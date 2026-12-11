"""Iltani Resources (ASX:ILT): Orient silver-indium project and the Isabel discovery, Herberton district, far north Queensland."""

META = {
    "kind": "stock",
    "date": "2026-12-11",
    "ticker": "ILT",
    "company": "Iltani Resources",
    "commodity": "silver",
    "asof": "Price: close 11 Dec 2026",
    "cover": ["Hidden in the silver:", "a metal *China restricts*"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:ILT  ·  Silver, indium  ·  QLD",
     "title": "Hidden in the silver: a metal *China restricts*",
     "stat": {"value": 725, "suffix": " t", "dp": 0, "caption": "indium contained in the Orient resource"},
     "chips": [{"label": "Resource", "text": "62.5Mt"},
               {"label": "Market value", "value": 30.5, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Next", "text": "Resource update, Q4"}],
     "say": "Hidden inside this Queensland silver deposit is a metal China restricts."},

    {"type": "bars", "label": "The metal", "title": "Who refines *indium*",
     "bars": [{"label": "China", "value": 760, "highlight": True},
              {"label": "South Korea", "value": 180},
              {"label": "Japan", "value": 65},
              {"label": "Canada", "value": 40}],
     "fmt": {"suffix": " t", "dp": 0},
     "note": "Refined indium, 2025 estimates, tonnes. World total ~1,100 t. USGS, Jan 2026.",
     "say": "It's indium, used in flat screens. China refined about seven in every ten tonnes last year."},

    {"type": "map", "label": "The project", "title": "Old tin country, *new metals*",
     "region": [144.75, -17.75, 146.05, -16.75], "zoom_from": "QLD",
     "pins": [{"name": "Orient", "sub": "~20 km west of Herberton", "lat": -17.35, "lon": 145.20,
               "kind": "project", "side": "left"},
              {"name": "Irvinebank", "lat": -17.43, "lon": 145.20, "kind": "town", "side": "left", "dy": 24},
              {"name": "Herberton", "lat": -17.385, "lon": 145.385, "kind": "town", "side": "right"},
              {"name": "Cairns", "lat": -16.92, "lon": 145.77, "kind": "town", "side": "right"}],
     "say": "Iltani Resources' Orient project sits west of Herberton, in far north Queensland."},

    {"type": "big", "label": "The orebody", "title": "Silver, with *indium* inside",
     "value": 62.5, "suffix": "Mt", "dp": 1, "caption": "Orient resource, Indicated + Inferred",
     "parts": [{"label": "Silver", "value": 45.9, "suffix": " Moz", "dp": 1, "note": "@ 23 g/t"},
               {"label": "Indium", "value": 725, "suffix": " t", "dp": 0, "note": "@ 12 g/t", "highlight": True},
               {"label": "Grade", "value": 81.5, "suffix": " g/t", "dp": 1, "note": "silver equivalent"}],
     "split": [{"label": "Indicated", "value": 38.8}, {"label": "Inferred", "value": 23.7}],
     "sub": "Contained metal in the ground, before mining and recovery.",
     "say": "Its resource holds almost forty-six million ounces of silver, and about seven hundred tonnes of indium."},

    {"type": "intercept", "label": "The new find", "title": "Isabel: *shallow* and high grade",
     "holes": [{"id": "ISDD003", "from": 15, "width": 11, "depth": 80,
                "headline": "11m @ 487 g/t", "sub": "AgEq from 15m"},
               {"id": "ISDD001", "from": 44, "width": 11, "depth": 80,
                "headline": "11m @ 475 g/t", "sub": "AgEq from 44m, 124 g/t indium"}],
     "note": "Downhole widths. AgEq excl. copper, tin. ASX, 10 Dec 2026.",
     "say": "This week, a second project, Isabel, hit eleven metres at four hundred and eighty-seven grams silver equivalent."},

    {"type": "stats", "label": "The money", "title": "A small company, *a big system*",
     "items": [{"label": "Market value", "value": 30.5, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 11 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.335, "prefix": "A$", "dp": 3, "note": "52 wks: A$0.29 to A$0.73"},
               {"label": "Cash", "value": 4.18, "prefix": "A$", "suffix": "m", "dp": 2, "note": "30 Sep 2026"},
               {"label": "Placement", "text": "A$4.6m", "note": "Oct 2026 at A$0.39"}],
     "say": "It's valued near thirty million dollars, and raised four point six million in October."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Q4 2026", "status": "Next up", "title": "Updated Orient resource",
                "why": "Adds the 110-hole program's results"},
               {"when": "Late Dec to early 2027", "title": "Assays: seven more Isabel holes",
                "why": "Tests whether the high grades continue"},
               {"when": "Early 2027", "title": "Orient scoping study",
                "why": "A first look at the cost to build a plant"},
               {"when": "By 31 Jan 2027", "title": "December quarter report",
                "why": "Cash left after the drilling push"}],
     "say": "What could move it? An updated resource is due this quarter. Seven more Isabel holes are at the lab. Then a scoping study early next year, and the December quarterly shows the cash."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["725t indium, 45.9Moz silver in resource",
                                                 "Isabel: 11m @ 487 g/t AgEq from 15m",
                                                 "QIC fund is the top holder (10.1%)"]},
     "against": {"title": "Working against it", "points": ["Low average grade: 23 g/t silver",
                                                          "No study yet on the cost to build",
                                                          "Small indium market, set by China"]},
     "say": "The catch: a low average grade, no cost study yet, and an indium market China sets."},
]

