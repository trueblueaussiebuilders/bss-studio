"""Great Boulder Resources (ASX:GBR): the Peak Hill gold project north of Meekatharra (bought from Westgold in 2026, with an ore purchase agreement) and the Side Well gold project, Murchison, WA."""

META = {
    "kind": "stock",
    "date": "2026-12-16",
    "ticker": "GBR",
    "company": "Great Boulder Resources",
    "commodity": "gold",
    "asof": "Price: close 16 Dec 2026",
    "cover": ["900,000 ounces mined.", "*Nothing* since 1997."],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:GBR  ·  Gold  ·  Murchison, WA",
     "title": "900,000 ounces mined. *Nothing* since 1997.",
     "stat": {"value": 900, "suffix": "koz+", "dp": 0, "caption": "historic gold output at Peak Hill"},
     "chips": [{"label": "Gold resource", "text": "~1.5Moz"},
               {"label": "Market value", "value": 116.4, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Next", "text": "Resource, Jan"}],
     "say": "This goldfield produced over nine hundred thousand ounces. Nobody has mined it since 1997."},

    {"type": "map", "label": "The projects", "title": "Two hubs in the *Murchison*",
     "region": [117.75, -26.95, 119.55, -24.95], "inset": True,
     "pins": [{"name": "Peak Hill", "sub": "Bought from Westgold, 2026", "lat": -25.64, "lon": 118.72,
               "kind": "project", "side": "right"},
              {"name": "Fortnum mill", "sub": "Westgold", "lat": -25.33, "lon": 118.37,
               "kind": "mine", "side": "left"},
              {"name": "Side Well", "sub": "Near Meekatharra", "lat": -26.56, "lon": 118.62,
               "kind": "project", "side": "left"}],
     "links": [{"from": "Peak Hill", "to": "Fortnum mill", "label": "~50 km"}],
     "say": "Great Boulder bought Peak Hill from Westgold this year. Westgold's Fortnum mill is about fifty kilometres away."},

    {"type": "big", "label": "The resource", "title": "Two projects, *one story*",
     "text": "1.5Moz", "caption": "gold in resource across both projects",
     "parts": [{"label": "Side Well", "text": "1.02Moz", "note": "@ 2.0 g/t, Dec 2025"},
               {"label": "Peak Hill", "value": 481, "suffix": "koz", "dp": 0, "note": "@ 1.6 g/t, May 2026", "highlight": True}],
     "say": "With Side Well, it holds about one and a half million ounces of gold in resource."},

    {"type": "intercept", "label": "The drilling", "title": "Shallow, *high-grade* hits",
     "holes": [{"id": "GEDD003", "from": 78.7, "width": 3.3, "depth": 130,
                "headline": "3.3m @ 40.6 g/t", "sub": "Au from 78.7m, Enigma"},
               {"id": "GJRC135", "from": 19, "width": 2, "depth": 130,
                "headline": "2m @ 35.8 g/t", "sub": "Au from 19m, Golden Treasure"}],
     "note": "Downhole widths as reported; hole lengths illustrative. ASX, Dec 2026.",
     "say": "Recent drilling hit three point three metres at forty point six grams per tonne."},

    {"type": "stats", "label": "The money", "title": "A miner *without a mill*",
     "items": [{"label": "Market value", "value": 116.4, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 16 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.059, "prefix": "A$", "dp": 3, "note": "52 wks: A$0.047 to A$0.155"},
               {"label": "Westgold stake", "value": 19.9, "suffix": "%", "dp": 1, "note": "largest holder"},
               {"label": "Raised for Peak Hill", "text": "A$40m", "note": "placement, mid-2026"}],
     "say": "It's valued near a hundred and sixteen million dollars, and plans to truck ore to Westgold's mill instead of building one."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Jan 2027", "status": "Next up", "title": "Peak Hill resource update",
                "why": "First estimate after 40,000m of drilling"},
               {"when": "By 31 Jan 2027", "title": "December quarter report",
                "why": "Cash left after a heavy drilling half"},
               {"when": "Early 2027", "title": "Studies and approvals begin",
                "why": "The first steps from explorer to miner"},
               {"when": "End of 2027", "title": "Company's mining target",
                "why": "Peak Hill ore trucked to a Westgold mill"}],
     "say": "What could move it? A Peak Hill resource update is due in January, then the December quarterly. Studies and approvals start early next year, aiming to mine by late 2027."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["~1.5Moz across two WA projects",
                                                 "Ore deal with Westgold, a mill ~50 km away",
                                                 "3.3m @ 40.6 g/t at Enigma"]},
     "against": {"title": "Working against it", "points": ["No feasibility study or mine approval yet",
                                                          "Peak Hill grade ~1.6 g/t",
                                                          "Nearly 2 billion shares on issue"]},
     "say": "The catch: no feasibility study or mining approval yet, a modest grade at Peak Hill, and nearly two billion shares on issue."},
]

