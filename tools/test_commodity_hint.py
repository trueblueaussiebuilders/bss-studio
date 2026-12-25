"""check.py warns when META["commodity"] has no element tile (python3 tools/test_commodity_hint.py)."""
import glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check

fails = 0
def ok(name, cond):
    global fails
    fails += not cond
    print(("ok  " if cond else "FAIL"), name)

known = check.known_commodities()
ok("reads the tile table (30+ names)", len(known) >= 30 and {"gold", "copper", "rubidium", "commodities"} <= known)
ok("known commodity: no warning", check.commodity_hint({"commodity": "copper"}) == [])
ok("case doesn't matter", check.commodity_hint({"commodity": "Rare Earths"}) == [])
ok("unknown commodity warns", len(check.commodity_hint({"commodity": "caesium"})) == 1)
ok("warning names the fix", "engine/style.py" in check.commodity_hint({"commodity": "caesium"})[0])
ok("no commodity: no warning", check.commodity_hint({}) == [])
# no false alarms on anything already made
quiet = [os.path.basename(f) for f in sorted(glob.glob(os.path.join(ROOT, "videos", "*")))
         if os.path.exists(os.path.join(f, "spec.py")) and check.commodity_hint(check.load(f).META)]
ok(f"every published video is quiet ({', '.join(quiet) or 'none flagged'})", not quiet)
print("all passed" if not fails else f"{fails} FAILED"); sys.exit(1 if fails else 0)
