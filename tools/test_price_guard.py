"""Offline tests for the price guard in tools/check.py and the stats-card text count-up in engine/scenes.py.

  python3 tools/test_price_guard.py
"""
import json, os, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "tools"))
import check  # noqa: E402

FAILS = []


def ok(cond, name):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAILS.append(name)


def quotes(root, tk="TST", history=(("2026-12-08", 1.165), ("2026-12-09", 1.06)), shares=132191358):
    os.makedirs(os.path.join(root, "data", "quotes"), exist_ok=True)
    last = history[-1] if history else None
    json.dump({"ticker": tk, "history": [list(h) for h in history],
               "close": {"value": last[1], "date": last[0]} if last else {},
               "shares": {"value": shares, "date": "2026-12-09"}},
              open(os.path.join(root, "data", "quotes", f"{tk}.json"), "w"))


def meta(asof="Price: close 9 Dec 2026", date="2026-12-09", tk="TST", kind="stock"):
    return {"kind": kind, "ticker": tk, "date": date, "asof": asof}


def stats(*items):
    return [{"type": "hook", "say": "x"}, {"type": "stats", "say": "x", "items": list(items)}]


MV = {"label": "Market value", "value": 140.1, "prefix": "A$", "suffix": "m", "dp": 1}
SP = {"label": "Share price", "value": 1.06, "prefix": "A$", "dp": 2}

with tempfile.TemporaryDirectory() as root:
    quotes(root)
    g = lambda m, s: check.price_guard(m, s, root=root)
    ok(check.asof_date("Price: close 9 Dec 2026").isoformat() == "2026-12-09", "asof date parsed")
    ok(check.asof_date("Prices: 12 November 2026").isoformat() == "2026-11-12", "long month name parsed")
    ok(check.asof_date("Data: ASX releases") is None, "no date -> None")
    ok(g(meta(), stats(MV, SP)) == [], "matching market value and price: no warnings")
    ok(g(meta(), stats({**MV, "value": 154.0})) != [], "market value off by 10% warns")
    ok(any("A$140.1m" in w for w in g(meta(), stats({**MV, "value": 154.0}))), "warning names the expected value")
    ok(g(meta(), stats({**MV, "value": 140})) == [], "rounded market value (A$140m) passes")
    ok(g(meta(), stats({"label": "Market cap", "text": "~A$140m"})) == [], "text market cap passes")
    ok(g(meta(), stats({"label": "Market cap", "text": "A$0.15bn"})) != [], "text market cap in bn compared")
    ok(g(meta(), stats({**SP, "value": 1.165})) != [], "previous day's price warns")
    ok(g(meta(), stats({"label": "Share price", "text": "A$1.06"})) == [], "text share price passes")
    ok(g(meta(asof="Price: close 8 Dec 2026"), stats({**SP, "value": 1.165})) == [], "price matches its own asof date")
    ok(any("no TST close" in w for w in g(meta(asof="Price: close 7 Dec 2026"), stats(SP))) is False,
       "asof before the quote history: no 'no close' noise")
    ok(any("no TST close" in w for w in g(meta(asof="Price: close 10 Dec 2026", date="2026-12-10"), stats(SP))),
       "asof inside the history with no close warns")
    ok(any("days before" in w for w in g(meta(asof="Price: close 1 Dec 2026"), stats(SP))), "stale asof warns")
    ok(any("has no date" in w for w in g(meta(asof="Data: ASX releases"), stats(SP))), "undated asof warns")
    ok(g(meta(kind="macro"), stats({**MV, "value": 999})) == [], "macro videos skipped")
    ok(g(meta(tk="NOFILE"), stats({**MV, "value": 999})) == [], "no quote file: skipped")
    ok(g(meta(), stats({"label": "Plant capex", "value": 155, "prefix": "A$", "suffix": "m"})) == [],
       "other A$ figures ignored")
    ok(g(meta(), stats({"label": "Gold price", "value": 4200, "prefix": "US$", "suffix": "/oz"})) == [],
       "US$ commodity price ignored")
    hook_chip = [{"type": "hook", "say": "x", "chips": [{"label": "Market cap", "text": "A$190m"}]}]
    ok(g(meta(), hook_chip) != [], "hook chip market cap checked")

# every video in videos/ still passes check.py (the guard only warns)
rc = [check.main(os.path.join(ROOT, "videos", d)) for d in sorted(os.listdir(os.path.join(ROOT, "videos")))]
ok(all(r == 0 for r in rc), f"check.py passes for all {len(rc)} videos")

# stats cards: text figures count up, land exactly, and keep their size
from engine import scenes  # noqa: E402
it = {"label": "US EXIM interest", "text": "US$190m"}
ok(scenes.big_value(it, 0.5) == "US$95m", "stats text counts up (US$95m halfway)")
ok(scenes.big_value(it, 1.0) == "US$190m", "stats text lands on the exact text")
ok(scenes.big_value({**it, "count": False}, 0.5) == "US$190m", "count: False keeps it static")
ok(scenes.big_value({"label": "Mining lease", "text": "Granted Sep 2026"}, 0.3) == "Granted Sep 2026", "words never count")
ok(scenes.big_value({"label": "Lands", "text": "2027"}, 0.5) == "2027", "a bare year never counts")
ok(scenes.big_value({"label": "Start", "text": "2027 start"}, 0.5) == "2027 start", "a year with words never counts")
ok(scenes.big_value({"label": "Market value", "value": 140.1, "prefix": "A$", "suffix": "m", "dp": 1}, 1.0) == "A$140.1m",
   "numeric values unchanged")

print(f"\n{'FAILED ' + str(len(FAILS)) if FAILS else 'all passed'}")
sys.exit(1 if FAILS else 0)
