"""Pre-flight checks for a video spec: structure, length, compliance wording, repeats and exclusions.

  python tools/check.py videos/2026-11-16-vka        -> exit 1 with reasons if anything fails
  python tools/check.py --layout videos/...          -> also render each scene's rest frame and fail on layout
                                                         problems (needs the render deps; see engine/layout.py)
"""
import datetime as dt, importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = {"hook", "map", "stats", "bars", "timeline", "catalysts", "versus", "list", "line", "intercept", "stack", "big", "outro"}

# Words that turn information into a recommendation or hype. Keep the account factual.
BANNED = [
    r"\bbuy\b", r"\bbuying\b", r"\bsell\b(?!-off)", r"\bselling\b", r"\bshould\b", r"\bmust\b", r"\bundervalued\b",
    r"\bovervalued\b", r"\bcheap\b", r"\bbargain\b", r"\bmoon\w*\b", r"\brocket\w*\b", r"\b\d+\s?x\s?(return|bagger)",
    r"\b(ten|multi)[- ]?bagger\b", r"\bguarantee\w*\b", r"\bcan'?t lose\b", r"\bprice target\b", r"\btarget price\b",
    r"\bnext big\b", r"\bdon'?t miss\b", r"\bget in\b", r"\bload up\b", r"\ball in\b", r"\beasy money\b",
    r"\bsure thing\b", r"\bwill (soar|explode|double|triple|rally|run)\b", r"\bupside of\b", r"\bfair value\b",
    r"\bworth (owning|a look|buying)\b", r"\bentry point\b", r"\bnot too late\b",
]
# Australian units and spelling. Gold, silver and PGMs stay in ounces (the Australian industry standard).
IMPERIAL = [r"\bpounds?\b", r"\blbs?\b", r"/lb\b", r"\bmiles?\b", r"\bfeet\b", r"\bfoot\b", r"\binch(es)?\b",
            r"\bacres?\b", r"\bgallons?\b", r"\bfahrenheit\b", r"\bshort tons?\b", r"\btons\b", r"\byards?\b"]
US_SPELLING = [r"\bmeters?\b", r"\bkilometers?\b", r"\bcenters?\b", r"\bdefense\b", r"\bcolou?r?ed\b(?<!coloured)",
               r"\baluminum\b", r"\bliters?\b", r"\bfavorable\b", r"\blabor\b", r"\bmold\b", r"\banalyze\b",
               r"\borganization\b", r"\brealize\b", r"\bprogramme\b"]
NEEDED_CAPTION = ["not financial advice", "do your own research", "#blackswanstocks"]


def mask_company(blob, meta):
    """The company's own full name (META["company"], exact case) isn't hype ("Moonlight Resources" would trip
    the moon pattern), so blank it out for the banned-word scan only. Anything else still counts: "Moonlight"
    on its own, or "to the moon", in the same video still fails."""
    name = (meta.get("company") or "").strip()
    return blob.replace(name, "the company") if len(name.split()) >= 2 else blob


