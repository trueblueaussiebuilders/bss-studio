"""Sky Metals (ASX:SKY): Tallebung tin-tungsten-silver project (NSW), Aug 2026 PFS, Nov 2026 drilling, assays, gold spin-out and resource update."""

META = {
    "kind": "stock",
    "date": "2026-12-04",
    "ticker": "SKY",
    "company": "Sky Metals",
    "commodity": "tin",
    "asof": "Price: close 4 Dec 2026",
    "cover": ["Its newest tungsten sits", "*outside* the mine plan"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:SKY  ·  Tin, tungsten, silver  ·  NSW",
     "title": "Its newest tungsten sits *outside* the mine plan",
     "stat": {"value": 7.54, "suffix": "% WO3", "dp": 2, "caption": "0.4m in hole TBD027, Nov 2026"},
     "chips": [{"label": "Resource", "text": "32.7Mt @ 0.16% SnEq"},
               {"label": "Study capex", "text": "A$138.8m"},
               {"label": "Next", "text": "Assays due"}],
     "say": "Much of its newest tungsten sits outside the mine plan."},

    {"type": "map", "label": "The project", "title": "An 1890s tin field, *drilled again*",
     "region": [144.6, -35.0, 151.9, -30.4], "inset": False,
     "pins": [{"name": "Tallebung", "sub": "~70 km NW of Condobolin", "lat": -32.64, "lon": 146.62,
               "kind": "project", "side": "right"},
              {"name": "Sydney", "lat": -33.87, "lon": 151.21, "kind": "town", "side": "left"},
              {"name": "Cobar", "lat": -31.50, "lon": 145.84, "kind": "town", "side": "right"}],
     "say": "Sky Metals is drilling Tallebung, an old tin field north-west of Condobolin, in New South Wales."},

    {"type": "big", "label": "The resource", "title": "Three metals, *one deposit*",
     "value": 32.7, "suffix": "Mt", "dp": 1, "caption": "at 0.16% tin equivalent, July 2026",
     "parts": [{"label": "Tin", "value": 36.8, "suffix": "kt", "dp": 1},
               {"label": "Tungsten (WO3)", "value": 1.14, "suffix": "m mtu", "dp": 2},
               {"label": "Silver", "value": 9.9, "suffix": "Moz", "dp": 1}],
     "sub": "Contained metal. 19.9Mt (61%) is Inferred.",
     "say": "The July resource: thirty-three million tonnes, holding tin, tungsten and silver."},

    {"type": "intercept", "label": "The drilling", "title": "Shallow tin, *new* tungsten",
     "holes": [{"id": "TBD023", "from": 17, "width": 31, "depth": 60,
                "headline": "31m @ 0.82% Sn", "sub": "incl. 6m @ 2.95% Sn"},
               {"id": "TBD028", "from": 54, "width": 10, "depth": 80,
                "headline": "10m @ 0.31% WO3", "sub": "and 41.9 g/t silver"}],
     "note": "Widths as reported; true widths not stated. ASX, 17 Nov 2026.",
     "say": "In November, one hole hit thirty-one metres at zero point eight two percent tin, from just seventeen metres down."},

    {"type": "bars", "label": "The money", "title": "A mine plan the size of *the company*",
     "bars": [{"label": "Upfront capex (PFS, Aug 2026)", "value": 138.8, "highlight": True},
              {"label": "Market value (close 4 Dec 2026)", "value": 140.0},
              {"label": "Cash (30 Sep 2026)", "value": 14.5}],
     "fmt": {"prefix": "A$", "suffix": "m", "dp": 1},
     "callout": {"text": "14c", "caption": "close, 4 Dec 2026"},
     "note": "1,000.1m shares at 14c. No binding finance or offtake yet. ASX, Aug to Dec 2026.",
     "say": "Building it would cost about one hundred and thirty-nine million: roughly the company's market value, and nearly ten times its cash."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Coming months", "status": "Next up", "title": "Assays from ~100 drill holes",
                "why": "Shows how far the new hits extend"},
               {"when": "Mar 2027", "title": "Gold spin-out conditions (non-binding)",
                "why": "Sky would hold ~18.75% of a new gold explorer"},
               {"when": "H1 2027", "title": "Updated resource estimate",
                "why": "Feeds the definitive feasibility study"}],
     "say": "What could move it? Assays from about a hundred holes are due in coming months. A gold spin-out targets March. And an updated resource is due by mid-year."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Tin, tungsten and silver together",
                                                 "PFS: A$438m pre-tax NPV (base case)",
                                                 "Tin hits from 17m down"]},
     "against": {"title": "Working against it", "points": ["No ore reserve declared yet",
                                                          "A$138.8m capex vs A$14.5m cash",
                                                          "Mining approval targeted late 2027"]},
     "say": "The catch: there's no ore reserve yet, a third of the mine plan is Inferred, and mining approval isn't expected until late 2027."},
]

