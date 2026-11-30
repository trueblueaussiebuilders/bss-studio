"""Tests for the cover's headline number and the header/cover layout checks. Offline, no voice.

  python3 tools/test_cover.py
"""
import glob, os, sys, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo
from engine import build, layout, render, style
from engine.style import W, H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAT = {"value": 68.1, "suffix": "% Sb", "dp": 1, "caption": "0.36m in hole ACP26DD023, Oct 2026"}


def spec(cover, stat=STAT, ticker="TST", meta=None):
    m = types.SimpleNamespace()
    hook = {"type": "hook", "title": "A *test*", "say": "A test hook line."}
    if stat: hook["stat"] = stat
    m.META = {"kind": "stock", "date": "2026-11-30", "ticker": ticker, "company": "Test Metals", "commodity": "antimony",
              "cover": cover, **(meta or {})}
    m.SCENES = [hook, {"type": "versus", "for": {"points": ["a"]}, "against": {"points": ["b"]}, "say": "Short."}]
    m.CAPTION = ""
    return m


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  ({extra})" if extra and not cond else ""))
    return bool(cond)


def cover_texts(m):
    style.LAYOUT = []
    try:
        render.draw_cover(m)
        return [b for b in style.LAYOUT if b[0] == "text"]
    finally:
        style.LAYOUT = None


def has(boxes, s):
    return [b for b in boxes if (b[5] or "").strip() == s]


def main():
    ok = True
    # 1. the hook stat lands on the cover, inside the grid crop, with its caption, and the layout is clean
    m = spec(["One Utah drill sample", "came back *this* rich"])
    tx = cover_texts(m)
    num = has(tx, "68.1% Sb")
    ok &= check("hook stat is drawn on the cover", num)
    ok &= check("its caption is drawn in caps", has(tx, STAT["caption"].upper()))
    ok &= check("number sits inside the grid crop", num and layout.GRID_TOP < num[0][2] and num[0][4] < layout.GRID_BOTTOM)
    ok &= check("cover lays out clean", not layout.cover_problems(m), layout.cover_problems(m))
    # 2. the number sits below the cover lines and above the element tile
    style.LAYOUT = []
    try:
        render.draw_cover(m); boxes = list(style.LAYOUT)
    finally:
        style.LAYOUT = None
    line = has(boxes, "came back") or [b for b in boxes if "came" in (b[5] or "")]
    tile = [b for b in boxes if b[0] == "card"]
    ok &= check("number below the cover lines", line and num and num[0][2] > max(b[4] for b in line))
    ok &= check("number above the element tile", not tile or (num and num[0][4] < min(b[2] for b in tile)))
    ok &= check("tile bottom stays inside the grid crop", not tile or max(b[4] for b in tile) <= layout.GRID_BOTTOM)
    # 3. no stat, cover_stat False, or a 3-line cover with no room -> no number, still clean
    ok &= check("no hook stat -> no number", not has(cover_texts(spec(["A test cover"], stat=None)), "68.1% Sb"))
    ok &= check("cover_stat False -> no number",
                not has(cover_texts(spec(["A test cover"], meta={"cover_stat": False})), "68.1% Sb"))
    over = {"value": 2.83, "suffix": "% Cu", "dp": 2, "caption": "over 12 metres"}
    ok &= check("cover_stat override is used", has(cover_texts(spec(["A test"], meta={"cover_stat": over})), "2.83% Cu"))
    long_ = spec(["A much longer cover line that wraps", "onto a third line and then keeps", "going on for a while"])
    ok &= check("3-line cover with no room drops the number", not has(cover_texts(long_), "68.1% Sb"))
    ok &= check("3-line cover still clean", not layout.cover_problems(long_), layout.cover_problems(long_))
    # 4. header: a long date line shrinks to clear the strap; an impossible one is flagged
    tl = types.SimpleNamespace(scenes=[(0, 5), (5, 10)])
    m2 = spec(["x"], meta={"asof": "Data: ASX releases to 9 Nov 2026"})
    ok &= check("long asof shrinks to clear the strap", not layout.header_problems(m2, tl), layout.header_problems(m2, tl))
    m3 = spec(["x"], meta={"asof": "Prices and figures from ASX releases to 9 Nov 2026"})
    ok &= check("asof that can't fit is flagged", any("overlaps" in p for p in layout.header_problems(m3, tl)))
    m4 = spec(["x"], meta={"asof": "Price: close 25 Nov 2026"})
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, W, H))
    style.LAYOUT = []
    try:
        render.header(ctx, m4, tl, 0.0, 0); hb = list(style.LAYOUT)
    finally:
        style.LAYOUT = None
    d = has(hb, "Price: close 25 Nov 2026")
    strap = has(hb, "General information only · Not financial advice")
    w20 = render.width(ctx, "Price: close 25 Nov 2026", render.MONO, 20)
    ok &= check("short asof keeps its 20px size", d and strap and abs((d[0][3] - d[0][1]) - w20) < 3
                and not layout.header_problems(m4, tl), d and (d[0][3] - d[0][1], w20))
    # 5. every video in videos/ has a clean header and cover
    import importlib.util
    for f in sorted(glob.glob(os.path.join(ROOT, "videos", "*", "spec.py"))):
        s = importlib.util.spec_from_file_location("spec", f); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
        tlv = build._guess_timeline(v)
        probs = layout.header_problems(v, tlv) + layout.cover_problems(v, tlv)
        ok &= check(f"{os.path.basename(os.path.dirname(f))}: header and cover clean", not probs, probs)
    print("ALL OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
