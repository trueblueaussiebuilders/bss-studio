"""Tests for the Sunday brief series mark (issue number on the header chip and the cover). Offline, no voice.

  python3 tools/test_series.py
"""
import os, sys, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import build, layout, render, series, style

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "videos")


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  ({extra})" if extra and not cond else ""))
    return bool(cond)


def texts(draw):
    style.LAYOUT = []
    try:
        draw()
        return [b for b in style.LAYOUT if b[0] == "text"]
    finally:
        style.LAYOUT = None


def fake(meta):
    m = types.SimpleNamespace()
    m.META = {"kind": "macro", "date": "2026-12-06", "chip": "SUNDAY BRIEF", "cover_word": "TEST",
              "commodity": "gold", "cover": ["A *test*", "cover"], **meta}
    m.SCENES = [{"type": "hook", "title": "A *test*", "say": "A test."},
                {"type": "versus", "for": {"points": ["a"]}, "against": {"points": ["b"]}, "say": "Short."}]
    m.CAPTION = ""
    return m


def main():
    ok = True
    macros = sorted(d for d in os.listdir(V) if os.path.isfile(os.path.join(V, d, "spec.py"))
                    and series.MACRO.search(open(os.path.join(V, d, "spec.py")).read()))
    # 1. numbering: 1, 2, 3... in date order, stable for older videos
    nums = [series.number(build.load_spec(os.path.join(V, d))) for d in macros]
    ok &= check("Sunday briefs number 1..n in date order", nums == list(range(1, len(macros) + 1)), nums)
    ok &= check("first brief is Nº 01", series.number(build.load_spec(os.path.join(V, "2026-11-15-gold-margins"))) == 1)
    # 2. stock videos, opt-out and override
    stock = build.load_spec(os.path.join(V, "2026-12-04-sky"))
    ok &= check("stock videos get no number", series.number(stock) is None)
    ok &= check("series False turns it off", series.number(fake({"series": False})) is None)
    ok &= check("series_no overrides", series.number(fake({"series_no": 7})) == 7)
    ok &= check("no file and no override: no number", series.number(fake({})) is None)
    # 3. header chip carries the number; stock chip unchanged; header lays out clean
    import cairo
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H))
    m = fake({"series_no": 4})
    tl = build._guess_timeline(m)
    hx = texts(lambda: render.header(ctx, m, tl, 0.0, 0))
    ok &= check("header chip reads 'SUNDAY BRIEF  NO. 04'", any((b[5] or "") == "SUNDAY BRIEF  NO. 04" for b in hx),
                [b[5] for b in hx])
    ok &= check("header lays out clean with the number", not layout.header_problems(m, tl), layout.header_problems(m, tl))
    stl = build._guess_timeline(stock)
    sx = texts(lambda: render.header(ctx, stock, stl, 0.0, 0))
    ok &= check("stock header chip unchanged", any((b[5] or "") == "ASX:SKY" for b in sx))
    # 4. cover: the issue number is drawn top right, inside the grid crop, and the cover lays out clean
    cx = texts(lambda: render.draw_cover(m))
    num = [b for b in cx if (b[5] or "") == "04"]
    ok &= check("cover shows the issue number", num)
    ok &= check("issue number sits inside the grid crop", num and num[0][2] >= layout.GRID_TOP + 20, num and num[0][2])
    ok &= check("issue number is right-aligned to the content edge", num and abs(num[0][3] - style.X1) < 4, num and num[0][3])
    ok &= check("cover lays out clean with the number", not layout.cover_problems(m), layout.cover_problems(m))
    ok &= check("long cover word still clean", not layout.cover_problems(fake({"series_no": 12, "cover_word": "URANIUM"})),
                layout.cover_problems(fake({"series_no": 12, "cover_word": "URANIUM"})))
    sc = texts(lambda: render.draw_cover(stock))
    ok &= check("stock cover has no issue number", not [b for b in sc if (b[5] or "") in ("Nº", "Nº")])
    print("ALL OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
