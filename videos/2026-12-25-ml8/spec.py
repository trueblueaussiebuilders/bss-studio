"""Moonlight Resources (ASX:ML8): the Peak Downs copper field and the Clermont gold project, central Queensland."""

META = {
    "kind": "stock",
    "date": "2026-12-25",
    "ticker": "ML8",
    "company": "Moonlight Resources",
    "commodity": "copper",
    "asof": "Price: close 24 Dec 2026",
    "cover": ["A *forgotten*", "copper field"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:ML8  ·  Copper + gold  ·  QLD",
     "title": "A *forgotten* Queensland copper field",
     "stat": {"value": 17, "suffix": "%", "dp": 0,
              "caption": "average grade mined 1862 to 1877 (historic, reported)"},
     "chips": [{"label": "Market value", "value": 10.2, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Copper resource", "text": "19,120t"},
               {"label": "Next", "text": "Quarterly, Jan"}],
     "say": "In the eighteen sixties, miners here dug ore grading seventeen percent copper."},

    {"type": "map", "label": "The project", "title": "Peak Downs, *central* Queensland",
     "region": [147.15, -23.15, 147.95, -22.55],
     "inset": True,
     "pins": [{"name": "Peak Downs", "sub": "Copper, south of Clermont", "lat": -22.87, "lon": 147.61,
               "kind": "project"},
              {"name": "Leo Grande", "sub": "Gold, ~15 km W of Clermont", "lat": -22.82, "lon": 147.49,
               "kind": "project"},
              {"name": "Clermont", "lat": -22.824, "lon": 147.638, "kind": "town"}],
     "say": "Moonlight Resources owns that field, Peak Downs, just south of Clermont in central Queensland."},

    {"type": "big", "label": "The copper", "title": "A first *resource*, out this month",
     "text": "19,120t", "caption": "contained copper, all Inferred, 15 Dec 2026",
     "parts": [{"label": "Tonnes", "text": "2.99Mt", "note": "at 0.64% copper"},
               {"label": "Main Lode", "text": "15,050t", "note": "about 80% of the copper", "highlight": True},
               {"label": "Pit concept", "text": "90m deep", "note": "1 km long, 240m wide"}],
     "say": "This month came a first resource: about nineteen thousand tonnes of copper, all Inferred, the lowest confidence level."},

    {"type": "intercept", "label": "The gold", "title": "Gold at *Goldfinger*, this week",
     "holes": [{"id": "Goldfinger RC", "from": 67, "width": 26, "depth": 150,
                "headline": "26m @ 2.33 g/t", "sub": "gold from 67m"}],
     "dip": 60,
     "note": "Hole length illustrative. Best sample 61.6 g/t. ASX, 23 Dec 2026.",
     "say": "There's gold too. This week, nearby Goldfinger hit twenty-six metres at two point three grams per tonne."},

    {"type": "stats", "label": "The numbers", "title": "A *ten million dollar* explorer",
     "items": [{"label": "Market value", "value": 10.2, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 24 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.105, "prefix": "A$", "dp": 3, "note": "52 wks: 0.09 to 0.22"},
               {"label": "Gold target", "text": "443-662koz", "count": False,
                "note": "exploration target, conceptual"},
               {"label": "Project area", "text": "268 km²", "note": "100% owned"}],
     "say": "The company is valued at about ten million dollars. Its gold target, still conceptual, is up to six hundred and sixty thousand ounces."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "By 31 Jan 2027", "status": "Next up", "title": "December quarterly report",
                "why": "Shows the cash left after a year of drilling"},
               {"when": "Near term (no date)", "title": "Maiden gold resource",
                "why": "Would turn the gold target into JORC ounces"},
               {"when": "By Q2 2027", "title": "13,000m gold drilling finishes",
                "why": "Tests Goldfinger, Petersens and Leo Grande"},
               {"when": "2027", "title": "Peak Downs metallurgy tests",
                "why": "Can the copper be leached cheaply?"}],
     "say": "What could move it? The December quarterly, due by late January, shows the cash left. A first gold resource is flagged as near term, with drilling to mid next year."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Historic high-grade copper field",
                                                 "First copper resource in hand",
                                                 "Gold hits open along strike and depth"]},
     "against": {"title": "Working against it", "points": ["Small resource, all Inferred",
                                                          "Old workings add uncertainty",
                                                          "Drilling costs money: raises possible"]},
     "say": "Against it: the copper resource is small and all Inferred, old workings add uncertainty, and more drilling could mean more raising."},
]