CAPTION = """Great Boulder Resources (ASX:GBR) is a WA gold explorer with two projects in the Murchison: Side Well, just east of Meekatharra, and Peak Hill, about 100 km north of Meekatharra, which it bought from Westgold Resources in 2026.

What's interesting
• Peak Hill produced more than 900,000 oz of gold historically; open-pit mining ran from 1988 to 1997 and nothing has been mined since
• Resources: Side Well 16Mt at 2.0 g/t for 1.02Moz (December 2025, 61% Indicated); Peak Hill 9.4Mt at 1.6 g/t for 481koz (May 2026)
• A binding ore purchase agreement with Westgold provides a route to its Murchison mills (Fortnum is about 50 km from Peak Hill), so no company-built mill is planned. Westgold holds 19.9% of Great Boulder
• Recent Peak Hill drilling: 3.3m at 40.6 g/t gold from 78.7m (GEDD003, Enigma) and 2m at 35.8 g/t from 19m (GJRC135, Golden Treasure)

What's coming
• January 2027: Peak Hill resource update, after at least 40,000m of drilling
• By 31 January 2027: December quarter report
• Early 2027: feasibility studies and approvals
• End of 2027: the company's target to return Peak Hill to production

What could go wrong
• No feasibility study or mining approval yet, and an earlier Side Well scoping study (2025) predates the current resource
• Peak Hill's resource grade is about 1.6 g/t, and the ore sale depends on delivery and commercial terms with Westgold
• About 1.97 billion shares on issue; more capital may be needed to get to production
• Gold price

Figures from ASX announcements to 14 Dec 2026. Price: ASX close, 16 Dec 2026. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in GBR. Do your own research.

#ASX #ASXstocks #gold #goldstocks #WesternAustralia #miningstocks #blackswanstocks"""

SOURCES = [
    "https://www.greatboulder.com.au/our-projects/peak-hill-project/",  # ~100 km N of Meekatharra; historic production >900,000 oz; open-pit mining 1988 (Mt Pleasant) to 1997 (Harmony), none since; 481 koz @ 1.6 g/t (9.4Mt, 4 May 2026); OPA with Westgold, Fortnum (~50 km), Bluebird or Tuckabianna mills; target return to production by end 2027; >=40,000m drilling H2 2026
    "https://mining.com.au/great-boulder-completes-peak-hill-acquisition-with-drilling-shortly/",  # 1 Jul 2026: acquisition complete; A$40m raise; feasibility studies and approvals early 2027, miner by year's end
    "https://preciousmetalsminergazette.substack.com/p/great-boulder-resources-free-edition",  # 12 Oct 2026: consideration A$25m cash + shares (Westgold 19.9%) + 1% NSR; A$40m gross placement; OPA subject to delivery and commercial terms; Ironbark scoping study July 2025
    "https://kalkinemedia.com/au/news/announcements/great-boulder-resources-highlights-1moz-side-well-resource-and-peak-hill-acquisition-at-2026-agm",  # AGM 17 Nov 2026: Westgold 19.9%; Peak Hill 481koz; 40,000m RC/DD
    "https://mining.com.au/great-boulder-increases-side-wells-resources/",  # 18-19 Dec 2025: Side Well 16Mt @ 2 g/t for 1.02Moz, 61% Indicated
    "https://discoveryalert.com/asx-stock-news/mining/gbr-great-boulder-resources-peak-hill-drilling-results-december-2026/",  # ASX ~14 Dec 2026: GEDD003 3.3m @ 40.6 g/t from 78.7m (Enigma); GJRC135 2m @ 35.8 g/t from 19m (Jubilee/Golden Treasure); Peak Hill MRE update January 2027
    "https://6ix.com/news/quarterly-activitiesappendix-5b-cash-flow-report-930",  # Sep qtr 2026 report (28-29 Oct 2026): 1,973m shares on issue (cash figure not retrievable, so left off)
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/gbr/header",  # via quote.yml run 49729292364 -> data/quotes/GBR.json: close A$0.059 on 16 Dec 2026, 1,973.0m shares, mkt cap A$116.4m, 52 wks A$0.047 to A$0.155
]
