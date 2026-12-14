"""Tests for tools/check.py's authoring hints (warnings, never failures). Run: python3 tools/test_check_hints.py

split_hints: a resource `big` scene that names JORC categories (Measured/Indicated/Inferred) in its caption, sub,
title or parts but has no `split` gets a warning, so the confidence bar is used whenever it fits.
"""
import glob, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check  # noqa: E402

fails = 0


def ok(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name); fails += 0 if cond else 1


big = lambda **k: dict({"type": "big", "value": 62.5, "suffix": "Mt", "say": "x"}, **k)
ok("caption naming Indicated + Inferred, no split: warns",
   len(check.split_hints([big(caption="Orient resource, Indicated + Inferred")])) == 1)
w = check.split_hints([{"type": "hook"}, big(sub="12Mlb of it is inferred")])
ok("lower-case in sub warns, names the scene and category", len(w) == 1 and "scene 1" in w[0] and "Inferred" in w[0])
ok("a part's note counts", len(check.split_hints([big(parts=[{"label": "Koppies", "note": "Indicated 43.6Mlb"}])])) == 1)
ok("with a split: no warning", check.split_hints([big(caption="Indicated + Inferred",
                                                      split=[{"label": "Indicated", "value": 1}, {"label": "Inferred", "value": 2}])]) == [])
ok("no JORC words: no warning", check.split_hints([big(caption="contained tin")]) == [])
ok("other scene types ignored", check.split_hints([{"type": "versus", "for": {"points": ["60% Inferred"]}},
                                                     {"type": "stats", "items": [{"label": "Inferred"}]}]) == [])
ok("'inferring' isn't a JORC word", check.split_hints([big(caption="inferring a trend")]) == [])
for v in sorted(glob.glob(os.path.join(ROOT, "videos", "*", "spec.py"))):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check.py"), os.path.dirname(v)],
                       capture_output=True, text=True)
    ok(f"check.py still passes: {os.path.basename(os.path.dirname(v))}", r.returncode == 0)
sys.exit(1 if fails else 0)
