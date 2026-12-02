"""Offline tests for publish/quotes.py: a local web server stands in for Yahoo's chart API and the ASX header API.

  python3 tools/test_quotes.py
"""
import datetime, http.server, json, os, sys, tempfile, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "publish"))

STATE = {"yahoo": "ok", "asx": "ok", "stooq": "down", "hits": []}
STOOQ_CSV = "Date,Open,High,Low,Close,Volume\n2025-01-02,1,1,1,0.5,10\n2026-11-30,0.1,0.1,0.09,0.097,5000\n2026-12-01,0.1,0.1,0.09,0.096,5000\n"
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
            if STATE["asx"] == "ks":     # the real ASX shape: header undated, shares in key-statistics
                mode = "ok"
                body = ({"data": {"numOfShares": 168345000, "priceClose": 0.09, "priceFiftyTwoWeekHigh": 0.2,
                                  "priceFiftyTwoWeekLow": 0.085}} if "key-statistics" in self.path else
                        {"data": {"priceLast": 0.099, "marketCap": 15151050, "symbol": "LPM"}})
            if STATE["asx"] == "undated":
                mode, body = "ok", {"data": {k: v for k, v in ASX_BODY["data"].items() if k != "priceLastDate"}}
        elif self.path.startswith("/q/d/l/"):
            if STATE["stooq"] == "down":
                self.send_response(503); self.end_headers(); return
            b = STOOQ_CSV.encode() if STATE["stooq"] == "ok" else b"No data"
            self.send_response(200); self.send_header("Content-Length", str(len(b))); self.end_headers()
            self.wfile.write(b); return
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
    os.environ.update(QUOTE_YAHOO_BASE=base, QUOTE_YAHOO_BASE2=base, QUOTE_ASX_BASE=base, QUOTE_STOOQ_BASE=base, QUOTE_TIMEOUT="3",
                      NO_PROXY="127.0.0.1,localhost", no_proxy="127.0.0.1,localhost")
    import quotes as Q
    Q.YAHOO = Q.YAHOO2 = Q.ASX = Q.STOOQ = base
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

    # 6. Yahoo rate-limited (what GitHub's runners get): Stooq gives history; an undated ASX price is dated by
    #    the fetch time and, after the close, becomes the close and the history's last row
    STATE["yahoo"], STATE["stooq"], STATE["asx"] = "down", "ok", "undated"
    real = Q.asx_day
    Q.asx_day = lambda now=None: ("2026-12-02", "close")
    q = Q.fetch("LPM")
    Q.asx_day = real
    check("stooq history used, old rows trimmed", q["history"][0] == ["2026-11-30", 0.097])
    check("dated ASX close is newer, so it's the close and joins the history",
          q["close"] == {"value": 0.099, "date": "2026-12-02", "source": "ASX"} and q["history"][-1] == ["2026-12-02", 0.099])
    Q.asx_day = lambda now=None: ("2026-12-02", "intraday")
    q = Q.fetch("LPM")
    Q.asx_day = real
    check("intraday ASX price never becomes the close", q["close"]["source"] == "Stooq" and q["close"]["date"] == "2026-12-01"
          and q["asx_price"]["kind"] == "intraday")
    STATE["stooq"] = "nodata"
    check("stooq 'No data' is an error, not a crash", any(e.startswith("stooq") for e in Q.fetch("LPM")["errors"]))
    STATE["yahoo"], STATE["stooq"], STATE["asx"] = "ok", "down", "ok"

    # 6b. history grows run by run when no history source works (ASX-only, as on GitHub today)
    STATE["yahoo"], STATE["stooq"], STATE["asx"] = "down", "down", "ks"
    out2 = tempfile.mkdtemp()
    for day, prev in (("2026-12-01", 0.1), ("2026-12-02", 0.09)):
        Q.asx_day = lambda now=None, d=day: (d, "close")
        q = Q.fetch("LPM")
        Q.save(q, out2)
    Q.asx_day = real
    h = Q.load("LPM", out2)["history"]
    check("ASX-only: previous close + close, merged across runs (official previous close wins)", h == [["2026-11-30", 0.09], ["2026-12-01", 0.09], ["2026-12-02", 0.099]])
    q = Q.load("LPM", out2)
    check("numOfShares read; market cap = shares x last price, not the header's",
          q["shares"]["value"] == 168345000 and q["market_cap"]["value"] == round(168345000 * 0.099)
          and q["range_52w"] == {"low": 0.085, "high": 0.2, "date": "2026-12-02", "source": "ASX"})
    STATE["yahoo"], STATE["stooq"], STATE["asx"] = "ok", "down", "ok"

    # 7. which day an undated ASX price belongs to (Sydney time)
    U = lambda s: datetime.datetime.fromisoformat(s).replace(tzinfo=datetime.timezone.utc)
    check("Wed 4:52pm AEDT = that day's close", real(U("2026-12-02 05:52")) == ("2026-12-02", "close"))
    check("Wed 1pm AEDT = intraday", real(U("2026-12-02 02:00")) == ("2026-12-02", "intraday"))
    check("Mon 9am AEDT = Friday's close", real(U("2026-11-29 22:00")) == ("2026-11-27", "close"))
    check("Sunday = Friday's close", real(U("2026-11-29 03:00")) == ("2026-11-27", "close"))

    # 8. featured window
    fp = os.path.join(out, "featured.txt")
    open(fp, "w").write("# date ticker\n2026-11-30 AT4\n2026-10-01 OLD\n2026-12-02 LPM\n2026-11-30 AT4\n")
    check("featured(): last N days, no repeats", Q.featured(30, fp, datetime.date(2026, 12, 2)) == ["AT4", "LPM"])

    srv.shutdown()
    print("\nall passed" if not fails else f"\n{len(fails)} FAILED")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
