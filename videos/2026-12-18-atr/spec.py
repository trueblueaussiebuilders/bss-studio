"""Astron Limited (ASX:ATR): the Donald rare earth and mineral sands project (MIN5532, Phase 1), Wimmera, Victoria, in a joint venture with Energy Fuels Inc."""

META = {
    "kind": "stock",
    "date": "2026-12-18",
    "ticker": "ATR",
    "company": "Astron",
    "commodity": "rare earths",
    "asof": "Price: close 18 Dec 2026",
    "cover": ["Under Victorian *farmland*:", "rare earths for Utah"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:ATR  ·  Rare earths  ·  Victoria",
     "title": "Under Victorian *farmland*: rare earths for Utah",
     "stat": {"text": "~9,000t", "caption": "rare earth concentrate a year, planned"},
     "chips": [{"label": "Market value", "value": 215.0, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Phase 1 build", "text": "A$450m"},
               {"label": "Next", "text": "FID, Q4 2026"}],
     "say": "Under Victorian farmland are rare earths bound for an American mill. Astron's Donald project plans nine thousand tonnes of rare earth concentrate a year."},

    {"type": "map", "label": "The project", "title": "Victoria's *Wimmera*",
     "region": [141.4, -38.3, 145.9, -35.4],
     "pins": [{"name": "Donald project", "sub": "MIN5532, Phase 1", "lat": -36.40, "lon": 142.78,
               "kind": "project", "side": "right"},
              {"name": "Horsham", "lat": -36.71, "lon": 142.20, "kind": "town", "side": "left"},
              {"name": "Melbourne", "lat": -37.81, "lon": 144.96, "kind": "town", "side": "left"}],
     "links": [{"from": "Donald project", "to": "Melbourne", "label": "~300 km by road"}],
     "say": "It's three hundred kilometres north-west of Melbourne, with its major approvals in hand."},

    {"type": "stats", "label": "What it makes", "title": "One mine, *two* products",
     "items": [{"label": "Heavy mineral conc.", "text": "225,000t", "note": "zircon and titanium, a year"},
               {"label": "Rare earth conc.", "text": "~9,000t", "note": "a year, to Energy Fuels, Utah", "highlight": True},
               {"label": "Mine life", "value": 40, "suffix": " yrs", "dp": 0, "note": "Phase 1, planned"}],
     "say": "The sands also hold zircon and titanium. Partner Energy Fuels will refine the rare earths in Utah."},

    {"type": "big", "label": "The resource", "title": "A big, *well-drilled* deposit",
     "value": 530, "suffix": "Mt", "dp": 0, "caption": "resource at 4.0% heavy minerals, MIN5532",
     "split": [{"label": "Measured", "value": 400}, {"label": "Indicated", "value": 110},
               {"label": "Inferred", "value": 20}],
     "parts": [{"label": "Ore reserve", "text": "293Mt", "note": "@ 4.5% heavy minerals"},
               {"label": "Ore processed", "text": "7.5Mt", "note": "a year, Phase 1"}],
     "say": "The resource is five hundred and thirty million tonnes, mostly Measured."},

    {"type": "stats", "label": "The money", "title": "Small company, *big build*",
     "items": [{"label": "Market value", "value": 215.0, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 18 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.50, "prefix": "A$", "dp": 2, "note": "52 wks: A$0.38 to A$0.86"},
               {"label": "Phase 1 capex", "text": "A$450m", "note": "incl. A$39m contingency"},
               {"label": "Cash", "text": "A$13.8m", "note": "group, 30 Sep 2026"},
               {"label": "Energy Fuels paid in", "text": "A$97.2m", "note": "of A$183m to earn 49%"}],
     "say": "Astron is valued near two hundred and fifteen million dollars. Phase one costs about four hundred and fifty million."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Q4 2026", "status": "Next up", "title": "Phase 1 investment decision",
                "why": "Needs final debt papers and JV sign-off"},
               {"when": "10 Jan 2027", "title": "China's export pause ends",
                "why": "Sets the tone for non-China supply"},
               {"when": "By 31 Jan 2027", "title": "December quarter report",
                "why": "Cash, financing and Energy Fuels' spend"},
               {"when": "2028", "title": "First production planned",
                "why": "When concentrate sales would begin"}],
     "say": "What could move it? An investment decision is targeted this quarter. China's export pause ends on January the tenth. Then the December quarterly, and first production in twenty twenty-eight."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Major Phase 1 approvals in hand",
                                                 "A$180m of debt conditionally approved",
                                                 "Energy Fuels funding A$183m of equity"]},
     "against": {"title": "Working against it", "points": ["No final investment decision yet",
                                                          "A$13.8m cash at 30 Sep",
                                                          "Rare earth prices hinge on China"]},
     "say": "The catch: the debt isn't final, Astron held under fourteen million in cash, and prices hinge on China."},
]

