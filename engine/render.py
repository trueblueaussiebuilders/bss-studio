"""Frame composition: background, persistent header, the current scene, subtitles. Plus the Reel cover."""
import math
import cairo
from engine.style import *          # noqa: F401,F403
from engine import scenes, series, swan

DEFAULT_DISCLAIMER = ("General information only, not financial advice. It doesn't consider your objectives or "
                      "situation. Speculative stocks are high risk and can lose most or all of their value. "
                      "We hold no position in this company. Do your own research.")


class Timeline:
    """Scene start/end times from the voice durations. subs[i] = [(start, end, sentence), ...] within scene i."""
    def __init__(self, durations, subs=None):
        self.durs = durations
        self.starts = [sum(durations[:i]) for i in range(len(durations))]
        self.scenes = [(s, s + d) for s, d in zip(self.starts, durations)]
        self.duration = sum(durations)
        self.subs = subs or [[] for _ in durations]

    def at(self, t):
        for i, (s, e) in enumerate(self.scenes):
            if t < e: return i, t - s
        return len(self.scenes) - 1, t - self.scenes[-1][0]


def topic_tile(m, com):
    """Sunday briefs that cut across commodities (JORC, capital raises, rates) can name their own topic:
    `META["topic"]` replaces the commodity name on the cover kicker and the element tile ("HOW IT WORKS" instead
    of "COMMODITIES") and `META["glyph"]` replaces the tile's symbol ("A$" instead of "$"), dropping the atomic
    number. The commodity's accent colour stays. Specs without them are unchanged."""
    sym, num, name, col = com
    if m.get("glyph"): sym, num = str(m["glyph"])[:3], ""
    if m.get("topic"): name = str(m["topic"])
    return sym, num, name, col


def env_for(spec):
    m = spec.META
    com = topic_tile(m, commodity(m.get("commodity")))
    return {"commodity": com, "accent": ACCENT, "meta": m,
            "disclaimer": m.get("disclaimer", DEFAULT_DISCLAIMER)}


def header(ctx, spec, tl, t, idx):
    m = spec.META
    swan.draw(ctx, X0 - 4, 112, 58, body=INK, beak=ACCENT, eye=BG)
    text(ctx, "BLACK SWAN STOCKS", X0 + 66, 154, SANS_SEMI, 25, INK, 1, tracking=0.16)
    chip = f"ASX:{m['ticker']}" if m.get("ticker") else m.get("chip", "SUNDAY BRIEF")
    no = series.number(spec)
    if no: chip = f"{chip}  {series.label(no)}"   # the Sunday brief's issue number, on every scene
    w_ = width(ctx, chip, MONO_BOLD, 24) + 36
    rrect(ctx, X1 - w_, 120, w_, 48, 24); rgba(ctx, INK, 0.9); ctx.set_line_width(2); ctx.stroke()
    text(ctx, chip, X1 - w_ / 2, 152, MONO_BOLD, 24, INK, 1, align="center")
    # story-style progress segments
    n = len(tl.scenes); gap = 8; seg = (X1 - X0 - gap * (n - 1)) / n
    for i, (s, e) in enumerate(tl.scenes):
        x = X0 + i * (seg + gap)
        rrect(ctx, x, 196, seg, 4, 2); rgba(ctx, INK, 0.16); ctx.fill()
        f = clamp((t - s) / (e - s))
        if f > 0:
            rrect(ctx, x, 196, seg * f, 4, 2); rgba(ctx, INK, 0.85); ctx.fill()
    strap = m.get("strap", "General information only · Not financial advice")
    text(ctx, strap, X0, 244, MONO, 20, MUTED, 1)
    asof = m.get("asof")
    if asof:   # shrink a long date line so it never runs into the disclaimer strap (min 15px, then the guard flags it)
        room, size = X1 - X0 - width(ctx, strap, MONO, 20) - 24, 20
        while width(ctx, asof, MONO, size) > room and size > 15: size -= 1
        text(ctx, asof, X1, 244, MONO, size, MUTED, 1, align="right")


