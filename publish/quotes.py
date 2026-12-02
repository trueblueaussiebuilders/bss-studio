"""Last ASX close, market cap and a year of daily closes for one or more tickers -> data/quotes/<TICKER>.json

  python publish/quotes.py LPM AAR            # fetch and write data/quotes/LPM.json, data/quotes/AAR.json
  python publish/quotes.py --featured 30      # every ticker in featured.txt from the last 30 days
  python publish/quotes.py --show LPM         # print what's saved (for writing a spec), no network

Runs on GitHub Actions (quote.yml), because the Claude sandbox can't reach quote sites. Two sources, both
optional: Yahoo Finance's chart API (dated daily closes, the last close and its date) and the ASX's own
company header API (last price, market cap, shares on issue). Whatever one source gives is kept if the other
fails; a ticker where both fail keeps its previous file untouched. Exit 1 if any ticker got nothing.

Every figure carries its date and source, so a spec can say "close 1 Dec 2026" rather than "~".
"""
import argparse, datetime, json, os, re, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "data", "quotes")
YAHOO = os.environ.get("QUOTE_YAHOO_BASE", "https://query1.finance.yahoo.com")
YAHOO2 = os.environ.get("QUOTE_YAHOO_BASE2", "https://query2.finance.yahoo.com")
ASX = os.environ.get("QUOTE_ASX_BASE", "https://asx.api.markitdigital.com")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
TIMEOUT = float(os.environ.get("QUOTE_TIMEOUT", "20"))


def get_json(url, tries=2):
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return json.loads(r.read().decode("utf-8"))
        except (urllib.error.URLError, ValueError, OSError) as e:
            err = e
            if i + 1 < tries:
                time.sleep(1.5)
    raise RuntimeError(f"{url.split('?')[0]}: {err}")


def yahoo(ticker, rng="1y"):
    """Daily closes from Yahoo's chart API. Dates are exchange-local (Sydney), so a close is dated the ASX day."""
    last = None
    for base in (YAHOO, YAHOO2):
        try:
            d = get_json(f"{base}/v8/finance/chart/{ticker}.AX?range={rng}&interval=1d&includePrePost=false")
            break
        except RuntimeError as e:
            last = e
    else:
        raise last
    res = (d.get("chart") or {}).get("result") or []
    if not res:
        raise RuntimeError(f"yahoo: no result for {ticker} ({(d.get('chart') or {}).get('error')})")
    r = res[0]
    meta = r.get("meta", {})
    off = int(meta.get("gmtoffset", 36000))
    ts = r.get("timestamp") or []
    closes = (((r.get("indicators") or {}).get("quote") or [{}])[0]).get("close") or []
    hist = []
    for t, c in zip(ts, closes):
        if c is None:
            continue
        day = (datetime.datetime.fromtimestamp(t, datetime.timezone.utc) + datetime.timedelta(seconds=off)).date()
        if hist and hist[-1][0] == day.isoformat():
            hist[-1][1] = round(c, 4)          # one row per day (the live bar can repeat the last day)
        else:
            hist.append([day.isoformat(), round(c, 4)])
    if not hist:
        raise RuntimeError(f"yahoo: no closes for {ticker}")
    return {"currency": meta.get("currency", "AUD"), "history": hist,
            "close": {"value": hist[-1][1], "date": hist[-1][0], "source": "Yahoo Finance"}}


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def asx(ticker):
    """The ASX website's company header: last price, market cap and shares on issue (field names vary, so search)."""
    d = get_json(f"{ASX}/asx-research/1.0/companies/{ticker.lower()}/header")
    data = d.get("data") or {}
    if not data:
        raise RuntimeError(f"asx: no data for {ticker}")
    flat = {k: v for k, v in data.items() if isinstance(v, (int, float, str)) or v is None}
    out = {"asx_raw": flat}
    price = next((_num(data[k]) for k in ("priceLast", "lastPrice", "price") if _num(data.get(k)) is not None), None)
    mcap = next((_num(data[k]) for k in ("marketCap", "marketCapitalisation") if _num(data.get(k)) is not None), None)
    shares = next((_num(data[k]) for k in ("numberOfShares", "sharesOnIssue", "sharesIssued")
                   if _num(data.get(k)) is not None), None)
    when = next((str(data[k])[:10] for k in ("priceLastDate", "dateLast", "lastTradeDate", "priceDate")
                 if data.get(k)), None)
    if price is not None:
        out["asx_price"] = {"value": price, "date": when, "source": "ASX"}
    if mcap is not None:
        out["market_cap"] = {"value": mcap, "date": when, "source": "ASX"}
    if shares is not None:
        out["shares"] = {"value": shares, "date": when, "source": "ASX"}
    return out