CAPTION = """Iltani Resources (ASX:ILT) is exploring the Orient silver-indium project, about 20 km west of Herberton in far north Queensland (about 120 km south-west of Cairns), and the nearby Isabel project, about 25 km east of Orient by road.

What's interesting
• Indium: China refined about 760 of the world's ~1,100 tonnes in 2025 (USGS estimates) and added indium to its export restrictions in February 2025
• Orient resource: 62.5Mt at 81.5 g/t AgEq (23 g/t Ag, 12 g/t In, 0.6% Pb, 0.7% Zn); 38.8Mt Indicated, 23.7Mt Inferred; about 45.9Moz silver and 725t indium contained
• Isabel's first diamond holes (10 Dec 2026): ISDD003 11.0m at 487 g/t AgEq from 15m; ISDD001 11.0m at 475 g/t AgEq from 44m (44 g/t Ag, 124 g/t In, 7.0% Zn), incl. 6.06m at 798 g/t AgEq. Downhole widths
• Queensland Investment Corporation's critical minerals fund took A$1.5m of the October placement and became the largest holder (10.1%)

What's coming
• Q4 2026: updated Orient West and East resource estimates (company guidance)
• Late 2026 to early 2027: assays from Isabel holes ISDD004 to ISDD010
• Early 2027: Orient scoping study
• By 31 Jan 2027: December quarter report

What could go wrong
• Low average grade, and the AgEq figures rest on the company's metal price and recovery assumptions
• Processing is untested beyond ore sorting trials; no study yet on the cost to build
• Cash: A$4.18m at 30 Sep 2026 before a A$4.6m placement at A$0.39 (Oct 2026); more drilling means more funding
• Indium is a small market whose supply and prices are dominated by China

Figures from ASX announcements to 10 Dec 2026 and USGS Mineral Commodity Summaries 2026. Price: ASX close, 11 Dec 2026. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in ILT. Do your own research.

#ASX #ASXstocks #silver #indium #criticalminerals #Queensland #miningstocks #blackswanstocks"""

SOURCES = [
    "https://discoveryalert.com/asx-stock-news/mining/ilt-iltani-resources-isabel-drilling-results-december-2026/",  # ASX 10 Dec 2026 "Isabel Delivers High Grade Assays": ISDD001 11.0m @ 475 g/t AgEq from 44m (44 Ag, 124 In, 7.0% Zn, 0.6% Pb), 6.06m @ 798 from 46m; ISDD003 11.0m @ 487 from 15m, 1.5m @ 1,155 from 17.33m; ISDD004-010 pending (004/005 at lab, results late 2026 to early 2027); Isabel ~25 km east of Orient by road
    "https://kalkinemedia.com/au/news/announcements/iltani-resources-unveils-high-grade-assay-results-from-initial-diamond-drill-holes-at-isabel-project",  # same release: AgEq excludes Cu and Sn; downhole widths
    "https://discoveryalert.com/asx-stock-news/mining/ilt-iltani-resources-orient-project-drilling-program-november-2026/",  # ASX 24 Nov 2026: resource 62.5Mt @ 81.5 g/t AgEq (23 g/t Ag, 12 g/t In, 0.6% Pb, 0.7% Zn), 38.8Mt Ind / 23.7Mt Inf, 45.9Moz Ag, 725t In; updated MRE on track for Q4 CY2026; scoping study early 2027; 2027 program ~145 holes
    "https://discoveryalert.com/asx-stock-news/mining/ilt-iltani-resources-orient-silver-project-drill-results-november-2026/",  # ASX 25 Nov 2026: 110-hole program complete; MRE Q4 2026; scoping early 2027
    "https://smallcaps.com.au/article/iltani-resources-advances-orient-project-with-high-grade-drilling-and-ore-sorting",  # Sep qtr 2026 report (29 Oct): cash A$4.18m at 30 Sep; A$3.15m exploration spend in the quarter; A$4.6m placement at A$0.39, QIC A$1.5m; ore sorting trials
    "https://industryqld.com.au/qic-throws-its-weight-behind-iltani-resources/",  # 2 Oct 2026: QIC Queensland Critical Minerals Fund A$1.5m, largest shareholder at 10.1%
    "https://mining.com.au/iltani-intends-to-orient-project-towards-growth/",  # Orient ~20 km west of Herberton, 9 km north of Irvinebank
    "https://announcements.asx.com.au/asxpdf/20251015/pdf/06qk4r078vkpkw.pdf",  # ASX 15 Oct 2025: Orient ~120 km SW of Cairns; AgEq formula and price/recovery assumptions
    "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-indium.pdf",  # USGS MCS 2026: 2025e refinery production China 760 t, Korea 180, Japan 65, Canada 40, world ~1,100 t; China export restrictions on indium Feb 2025; uses in ITO for flat-panel displays
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/ilt/header",  # via quote.yml run 48722973252 -> data/quotes/ILT.json: close A$0.335 on 11 Dec 2026, 91.0m shares, mkt cap A$30.5m, 52 wks A$0.29 to A$0.73
]
