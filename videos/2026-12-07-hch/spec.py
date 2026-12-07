"""Hot Chili (ASX:HCH): Costa Fuego copper-gold project and the La Verde discovery, Atacama region, Chile."""

META = {
    "kind": "stock",
    "date": "2026-12-07",
    "ticker": "HCH",
    "company": "Hot Chili",
    "commodity": "copper",
    "asof": "Price: close 7 Dec 2026",
    "cover": ["One hole, copper", "*all the way down*"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:HCH  ·  Copper, gold  ·  Chile",
     "title": "One hole, copper *all the way down*",
     "stat": {"value": 638, "suffix": "m", "dp": 0, "caption": "@ 0.41% CuEq from surface, DKD086, Nov 2026"},
     "chips": [{"label": "Ore reserve", "text": "502Mt (Probable)"},
               {"label": "Study capex", "text": "US$1.27bn"},
               {"label": "Next", "text": "Assays, late Dec"}],
     "say": "This copper hole stayed mineralised for six hundred and thirty-eight metres."},

    {"type": "map", "label": "The project", "title": "A new find *beside* the plan",
     "region": [-72.4, -30.3, -69.4, -26.9], "zoom_from": "SOUTH_AMERICA", "highlight": ["Chile"], "inset": True,
     "pins": [{"name": "Costa Fuego hub", "sub": "Planned processing plant", "lat": -28.70, "lon": -70.85,
               "kind": "mine", "side": "right", "dy": -20},
              {"name": "La Verde", "sub": "New discovery, ~30 km south", "lat": -28.97, "lon": -70.87,
               "kind": "project", "side": "right", "dy": 30},
              {"name": "Copiapó", "lat": -27.37, "lon": -70.33, "kind": "town", "side": "right"},
              {"name": "La Serena", "lat": -29.90, "lon": -71.25, "kind": "town", "side": "right"}],
     "say": "Hot Chili's Costa Fuego copper project is in Chile's Atacama. La Verde, its new find, sits thirty kilometres south."},

    {"type": "intercept", "label": "The drilling", "title": "Wide copper, *from surface*",
     "holes": [{"id": "DKD086", "from": 0, "width": 638, "depth": 660,
                "headline": "638m @ 0.41%", "sub": "CuEq from surface"},
               {"id": "DKP073", "from": 82, "width": 70, "depth": 200,
                "headline": "70m @ 0.65%", "sub": "CuEq from 82m, La Verde South"}],
     "note": "Downhole widths as reported; hole lengths illustrative. ASX, 17 Nov 2026.",
     "say": "In November, one hole ran six hundred and thirty-eight metres from surface, at zero point four one percent copper equivalent."},

    {"type": "big", "label": "The plan", "title": "A *billion-dollar* build",
     "value": 1.27, "prefix": "US$", "suffix": "bn", "dp": 2, "caption": "start-up capex, Costa Fuego PFS, Mar 2025",
     "parts": [{"label": "Post-tax NPV (8%)", "value": 1.2, "prefix": "US$", "suffix": "bn", "dp": 1},
               {"label": "Mine life", "value": 20, "suffix": " years", "dp": 0},
               {"label": "Copper, first 14 yrs", "value": 95, "suffix": " kt/yr", "dp": 0}],
     "sub": "Study predates La Verde. A revised PFS follows its first resource.",
     "say": "A 2025 study put the upfront cost at one point two seven billion US dollars."},

    {"type": "stats", "label": "The money", "title": "A small company, *a big plan*",
     "items": [{"label": "Market value", "value": 236, "prefix": "A$", "suffix": "m", "dp": 0,
                "note": "close 7 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 1.165, "prefix": "A$", "dp": 3, "note": "52 wks: A$1.065 to A$2.19"},
               {"label": "Cash", "value": 29.3, "prefix": "A$", "suffix": "m", "dp": 1, "note": "30 Sep 2026, no debt"},
               {"label": "Royalty funding", "text": "US$30m", "note": "OR Royalties, total to date"}],
     "say": "The company is valued near two hundred and thirty-six million, with twenty-nine million in cash."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Late Dec 2026", "status": "Next up", "title": "Assays from the last 21 holes",
                "why": "The final data before a first resource"},
               {"when": "After assays", "title": "Maiden La Verde resource",
                "why": "First official tonnes and grade for the find"},
               {"when": "Ongoing", "title": "Partner talks (non-binding proposals)",
                "why": "A partner could help fund the build"},
               {"when": "Q2 2027", "title": "Environmental filings: mine and seawater",
                "why": "Starts the formal approval process"}],
     "say": "What could move it? Assays from twenty-one holes are due late December. Then La Verde's first resource. Partner talks continue. And environmental filings are due by mid-2027."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["638m from surface at La Verde",
                                                 "Probable ore reserve: 502Mt",
                                                 "Royalty deal added US$15m in 2026"]},
     "against": {"title": "Working against it", "points": ["US$1.27bn capex vs A$29.3m cash",
                                                          "No partner or financing agreed",
                                                          "Environmental filings not yet lodged"]},
     "say": "The catch: a billion-dollar build for a small company, no partner locked in, and permits still ahead."},
]

