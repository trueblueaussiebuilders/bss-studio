"""Hook chips and a `{text}` hook stat count up like stats and big figures (backlog #8). Offline, no voice.

  python3 tools/test_hook_count.py
"""
import os, sys, glob, runpy, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo
from engine import build, layout, scenes, render, style
from engine.style import W, H, SLOW

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = True


def check(name, cond, extra=""):
    global ok
    print(("ok   " if cond else "FAIL ") + name + (f"  ({extra})" if extra and not cond else ""))
    ok &= bool(cond)


CHIPS = [{"label": "Namibia resource", "text": "129Mlb"},
         {"label": "Market value", "value": 126.5, "prefix": "A$", "suffix": "m", "dp": 1},
         {"label": "Next", "text": "Pilot assays, Jan"}]


def spec(hook):
    m = types.SimpleNamespace()
    m.META = {"kind": "stock", "date": "2026-12-16", "ticker": "TST", "company": "Test", "commodity": "gold"}
    m.SCENES = [hook, {"type": "versus", "title": "Both *sides*", "for": {"points": ["One"]},
                       "against": {"points": ["One"]}, "say": "The catch."}]
    m.CAPTION = ""
    return m


def drawn(hook, real_t):
    """Every text string the hook draws at real time real_t."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    style.LAYOUT = []
    try:
        scenes.hook(ctx, dict(hook), real_t * SLOW, 4 * SLOW, render.env_for(spec(hook)))
        return [b[-1] for b in style.LAYOUT if b[0] == "text"]
    finally:
        style.LAYOUT = None


hook = {"type": "hook", "kicker": "ASX:TST", "title": "Most of this ore is *waste*", "chips": CHIPS, "say": "Hook."}
mid, end = drawn(hook, 1.5), drawn(hook, 4.0)
mid_chip = [s for s in mid if s.endswith("Mlb")]
check("text chip is counting at 1.5s", mid_chip and mid_chip[0] != "129Mlb", mid_chip)
check("text chip lands exactly on its text", "129Mlb" in end, end)
check("word chip never changes", "Pilot assays, Jan" in end and "Pilot assays, Jan" in drawn(hook, 1.8))
check("numeric chip still counts", any(s.startswith("A$") and s != "A$126.5m" for s in mid) and "A$126.5m" in end)
for txt in ("1997", "Q1 2027", "Resource, Jan", "5-10%", "1:4"):
    h = dict(hook, chips=[{"label": "X", "text": txt}])
    check(f"'{txt}' chip stays static", drawn(h, 1.5).count(txt) == 1)
h = dict(hook, chips=[{"label": "X", "text": "129Mlb", "count": False}])
check("count: False keeps a chip static", "129Mlb" in drawn(h, 1.5))

# a {text} hook stat
st = {"text": "~A$23m", "caption": "cash at 30 Sep"}
h = dict(hook, stat=st)
m1, e1 = drawn(h, 0.5), drawn(h, 2.0)
check("text stat counts at 0.5s", not any(s == "~A$23m" for s in m1) and any(s.startswith("~A$") for s in m1), m1)
check("text stat lands exactly", "~A$23m" in e1)
check("hook_counts: value, counting text, static text",
      scenes.hook_counts({"value": 3}) and scenes.hook_counts(st) and not scenes.hook_counts({"text": "Q2 2027"})
      and not scenes.hook_counts({"text": "9x", "count": False}))
hit = [t for t, k in scenes.cues(dict(hook, stat=st), 4 * SLOW) if k == "hit"][0]
check("text stat's hit lands as the figure lands, by 1.5s real", hit == scenes.settles(st, 0.2, 0.9, value=scenes.big_value)
      and hit / SLOW <= 1.5, hit / SLOW)
check("static text stat keeps the 0.95 underline hit",
      [t for t, k in scenes.cues(dict(hook, stat={"text": "Q2 2027"}), 4 * SLOW) if k == "hit"] == [0.95])
check("value stat hit unchanged", [t for t, k in scenes.cues(dict(hook, stat={"value": 88, "suffix": "%"}), 4 * SLOW)
                                    if k == "hit"] == [scenes.settles({"value": 88, "suffix": "%"}, 0.2, 0.9)])
s = spec(dict(hook, stat=st))
got = layout.check(s, build._guess_timeline(s))
check("layout clean with a text stat and text chips", not got, got)

# every video's hook still lands on exactly its spec text
for path in sorted(glob.glob(os.path.join(ROOT, "videos", "*", "spec.py"))):
    sp = runpy.run_path(path)
    hk = next((x for x in sp["SCENES"] if x.get("type") == "hook"), None)
    if not hk: continue
    end = drawn(hk, 4.0)
    want = [scenes.value_of(c) for c in hk.get("chips", [])[:3]]
    check(f"{os.path.basename(os.path.dirname(path))}: chips land on their spec text", all(w in end for w in want),
          [w for w in want if w not in end])

print("all ok" if ok else "FAILURES")
sys.exit(0 if ok else 1)
