"""Tests for the `big` scene's resource category bar (`split`).
Run: python3 tools/test_split.py

Checks split_items keeps 2 to 3 positive items and ignores bad input (so a malformed spec still builds),
segments are drawn in proportion to their values, the cues add one tick per segment and push the parts'
ticks after them (no bunching), a big scene without `split` keeps its old timing, the worst cases lay out
clean (1 and 2-line titles and captions, 2 or 3 segments, a tiny segment, long labels, with and without
parts and sub), and every video in videos/ still lays out clean.
"""
import glob, importlib.util, os, sys, types

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import cairo  # noqa: E402
from engine import build, layout, render, scenes, style  # noqa: E402

fails = 0


def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name); fails += 0 if cond else 1
    return cond


si = scenes.split_items
check("split_items: two items kept", len(si({"split": [{"label": "Ind", "value": 1}, {"label": "Inf", "value": 2}]})) == 2)
check("split_items: one item is no bar", si({"split": [{"label": "Ind", "value": 1}]}) == [])
check("split_items: zero/negative values dropped", si({"split": [{"label": "M", "value": 0}, {"label": "I", "value": 3},
                                                                 {"label": "F", "value": -1}]}) == [])
check("split_items: caps at 3", len(si({"split": [{"label": str(i), "value": 1} for i in range(5)]})) == 3)
check("split_items: missing or junk -> no bar", si({}) == [] and si({"split": "x"}) == [] and si({"split": None}) == [])

base = {"type": "big", "title": "x", "value": 62.5, "suffix": "Mt", "dp": 1, "caption": "c",
        "parts": [{"label": "A", "value": 1}, {"label": "B", "value": 2}]}
old = scenes.cues(base, 6.0)
new = scenes.cues(dict(base, split=[{"label": "Indicated", "value": 38.8}, {"label": "Inferred", "value": 23.7}]), 6.0)
check("no split: cues unchanged (2 part ticks at the old times)",
      [t for t, k in old if k == "tick"] == [scenes.BIG_PARTS[0], scenes.BIG_PARTS[0] + scenes.BIG_PARTS[1]])
nt = [t for t, k in new if k == "tick"]
check(f"split: 2 segment ticks then 2 part ticks, in order, >=0.2s apart ({[round(x, 2) for x in nt]})",
      len(nt) == 4 and nt == sorted(nt) and min(b - a for a, b in zip(nt, nt[1:])) >= 0.2)


def spec_of(scs):
    m = types.SimpleNamespace()
    m.META = {"kind": "stock", "date": "2026-12-11", "ticker": "TST", "company": "Test", "commodity": "silver",
              "asof": "Price: close 11 Dec 2026", "cover": ["x"]}
    m.SCENES = [{"type": "hook", "title": "Hook", "say": "Hook line."}] + scs + \
        [{"type": "list", "title": "After", "items": ["a"], "say": "x"}]   # big is never the last scene
    m.CAPTION = ""; m.SOURCES = []
    return m


# segment widths follow the values: render the rest frame and measure the accent pixels on the bar's row
sc = dict(base, split=[{"label": "Indicated", "value": 75}, {"label": "Inferred", "value": 25}], title="t", say="x")
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H); ctx = cairo.Context(surf)
env = render.env_for(spec_of([sc])); style.LAYOUT = []
scenes.big(ctx, dict(sc, _n=1), 5.0, 8.0, env)
bar = [b for b in style.LAYOUT if b[5] == "split"]; style.LAYOUT = None
check("split bar recorded for the layout guard", len(bar) == 1)
if bar:
    _, x0, y0, x1, y1, _ = bar[0]; row = int((y0 + y1) / 2); stride = surf.get_stride(); data = surf.get_data()
    reds = []
    for x in range(int(x0), int(x1)):
        b, g, r = data[row * stride + x * 4], data[row * stride + x * 4 + 1], data[row * stride + x * 4 + 2]
        reds.append(r - max(g, b))
    strong = sum(1 for v in reds if v > 120); weak = sum(1 for v in reds if 25 < v <= 120)
    check(f"segments in proportion: strong {strong}px vs weaker {weak}px (~3:1)", 2.4 < strong / max(1, weak) < 3.8)

# mid-animation: the first segment is part-grown and the second hasn't started
style.LAYOUT = []
surf2 = cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H); ctx2 = cairo.Context(surf2)
scenes.big(ctx2, dict(sc, _n=1), scenes.BIG_SPLIT[0] + 0.15, 8.0, env); style.LAYOUT = None
d2 = surf2.get_data(); s2 = surf2.get_stride()
if bar:
    reds2 = [d2[row * s2 + x * 4 + 2] - max(d2[row * s2 + x * 4], d2[row * s2 + x * 4 + 1]) for x in range(int(x0), int(x1))]
    grown = sum(1 for v in reds2 if v > 120)
    check(f"mid-grow: first segment partly drawn ({grown}px of {strong}px), second not yet",
          0 < grown < strong and sum(1 for v in reds2 if 25 < v <= 120) <= 6)

cases = []
for title in ["Silver, with *indium* inside", "A much longer title that wraps onto *two lines* here"]:
    for cap in ["Orient resource", "Orient resource, Indicated + Inferred, at a 30 g/t silver equivalent cut-off"]:
        for split in ([{"label": "Indicated", "value": 38.8}, {"label": "Inferred", "value": 23.7}],
                      [{"label": "Measured", "value": 0.5}, {"label": "Indicated", "value": 12.3}, {"label": "Inferred", "value": 19.9}],
                      [{"label": "Indicated resource", "value": 95}, {"label": "Inferred resource", "value": 5}]):
            for parts in (base["parts"], [dict(p, note="note") for p in base["parts"]] + [{"label": "C", "text": "81.5 g/t"}], []):
                cases.append({"type": "big", "label": "The orebody", "title": title, "value": 62.5, "suffix": "Mt", "dp": 1,
                              "caption": cap, "split": split, "parts": parts,
                              "sub": "Contained metal in the ground, before mining and recovery.", "say": "x"})
bad = []
for i, c in enumerate(cases):
    s_ = spec_of([c]); probs = layout.check(s_, build._guess_timeline(s_))
    if probs: bad.append((i, probs))
check(f"layout clean: {len(cases)} big+split cases", not bad) or print("   ", bad[:3])

for d in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "videos", "*", "spec.py"))):
    s = importlib.util.spec_from_file_location("v", d); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    probs = layout.check(m, build._guess_timeline(m))
    check(f"layout clean: {os.path.basename(os.path.dirname(d))}", not probs) or print("   ", probs)

print("\nall passed" if not fails else f"\n{fails} failed"); sys.exit(1 if fails else 0)
