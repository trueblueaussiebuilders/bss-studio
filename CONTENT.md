# Content guide

## The two formats

**Mon / Wed / Fri: the stock breakdown (~55 s).** Typical order: hook → the metal or the angle → map → drilling or resource → numbers → catalysts → both sides (ends the video). One ASX-listed speculative mining company (explorer or early developer, roughly under A$500m market cap) with something genuinely happening. Rotate commodities and jurisdictions through the week. Never a ticker in `exclusions.txt`, never a repeat within 180 days (`featured.txt`).

**Sunday: the big picture.** One topic that moves the whole sector, explained simply: a commodity price move and why, what AISC or capex means, why the AUD matters to miners, China export controls, how a capital raise works, what a JORC resource is, what drives uranium contracts, and so on. `META["kind"] = "macro"`, no ticker, `META["chip"] = "SUNDAY BRIEF"`, `META["cover_word"]` is the big cover word (e.g. "GOLD", "AISC").

## Editorial rules (these keep the account on the right side of ASIC INFO 269)

- Factual information, not advice. Explain what the company is, what it owns, the numbers, the catalysts, and both sides. Never say or imply buy, sell, hold, cheap, undervalued, price targets or "could go 10x". `tools/check.py` blocks the common phrases, but the test is whether a reasonable viewer would take it as a recommendation.
- Make it interesting with the story, not the hype: the history, the geology, the geopolitics, the catalyst calendar. Questions in hooks are fine ("Can a 1950s mine come back?").
- **Open with a hook sentence** (12 words or fewer) that makes people stay: a tension, a contrast or a surprising fact, not the company name. "China controls most of the world's tungsten. This tiny explorer wants to bring an old American mine back." Then introduce the company.
- **Catalysts get real airtime** (about a quarter of the narration). Use a `catalysts` scene with 3 or 4 dated events and, for each, one plain line on why it matters (what it would prove or change). Where there's a factual precedent (a peer's share price reaction to the same kind of news, with source and date), a `bars` scene showing it is a strong addition. Describe what could move the story; never predict that it will.
- Every stock video has a "both sides" scene (`versus`) with real risks: dilution, no resource, permitting, funding, commodity price, sovereign risk.
- **End on the final point.** No spoken sign-off, no "not advice", no "follow for more". The last scene's narration is the last real point (usually the risks), and the disclaimer card appears at the bottom automatically.
- Every number comes from a source listed in `SOURCES` (ASX announcements first). Put the price date in `META["asof"]`. Mark approximations ("~A$23m"). Never invent a figure; if you can't verify it, leave it out.
- **Australian English and units.** Metres, kilometres, tonnes, grams per tonne, hectares. Gold, silver and PGMs in ounces (the Australian norm). Copper, nickel, zinc, iron ore and other base metals in US dollars per tonne, never per pound. The one exception is uranium, which is priced globally in US$ per pound of uranium oxide. Australian spelling (defence, metres, aluminium). `tools/check.py` blocks imperial units and US spellings outside the uranium case.
- **Pronunciation.** The voice reads `lexicon.json` before speaking: acronyms (ASX, WA, JORC), units (g/t, koz, km) and Australian place and company names. Write narration normally, then check any unusual name: if the voice is likely to mispronounce it (Aboriginal place names, Dutch or unusual company names), add it to `lexicon.json` with an IPA pronunciation or a respelling.
- Narration: 120 to 135 words (about 55 seconds). The engine paces the graphics slowly; don't cram. Short sentences. Say numbers the way a person would ("zero point five six percent", "twenty-three million dollar"). No "mate", no slang.
- Caption: what it is, "What's interesting" and "What could go wrong" bullets, data date line, the standard disclaimer, 6 to 8 hashtags ending with #blackswanstocks.

## Spec format (`videos/YYYY-MM-DD-slug/spec.py`)

```python
META = {"kind": "stock", "date": "2026-11-16", "ticker": "VKA", "company": "Viking Mines", "commodity": "tungsten",
        "asof": "Prices: 12 Nov 2026", "cover": ["Can a *1950s* tungsten", "mine come back?"]}
SCENES = [ {...}, ... ]   # "hook" first, 6 to 8 scenes, no "outro" (the disclaimer end card is automatic)
CAPTION = """..."""
SOURCES = ["https://...", ...]
```