CAPTION = """Sky Metals (ASX:SKY) is developing the Tallebung tin-tungsten-silver project, about 70 km north-west of Condobolin in central-western New South Wales. Tin was first found there in the 1890s.

What's interesting
• Resource (Jul 2026): 32.7Mt at 0.16% SnEq for 36.8kt tin, 1.14m mtu WO3 and 9.94Moz silver; 19.9Mt is Inferred
• Pre-feasibility study (10 Aug 2026): open pit, ore sorting and gravity, 3Mtpa for ~7.3 years; A$138.8m pre-production capex (excl. contingency); pre-tax NPV A$438m and IRR 69% at US$45,000/t tin (base case)
• Drilling (17 Nov 2026): TBD023 31m @ 0.82% Sn from 17m, incl. 6m @ 2.95% Sn; TBD028 10m @ 0.31% WO3 and 41.9 g/t Ag from 54m; TBD027 0.4m @ 7.54% WO3. Much of the new tungsten is outside the PFS mine schedule

What's coming
• Assays from about 100 holes "over the coming months"
• Exploration licence EL6699 renewal before it expires on 10 Jan 2027
• Proposed gold spin-out with Advance Metals (non-binding): conditions targeted by Mar 2027, A$6m IPO in H1 2027, Sky to hold ~18.75%
• Updated resource in H1 2027 to support a definitive feasibility study; mining approval targeted late 2027

What could go wrong
• No ore reserve has been declared; about a third of the PFS mine plan is Inferred material
• Funding: A$138.8m capex against A$14.5m cash at 30 Sep 2026 and a market value of about A$140m (1,000.1m shares at the 14c close on 4 Dec 2026); no binding finance or offtake yet
• Depends on tin, tungsten and silver prices

Figures from ASX announcements to 1 Dec 2026. Price: ASX close, 4 Dec 2026. Drill widths as reported; true widths not stated. Map location is approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in SKY. Do your own research.

#ASX #ASXstocks #tin #tungsten #NSW #miningstocks #juniorminers #blackswanstocks"""

SOURCES = [
    "https://announcements.asx.com.au/asxpdf/20260810/pdf/072lf54hxm8yvq.pdf",  # 10 Aug 2026 Tallebung PFS: capex A$138.77m excl contingency, pre-tax NPV8 A$438.11m, IRR 68.7%, 3Mtpa, ~7.25 yrs, 2,040t Sn/yr, 31,700 mtu WO3, 315koz Ag; US$45,000/t Sn base; no Ore Reserve; ~66% M&I / 34% Inferred in plan; MRE 32.7Mt @ 0.16% SnEq; 70 km NW of Condobolin; EL6699 expires 10 Jan 2027; mining approval late 2027; first production mid-2028; no binding finance/offtake
    "https://smallcaps.com.au/article/sky-metals-outlines-tallebung-economics-with-completed-pfs",  # 29 Oct 2026: cash A$14.5m at 30 Sep 2026; MRE contained metal; 19.9Mt Inferred
    "https://discoveryalert.com/asx-stock-news/mining/sky-metals-tallebung-drilling-results-november-2026/",  # 17 Nov 2026 intercepts TBD023/027/028; ~100 holes assays pending over coming months; MRE update H1 CY2027 for DFS; new tungsten outside MRE and PFS schedule
    "https://news.metal.com/newscontent/LQGG42TEA5RSCQ4LS325QEQPVW3ZCJP5S3UJG5A-sky-metals-reports-tin-tungsten-silver-intercepts-at-tallebung-plans-h1-2027-resource-update",  # 18 Nov 2026: intercepts confirmed, H1 2027 MRE, Theirman drilling
    "https://smallcaps.com.au/article/sky-metals-and-advance-metals-propose-spin-out-of-gold-assets",  # 13 Nov 2026: non-binding gold spin-out, conditions by Mar 2027, A$6m IPO H1 2027, Sky 18.75%
    "https://www.skymetals.com.au/projects/tallebung",  # ~70 km NW of Condobolin; tin first found 1890s
    "https://www.investsmart.com.au/security/asx/sky/sky-metals-limited/announcements",  # announcement list to 1 Dec 2026
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/sky/header",  # via quote.yml run 47276165457 -> data/quotes/SKY.json: close A$0.14 on 4 Dec 2026, 1,000.1m shares, mkt cap A$140.0m
]
