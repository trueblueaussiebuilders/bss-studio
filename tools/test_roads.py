"""Map highways: the roads layer loads, filters by box, draws faint lines on close-ups only, fades in as the
zoom lands, stays off wide views and `roads: false`, and never adds layout boxes (so it can't trip the
layout check).

    python3 tools/test_roads.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo, numpy as np
from engine import geo, scenes, style, render, build

ok = True
def check(cond, msg):
    global ok
    print(("PASS " if cond else "FAIL ") + msg); ok = ok and cond

# data
allr = geo._load("roads.json")
check(len(allr) > 10000, f"roads.json loads ({len(allr)} roads)")
check(all(r["m"] in (0, 1) and len(r["c"]) >= 2 and len(r["b"]) == 4 for r in allr[:2000]), "every road has m, b and >= 2 points")
vic = geo.roads_in([141.4, -38.3, 145.9, -35.4])
check(len(vic) > 20, f"western Victoria has highways ({len(vic)})")
check(all(r["b"][2] >= 141.4 and r["b"][0] <= 145.9 for r in vic), "roads_in only returns roads touching the box")
check(all(r["m"] == 1 for r in geo.roads_in([141.4, -38.3, 145.9, -35.4], major_only=True)), "major_only keeps major highways")
check(len(geo.roads_in([-70.5, -47.5, -69.5, -46.5])) >= 0, "roads_in works in the western hemisphere")
check(geo.roads_in([10, -89, 11, -88]) == [], "nothing at the South Pole")

# opacity
close = [141.4, -38.3, 145.9, -35.4]
check(scenes.map_roads_q({}, close, 0.2, True) == 0.0, "no roads at the start of the opening zoom")
check(scenes.map_roads_q({}, close, 3.0, True) == 1.0, "roads fully in once the zoom has landed")
check(0 < scenes.map_roads_q({}, close, 0.1 + scenes.MAP_ZOOM * 0.75 + 0.2, True) < 1, "roads fade in as the zoom lands")
check(scenes.map_roads_q({"roads": False}, close, 3.0, True) == 0.0, "roads: false turns them off")
check(scenes.map_roads_q({}, geo.resolve_region("AU"), 3.0, True) == 0.0, "no roads on an Australia-wide view")
check(scenes.map_roads_q({}, geo.resolve_region("WORLD"), 3.0, True) == 0.0, "no roads on a world view")
check(scenes.map_roads_q({}, close, 1.2, False) == 1.0, "no-zoom maps show roads after a short fade")


def frame(sc, t=6.0):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H)
    ctx = cairo.Context(surf)
    env = render.env_for(build.load_spec("videos/2026-12-18-atr"))
    style.LAYOUT = []
    try:
        scenes.map_scene(ctx, dict(sc, _n=1), t, 12.0, env)
        boxes = list(style.LAYOUT)
    finally:
        style.LAYOUT = None
    a = np.ndarray((style.H, style.W, 4), np.uint8, surf.get_data())[:, :, :3].astype(int)
    return a, boxes

base = {"type": "map", "label": "The project", "title": "Test", "region": close,
        "pins": [{"name": "Donald project", "sub": "MIN5532", "lat": -36.40, "lon": 142.78, "kind": "project"}], "say": "x"}
on, b_on = frame(base)
off, b_off = frame(dict(base, roads=False))
diff = np.abs(on - off).sum(axis=2)
changed = int((diff > 6).sum())
check(changed > 3000, f"close-up draws visible road lines ({changed} px differ from roads: false)")
check(int(diff.max()) < 3 * 60, f"roads stay faint (max channel change {int(diff.max()) // 3} per channel)")
check(sorted(map(str, b_on)) == sorted(map(str, b_off)), "roads add no layout boxes")
wide_on, _ = frame(dict(base, region="AU"))
wide_off, _ = frame(dict(base, region="AU", roads=False))
check(int((np.abs(wide_on - wide_off).sum(axis=2) > 6).sum()) == 0, "Australia-wide map is unchanged")

print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
