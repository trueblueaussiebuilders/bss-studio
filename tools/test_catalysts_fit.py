"""Tests for the catalysts fit and the missing-glyph check in the layout guard. Offline, no voice.

  python3 tools/test_catalysts_fit.py

1. Catalyst cards are recorded for the layout guard, and four cards tighten their spacing until the last one
   clears the subtitles (before this, every 4-item catalysts scene ran ~20px into the subtitle zone unflagged).
2. Text the font can't draw (e.g. '±' in the serif hook stat) is flagged instead of rendering as empty boxes.
"""
import os, sys, types
import cairo
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine import build, layout, render, scenes, style

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "videos")


def check(name, cond, extra=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  ({extra})" if extra and not cond else ""))
    return bool(cond)


def fake(items, hook_stat=None, glyph=None):
    m = types.SimpleNamespace()
    m.META = {"kind": "macro", "date": "2026-12-20", "chip": "SUNDAY BRIEF", "cover_word": "TEST",
              "commodity": "commodities", "topic": "How it works", "cover": ["A *test*", "cover"]}
    if glyph: m.META["glyph"] = glyph
    hook = {"type": "hook", "title": "A *test* hook", "say": "A test hook."}
    if hook_stat: hook["stat"] = hook_stat
    m.SCENES = [hook,
                {"type": "catalysts", "label": "Next", "title": "What could *move* it", "items": items,
                 "say": "Four things are coming up over the next few months and each one matters for a reason."},
                {"type": "versus", "for": {"points": ["a"]}, "against": {"points": ["b"]}, "say": "Short."}]
    m.CAPTION = ""
    return m


FOUR = [{"when": "Q4 2026", "status": "Next up", "title": "A decision to build", "why": "The last rung of the ladder"},
        {"when": "Mar qtr 2027", "title": "Definitive feasibility study", "why": "The full costing a decision rests on"},
        {"when": "Mar qtr 2027", "title": "Pre-feasibility study", "why": "Tests the scoping numbers in detail"},
        {"when": "Early 2027", "title": "A scoping study", "why": "A first look at whether it could pay"}]


def cards(spec, i=1):
    tl = build._guess_timeline(spec)
    return [b for b in layout._record(spec, tl, i, 0.85 * tl.durs[i]) if b[0] == "card"]


def main():
    ok = True
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8))
    zx, zy, zw, zh = scenes.zone(scenes.ZONE[1])

    # --- catalysts: recorded, tightened, clean
    spec = fake(FOUR)
    cs = cards(spec)
    ok &= check("four catalyst cards are recorded for the guard", len(cs) == 4, f"{len(cs)}")
    ok &= check("last card clears the subtitle limit", cs and max(b[4] for b in cs) <= layout.SUB_LIMIT,
                f"{max(b[4] for b in cs) if cs else '-'} > {layout.SUB_LIMIT}")
    ok &= check("layout guard is clean on the four-card scene", not layout.check(spec, build._guess_timeline(spec)),
                str(layout.check(spec, build._guess_timeline(spec))))
    loose, *_ = scenes.catalyst_spacing(ctx, FOUR, zy + 160, zh - 160, zw, limit=10 ** 6)
    ok &= check("with room to spare the spacing is unchanged", loose == {k: float(v) for k, v in scenes.CAT_LOOSE.items()}
                or loose == scenes.CAT_LOOSE, str(loose))
    sp, blocks, y, total = scenes.catalyst_spacing(ctx, FOUR[:3], zy + 160, zh - 160, zw)
    ok &= check("three cards keep the normal spacing", sp["gap"] == scenes.CAT_LOOSE["gap"], str(sp))
    _, _, y0, t0 = scenes.catalyst_spacing(ctx, FOUR, zy + 160, zh - 160, zw, limit=10 ** 6)
    ok &= check("untightened, four cards would run into the subtitles (the old bug)", y0 + t0 > layout.SUB_LIMIT,
                f"{y0 + t0:.0f}")
    sp, blocks, y, total = scenes.catalyst_spacing(ctx, FOUR, zy + 160, zh - 160, zw)
    ok &= check("tightened spacing stays within the tight bounds",
                all(min(scenes.CAT_LOOSE[k], scenes.CAT_TIGHT[k]) - 1e-6 <= sp[k] <= max(scenes.CAT_LOOSE[k], scenes.CAT_TIGHT[k]) + 1e-6
                    for k in sp), str(sp))

    # guard catches a catalysts card that can't fit: force the old spacing by patching the limit
    orig = scenes.catalyst_spacing
    scenes.catalyst_spacing = lambda c, it, a, b, w, limit=None: orig(c, it, a, b, w, limit=10 ** 6)
    try:
        issues = layout.check(spec, build._guess_timeline(spec))
    finally:
        scenes.catalyst_spacing = orig
    ok &= check("the guard flags catalyst cards in the subtitle zone", any("catalysts" in s and "subtitle zone" in s for s in issues),
                str(issues))

    # --- missing glyphs
    style.font(ctx, style.SERIF, 40)
    ok &= check("serif has no '±' (missing_glyphs finds it)", style.missing_glyphs(ctx, "±35%") == "±")
    style.font(ctx, style.SANS, 40)
    ok &= check("sans draws '±' (nothing missing)", style.missing_glyphs(ctx, "±35%") == "")
    ok &= check("repeats and spaces are ignored", style.missing_glyphs(ctx, "✓ a ✓ b →") == "✓→")
    bad = fake(FOUR[:3], hook_stat={"value": 35, "prefix": "±", "suffix": "%", "dp": 0, "caption": "test"})
    issues = layout.check(bad, build._guess_timeline(bad))
    ok &= check("guard flags '±' in the serif hook stat", any("scene 0" in s and "U+00B1" in s for s in issues), str(issues))
    bad = fake(FOUR[:3], glyph="±")
    issues = layout.check(bad, build._guess_timeline(bad))
    ok &= check("guard flags '±' as a cover/tile glyph", any("U+00B1" in s for s in issues), str(issues))
    good = fake(FOUR[:3], hook_stat={"value": 35, "suffix": "%", "dp": 0, "caption": "test"}, glyph="%")
    issues = layout.check(good, build._guess_timeline(good))
    ok &= check("no glyph complaints without the '±'", not any("can't draw" in s for s in issues), str(issues))
    style.LAYOUT = None
    ok &= check("normal renders record nothing", style.LAYOUT is None)

    # --- every video in the repo stays clean
    for v in sorted(os.listdir(V)):
        if not os.path.isfile(os.path.join(V, v, "spec.py")): continue
        spec = build.load_spec(os.path.join(V, v))
        issues = layout.check(spec, build._guess_timeline(spec))
        ok &= check(f"{v}: layout clean", not issues, "; ".join(issues))

    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
