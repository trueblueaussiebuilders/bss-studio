"""Offline tests for publish/quotes.py: a local web server stands in for Yahoo's chart API and the ASX header API.

  python3 tools/test_quotes.py
"""
import datetime, http.server, json, os, sys, tempfile, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "publish"))

STATE = {"yahoo": "ok", "asx": "ok", "hits": []}
AEDT = 11 * 3600


def ts(day, hour_local=16, off=AEDT):
    d = datetime.datetime.fromisoformat(day).replace(tzinfo=datetime.timezone.utc)
    return int((d + datetime.timedelta(hours=hour_local) - datetime.timedelta(seconds=off)).timestamp())


def yahoo_body():
    days = ["2026-11-26", "2026-11-27", "2026-11-30", "2026-12-01", "2026-12-02"]
    stamps = [ts(d) for d in days] + [ts("2026-12-02", 16, AEDT) + 60]   # live bar repeats the last day
    closes = [0.105, None, 0.098, 0.1, 0.0985, 0.099]
    return {"chart": {"result": [{"meta": {"currency": "AUD", "gmtoffset": AEDT},
                                  "timestamp": stamps, "indicators": {"quote": [{"close": closes}]}}], "error": None}}


ASX_BODY = {"data": {"priceLast": 0.099, "marketCap": 17234567, "numberOfShares": 174086535,
                     "priceLastDate": "2026-12-02T16:10:00+1100", "displayName": "LITHIUM PLUS", "nested": {"x": 1}}}


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        STATE["hits"].append(self.path)
        if "/v8/finance/chart/" in self.path:
            mode, body = STATE["yahoo"], yahoo_body()
            if mode == "empty":
                body = {"chart": {"result": None, "error": {"code": "Not Found"}}}
        elif "/asx-research/" in self.path:
            mode, body = STATE["asx"], ASX_BODY
        else:
            mode, body = "down", None
        if mode == "down":
            self.send_response(503); self.end_headers(); return
        b = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)


def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    os.environ.update(QUOTE_YAHOO_BASE=base, QUOTE_YAHOO_BASE2=base, QUOTE_ASX_BASE=base, QUOTE_TIMEOUT="3",
                      NO_PROXY="127.0.0.1,localhost", no_proxy="127.0.0.1,localhost")
    import quotes as Q
    Q.YAHOO = Q.YAHOO2 = Q.ASX = base
    out = tempfile.mkdtemp()
    fails = []

    def check(name, cond):
        print(("ok   " if cond else "FAIL ") + name)
        if not cond:
            fails.append(name)

    # 1. both sources up
    q = Q.fetch("lpm")
    check("ticker upper-cased, .AX asked for", q["ticker"] == "LPM" and any("/LPM.AX?" in h for h in STATE["hits"]))
    check("close is the last ASX day, in Sydney time", q["close"] == {"value": 0.099, "date": "2026-12-02", "source": "Yahoo Finance"})
    check("null closes skipped, one row per day", [r[0] for r in q["history"]] ==
          ["2026-11-26", "2026-11-30", "2026-12-01", "2026-12-02"])
    check("market cap and shares from ASX, dated", q["market_cap"]["value"] == 17234567 and q["shares"]["value"] == 174086535
          and q["market_cap"]["date"] == "2026-12-02")
    check("ASX raw keeps scalars only", "nested" not in q["asx_raw"] and q["asx_raw"]["displayName"] == "LITHIUM PLUS")
    check("no errors when both work", "errors" not in q)
    check("saved", Q.save(q, out) and Q.load("LPM", out)["close"]["date"] == "2026-12-02")
    s = Q.summary(Q.load("LPM", out))
    check("summary shows close date and market cap", "on 2026-12-02" in s and "A$17.2m" in s and "174.1m" in s)

    # 2. Yahoo down: ASX alone gives a dated close; market cap kept
    STATE["yahoo"] = "down"
    q = Q.fetch("LPM")
    check("yahoo down: close falls back to ASX, dated", q["close"]["source"] == "ASX" and q["close"]["date"] == "2026-12-02")
    check("yahoo down: error recorded, no history", any(e.startswith("yahoo") for e in q["errors"]) and "history" not in q)

    # 3. ASX down: history and close from Yahoo, no market cap
    STATE["yahoo"], STATE["asx"] = "ok", "down"
    q = Q.fetch("LPM")
    check("asx down: Yahoo close and history kept", q["close"]["value"] == 0.099 and len(q["history"]) == 4 and "market_cap" not in q)

    # 4. both down: nothing written, previous file untouched, exit 1
    STATE["yahoo"], STATE["asx"] = "empty", "down"
    before = open(os.path.join(out, "LPM.json")).read()
    rc = Q.main(["LPM", "--out", out])
    check("both down: exit 1, previous file kept", rc == 1 and open(os.path.join(out, "LPM.json")).read() == before)

    # 5. CLI: comma list, show without network
    STATE["yahoo"], STATE["asx"] = "ok", "ok"
    rc = Q.main(["LPM,aar", "--out", out])
    check("comma list fetches each ticker", rc == 0 and Q.load("AAR", out) is not None)
    STATE["hits"].clear()
    rc = Q.main(["LPM", "XYZ", "--show", "--out", out])
    check("--show uses no network", rc == 0 and not STATE["hits"])

    # 6. featured window
    fp = os.path.join(out, "featured.txt")
    open(fp, "w").write("# date ticker\n2026-11-30 AT4\n2026-10-01 OLD\n2026-12-02 LPM\n2026-11-30 AT4\n")
    check("featured(): last N days, no repeats", Q.featured(30, fp, datetime.date(2026, 12, 2)) == ["AT4", "LPM"])

    srv.shutdown()
    print("\nall passed" if not fails else f"\n{len(fails)} FAILED")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