**Prices.** The sandbox can't reach quote sites, so `quote.yml` (GitHub Actions) fetches them: `gh workflow run quote.yml -f tickers=LPM`, then `git pull` and `python3 publish/quotes.py --show LPM` prints the last ASX close with its date, shares on issue, market cap (shares x that close, not the ASX header's figure, which uses the previous close) and the 52-week range, from `data/quotes/LPM.json`. Use that close in `META["asof"]` ("Price: close 2 Dec 2026") and cite the run in `SOURCES`. A weekday daily run keeps recently featured tickers current and grows each file's `history` of daily closes for later follow-ups and price charts.

Optional `META["music"]`: every video gets a generated backing track ducked under the voice. Leave it out (or `True`) and the engine picks a style, key and chord loop from the slug, so videos vary but a rebuild sounds the same. Set `"lofi"` (laid-back beat, electric piano), `"pulse"` (steady four-on-the-floor, arpeggio) or `"ambient"` (pad, plucks, slow heartbeat kick) to choose one, or `False` for voice only.

Optional `META["cover_stat"]`: the cover shows the hook's `stat` (the headline number, in red serif with its caption) under the cover lines, so the cover reads at grid size. Nothing to add when the hook has a `stat`; set a stat dict (`{value, prefix, suffix, dp, caption}` or `{text, caption}`) to show a different number, or `False` for none. Sunday briefs can use it too. If a 3-line cover leaves no room, the number is left off automatically. Keep `META["asof"]` short (about 24 characters, e.g. "Price: close 25 Nov 2026"): a longer one shrinks to clear the disclaimer strap and the layout check flags it if it still can't fit.

Optional `META["series_no"]` / `META["series"]`: every Sunday brief (`kind: "macro"`) is numbered automatically as an issue of the series (the header chip reads "SUNDAY BRIEF  NO. 04" on every scene, and the cover shows a big serif "Nº 04" top right). The number is the video's place among all macro specs in `videos/` up to its own date, so older videos keep their number on a rebuild. Nothing to add to the spec; set `series_no` (int) to force a number or `series: False` to leave it off. `tools/test_series.py` tests it.

Optional `META["sfx"]`: sound design on the reveals is automatic (a soft tick as each card, bar, list item or catalyst appears, a hit as the hook `stat` or a `big` number lands, as the highlighted bar finishes growing and as a `stack` margin appears, a soft drop as the project pin lands on a map, and a riser into the `catalysts` scene). Nothing to add to the spec; set `False` to turn the cue sounds off (whooshes stay unless `music` is `False`).

**Price check.** For stock videos, `tools/check.py` warns (never fails) when `META["asof"]` has no date, is more than 4 days before the video, or has no close in `data/quotes/<TICKER>.json`, and when a share price or market value on screen (stats cards, `big` parts, hook chips, A$ figures labelled "share price"/"price"/"close" or "market value"/"market cap") doesn't match that day's close or shares x close (1% / 3% tolerance for rounding). Fix the spec or rerun `quote.yml`. `tools/test_price_guard.py` tests it.

