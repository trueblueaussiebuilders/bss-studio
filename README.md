# Black Swan Stocks studio

Automated motion-graphics Reels for [@blackswanstocks](https://instagram.com/blackswanstocks): one speculative ASX miner every Monday, Wednesday and Friday, and one big-picture topic (commodities, costs, policy) every Sunday. Roughly 55 seconds each.

## How it runs

| Who | When | What |
|---|---|---|
| Claude (scheduled task) | Mon, Wed, Fri, Sun ~4:45pm Melbourne | Researches the day's topic, writes `videos/<date>-<slug>/spec.py`, runs `tools/check.py`, renders test stills, adds the slug to `queue.txt` and `featured.txt`, pushes to `main` |
| GitHub (preview.yml) | On every push that changes `videos/` | Renders the new video and attaches it to the run (Actions → Render preview → previews.zip) |
| GitHub (post.yml) | Mon, Wed, Fri, Sun 7:30pm Melbourne | Posts **today's** video only (stale videos never post), after the compliance check passes |
| GitHub (post-on-time.yml) | Armed by the push that adds the day's video to `queue.txt` | Waits until post.yml's own cron time (08:30 UTC, read from post.yml) and dispatches post.yml for today, because GitHub has been starting the scheduled run 5 to 21 hours late. Same days and time as the cron; does nothing on other days, with nothing queued, once posted or more than 20 minutes past the cron time. post.yml's concurrency group and `posted.txt` stop a double post if the cron also runs. `tools/ontime.py`, tested by `tools/test_ontime.py`. Turn off: Actions → Post on time → Disable workflow |
| GitHub (quote.yml) | Weekdays ~6:41pm Melbourne, and on demand | `publish/quotes.py`: last ASX close (dated), shares on issue, market cap and 52-week range for recently featured tickers (or `-f tickers=LPM`) into `data/quotes/<TICKER>.json`, growing a daily `history`. Dated with the ASX trading calendar (holidays, early closes; `tools/test_asx_calendar.py`). The research run triggers it for the day's ticker because the sandbox can't reach quote sites. `tools/test_quotes.py` tests it offline |
| GitHub (maintenance.yml) | Weekly | Checks the Instagram connection and refreshes the 60-day token |
| GitHub (insights.yml, quote.yml) | With their runs | `tools/missed.py --issue` opens a GitHub issue (label `missed-post`, GitHub emails the owner) for any `queue.txt` video from the last 7 days that never reached `posted.txt`, one issue per video. Never posts, never fails the run. `tools/test_missed.py` tests it offline |
| GitHub (insights.yml) | Daily ~7:17am Melbourne | Pulls each post's metrics (views, reach, likes, comments, shares, saves, follows, watch time) for every media ID in `posted.txt` into `insights.csv`. Needs the insights permission on the token (see below) |

To stop a post: delete its line from `queue.txt` before 7:30pm. To pull one that's up: Actions → Delete Instagram posts → paste the media ID from `posted.txt`.

## One-time setup

1. **Repo settings → Pages → Source: GitHub Actions.**
2. **Repo settings → Secrets and variables → Actions:**

   | Secret | Where it comes from |
   |---|---|
   | `IG_ACCESS_TOKEN` | Meta developer app → Instagram → API setup with Instagram login → add the blackswanstocks account → Generate token |
   | `IG_USER_ID` | Same screen, shown next to the account |
   | `GH_PAT` (optional) | Fine-grained token, this repo only, *Secrets: read and write*. Lets the weekly job refresh the Instagram token |
   | `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` (optional) | Only if you switch `voice.json` to `elevenlabs` |

3. **Test:** Actions → *Token refresh + connection check* → Run. It should print `connected: blackswanstocks`.
4. **Insights permission:** the token must include `instagram_manage_insights` (Facebook Login tokens, starting `EA`) or `instagram_business_manage_insights` (Instagram Login tokens, starting `IG`). Without it, Actions → *Pull Instagram insights* saves likes and comments only and fails with the exact permission to add. Test with Actions → *Pull Instagram insights* → Run.
5. **Dry run:** Actions → *Post today's video* → Run with dry run ticked and a date that has a video (e.g. `2026-11-16`).

## Local build

```
bash tools/install.sh                      # or: apt ffmpeg libcairo2-dev, pip install -r requirements.txt kokoro-onnx, copy assets/fonts to ~/.fonts
python3 tools/check.py videos/2026-11-16-vka
python3 -m engine.build videos/2026-11-16-vka --out out --sheet      # contact sheet of every scene + layout check, no voice needed
python3 tools/check.py --layout videos/2026-11-16-vka                # also fails on layout problems (overlaps, off screen, subtitle zone)
python3 -m engine.build videos/2026-11-16-vka --out out              # full mp4 + caption + cover
python3 -m brand.make --out brand/out                                # profile pics, highlight covers, pinned carousel
```

See `CONTENT.md` for the spec format and editorial rules, and `BRAND.md` for the account setup.

## Files

- `engine/` renderer: `scenes.py` (all scene types), `render.py` (header, subtitles, cover), `voice.py` (Kokoro/ElevenLabs), `audio.py` (generated backing track: lofi, pulse or ambient, picked per video and ducked under the voice; `tools/test_audio.py` tests it; plus cue sounds on the reveals, timed from `scenes.cues`, tested by `tools/test_sfx.py`), `geo.py` (maps; every map scene opens zoomed out on Australia or the continent and eases into the region, `tools/test_map_zoom.py` tests it; salt and fresh lakes from `assets/geo/lakes.json`, rebuilt by `tools/build_lakes.py`, tested by `tools/test_lakes.py`; close-ups get a scale bar, `scenes.scale_km`/`scale_spot`, tested by `tools/test_scale.py`; close-ups also draw the main highways from `assets/geo/roads.json`, rebuilt by `tools/build_roads.py`, tested by `tools/test_roads.py`; pin cards declutter themselves, `scenes.place_pins`, tested by `tools/test_declutter.py`)
- `engine/series.py` Sunday brief issue number (header chip and cover; `tools/test_series.py` tests it)
- `engine/render.py` header, subtitles and the cover (the hook `stat` appears on the cover; `tools/test_cover.py` tests it and the header/cover checks)
- `engine/layout.py` layout guard (also checks the header and the cover's grid crop): renders each scene's rest frame with a recorder on and flags overlapping cards or labels, text crossing a card edge or other text, anything off screen, in the subtitle zone or under the closing disclaimer card (`tools/test_layout.py` tests it). It also flags characters the font can't draw (empty boxes, e.g. `±` in the serif) and records the catalyst cards, which tighten to clear the subtitles (`tools/test_catalysts_fit.py` tests both)
- `engine/scenes.py` hook: optional `stat` count-up and the quicker first cut (`voice.HOOK_GAP`); `tools/test_hook.py` tests it, plus the overseas locator inset (`geo.inset_region`)
- `engine/scenes.py` intercept: depth ruler, moving bit and the metres count-up (`drill_times`, `depth_step`), headline cards that clear the surface line and each other (`card_ys`); `tools/test_intercept.py` tests it
- `engine/scenes.py` big: text figures count up (`count_text`) and optional `parts` breakdown cards; `tools/test_big.py` tests both
- `tools/check.py` price guard: warns when a stock video's price, market value or `asof` date doesn't match `data/quotes/<TICKER>.json`; stats cards count up text figures too. `tools/test_price_guard.py` tests both
- `assets/fonts` Inter Tight, Instrument Serif, JetBrains Mono (all SIL OFL). `assets/geo` Natural Earth outlines via world-atlas
- `publish/insights.py` writes `insights.csv` (one row per post, latest numbers; `tools/test_insights.py` tests it offline)
- `data/quotes/` dated ASX closes, market cap, shares and daily close history per ticker (written by quote.yml)
- `exclusions.txt` tickers never to feature (holdings and conflicts). `featured.txt` everything already featured (no repeats within 180 days)
