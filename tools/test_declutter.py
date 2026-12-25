"""Map pin declutter: pin name cards move to a clear side or height when they would overlap another card,
another pin's dot, a distance label or the map's edge; pins with `side`/`dy` in the spec keep them; clear
cards stay where they always were, so no published map moves; `declutter: false` turns it off.

    python3 tools/test_declutter.py
"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo
from engine import geo, scenes, style, render, build, layout

ok = True
def check(cond, msg):
    global ok
    print(("PASS " if cond else "FAIL ") + msg); ok = ok and cond

env = render.env_for(build.load_spec("videos/2026-12-21-chw"))


def record(sc, t=9.0):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H)
    ctx = cairo.Context(surf)
    style.LAYOUT = []
    try:
        scenes.map_scene(ctx, dict(sc, _n=1), t, 12.0, env)
        return list(style.LAYOUT)
    finally:
        style.LAYOUT = None


def pin_clashes(sc):
    """Layout problems that involve a pin card or a distance label (not context towns or lakes)."""
    out = layout.problems(record(sc), layout.SUB_LIMIT)
    return [p for p in out if "overlap" in p or "crosses the edge of card" in p]


# 1. the first draft of the 23 Dec map: Geraldton's card sat on the "~300 km" label
emc = {"type": "map", "label": "The project", "title": "Mt Edon", "region": [113.6, -32.6, 119.6, -27.6], "say": "x",
       "pins": [{"name": "Mt Edon", "sub": "~5 km SW of Paynes Find", "lat": -29.29, "lon": 117.64, "kind": "project", "side": "right"},
                {"name": "Geraldton", "sub": "Plant site considered", "lat": -28.776, "lon": 114.615, "kind": "town"},
                {"name": "Perth", "lat": -31.953, "lon": 115.857, "kind": "town", "side": "right"}],
       "links": [{"from": "Mt Edon", "to": "Geraldton", "label": "~300 km"}]}
before = pin_clashes(dict(emc, declutter=False))
after = pin_clashes(emc)
check(len(before) > 0, f"without declutter the Geraldton card hits the distance label ({len(before)} problems)")
check(not after, f"with declutter it's clear ({after or 'clean'})")

# 2. two pins close together with no side set (the Cerro Bayo / Chile Chico case)
near = {"type": "map", "label": "The project", "title": "Two pins", "region": [-73.5, -47.5, -70.5, -45.5], "say": "x",
        "pins": [{"name": "Cerro Bayo", "sub": "Mine and mill", "lat": -46.55, "lon": -71.80, "kind": "project"},
                 {"name": "Chile Chico", "sub": "Town", "lat": -46.54, "lon": -71.72, "kind": "town"}]}
check(len(pin_clashes(dict(near, declutter=False))) > 0, "two close pins overlap without declutter")
check(not pin_clashes(near), f"two close pins are separated ({pin_clashes(near) or 'clean'})")

# 3. a pin that sets side/dy keeps exactly that
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10); ctx = cairo.Context(surf)
rect = (60, 300, 960, 1000)
proj = geo.Projection(geo.resolve_region(near["region"]), rect, pad=10)
fixed = [dict(near["pins"][0], side="left", dy=12), dict(near["pins"][1], side="left", dy=-30)]
got = scenes.place_pins(ctx, fixed, proj, rect)
check([(p["side"], p["dy"]) for p in got] == [("left", 12), ("left", -30)], "explicit side/dy are never changed")
check("side" not in near["pins"][1], "the spec's pin dicts aren't modified")

# 4. a lone, clear pin gets no side/dy added
lone = scenes.place_pins(ctx, [dict(near["pins"][0]), {"name": "Far", "lat": -45.7, "lon": -73.2, "kind": "town"}], proj, rect)
check(all("side" not in p and "dy" not in p for p in lone), "clear cards stay at the default spot")

# 5. no published map moves: every map scene made before declutter shipped (23 Dec 2026) places exactly as it
#    did before. Later videos are written with declutter on and may rely on it (2026-12-25-ml8 does).
moved = []
for d in sorted(glob.glob("videos/*/")):
    if os.path.basename(d.rstrip("/")) >= "2026-12-24": continue
    spec = build.load_spec(d.rstrip("/"))
    for i, sc in enumerate(spec.SCENES):
        if sc["type"] != "map" or len(sc.get("pins", [])) < 2: continue
        p_ = geo.Projection(geo.resolve_region(sc.get("region", "AU")), rect, pad=10)
        new = scenes.place_pins(ctx, sc["pins"], p_, rect)
        for a, b in zip(sc["pins"], new):
            if (a.get("side"), a.get("dy")) != (b.get("side"), b.get("dy")):
                moved.append(f"{os.path.basename(d.rstrip('/'))} scene {i}: {a['name']}")
check(not moved, f"no pin in a published map moves ({', '.join(moved) or 'none moved'})")

print("all passed" if ok else "SOME TESTS FAILED")
sys.exit(0 if ok else 1)
