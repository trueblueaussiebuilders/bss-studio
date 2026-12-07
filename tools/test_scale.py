"""Map scale bar: picks a round distance that matches the projection, finds a clear corner, stays off
continent-wide views, and `scale: false` turns it off.

    python3 tools/test_scale.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo
from engine import geo, scenes, style, render, build

ok = True
def check(cond, msg):
    global ok
    print(("PASS " if cond else "FAIL ") + msg); ok = ok and cond

# round distances
check(scenes.scale_km(2.0, 260) == 100, "2 px/km in 260 px -> 100 km")
check(scenes.scale_km(5.0, 260) == 50, "5 px/km in 260 px -> 50 km")
check(scenes.scale_km(0.05, 260) is None, "nothing fits when even 1000 km is too short to read")

# the bar's pixels match the projection's real distances (Kalgoorlie to Kambalda ~ 55 km)
rect = (60, 300, 960, 1000)
p = geo.Projection([120.7, -31.75, 122.25, -30.45], rect, pad=10)
a, b = (121.47, -30.75), (121.66, -31.20)
px = ((p(*a)[0] - p(*b)[0]) ** 2 + (p(*a)[1] - p(*b)[1]) ** 2) ** 0.5
km = geo.km_between(a, b)
check(abs(px / km - p.km()) / p.km() < 0.03, f"projection px/km matches great-circle distance ({px / km:.2f} vs {p.km():.2f})")

# placement: bottom-left first, moves when blocked, None when everything is blocked
check(scenes.scale_spot(rect, 200, [], None)[0] == rect[0] + 16, "clear map -> bottom-left")
bl = scenes.scale_spot(rect, 200, [], None)
moved = scenes.scale_spot(rect, 200, [(bl[0], bl[1], bl[0] + 50, bl[1] + 20)], None)
check(moved is not None and moved != bl, "a label in the bottom-left moves the bar to another corner")
everything = [(0, 0, 1080, 1920)]
check(scenes.scale_spot(rect, 200, everything, None) is None, "no clear corner -> no bar")


def record(sc, t=9.0):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H)
    ctx = cairo.Context(surf)
    env = render.env_for(build.load_spec("videos/2026-11-27-aar"))
    style.LAYOUT = []
    try:
        scenes.map_scene(ctx, dict(sc, _n=1), t, 12.0, env)
        return list(style.LAYOUT)
    finally:
        style.LAYOUT = None

base = {"type": "map", "label": "The project", "title": "Test", "region": [120.7, -31.75, 122.25, -30.45], "inset": True,
        "pins": [{"name": "Mandilla", "sub": "Deposit", "lat": -31.17, "lon": 121.53, "kind": "project"}], "say": "x"}
bars = lambda bx: [b for b in bx if str(b[-1]).startswith("scale ")]
got = bars(record(base))
check(len(got) == 1, f"close-up map draws one scale bar ({got[0][-1] if got else 'none'})")
check(not bars(record(base, t=0.3)), "no bar while the opening zoom is still moving")
check(not bars(record(dict(base, scale=False))), "scale: false turns it off")
check(not bars(record(dict(base, region="AU", inset=False))), "no bar on an Australia-wide view")
if got:
    g = got[0]
    labels = [b for b in record(base) if b[0] == "card" and not str(b[-1]).startswith("scale ")]
    clash = [l for l in labels if min(g[3], l[3]) - max(g[1], l[1]) > 6 and min(g[4], l[4]) - max(g[2], l[2]) > 6]
    check(not clash, "the bar doesn't overlap a pin label or the inset")

print("all passed" if ok else "SOME TESTS FAILED")
sys.exit(0 if ok else 1)