def fetch(ticker):
    ticker = ticker.upper()
    q = {"ticker": ticker, "fetched_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M")}
    errors = []
    for name, fn in (("yahoo", yahoo), ("asx", asx)):
        try:
            q.update(fn(ticker))
        except Exception as e:   # one source down must not stop the other
            errors.append(f"{name}: {e}")
    if "close" not in q and "asx_price" in q and q["asx_price"].get("date"):
        q["close"] = dict(q["asx_price"])
    if "market_cap" not in q and "shares" in q and "close" in q:
        q["market_cap"] = {"value": q["shares"]["value"] * q["close"]["value"], "date": q["close"]["date"],
                           "source": "shares x close"}
    if errors:
        q["errors"] = errors
    return q


def save(q, out_dir=OUT_DIR):
    """Write the quote unless it has nothing usable (then the previous file stays)."""
    if not any(k in q for k in ("close", "asx_price", "market_cap")):
        return False
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, f"{q['ticker']}.json"), "w") as f:
        json.dump(q, f, indent=1)
        f.write("\n")
    return True


def featured(days, path=os.path.join(ROOT, "featured.txt"), today=None):
    today = today or datetime.date.today()
    out = []
    for line in open(path):
        m = re.match(r"(\d{4}-\d{2}-\d{2})\s+([A-Z0-9]{3,4})\b", line.strip())
        if m and (today - datetime.date.fromisoformat(m.group(1))).days <= days and m.group(2) not in out:
            out.append(m.group(2))
    return out


def load(ticker, out_dir=OUT_DIR):
    p = os.path.join(out_dir, f"{ticker.upper()}.json")
    return json.load(open(p)) if os.path.exists(p) else None


def summary(q):
    def money(v):
        return f"A${v/1e9:.2f}bn" if v >= 1e9 else f"A${v/1e6:.1f}m"
    s = [f"{q['ticker']} (fetched {q['fetched_utc']} UTC)"]
    if "close" in q:
        c = q["close"]
        s.append(f"  close     A${c['value']:.4g}  on {c['date']}  ({c['source']})")
    if "asx_price" in q:
        c = q["asx_price"]
        s.append(f"  ASX last  A${c['value']:.4g}  {c.get('date') or '(undated)'}")
    if "market_cap" in q:
        c = q["market_cap"]
        s.append(f"  mkt cap   {money(c['value'])}  {c.get('date') or ''}  ({c['source']})")
    if "shares" in q:
        s.append(f"  shares    {q['shares']['value']/1e6:,.1f}m")
    h = q.get("history") or []
    if h:
        lo, hi = min(h, key=lambda r: r[1]), max(h, key=lambda r: r[1])
        s.append(f"  history   {len(h)} closes {h[0][0]} to {h[-1][0]}; low {lo[1]:.4g} ({lo[0]}), high {hi[1]:.4g} ({hi[0]})")
    for e in q.get("errors", []):
        s.append(f"  ! {e}")
    return "\n".join(s)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("tickers", nargs="*")
    ap.add_argument("--featured", type=int, metavar="DAYS", help="add every ticker featured in the last DAYS days")
    ap.add_argument("--show", action="store_true", help="print saved quotes, no network")
    ap.add_argument("--out", default=OUT_DIR)
    a = ap.parse_args(argv)
    tickers = []
    for arg in a.tickers:
        tickers += [t.upper() for t in re.split(r"[,\s]+", arg) if t and t.upper() not in tickers]
    if a.featured is not None:
        tickers += [t for t in featured(a.featured) if t not in tickers]
    if not tickers:
        ap.error("no tickers")
    if a.show:
        for t in tickers:
            q = load(t, a.out)
            print(summary(q) if q else f"{t}: no saved quote (run: gh workflow run quote.yml -f tickers={t})")
        return 0
    bad = []
    for t in tickers:
        q = fetch(t)
        ok = save(q, a.out)
        print(summary(q) + ("" if ok else "\n  -> nothing usable, previous file kept"))
        if not ok:
            bad.append(t)
    if bad:
        print(f"no quote for: {', '.join(bad)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