def subtitles(ctx, tl, idx, lt):
    for s, e, sent in tl.subs[idx]:
        if s - 0.05 <= lt < e + 0.25:
            break
    else:
        return
    a = ease_out(prog(lt, s - 0.05, 0.2)) * (1 - prog(lt, e + 0.1, 0.15))
    words = sent.split()
    f = clamp((lt - s) / max(0.3, e - s))
    lines = wrap(ctx, sent, SANS_MED, 40, 900)[:3]
    said = int(round(f * len(words) + 0.5))
    k = 0
    y0 = SUB_Y + 40 if len(lines) < 3 else SUB_Y + 10
    for li, ln in enumerate(lines):
        lw = width(ctx, ln, SANS_MED, 40)
        x = W / 2 - lw / 2
        for w_ in ln.split():
            text(ctx, w_, x, y0 + li * 52, SANS_MED, 40, INK, a * (1.0 if k < said else 0.34))
            x += width(ctx, w_ + " ", SANS_MED, 40); k += 1


def draw_frame(spec, tl, t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    background(ctx, t)
    idx, lt = tl.at(t)
    env = env_for(spec)
    sc = dict(spec.SCENES[idx]); sc["_n"] = sum(1 for s in spec.SCENES[:idx + 1] if s["type"] not in ("hook", "outro"))
    D = tl.durs[idx]
    out = prog(lt, D - 0.4, 0.4) if idx < len(tl.scenes) - 1 else 0.0
    ctx.push_group()
    if out: ctx.translate(0, -28 * ease_in_out(out))
    # animations run at SLOW x real time so each graphic builds calmly
    scenes.RENDER[sc["type"]](ctx, sc, lt * SLOW, D * SLOW, env)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(1 - ease_in_out(out))
    header(ctx, spec, tl, t, idx)
    last = idx == len(tl.scenes) - 1
    spoken_end = tl.subs[idx][-1][1] if tl.subs[idx] else D - END_HOLD
    if spec.META.get("subtitles", True) and sc["type"] != "outro":
        if not (last and lt > spoken_end + 0.3):
            subtitles(ctx, tl, idx, lt)
    if last and sc["type"] != "outro":
        end_card(ctx, env, prog(lt, spoken_end + 0.35, 0.6))
    return surf


def end_card(ctx, env, p):
    """Closing disclaimer, shown at the bottom once the final point has been made."""
    if p <= 0: return
    q = ease_out(p)
    disc = env["disclaimer"]
    lines = wrap(ctx, disc, SANS, 27, X1 - X0 - 120)
    h = 74 + len(lines) * 36
    y = SAFE_BOTTOM - h + (1 - q) * 30
    card(ctx, X0, y, X1 - X0, h, q, r=22)
    swan.draw(ctx, X0 + 26, y + 20, 48, body=INK, beak=ACCENT, eye=CARD)
    text(ctx, "THE FINE PRINT", X0 + 90, y + 50, MONO, 21, env["accent"], q, tracking=0.1)
    for k, ln in enumerate(lines):
        text(ctx, ln, X0 + 90, y + 88 + k * 36, SANS, 27, INK, q * 0.85)


COVER_STAT_MAX, COVER_STAT_MIN = 170, 110   # serif size of the cover's headline number
COVER_CAP_GAP, COVER_TILE_GAP = 58, 62       # number baseline -> caption baseline -> element tile top
COVER_TILE_LIMIT = 1360                      # tile top; its 300px bottom must stay inside the grid crop (y <= 1660)


def cover_stat(spec):
    """The number for the cover: META["cover_stat"] (a hook-style stat dict, or False for none), else the hook's stat."""
    m = spec.META
    if "cover_stat" in m: return m["cover_stat"] or None
    hook_ = next((sc for sc in spec.SCENES if sc.get("type") == "hook"), None)
    return (hook_ or {}).get("stat")


def cover_stat_place(ctx, spec, top):
    """(stat, size, baseline) for the cover number below the cover lines (which end at y=top), or None when there
    is no stat or it can't fit at COVER_STAT_MIN without pushing the element tile out of the grid crop."""
    st = cover_stat(spec)
    if not st: return None
    val = fmt(st["value"], st) if "value" in st else st.get("text", "")
    if not val: return None
    size = COVER_STAT_MAX
    while size >= COVER_STAT_MIN:
        base = top + 34 + size * 0.72
        if width(ctx, val, SERIF, size) <= X1 - X0 and base + COVER_CAP_GAP + COVER_TILE_GAP <= COVER_TILE_LIMIT:
            return st, size, base
        size -= 10
    return None


def cover_series_mark(ctx, no):
    """Issue number in the cover's top-right corner, level with the wordmark, so the Sunday series reads on the grid:
    a red italic 'Nº' and a big serif number, with 'SUNDAY BRIEF' in small mono caps above."""
    num, size = f"{no:02d}", 150
    right, base = X1, 410
    nw = width(ctx, num, SERIF, size)
    text(ctx, num, right - nw, base, SERIF, size, INK, 1)
    text(ctx, "N\u00ba", right - nw - 12, base, SERIF_IT, 64, ACCENT, 1, align="right")
    text(ctx, "SUNDAY BRIEF", right, base - 118, MONO, 20, MUTED, 1, align="right", tracking=0.1)


def draw_cover(spec, tl=None):
    """Static Reel cover. The profile grid crops to the middle 3:4, so everything sits in y 260-1660."""
    m = spec.META
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    background(ctx, 0.0)
    env = env_for(spec)
    sym, num, name, col = env["commodity"]
    swan.draw(ctx, X0 - 4, 300, 64, body=INK, beak=ACCENT, eye=BG)
    text(ctx, "BLACK SWAN STOCKS", X0 + 72, 346, SANS_SEMI, 27, INK, 1, tracking=0.16)
    no = series.number(spec)
    if no: cover_series_mark(ctx, no)
    big_txt = m.get("ticker") or m.get("cover_word", "SUNDAY")
    size = 330 if len(big_txt) <= 3 else 250
    while width(ctx, big_txt, SERIF, size) > X1 - X0 and size > 120: size -= 10
    kick = f"ASX:{m['ticker']}  ·  {name.upper()}" if m.get("ticker") else name.upper()
    text(ctx, kick, X0, 520, MONO, 34, col, 1, tracking=0.08)
    text(ctx, big_txt, X0 - 6, 520 + size * 0.86, SERIF, size, INK, 1)
    y = 520 + size * 0.86 + 150
    lines = rich_lines(ctx, " ".join(m.get("cover", [])), 96, X1 - X0)
    for ln in lines[:3]:
        rich_draw_line(ctx, ln, X0, y, 96, INK, ACCENT)
        y += 104
    ty = max(y + 20, 1290)
    place = cover_stat_place(ctx, spec, y - 104 + 34)
    if place:   # the headline number, so the cover reads at grid size (falls back to no number if it can't fit)
        st, size, base = place
        val = fmt(st["value"], st) if "value" in st else st.get("text", "")
        text(ctx, val, X0 - 4, base, SERIF, size, ACCENT, 1)
        rrect(ctx, X0, base + 18, width(ctx, val, SERIF, size), 5, 2.5); rgba(ctx, ACCENT, 0.85); ctx.fill()
        cap = (st.get("caption") or "").upper()
        if cap:
            cs = 26
            while width(ctx, cap, MONO, cs, 0.06) > X1 - X0 and cs > 18: cs -= 1
            text(ctx, cap, X0, base + COVER_CAP_GAP, MONO, cs, MUTED, 1, tracking=0.06)
        ty = max(ty, base + COVER_CAP_GAP + COVER_TILE_GAP)
    scenes.element_tile(ctx, X0, ty, 300, 99, env, start=0)
    if m.get("company"):
        text(ctx, m["company"], X0 + 340, ty + 70, SANS_SEMI, 44, INK, 1)
    rrect(ctx, X0 + 340, ty + 236, 330, 64, 32); rgba(ctx, ACCENT); ctx.fill()
    text(ctx, m.get("cover_tag", "THE BREAKDOWN" if m.get("ticker") else "SUNDAY BRIEF"), X0 + 340 + 165, ty + 279,
         MONO_BOLD, 26, INK, 1, align="center", tracking=0.06)
    return surf
