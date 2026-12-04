"""Tests for the `big` scene upgrade: text figures count up, and the optional `parts` breakdown cards.
Run: python3 tools/test_big.py

Checks count_text keeps decimals, commas, prefixes and suffixes and always ends on the exact original text,
leaves non-numeric or ambiguous text alone ("Granted", "Q2 2027", "5-10%", "1:4", "3 to 5"), the big scene's
hit lands when a text figure finishes counting, parts tick in one by one, `count: False` keeps text static,
a big scene with parts lays out clean (1 and 2-line titles, 1 to 3 parts, long labels and values), and every
video in videos/ still lays out clean.
"""
import glob, os, sys, types

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import build, layout, scenes  # noqa: E402
from engine.style import ease_out, prog  # noqa: E402

fails = 0


def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name); fails += 0 if cond else 1
    return cond


ct = scenes.count_text
for txt, mid in [("16x", "8x"), ("89%", "44%"), ("2.0Mt", "1.0Mt"), ("~A$23m", "~A$12m"), ("1,269 g/t", "634 g/t"),
                 ("115kt", "58kt"), ("US$350/t", "US$175/t"), ("-21%", "-10%")]:
    check(f"count_text {txt!r}: halfway {ct(txt, 0.5)!r}, ends exact", ct(txt, 0.5) == mid and ct(txt, 1.0) == txt)
check("count_text keeps thousands commas mid-count", ct("12,500t", 0.9) == "11,250t")
for txt in ["Granted", "Q2 2027", "5-10%", "1:4", "3 to 5", "1/2", "", "Mar qtr"]:
    check(f"count_text leaves {txt!r} alone", all(ct(txt, p) == txt for p in (0, 0.3, 0.7, 1)))

sc = {"type": "big", "title": "x", "text": "16x", "caption": "c"}
c = scenes.cues(sc, 5.0)
hit = [t for t, k in c if k == "hit"][0]
check(f"text figure: hit at {hit:.2f} when it lands (later than the old fixed 0.35)", hit > 0.9 and
      scenes.big_value(sc, ease_out(prog(hit, *scenes.BIG_NUM))) == "16x" and
      scenes.big_value(sc, ease_out(prog(hit - 0.12, *scenes.BIG_NUM))) != "16x")
c = scenes.cues({"type": "big", "title": "x", "text": "Granted"}, 5.0)
check("non-numeric text: hit as it arrives", [t for t, k in c if k == "hit"] == [scenes.BIG_NUM[0]])
c = scenes.cues({"type": "big", "title": "x", "text": "16x", "count": False}, 5.0)
check("count: False: static text, hit as it arrives", [t for t, k in c if k == "hit"] == [scenes.BIG_NUM[0]]
      and scenes.big_value({"text": "16x", "count": False}, 0.5) == "16x")
parts = [{"label": "Tin", "value": 36.8, "suffix": "kt", "dp": 1}, {"label": "Tungsten (WO3)", "value": 1.14, "suffix": "m mtu", "dp": 2},
         {"label": "Silver", "text": "9.9Moz"}]
c = scenes.cues({"type": "big", "title": "x", "value": 32.7, "suffix": "Mt", "dp": 1, "parts": parts}, 6.0)
ticks = [t for t, k in c if k == "tick"]
check("parts: one tick per card, in order, after the number starts", len(ticks) == 3 and ticks == sorted(ticks) and ticks[0] > 0.35)


def spec_of(scs, kind="stock"):
    m = types.SimpleNamespace()
    m.META = {"kind": kind, "date": "2026-12-04", "ticker": "TST", "company": "Test", "commodity": "tin", "asof": "Price: close 4 Dec 2026", "cover": ["x"]}
    m.SCENES = [{"type": "hook", "title": "Hook", "say": "Hook line."}] + scs
    m.CAPTION = ""; m.SOURCES = []
    return m


cases = []
for title in ["Three metals, *one deposit*", "A much longer title that wraps onto *two lines* here"]:
    for n in (1, 2, 3):
        cases.append({"type": "big", "label": "The resource", "title": title, "value": 32.7, "suffix": "Mt", "dp": 1,
                      "caption": "at 0.16% tin equivalent, July 2026, a caption long enough to wrap onto two lines",
                      "parts": [dict(p, note="Jul 2026") for p in parts][:n], "sub": "Contained metal. 19.9Mt (61%) is Inferred.", "say": "x"})
cases.append({"type": "big", "title": "Long", "text": "1,140,000", "caption": "c",
              "parts": [{"label": "A very long label for a card", "text": "US$45,000/t"}] * 3, "sub": "s", "say": "x"})
for i, sc in enumerate(cases):
    s_ = spec_of([sc]); probs = layout.check(s_, build._guess_timeline(s_))
    check(f"layout clean: big with parts case {i}", not probs) or print("   ", probs)

for d in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "videos", "*", "spec.py"))):
    import importlib.util
    s = importlib.util.spec_from_file_location("v", d); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    probs = layout.check(m, build._guess_timeline(m))
    check(f"layout clean: {os.path.basename(os.path.dirname(d))}", not probs) or print("   ", probs)

print("\nall passed" if not fails else f"\n{fails} failed"); sys.exit(1 if fails else 0)
