"""Series mark for the Sunday brief: every macro video gets an issue number (Nº 01, Nº 02, ...).

The number is the video's place among all Sunday briefs in videos/ up to its own date, so a rebuild of an older
video always shows the same number. META["series_no"] (int) overrides it; META["series"] = False turns it off.
"""
import os, re

MACRO = re.compile(r"""["']kind["']\s*:\s*["']macro["']""")
_CACHE = {}


def number(spec):
    m = getattr(spec, "META", {}) or {}
    if m.get("kind") != "macro" or m.get("series") is False:
        return None
    if isinstance(m.get("series_no"), int) and m["series_no"] > 0:
        return m["series_no"]
    f = getattr(spec, "__file__", None)
    if not f:
        return None
    here = os.path.dirname(os.path.abspath(f))
    vids, me = os.path.dirname(here), os.path.basename(here)
    key = (vids, me)
    if key not in _CACHE:
        n = 0
        for d in sorted(os.listdir(vids)):
            p = os.path.join(vids, d, "spec.py")
            if d[:10] > me[:10] or not os.path.isfile(p):
                continue
            try:
                with open(p, encoding="utf-8") as fh:
                    if MACRO.search(fh.read()):
                        n += 1
            except OSError:
                continue
        _CACHE[key] = n or None
    return _CACHE[key]


def label(n):
    """'NO. 04' for the mono header chip (in mono the \u00ba reads like a degree sign; the cover uses a serif italic N\u00ba)."""
    return f"NO. {n:02d}"