CAPTION = """Hot Chili (ASX:HCH) is developing Costa Fuego, a copper-gold project in the coastal range of Chile's Atacama region. In 2025 it found La Verde, about 30 km south of the planned processing hub.

What's interesting
• La Verde drilling (17 Nov 2026): DKD086 638m at 0.41% CuEq from surface; DKP073 70m at 0.65% CuEq from 82m at La Verde South, a second porphyry centre
• Costa Fuego PFS (27 Mar 2025): US$1.27bn start-up capex, post-tax NPV8 ~US$1.2bn, IRR 19%, 20-year life, ~95kt copper a year for the first 14 years. Probable reserve 502Mt at 0.37% Cu. Predates La Verde
• OR Royalties has invested US$30m in total; an extra US$15m in 2026 added La Verde to its royalty

What's coming
• Assays from the final 21 holes, expected late Dec 2026
• Maiden La Verde mineral resource once final assays are in, then a revised PFS (no dates given)
• Partnering process: talks on non-binding, conditional proposals; no certainty of a deal
• Environmental impact assessments for Costa Fuego and the Huasco Water seawater project, targeted for lodgement in Q2 2027

What could go wrong
• Funding: US$1.27bn start-up capex against A$29.3m cash at 30 Sep 2026 and a market value of about A$236m (202.9m shares at the A$1.165 close on 7 Dec 2026)
• No partner, project finance or offtake agreed
• Permits: environmental applications not yet lodged; FID targeted for 2029
• Depends on copper and gold prices

Figures from ASX and TSXV announcements to 17 Nov 2026. Price: ASX close, 7 Dec 2026. CuEq includes gold, as reported. Drill widths are downhole. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in HCH. Do your own research.

#ASX #ASXstocks #copper #Chile #miningstocks #juniorminers #smallcaps #blackswanstocks"""

SOURCES = [
    "https://www.reporteminero.cl/noticia/exploraciones/2026/11/hot-chili-la-verde-amplia-cobre-oro-atacama-chile",  # 17 Nov 2026: DKD086 638m @ 0.41% CuEq from surface (0.32% Cu, 0.10 g/t Au); DKP073 70m @ 0.65% CuEq from 82m; assays from 21 holes due late Dec 2026; La Verde South 250m south; Phase 3 from new year; ~45,000m drilled; 30 km south of Costa Fuego
    "https://www.placera.se/pressmeddelanden/hot-chili-hot-chili-limited-quarterly-report-period-ending-30-september-2026-20261030",  # Sep qtr 2026 report (30 Oct 2026): cash A$29.3m, no debt; A$20.4m net OR royalty proceeds; extra US$15m, total US$30m, La Verde added; partnering process with BMO, non-binding proposals, no certainty; EIA 1A/1B Q2 2027; 2.29 quarters funding; maiden MRE and PFS2 pending
    "https://www.stocktitan.net/news/HHLKF/hot-chili-announces-pfs-maiden-1-mineral-reserve-2-for-the-costa-9w724q4z9msk.html",  # 27 Mar 2025 PFS: capex US$1.27bn, post-tax NPV8 ~US$1.2bn, IRR 19%, 20 years, 95kt Cu + 48koz Au/yr first 14 yrs; Probable reserve 502Mt @ 0.37% Cu, 0.10 g/t Au; 740m elevation; port ~60 km
    "https://www.stocktitan.net/news/HHLKF/thick-high-grade-surface-enrichment-zone-extends-at-la-gmls2r9jdtor.html",  # 8 Sep 2026: DKD060 472m @ 0.41% CuEq from 49m; La Verde 30 km south of planned processing hub; EIA Q2 2027
    "https://www.hotchili.net.au/investors/media-centre/news/la-verde-is-heating-up-as-a-cornerstone-asset-for-hot-chili",  # Jul 2026: La Verde ~30 km south of the hub, coastal Atacama
    "https://www.fool.com.au/2026/08/04/hot-chili-costa-fuego-pfs-and-2026-outlook/",  # FID targeted 2029, first production 2031, environmental permitting 2027
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/hch/header",  # via quote.yml run 47758788065 -> data/quotes/HCH.json: close A$1.165 on 7 Dec 2026, 202.9m shares, mkt cap A$236.4m, 52 wks A$1.065 to A$2.19
]