def load(folder):
    s = importlib.util.spec_from_file_location("spec", os.path.join(folder, "spec.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def lines(name):
    p = os.path.join(ROOT, name)
    return [l.strip() for l in open(p) if l.strip() and not l.startswith("#")] if os.path.exists(p) else []


def texts(sc):
    out = [sc.get("say", ""), sc.get("title", ""), sc.get("kicker", "")]
    for k in ("chips", "items", "bars", "events", "pins"):
        for it in sc.get(k, []) or []:
            out += [str(v) for v in (it.values() if isinstance(it, dict) else [it]) if isinstance(v, str)]
    for k in ("for", "against"):
        if k in sc: out += sc[k].get("points", [])
    return out


# ---------------------------------------------------------------- price guard
MONTHS = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
PRICE_LABEL = re.compile(r"\b(share price|last price|price|close)\b", re.I)
MCAP_LABEL = re.compile(r"\b(market (value|cap\w*)|mkt cap)\b", re.I)


def asof_date(asof):
    """The date in META["asof"] ("Price: close 9 Dec 2026" -> 2026-12-09), or None."""
    m = re.search(r"\b(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})\b", asof or "")
    if not m or m.group(2).lower() not in MONTHS: return None
    try: return dt.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
    except ValueError: return None


def figures(scenes):
    """Every labelled numeric figure on screen: (label, value in A$, shown) from stats items, big parts and
    hook chips. Text figures are read too ("A$140m", "~A$23m", "A$1.06"); only A$ figures are compared."""
    out = []
    for sc in scenes:
        for it in (sc.get("items") or []) + (sc.get("parts") or []) + (sc.get("chips") or []):
            if not isinstance(it, dict) or not it.get("label"): continue
            if "value" in it:
                if (it.get("prefix") or "").replace("~", "") not in ("A$", "$"): continue
                v, suf = float(it["value"]), (it.get("suffix") or "").strip().lower()
                shown = f"{it.get('prefix', '')}{it['value']}{it.get('suffix', '')}"
            else:
                m = re.match(r"~?A?\$\s?([\d,]*\.?\d+)\s*(bn|b|m|k|c)?\b", it.get("text") or "")
                if not m or "A$" not in it["text"]: continue
                v, suf, shown = float(m.group(1).replace(",", "")), (m.group(2) or "").lower(), it["text"]
            v *= {"bn": 1e9, "b": 1e9, "m": 1e6, "k": 1e3, "c": 0.01}.get(suf, 1)
            out.append((it["label"], v, shown))
    return out


def price_guard(meta, scenes, root=ROOT):
    """Warnings when a stock video's price figures don't match data/quotes/<T>.json (written by quote.yml):
    the asof date has no close on file, is older than the video, or a share price / market value on screen
    differs from that day's close (or shares x close) by more than rounding. Warnings only: quote files
    keep updating after a video is queued, so this must never block a post."""
    out = []
    if meta.get("kind") != "stock": return out
    tk = (meta.get("ticker") or "").upper()
    path = os.path.join(root, "data", "quotes", f"{tk}.json")
    if not tk or not os.path.exists(path): return out
    try: q = json.load(open(path))
    except (OSError, ValueError): return [f"price: data/quotes/{tk}.json is unreadable"]
    day = asof_date(meta.get("asof"))
    if not day:
        return [f"price: META asof ('{meta.get('asof')}') has no date; use e.g. 'Price: close 9 Dec 2026'"]
    vdate = dt.date.fromisoformat(meta["date"])
    if (vdate - day).days > 4:
        out.append(f"price: asof {day} is {(vdate - day).days} days before the video ({vdate}); refresh with quote.yml")
    closes = {d: c for d, c in q.get("history") or []}
    if (q.get("close") or {}).get("date") and (q["close"].get("value") is not None):
        closes.setdefault(q["close"]["date"], q["close"]["value"])
    close = closes.get(day.isoformat())
    if close is None:
        if closes and day >= dt.date.fromisoformat(min(closes)):   # older videos predate our quote history
            out.append(f"price: no {tk} close on file for {day} (data/quotes has {min(closes)} to {max(closes)})")
        return out
    shares = (q.get("shares") or {}).get("value")
    for label, v, shown in figures(scenes):
        if MCAP_LABEL.search(label) and shares:
            want = shares * close
            if abs(v - want) / want > 0.03:
                out.append(f"price: '{label}' shows {shown}, but {shares / 1e6:.1f}m shares x A${close:g} close on {day} = A${want / 1e6:.1f}m")
        elif PRICE_LABEL.search(label) and not MCAP_LABEL.search(label) and v < 1000:
            if abs(v - close) > max(0.006, close * 0.01):
                out.append(f"price: '{label}' shows {shown}, but the {tk} close on {day} was A${close:g}")
    return out


JORC_WORDS = re.compile(r"\b(Measured|Indicated|Inferred)\b", re.I)


def known_commodities():
    """The commodity names engine/style.py has an element tile for, read without importing the render deps."""
    import ast
    tree = ast.parse(open(os.path.join(ROOT, "engine", "style.py")).read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "COMMODITIES" for t in node.targets):
            return {k.value for k in node.value.keys if isinstance(k, ast.Constant)}
    return set()


def commodity_hint(meta):
    """Warn when META["commodity"] has no element tile: the hook and cover would show a blank dot (rubidium,
    23 Dec, until it was added to style.COMMODITIES)."""
    name = (meta.get("commodity") or "").strip().lower()
    known = known_commodities()
    if not name or not known or name in known:
        return []
    return [f"commodity '{meta.get('commodity')}' has no element tile (the hook and cover show a blank dot): "
            f"use one of {', '.join(sorted(known))} or add it to COMMODITIES in engine/style.py"]


def split_hints(scenes):
    """Warnings for resource `big` scenes that name JORC categories in small print but have no `split` bar
    (the bar shows at phone size how much of a resource is Inferred; captions and subs don't)."""
    out = []
    for i, sc in enumerate(scenes):
        if sc.get("type") != "big" or sc.get("split"): continue
        small = [sc.get("caption", ""), sc.get("sub", ""), sc.get("title", "")]
        small += [str(p.get(k, "")) for p in sc.get("parts") or [] for k in ("label", "note", "text")]
        hits = sorted({h.capitalize() for t in small for h in JORC_WORDS.findall(t)})
        if hits:
            out.append(f"scene {i} (big) mentions {'/'.join(hits)} but has no `split`: add "
                       f"split: [{{label, value}}, ...] so the confidence bar shows it (see CONTENT.md)")
    return out


def main(folder):
    folder = folder.rstrip("/")
    slug = os.path.basename(folder)
    err, warn = [], []
    m = load(folder)
    meta, scenes, cap = m.META, m.SCENES, m.CAPTION
    if not slug.startswith(meta.get("date", "?")): err.append(f"folder name should start with META date {meta.get('date')}")
    if meta.get("kind") not in ("stock", "macro"): err.append("META kind must be 'stock' or 'macro'")
    types = [sc.get("type") for sc in scenes]
    if types[0] != "hook": err.append("first scene must be the hook")
    if "outro" in types: err.append("no outro scene: end on the final point (the disclaimer card is added automatically)")
    if meta.get("kind") == "stock":
        if "catalysts" not in types: err.append("stock videos need a 'catalysts' scene")
        if "versus" not in types: err.append("stock videos need a 'versus' (both sides) scene")
    first = re.split(r"(?<=[.!?])\s+", scenes[0].get("say", "").strip())[0]
    if len(first.split()) > 14: warn.append(f"hook opener is {len(first.split())} words; keep the first sentence punchy (<= 12)")
    if re.search(r"not (financial )?advice|follow for", " ".join(sc.get("say", "") for sc in scenes), re.I):
        err.append("don't say the disclaimer or a follow line in the narration; the end card covers it")
    for i, sc in enumerate(scenes):
        if sc.get("type") not in TYPES: err.append(f"scene {i}: unknown type {sc.get('type')}")
        if not sc.get("say"): err.append(f"scene {i}: no narration ('say')")
    warn += split_hints(scenes)
    warn += commodity_hint(meta)
    words = sum(len(sc.get("say", "").split()) for sc in scenes)
    if not 115 <= words <= 140: warn.append(f"narration is {words} words; aim for 120-135 (~55s)")
    blob = "\n".join(t for sc in scenes for t in texts(sc)) + "\n" + cap
    for pat in BANNED:
        for hit in re.finditer(pat, mask_company(blob, meta), flags=re.I):
            ctx_ = blob[max(0, hit.start() - 30): hit.end() + 30].replace("\n", " ")
            err.append(f"compliance: '{hit.group(0)}' in ...{ctx_}...")
    for pat in (IMPERIAL if (meta.get("commodity") or "").lower() != "uranium" else IMPERIAL[3:]):
        for hit in re.finditer(pat, blob, flags=re.I):
            err.append(f"units: '{hit.group(0)}' is imperial. Use metric (copper and base metals in US$ per tonne, gold in ounces)")
    for pat in US_SPELLING:
        for hit in re.finditer(pat, blob):
            err.append(f"spelling: '{hit.group(0)}' is US spelling. Use Australian English")
    low = cap.lower()
    for need in NEEDED_CAPTION:
        if need not in low: err.append(f"caption is missing '{need}'")
    if len(re.findall(r"#\w+", cap)) > 10: warn.append("more than 10 hashtags")
    if len(cap) > 2100: err.append("caption over Instagram's 2,200 character limit (keep a margin)")
    if not getattr(m, "SOURCES", None): err.append("SOURCES list is empty; every figure needs a source")
    if meta.get("kind") == "stock":
        tk = meta.get("ticker", "").upper()
        if tk in {x.split()[0].upper() for x in lines("exclusions.txt")}:
            err.append(f"{tk} is on exclusions.txt (a holding or conflict); pick another company")
        today = dt.date.fromisoformat(meta["date"])
        for l in lines("featured.txt"):
            d, t = l.split()[:2]
            if t.upper() == tk and l.split()[0] != meta["date"] and (today - dt.date.fromisoformat(d)).days < 180:
                err.append(f"{tk} was featured on {d}; no repeats within 180 days")
        warn += price_guard(meta, scenes)
    if LAYOUT:   # rest frame of every scene, timed from word counts like a --sheet build
        sys.path.insert(0, ROOT)
        from engine import build, layout
        for p in layout.check(m, build._guess_timeline(m)): err.append(f"layout: {p}")
    for w_ in warn: print("WARN ", w_)
    for e in err: print("ERROR", e)
    print(f"{slug}: {words} words, {len(scenes)} scenes -> {'FAIL' if err else 'OK'}")
    return 1 if err else 0


LAYOUT = False

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--layout" in args: LAYOUT = True; args.remove("--layout")
    sys.exit(max(main(f) for f in args))
