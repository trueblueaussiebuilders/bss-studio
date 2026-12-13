"""Tests for rich-text punctuation glue and the Sunday brief topic tile (META["topic"], META["glyph"]). Offline.

  python3 tools/test_topic.py
"""
import os, sys, types
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo
from engine import build, layout, render, scenes, style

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


def fake(meta, title="A *test*"):
    m = types.SimpleNamespace()
    m.META = {"kind": "macro", "date": "2026-12-13", "chip": "SUNDAY BRIEF", "cover_word": "RAISE",
              "commodity": "commodities", "cover": ["How a *capital raise*", "really works"], "series_no": 5, **meta}
    m.SCENES = [{"type": "hook", "title": title, "stat": {"value": 25, "suffix": "%", "caption": "test"}, "say": "A test."},
                {"type": "versus", "for": {"points": ["a"]}, "against": {"points": ["b"]}, "say": "Short."}]
    m.CAPTION = ""
    return m


def words(s):
    return ["+".join(w for w, _ in wd) for wd in style._words(style._tokens(s))]


def main():
    ok = True
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, style.W, style.H))
    # 1. punctuation after a closing star stays glued; plain spacing unchanged
    ok &= check("full stop glues to a marked word", words("Most explorers *earn nothing*. So") ==
                ["Most", "explorers", "earn", "nothing+.", "So"], words("Most explorers *earn nothing*. So"))
    ok &= check("brackets glue on both sides", words("(*so far*) ok") == ["(+so", "far+)", "ok"], words("(*so far*) ok"))
    ok &= check("possessive glues", words("the *miner*'s cash") == ["the", "miner+'s", "cash"])
    ok &= check("spaced stars unchanged", words("How *sure* is a") == ["How", "sure", "is", "a"])
    ok &= check("leading star unchanged", words("*Gold* rush") == ["Gold", "rush"])
    ok &= check("empty stars are harmless", words("**") == [])
    # 2. drawn width: no space before the glued full stop, and a glued pair never splits across lines
    line = style.rich_lines(ctx, "*nothing*.", 108, 2000)[0]
    sp = style.width(ctx, " ", style.SERIF, 108)
    w_glued = style.rich_line_width(line, sp)
    w_parts = style.width(ctx, "nothing", style.SERIF_IT, 108) + style.width(ctx, ".", style.SERIF, 108)
    ok &= check("glued line is exactly word + stop wide", abs(w_glued - w_parts) < 0.01, (w_glued, w_parts))
    narrow = style.rich_lines(ctx, "aaa *nothing*.", 108, style.width(ctx, "aaa nothing", style.SERIF_IT, 108))
    ok &= check("the full stop never starts a line", all(not ln[0][3] for ln in narrow) and
                not any(ln[0][0] == "." for ln in narrow), [[p[0] for p in ln] for ln in narrow])
    m = fake({}, title="Most explorers *earn nothing*. So they issue new shares.")
    tb = texts(lambda: scenes.hook(ctx, m.SCENES[0], 3.0, 4.0, render.env_for(m)))
    nb = [b for b in tb if b[5] == "nothing"]; db = [b for b in tb if b[5] == "."]
    ok &= check("hook draws the stop right after the word", nb and db and 0 <= db[0][1] - nb[0][3] < 10,
                (nb[:1], db[:1]))
    # 3. topic and glyph override the tile and kicker; colour kept; defaults unchanged
    base = render.env_for(fake({}))["commodity"]
    ok &= check("default tile unchanged", base[:3] == ("$", "", "Commodities"), base[:3])
    com = render.env_for(fake({"topic": "How it works", "glyph": "A$"}))["commodity"]
    ok &= check("topic and glyph replace name and symbol", com[:3] == ("A$", "", "How it works"), com[:3])
    ok &= check("accent colour kept", tuple(com[3]) == tuple(base[3]))
    g = render.env_for(fake({"commodity": "gold", "glyph": "Au*"}))["commodity"]
    ok &= check("glyph drops the atomic number", g[0] == "Au*" and g[1] == "", g[:2])
    cx = texts(lambda: render.draw_cover(fake({"topic": "How it works", "glyph": "A$"})))
    ok &= check("cover kicker reads HOW IT WORKS", any(b[5] == "HOW IT WORKS" for b in cx), [b[5] for b in cx][:8])
    ok &= check("cover no longer says COMMODITIES", not any(b[5] == "COMMODITIES" for b in cx))
    for t in ("How it works", "How to read", "Rates and explorers"):
        mm = fake({"topic": t, "glyph": "%"})
        ok &= check(f"cover lays out clean with topic '{t}'", not layout.cover_problems(mm), layout.cover_problems(mm))
        tile = texts(lambda: scenes.element_tile(ctx, 0, 0, 300, 9, render.env_for(mm), start=0))
        lab = [b for b in tile if b[5] == t.upper()]
        ok &= check(f"tile label '{t.upper()}' fits inside the tile", lab and lab[0][1] >= 12 and lab[0][3] <= 288,
                    lab[:1])
    stock = build.load_spec(os.path.join(V, "2026-12-04-sky"))
    ok &= check("stock tile unchanged", render.env_for(stock)["commodity"][:3] == ("Sn", 50, "Tin"))
    # 4. every video's cover and title layout still clean
    bad = []
    for d in sorted(os.listdir(V)):
        if not os.path.isfile(os.path.join(V, d, "spec.py")): continue
        sp_ = build.load_spec(os.path.join(V, d))
        if layout.cover_problems(sp_): bad.append(d)
    ok &= check("every video's cover lays out clean", not bad, bad)
    print("ALL OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
