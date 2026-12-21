# Brand and account setup

**Look:** near-black canvas, warm white type, one red accent (the swan's beak). Instrument Serif headlines with red italic emphasis, Inter Tight for body, JetBrains Mono for numbers and labels. Each commodity has its own accent on the element tile (`engine/style.py`).

| Token | Hex |
|---|---|
| Night (background) | `#0B0B0C` |
| Paper (type) | `#F3F0EA` |
| Beak red (accent) | `#E5484D` |
| Muted | `#8E8B85` |
| Up / down | `#3DD68C` / `#F2555A` |

## Profile

- **Profile picture:** `profile_light.png` (black swan on paper). It stands out against the dark Reels grid. `profile_dark.png` is the alternative.
- **Name field (searchable):** `Black Swan Stocks | ASX junior miners`
- **Category:** Education (not "Financial service" or "Financial adviser")
- **Bio:**
  ```
  ASX junior miners, explained in 60 sec
  Mon · Wed · Fri: one stock | Sun: the big picture
  General info only, not financial advice
  ```
- **Highlights:** post each `highlight_*.png` as a story, then save to a highlight named Junior miners, Sundays, How to read, Fine print, About.
- **Pinned post:** `pinned_1.png` to `pinned_3.png` as one carousel. Pin it to the top of the grid.

## Hashtags

Rotate 6 to 8 per post: `#ASX #ASXstocks #smallcaps #mining #miningstocks #juniorminers` plus the commodity (`#gold #copper #lithium #uranium #tungsten #rareearths #criticalminerals`) and always `#blackswanstocks`.

## Motion

Maps open wide and zoom in: every map scene starts on the whole of Australia (or the continent around an overseas project, e.g. the USA for Nevada) with the target area outlined in the accent red, then eases into the region over about 1.4 seconds. The outline fades as the zoom lands and the pins, links and labels pop in straight after. Regions that are already continent-wide (AU, USA, WORLD) don't zoom. The locator inset shows Australia for Australian projects and the continent (e.g. South America) for overseas ones.

Maps show lakes for context (from 27 Nov 2026), so inland close-ups aren't an empty field: salt lakes are pale pans (ink at 10% with a fine 30% edge), fresh lakes are filled with the background colour like the sea. Up to three of the biggest named lakes in view get a quiet label in serif italic, muted grey, 26px, placed on the lake or just beside it and never over a pin, a card or the inset.

Close-up maps carry a scale bar (from 7 Dec 2026): a round distance ("25 KM", "100 KM") in small muted mono caps over a thin bar of four alternating ink segments (85% and 22%), like a survey plan. It sits in the first clear corner of the map (bottom-left, then top-left, top-right, bottom-right when there is no inset), grows in as the pins land, is sized to about a quarter of the map width, and is left off continent-wide views, where the projection's scale drifts too much to be honest.

Close-up maps also draw the main highways (from 18 Dec 2026), so a project reads as reachable country rather than a dot in a void: major highways as thin solid ink lines at 17% (2.2px), secondary highways fainter at 9% (1.4px), round joins, no labels (Natural Earth has no road names for Australia). They sit under lakes, state borders, pins and cards, stay solid so they never read as the dashed state borders or distance links, and fade in as the opening zoom lands. Continent-wide views leave them off.

The hook lands fast: the kicker is up on the first frame, the title slides in from 0s, and the hook's headline number (`stat`) counts up in the accent red, landing by about 1.4s with a red underline sweep. The hook cuts to the next scene about a third of a second after its line, so the first cut comes at roughly 4s instead of 4.5s. The hook chips count up with it, text figures included ("129Mlb", "~1.5Moz"; from 16 Dec 2026), so every number on the opening frame moves; words, dates and years stay still.

Stats cards count up every figure as they tick in, text figures included ("US$190m" counts with the A$ values beside it, from 9 Dec 2026), and each card's font size is set from its final figure so it never changes mid-count.

The `big` scene's number always counts up, including text figures like "16x" (from 4 Dec 2026), and its optional breakdown cards (`parts`) tick in one by one under the caption: dark cards like the stats cards, label in small mono caps, value in mono bold (56px, shrinking to fit), the highlighted one in the accent red. The number sits higher when there are parts, so the scene fills the zone instead of leaving a gap above the subtitles.

A resource number can carry a confidence bar (`split`, from 11 Dec 2026): a thin 18px rounded bar under the caption, split into Measured / Indicated / Inferred in proportion to their tonnes, with 6px gaps. Every segment is the accent red, strongest for the most confident category and fading for each step down (100%, 62%, 34%), so the eye reads "how much of this is solid" without a legend. The segments grow left to right one after another, each with a soft tick, and a small mono caps label sits above ("BY JORC CATEGORY"); under each segment, its name and tonnes in mono caps and its share as a percentage (the first in red).

Drill holes read against a depth ruler (from 21 Dec 2026): faint ink lines (13%, 1.5px) at round downhole depths across the ground panel, labelled at the left in muted mono (24px), with "SURFACE · DEPTHS DOWNHOLE" at the surface line. A white bit with a soft halo leads each trace down with its depth beside it in mono bold (28px). When it enters the hit, the callout opens and the metres count up as the bit cuts them, then the bit shrinks to a small dot at the end of the hole. The source note sits just under the panel.

## Cover

Ticker (or the Sunday cover word) big in serif, the cover line under it with one red italic word, then the headline number in the accent red with a red underline and its caption in small mono caps (from 30 Nov 2026), then the element tile, company name and the red "THE BREAKDOWN" / "SUNDAY BRIEF" pill. The number is the hook's `stat`, so the grid shows the same figure the video opens on. Everything sits inside the middle 3:4 (y 240 to 1680), which is what the profile grid shows.

## Sound

Voice first. Under it, a generated backing track (no licensing): one of three styles, lofi (84 bpm), pulse (104 bpm) or ambient (76 bpm), in a minor-leaning four-chord loop. It sits about 16 dB under the voice while it's speaking and rises a little in the pauses. Keys and bass open the first bar and the beat drops in on bar 2. Soft whooshes on scene changes. Sound design on the reveals, all in the track's key and well under the voice: a soft tick as each card, bar, item or date appears (stepping up an A-minor pentatonic within a scene, so a run of cards rises), a low thump with a mallet note as a headline number lands, a gentle drop as the project pin lands, and a filtered-noise riser into the catalysts scene in place of its whoosh. They follow the on-screen timing exactly (`scenes.cues`). The final mix is loudness-normalised to -14 LUFS, true peak -1.5 dBFS.

Sunday briefs are a numbered series (from 6 Dec 2026). The cover carries the issue number top right, level with the wordmark: a red serif italic "Nº" (64px) beside the number in Instrument Serif at 150px in paper white, with "SUNDAY BRIEF" in small muted mono caps above it, so the Sunday posts read as one series on the profile grid. On every scene the header chip reads "SUNDAY BRIEF  NO. 04" (mono, where "º" would read like a degree sign). Stock videos are unchanged.

Cross-sector Sunday briefs name their topic (from 13 Dec 2026). When a brief isn't about one commodity (JORC, capital raises, rates), `META["topic"]` replaces "COMMODITIES" on the cover kicker and the element tile (e.g. "HOW IT WORKS") and `META["glyph"]` replaces the tile's "$" (e.g. "A$"), in the same accent colour. A long topic shrinks to fit inside the tile. Red italic words in headlines keep their punctuation attached ("*earn nothing*." draws the full stop right after the word, not a space away).