CAPTION = """Moonlight Resources (ASX:ML8) owns the Peak Downs copper field just south of Clermont in central Queensland, where about 100,000t of oxidised ore averaging a reported 17% copper was mined between 1862 and 1877. It also explores for gold across its 268 km² Clermont project.

What's interesting
• Maiden copper resource (15 Dec 2026): 2.99Mt at 0.64% copper for 19,120t contained, all Inferred. Main Lode holds about 80% of it
• Maiden drilling at Goldfinger (23 Dec 2026): 26m at 2.33 g/t gold from 67m and 3m at 20.75 g/t from 108m, open along strike and at depth
• Gold exploration target (Oct 2026) of 16.2 to 19.8Mt at 0.94 to 1.15 g/t for 443,000 to 662,000oz. Conceptual: not enough drilling yet for a resource, and it may never become one

What's coming
• By 31 Jan 2027: December quarterly report and cash position
• Near term (no date given): maiden gold resource at Leo Grande and Goldfinger
• By Q2 CY2027: 13,000m RC program across Goldfinger, Petersens and Leo Grande
• 2027: Peak Downs metallurgical and heap leach testwork

What could go wrong
• The copper resource is small and all Inferred, the lowest confidence category
• Old underground workings add uncertainty to the resource
• A market value of about A$10m and an active drill program mean more capital raising and dilution are possible
• Thinly traded shares

Figures from ASX announcements to 23 Dec 2026. Price: ASX close, 24 Dec 2026. Map positions approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in ML8. Do your own research.

#ASX #ASXstocks #copper #gold #Queensland #juniorminers #miningstocks #blackswanstocks"""

SOURCES = [
    "https://www.marketindex.com.au/asx/ml8/announcements/moonlight-defines-copper-mineral-resource-at-peak-downs-2A1716990",  # ASX 15 Dec 2026, Moonlight defines Copper Mineral Resource at Peak Downs (55 pages)
    "https://www.businessnews.com.au/article/Moonlight-strikes-copper-riches-at-historic-Queensland-mine",  # 15 Dec 2026 (sponsored, carries the announcement): 2.99Mt @ 0.64% Cu, 19,120t, Inferred (Mining One); Main Lode 1.97Mt @ 0.76%, 15,050t (~80%); pit concept 1 km x 240m x 90m deep; heap leach investigated; 1862-1877 ~100,000t oxidised ore at a reported 17% Cu; uncertainty over old underground workings; 2027 metallurgical testwork; Peak Downs 5 km S of Clermont; 268 km2 project
    "https://www.businessnews.com.au/article/Moonlight-drills-forgotten-Queensland-copper-field",  # 3 Aug 2026: Peak Downs ~10 km SW of Clermont (pin approx. -22.87, 147.61), 100% owned, 1862-1877 history
    "https://www.sharecafe.com.au/2026/12/23/moonlight-resources-intersects-high-grade-gold-in-maiden-drilling-at-goldfinger-prospect/",  # ASX 23 Dec 2026 Goldfinger: 21 holes 2,210m; 26m @ 2.33 g/t from 67m; 3m @ 20.75 g/t from 108m; best sample 61.6 g/t; open along strike and at depth
    "https://announcements.asx.com.au/asxpdf/20261014/pdf/0759dxwczbpym2.pdf",  # ASX 14 Oct 2026 gold exploration target 16.2-19.8Mt @ 0.94-1.15 g/t, 443-662koz (conceptual); 13,000m RC to finish by Q2 CY2027; maiden gold MRE near term; Leo Grande ~15 km W of Clermont (pin approx.)
    "https://cdn-api.markitdigital.com/apiman-gateway/ASX/asx-research/1.0/file/2924-03050304-2A1650354",  # Dec qtr 2025 report: Clermont 268 km2, 100% (PGE Minerals); 96.93m shares
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/ml8/header",  # via quote.yml run 51734354967 -> data/quotes/ML8.json: last close A$0.105 (24 Dec 2026 session), 96.9m shares, mkt cap A$10.2m, 52 wks A$0.09 to A$0.22
]
