"""Rebuild assets/geo/roads.json from Natural Earth (public domain) 10m roads.

    curl -LO https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_roads.geojson
    python3 tools/build_roads.py ne_10m_roads.geojson

Output: [{"m": 1 for a major highway else 0, "b": [lon0, lat0, lon1, lat1], "c": [[lon, lat], ...]}, ...]
Major and secondary highways only (no ferries, tracks or minor roads), rounded to 0.01 degrees (~1 km,
finer than a close-up map can show). Natural Earth has no road names for most countries (Australia
included), so roads are drawn as unlabelled context lines.
"""
import json, sys

KEEP = {"Major Highway": 1, "Secondary Highway": 0}


def lines(g):
    if g["type"] == "LineString": return [g["coordinates"]]
    if g["type"] == "MultiLineString": return g["coordinates"]
    return []


def simplify(line, q=100):
    out = []
    for lo, la in (p[:2] for p in line):
        p = [round(lo * q) / q, round(la * q) / q]
        if not out or p != out[-1]: out.append(p)
    # drop collinear-ish middle points on straight runs (keeps the shape at map scale)
    if len(out) > 2:
        kept = [out[0]]
        for a, b in zip(out[1:-1], out[2:]):
            o = kept[-1]
            cross = (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
            if abs(cross) > 1e-5: kept.append(a)
        kept.append(out[-1])
        out = kept
    return out if len(out) >= 2 else None


def main(path, out="assets/geo/roads.json"):
    res = []
    for f in json.load(open(path))["features"]:
        p = f["properties"]
        m = KEEP.get(p.get("type"))
        if m is None or p.get("featurecla") != "Road": continue
        for ln in lines(f["geometry"]):
            c = simplify(ln)
            if not c: continue
            xs = [q[0] for q in c]; ys = [q[1] for q in c]
            if max(xs) - min(xs) > 300: continue   # split at the antimeridian
            res.append({"m": m, "b": [min(xs), min(ys), max(xs), max(ys)], "c": c})
    json.dump(res, open(out, "w"), separators=(",", ":"))
    print(f"{len(res)} roads -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:])