CAPTION = """Astron Limited (ASX:ATR) is developing the Donald rare earth and mineral sands project, about 300 km north-west of Melbourne in Victoria's Wimmera, with US-listed Energy Fuels, which earns 49% by funding the first A$183m of equity (Astron keeps 51% and manages it).

What's interesting
• Phase 1 (MIN5532) plans about 9,000 t a year of rare earth concentrate, to be bought by Energy Fuels for its White Mesa Mill in Utah, and about 225,000 t a year of heavy mineral concentrate (zircon and titanium minerals), over a planned life of about 40 years
• MIN5532 resource: 530Mt at 4.0% heavy minerals (400Mt Measured, 110Mt Indicated, 20Mt Inferred); ore reserve 293Mt at 4.5% (31 Dec 2025)
• Phase 1 has its major approvals, including permission (Aug 2026) to export the rare earth concentrate to Utah
• Export Finance Australia and the National Reconstruction Fund Corporation have conditionally approved up to A$180m of a proposed A$200m senior debt facility

What's coming
• Q4 2026: targeted Phase 1 final investment decision, subject to JV approval and financing
• 10 Jan 2027: China's pause on its wider rare earth export controls ends
• By 31 Jan 2027: December quarter report
• 2028: first production planned

What could go wrong
• The investment decision and debt aren't final: documents, due diligence, the commercial lenders' share and approvals are outstanding
• Phase 1 capex is about A$450m against a company with A$13.8m of group cash at 30 September 2026, so it relies on Energy Fuels' equity and the debt
• Rare earth, zircon and titanium prices, and rare earth policy driven by China
• Construction, ramp-up and cost risk

Figures from ASX announcements and company releases to 30 Oct 2026. Price: ASX close, 18 Dec 2026. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in ATR. Do your own research.

#ASX #ASXstocks #rareearths #mineralsands #criticalminerals #Victoria #miningstocks #blackswanstocks"""

SOURCES = [
    "https://announcements.asx.com.au/asxpdf/20261030/pdf/0760gk0252vmgl.pdf",  # Sep qtr 2026 report: group cash A$13.8m at 30 Sep 2026; Energy Fuels contributed A$97.2m of A$183m; Phase 1 capex A$450m; FID Q4 2026 subject to JV approval and financing; first production 2028; Phase 1 has all major approvals; REEC export permission Aug 2026; A$200m senior debt, EFA up to A$70m, NRFC up to A$110m
    "https://www.miningweekly.com/article/donald-rare-earth-and-mineral-sands-project-australia-update-2026-11-26",  # 27 Nov 2026: ~300 km NW of Melbourne; ~9,000 t/y REEC, ~225,000 t/y HMC, ~40-year life; 7.5 Mt/y; capex ~$450m incl $39m contingency; NPV8 $759m; A$180m conditionally approved; FID by end 2026; first production early 2028
    "https://www.sharecafe.com.au/2026/10/27/astron-limited-secures-conditional-a180-million-debt-for-donald-project-phase-1/",  # 27 Oct 2026 ASX: A$180m conditional debt approval (EFA A$70m, NRFC A$110m); conditions; JV Astron 51% / Energy Fuels
    "https://www.stocktitan.net/news/UUUU/donald-rare-earth-and-mineral-sands-project-achieves-major-28qkh2qry1sg.html",  # Energy Fuels release 26 Oct 2026: earning 49% by funding first A$183m of equity; REEC to White Mesa Mill, Utah; FID targeted by end 2026
    "https://www.marketindex.com.au/data-api/api/v1/announcements/XASX:ATR:2A1657170/pdf/inline/min5532-mineral-resource-and-ore-reserve-update",  # 27 Feb 2026 ASX: MIN5532 resource 530Mt @ 4.0% HM (Measured 400, Indicated 110, Inferred 20); ore reserve 293Mt @ 4.5% HM (31 Dec 2025)
    "https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027",  # China's suspension extended to 10 Jan 2027
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/atr/header",  # via quote.yml run 50234809284 -> data/quotes/ATR.json: close A$0.50 on 18 Dec 2026, 429.9m shares, mkt cap A$215.0m, 52 wks A$0.38 to A$0.86
]