**Layout check.** `--sheet` builds end with `layout: clean` or LAYOUT lines, and `tools/check.py --layout` fails on the same problems: cards or labels overlapping (e.g. two drill-hole callouts at similar depths, a map label on the locator inset), text off screen, content in the subtitle zone, or the last scene running under the disclaimer card. It also checks the header (the date line against the disclaimer strap) and the cover (nothing outside the profile grid's 3:4 crop, nothing overlapping). Fix them in the spec (fewer holes or items, a tighter map region, `side`/`dy` on pins, shorter text). The `versus` scene tightens its own spacing to clear the disclaimer card.

`*word*` in any title turns that word into red italic. Every scene has `say` (narration); most have `label` (small section label) and `title`.

| type | data | use it for |
|---|---|---|
| `hook` | `kicker`, `title`, `chips: [{label, text} or {label, value, prefix, suffix, dp}]` (max 3), optional `stat: {value, prefix, suffix, dp, caption}` (or `{text, caption}`) | opener with the element tile. `stat` is the hook's headline number: big red serif under the title, counting up and landing by ~1.4s with an underline sweep, caption in small caps under it. Use it on every stock video (the most striking sourced figure, e.g. the best grade or the resource). The hook cuts to scene 2 about 0.35s after its line ends |
| `map` | `region` (AU, WA, WA_SOUTH, GOLDFIELDS, PILBARA, QLD, NSW_VIC, SA_NT, USA, USA_WEST, NEVADA, CANADA, AFRICA, WEST_AFRICA, SOUTH_AMERICA, EUROPE, WORLD or `[lon0, lat0, lon1, lat1]`), `pins: [{name, sub, lat, lon, kind: project/mine/town, side, dy}]`, `links: [{from, to, label}]`, `areas: ["Nevada"]`, `highlight: [country]`, `inset: true` (a locator: Australia, or the continent for overseas projects), `zoom: false` (skip the opening zoom), `zoom_from` (region name or bbox to start the zoom from; default Australia, or the continent for overseas regions), `lakes: false` (hide lakes), `scale: false` (hide the scale bar) | where the project is, neighbours, distances. Opens zoomed out on Australia and eases into the region automatically. Salt and fresh lakes are drawn for context and the biggest named ones labelled (e.g. Lake Lefroy beside Kambalda), clear of pins and cards. Close-ups (regions up to 12° tall) get a scale bar (a round distance such as "25 KM") in the first clear corner once the zoom lands |
| `stats` | `items: [{label, value, prefix, suffix, dp, note, highlight} or {label, text, count, ...}]` (2 to 6) | price, market cap, cash, EV, resource. Every card's figure counts up as it ticks in, including `text` figures with a leading number ("US$190m", "1.85bn"); words, dates, years and ranges stay static, and `count: false` keeps one static |
| `bars` | `bars: [{label, value, highlight}]`, `fmt`, `callout: {text, caption}`, `note` | peer comparisons, EV per ounce, price gaps |
| `line` | `series: [[label, value], ...]`, `fmt`, `annotations: [{at, text, above}]`, `color: "commodity"`, `note` | price history, commodity trends (only real data points) |
| `intercept` | `holes: [{id, from, width, depth, headline, sub}]` (max 2), `dip`, `note` | drill results |
| `stack` | `items: [{label, value}]`, `price: {label, value}`, `fmt`, `total_label`, `margin_label` | cost stacks vs price (great for Sundays) |
| `catalysts` | `items: [{when, title, why, status}]` (3 to 4) | what's coming and why each matters (required for stock videos) |
| `timeline` | `events: [{when, text, done}]` (max 5) | history or a longer calendar |
| `versus` | `for: {title, points}`, `against: {title, points}` | both sides (always include) |
| `list` | `items: [str]` (max 5) | risks, steps, explainers |
| `big` | `value`+`prefix`/`suffix` or `text`, `caption`, optional `parts: [{label, value, prefix, suffix, dp, note, highlight} or {label, text}]` (2 to 3), `sub` (wraps to two lines), `count: false` | one number that matters. A `text` figure with a leading number ("16x", "89%", "~A$23m") counts up like a `value` (`count: false` keeps it static; ranges and dates never count). `parts` adds a row of breakdown cards under the caption that tick in and count up (e.g. the contained tin, tungsten and silver behind a resource): use it instead of cramming figures into `sub`, which is small print. Optional `split: [{label, value}]` (2 to 3, most confident first, e.g. `[{"label": "Indicated", "value": 38.8}, {"label": "Inferred", "value": 23.7}]`; figures use the scene's `suffix`/`dp` unless an item sets its own) draws a confidence bar under the caption, split in proportion, with each category's tonnes and share: use it on every resource `big` that reports categories, so a mostly-Inferred resource is visible at a glance (`split_label` changes the "BY JORC CATEGORY" label) |
| `outro` | optional `cta`, `disclaimer` | not used any more (kept for old videos) |
