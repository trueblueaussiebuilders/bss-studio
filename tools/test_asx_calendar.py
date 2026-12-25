"""ASX trading calendar for quote dating: holidays and early closes (python3 tools/test_asx_calendar.py).

A quote fetched on an ASX holiday must be dated the last trading day, not the holiday. On 25 Dec 2026 ML8's
24 Dec close was stored as a 25 Dec close and the previous close (23 Dec) as 24 Dec, so the price guard compared
the video with the wrong day."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "publish"))
import quotes as Q
from zoneinfo import ZoneInfo

D = dt.date
SYD = ZoneInfo("Australia/Sydney")
fails = 0


def check(name, got, want):
    global fails
    ok = got == want
    fails += not ok
    print(("ok  " if ok else "FAIL"), name, "->", got, "" if ok else f"(want {want})")


def at(y, m, d, h, mi=0):
    return dt.datetime(y, m, d, h, mi, tzinfo=SYD)


# published ASX trading holidays
check("2026 holidays", sorted(Q.asx_holidays(2026)),
      [D(2026, 1, 1), D(2026, 1, 26), D(2026, 4, 3), D(2026, 4, 6), D(2026, 4, 25), D(2026, 6, 8),
       D(2026, 12, 25), D(2026, 12, 28)])
check("2027 holidays", sorted(Q.asx_holidays(2027)),
      [D(2027, 1, 1), D(2027, 1, 26), D(2027, 3, 26), D(2027, 3, 29), D(2027, 4, 25), D(2027, 6, 14),
       D(2027, 12, 27), D(2027, 12, 28)])
check("2022 Christmas on Sunday", sorted(d for d in Q.asx_holidays(2022) if d.month == 12), [D(2022, 12, 26), D(2022, 12, 27)])
check("2025 Easter", Q._easter(2025), D(2025, 4, 20))
check("2028 New Year's Day Sat -> Mon 3 Jan", D(2028, 1, 3) in Q.asx_holidays(2028), True)

# dating a fetch
check("Christmas Day fetch (the ML8 case)", Q.asx_day(at(2026, 12, 25, 16, 46)), ("2026-12-24", "close"))
check("24 Dec after the early close", Q.asx_day(at(2026, 12, 24, 15, 0)), ("2026-12-24", "close"))
check("24 Dec before the early close", Q.asx_day(at(2026, 12, 24, 13, 0)), ("2026-12-24", "intraday"))
check("31 Dec after the early close", Q.asx_day(at(2026, 12, 31, 14, 30)), ("2026-12-31", "close"))
check("Boxing Day substitute (Mon 28 Dec)", Q.asx_day(at(2026, 12, 28, 17, 0)), ("2026-12-24", "close"))
check("Tue 29 Dec before the open", Q.asx_day(at(2026, 12, 29, 9, 0)), ("2026-12-24", "close"))
check("New Year's Day 2027", Q.asx_day(at(2027, 1, 1, 18, 0)), ("2026-12-31", "close"))
check("Easter Monday", Q.asx_day(at(2026, 4, 6, 17, 0)), ("2026-04-02", "close"))
check("normal weekday close", Q.asx_day(at(2026, 12, 2, 17, 0)), ("2026-12-02", "close"))
check("normal weekday 4:14pm", Q.asx_day(at(2026, 12, 2, 16, 14)), ("2026-12-02", "intraday"))
check("Saturday", Q.asx_day(at(2026, 12, 5, 12, 0)), ("2026-12-04", "close"))
check("Monday before the open", Q.asx_day(at(2026, 12, 7, 8, 0)), ("2026-12-04", "close"))
check("previous close before 24 Dec", Q.prev_trading_day(D(2026, 12, 24)), D(2026, 12, 23))
check("previous close before 29 Dec", Q.prev_trading_day(D(2026, 12, 29)), D(2026, 12, 24))

print("all passed" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)
