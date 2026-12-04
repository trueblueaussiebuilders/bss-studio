"""Tests for the sound-design cues (engine/scenes.cues, engine/build.sound_cues, engine/audio.cue_track).
Run: python3 tools/test_sfx.py

Checks the cue times line up with what's on screen (a "hit" lands as the count-up first shows its final
value), every video in videos/ gets sensible cues inside its scenes, each cue makes a sound at its time and
nowhere else, fast reveals don't machine-gun, the cues sit well under the voice without clipping, a riser
replaces the whoosh into the catalysts scene, and META["sfx"] = False turns them off.
"""
import glob, os, sys, types
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from engine import audio, build, render, scenes  # noqa: E402
from engine.style import SLOW, ease_out, prog  # noqa: E402

fails = 0


def check(name, cond):
    global fails
    print(("PASS " if cond else "FAIL ") + name); fails += 0 if cond else 1


def db(x): return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-12)


# 1. hits land when the number does
for item, start, dur, label in [({"value": 21, "prefix": "-", "suffix": "%", "dp": 0}, 0.2, 0.9, "hook stat"),
                                ({"value": 1.74, "suffix": " Moz", "dp": 2}, 0.35, 1.4, "big value"),
                                ({"value": 141, "prefix": "US$", "suffix": "bn", "dp": 0}, 0.35, 1.4, "big value 141")]:
    t = scenes.settles(item, start, dur)
    shown = scenes.value_of(item, ease_out(prog(t, start, dur)))
    before = scenes.value_of(item, ease_out(prog(t - 0.12, start, dur)))
    check(f"{label}: hit at {t:.2f} shows the final value, 0.12 earlier it's still counting",
          shown == scenes.value_of(item) and before != shown)
hook = {"type": "hook", "title": "x", "stat": {"value": 13.5, "suffix": " g/t", "dp": 1}, "chips": [{"label": "a", "text": "b"}] * 3}
c = scenes.cues(hook, 4.0)
check("hook: one hit (stat) and chip ticks", [k for _, k in c].count("hit") == 1 and [k for _, k in c].count("tick") == 3)
check("hook hit lands by ~1.5s real time", 0.8 < [t for t, k in c if k == "hit"][0] / SLOW < 1.5)
check("hook without a stat: no hit", "hit" not in [k for _, k in scenes.cues({"type": "hook", "title": "x"}, 4.0)])
check("map with pins: one drop", [k for _, k in scenes.cues({"type": "map", "pins": [{"lat": 0, "lon": 0}]}, 6.0)] == ["drop"])
check("big text figure (16x) counts up: hit as it lands", scenes.cues({"type": "big", "text": "16x"}, 5.0)
      == [(scenes.settles({"text": "16x"}, 0.35, 1.4, value=scenes.big_value), "hit")])
check("big non-numeric text: hit as it arrives", scenes.cues({"type": "big", "text": "Granted"}, 5.0) == [(0.35, "hit")])
check("cues never fall in the scene's last 0.3s", all(t < 1.2 - 0.3 for t, _ in scenes.cues(
    {"type": "list", "items": ["a", "b", "c", "d", "e"]}, 1.2)))

# 2. every video in videos/ gets cues inside its scenes
for folder in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "..", "videos", "*"))):
    spec = build.load_spec(folder)
    tl = build._guess_timeline(spec)
    cs = build.sound_cues(spec, tl)
    kinds = {k for _, k in cs}
    ok = cs == sorted(cs) and all(0 <= t < tl.duration for t, _ in cs) and "tick" in kinds
    ok &= ("rise" in kinds) == any(s.get("type") == "catalysts" for s in spec.SCENES[1:])
    check(f"{os.path.basename(folder)}: {len(cs)} cues, all inside the video ({', '.join(sorted(kinds))})", ok)
off = types.SimpleNamespace(META={"sfx": False}, SCENES=[hook])
check('META["sfx"] = False gives no cues', build.sound_cues(off, render.Timeline([4.0])) == [])

# 3. each cue sounds at its time, and only there
SR, n = audio.SR, 8 * audio.SR
cues = [(1.0, "tick"), (1.05, "tick"), (2.0, "hit"), (4.0, "drop"), (6.0, "rise")]
tr = audio.cue_track(n, cues, vrms=0.1)
win = lambda a, b: tr[int(a * SR):int(b * SR)]
check("no NaN, deterministic", not np.isnan(tr).any() and np.allclose(tr, audio.cue_track(n, cues, vrms=0.1)))
check("tick, hit and drop sound at their times", all(db(win(t, t + 0.05)) > -55 for t in (1.0, 2.0, 4.0)))
check("riser builds into its cue and stops there", db(win(5.6, 5.98)) > db(win(5.1, 5.3)) + 6 and db(win(6.01, 6.5)) < -90)
check("silence between cues", db(win(3.0, 3.9)) < -90 and db(win(0.0, 0.95)) < -90)
single = audio.cue_track(n, [(1.0, "tick")], vrms=0.1)
check("a tick within 0.1s of the last cue is dropped", np.allclose(win(0.9, 1.5), single[int(0.9 * SR):int(1.5 * SR)]))
check("ticks step up in pitch within a scene", not np.allclose(audio.cue_track(n, [(1, "tick"), (1.5, "tick")], .1)[int(1.5 * SR):int(1.6 * SR)],
                                                              audio.cue_track(n, [(1.5, "tick")], .1)[int(1.5 * SR):int(1.6 * SR)]))

# 4. under the voice, no clipping, riser replaces the whoosh
rnd = np.random.default_rng(1); n = 12 * SR
voice = np.zeros(n, dtype=np.float32)
for i in range(0, n - SR, int(0.65 * SR)):
    voice[i:i + int(0.4 * SR)] = np.convolve(rnd.standard_normal(int(0.4 * SR)), np.ones(4) / 4, "same") * 0.15
cs = [(0.8, "tick"), (1.2, "hit"), (3.0, "tick"), (3.3, "tick"), (5.0, "drop"), (8.0, "rise"), (8.4, "tick")]
base = audio.mix(voice, [0.0, 4.0, 8.0], music=True, sfx=True, slug="t")
wet = audio.mix(voice, [0.0, 4.0, 8.0], music=True, sfx=True, slug="t", cues=cs)
check("no cues = exactly the old mix", np.allclose(base, audio.mix(voice, [0.0, 4.0, 8.0], music=True, sfx=True, slug="t", cues=None)))
vr = db(voice[np.abs(voice) > 0.01])
hit = audio.cue_track(n, [(1.2, "hit")], np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2)))
check(f"a hit peaks under the voice ({db(hit[int(1.2 * SR):int(1.5 * SR)]) - vr:.1f} dB RMS vs voice)",
      -24 < db(hit[int(1.2 * SR):int(1.5 * SR)]) - vr < -8)
check("mix with cues doesn't clip", np.max(np.abs(wet)) < 1.0)
whoosh_zone = slice(int(7.78 * SR), int(7.95 * SR))
nocue = audio.mix(voice, [0.0, 4.0, 8.0], music=False, sfx=True, slug="t")
rise_only = audio.mix(voice, [0.0, 4.0, 8.0], music=False, sfx=True, slug="t", cues=[(8.0, "rise")])
check("riser replaces the whoosh into its scene (whoosh at 4s kept)",
      not np.allclose(nocue[whoosh_zone], rise_only[whoosh_zone])
      and np.allclose(nocue[int(3.7 * SR):int(4.3 * SR)], rise_only[int(3.7 * SR):int(4.3 * SR)]))

print("all passed" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
