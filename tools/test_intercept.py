"""Drill-hole scene: depth ruler steps, bit timing, the metres count-up, its sound cues and the layout.

    python3 tools/test_intercept.py
"""
import glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); os.chdir(ROOT)
import cairo
from engine import build, render, scenes, style

ok = True
def check(cond, msg):
    global ok
    print(("PASS " if cond else "FAIL ") + msg); ok = ok and bool(cond)

ENV = render.env_for(build.load_spec("videos/2026-12-21-chw"))
D = 6.0

def draw(sc, t):
    """(layout boxes, pixels) of one frame."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H); ctx = cairo.Context(surf)
    style.LAYOUT = []
    try:
        scenes.intercept(ctx, dict(sc, _n=1), t, D, ENV)
        surf.flush(); return list(style.LAYOUT), bytes(surf.get_data())
    finally:
        style.LAYOUT = None

texts = lambda boxes: [b[5] for b in boxes if b[0] == "text"]

# ruler: a round step, never more than 5 lines, at least 2 on any normal hole
for dmax in (24, 45, 60, 80, 90, 130, 260, 440, 660, 1200):
    s = scenes.depth_step(dmax)
    check(2 <= int(dmax / s) <= 5, f"{dmax}m hole -> every {s}m ({int(dmax / s)} lines)")

# timing: enter < middle < landed, count lasts at least 0.6s, a hit from surface or to the end of the hole works
for h in ({"from": 278, "width": 161, "depth": 440}, {"from": 19, "width": 2, "depth": 130},
          {"from": 0, "width": 638, "depth": 660}, {"from": 50, "width": 50, "depth": 100}):
    st, a, m, b = scenes.drill_times(h, 0)
    check(st <= a < m < b and b - a >= 0.6 - 1e-9, f"times in order for {h['from']}m + {h['width']}m of {h['depth']}m")
    p = scenes.ease_in_out(scenes.prog(a, st, scenes.DRILL[2])) * h["depth"]
    check(abs(p - h["from"]) < 0.5, f"the bit is at {h['from']}m when the callout opens ({p:.1f}m)")

# count-up: part way while the bit is in the hit, exact at rest, and nothing shown before the bit gets there
sc = {"type": "intercept", "title": "Test", "say": "x", "holes": [
    {"id": "A1", "from": 100, "width": 100, "depth": 220, "headline": "100m @ 1.50%", "sub": "from 100m"}]}
st, a, m, b = scenes.drill_times(sc["holes"][0], 0)
check(not any("@" in s for s in texts(draw(sc, a - 0.05)[0])), "no result on screen before the bit reaches the hit")
mid = [s for s in texts(draw(sc, (a + b) / 2)[0]) if "@" in s]
check(len(mid) == 1 and mid[0] != "100m @ 1.50%" and mid[0].endswith("m @ 1.50%"), f"metres part way, grade fixed ({mid})")
check("100m @ 1.50%" in texts(draw(sc, b + 0.01)[0]), "exact headline once landed")
check("50m" in texts(draw(sc, D)[0]) and "200m" in texts(draw(sc, D)[0]), "ruler labels on screen")
check(draw(sc, st + 0.4)[1] != draw(sc, st + 0.5)[1], "the bit moves between frames")

# cues: a tick as each callout opens, a hit as the lead result lands
two = dict(sc, holes=[sc["holes"][0], dict(sc["holes"][0], id="A2", **{"from": 20, "width": 10})])
c = scenes.cues(two, D)
check([k for _, k in c].count("tick") == 2 and [k for _, k in c].count("hit") == 1, "two ticks and one hit")
check(any(k == "hit" and abs(t_ - b) < 1e-6 for t_, k in c), "the hit lands with the count")


# headline cards: never above the surface line (a hit from surface used to sit on "SURFACE" and the rig), never
# overlapping each other, never past the bottom, and a card with room stays centred on its hit as before
gy, bot = 600, 1500
ys = scenes.card_ys([gy + 3, gy + 700], gy, bot)
check(ys[0] >= gy + 18 and ys[1] == gy + 700 - 64, f"surface card drops below the line, deep card unchanged ({ys})")
ys = scenes.card_ys([gy + 300, gy + 330], gy, bot)
check(ys[0] == gy + 236 and abs(ys[1] - ys[0]) >= scenes.CARD_H + scenes.CARD_GAP, f"close hits don't stack ({ys})")
ys = scenes.card_ys([gy + 2, gy + 6], gy, bot)
check(ys[1] - ys[0] >= scenes.CARD_H + scenes.CARD_GAP and min(ys) >= gy + 18, f"two surface hits stack downward ({ys})")
ys = scenes.card_ys([gy + 700, gy + 120], gy, bot)
check(ys[0] == gy + 636 and ys[1] == gy + 56, f"listed deep first: each card stays by its own hit ({ys})")
ys = scenes.card_ys([bot - 10, bot - 5], gy, bot)
check(all(y + scenes.CARD_H <= bot for y in ys) and abs(ys[1] - ys[0]) >= scenes.CARD_H + scenes.CARD_GAP,
      f"cards near the bottom stay on screen and apart ({ys})")
surf = dict(sc, holes=[{"id": "S1", "from": 0, "width": 4, "depth": 40, "headline": "4m @ 5.2% Sb", "sub": "from surface"},
                       {"id": "S2", "from": 76, "width": 24, "depth": 100, "headline": "24m @ 2.9 g/t", "sub": "to end"}])
boxes, _ = draw(surf, D)
lab = [b_ for b_ in boxes if b_[0] == "text" and b_[5].startswith("SURFACE")][0]
heads = [b_ for b_ in boxes if b_[0] == "text" and b_[5] in ("4m @ 5.2% Sb", "24m @ 2.9 g/t")]
check(len(heads) == 2 and all(h[2] > lab[4] for h in heads), "a hit from surface: both headlines sit below the SURFACE label")

# every published drill scene: exact headlines at rest, count finished in good time, note inside the panel's width
# and clear of the subtitles
for d in sorted(glob.glob("videos/*")):
    spec = build.load_spec(d)
    for s in spec.SCENES:
        if s["type"] != "intercept": continue
        boxes, _ = draw(s, D); tx = texts(boxes); slug = os.path.basename(d)
        check(all(h["headline"] in tx for h in s["holes"]), f"{slug}: headlines exact at rest")
        check(all(scenes.drill_times(h, j)[3] < 3.6 for j, h in enumerate(s["holes"])), f"{slug}: all landed by 3.6")
        note = [b_ for b_ in boxes if b_[0] == "text" and b_[5] == s.get("note")]
        check(not s.get("note") or (note and note[0][4] <= style.SUB_Y - 15 and note[0][3] <= style.X1 + 2),
              f"{slug}: note fits and clears the subtitles")

print("all passed" if ok else "FAILED"); sys.exit(0 if ok else 1)
