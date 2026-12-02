"""Lithium Plus Minerals (ASX:LPM): Lei lithium deposit (Bynoe project, NT), DSO scoping study, placement and PFS."""

META = {
    "kind": "stock",
    "date": "2026-12-02",
    "ticker": "LPM",
    "company": "Lithium Plus Minerals",
    "commodity": "lithium",
    "asof": "Data to 2 Dec 2026",
    "cover": ["Its mine plan", "costs *~5x* the", "company"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:LPM  ·  Lithium  ·  Northern Territory",
     "title": "Its mine plan costs *~5x* the company",
     "stat": {"value": 87.7, "prefix": "A$", "suffix": "m", "dp": 1, "caption": "upfront capex, Oct 2026 scoping study"},
     "chips": [{"label": "Resource", "text": "5.22Mt @ 1.50%"},
               {"label": "Mining lease", "text": "Granted"},
               {"label": "Next", "text": "PFS, Mar qtr"}],
     "say": "This mine plan costs about five times the company's market value."},

    {"type": "map", "label": "The project", "title": "Lithium on Darwin's *doorstep*",
     "region": [129.95, -13.35, 131.55, -12.05], "inset": True,
     "pins": [{"name": "Lei deposit", "sub": "Bynoe project, Cox Peninsula", "lat": -12.72, "lon": 130.68,
               "kind": "project", "side": "left", "dy": 30},
              {"name": "Darwin", "sub": "Port, ~80 km by road", "lat": -12.46, "lon": 130.84,
               "kind": "town", "side": "right", "dy": -20}],
     "say": "Lithium Plus Minerals owns the Lei deposit near Darwin, about eighty kilometres by road from the port."},

    {"type": "big", "label": "The resource", "title": "Contained lithium up *a third*",
     "value": 5.22, "suffix": "Mt", "dp": 2, "caption": "at 1.50% Li2O, Lei primary pegmatite, July 2026",
     "sub": "78.4 kt contained Li2O, up 34%. 55% Indicated, 45% Inferred.",
     "say": "In July, its contained lithium grew by a third: five point two million tonnes at one and a half percent."},

    {"type": "stats", "label": "The plan", "title": "Dig it, crush it, *ship it*",
     "items": [{"label": "Upfront capex", "value": 87.7, "prefix": "A$", "suffix": "m", "dp": 1, "highlight": True},
               {"label": "Mine life", "value": 6, "suffix": " years", "dp": 0, "note": "underground"},
               {"label": "Mining rate", "value": 750, "suffix": " kt/yr", "dp": 0, "note": "direct shipping ore"},
               {"label": "Price assumed", "text": "US$350/t", "note": "DSO, delivered China"}],
     "say": "The plan: mine it underground, crush it, and ship it to China. Upfront cost: eighty-eight million dollars."},

    {"type": "bars", "label": "The money", "title": "The gap to *close*",
     "bars": [{"label": "Upfront capex (scoping study)", "value": 87.7, "highlight": True},
              {"label": "Market value (~2 Dec 2026)", "value": 17.0},
              {"label": "Placement, Nov 2026", "value": 1.66}],
     "fmt": {"prefix": "A$", "suffix": "m", "dp": 1},
     "callout": {"text": "10c", "caption": "placement price per share, Nov 2026"},
     "note": "Market value approximate. Cash was A$2.4m at 30 Jun 2026. ASX, Oct and Nov 2026.",
     "say": "The company is valued near seventeen million. In November it raised one point seven million at ten cents."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "4 Dec 2026", "status": "Next up", "title": "Share purchase plan result (up to A$1m)",
                "why": "Shows how much existing holders chipped in"},
               {"when": "Pending", "title": "Assays from 10 new holes",
                "why": "Could firm up Inferred tonnes and a second pegmatite"},
               {"when": "Mar qtr 2027", "title": "Pre-feasibility study",
                "why": "Tests the scoping numbers in more detail"},
               {"when": "Jun qtr 2027", "title": "Target: decision to build",
                "why": "Needs funding and binding offtake first"}],
     "say": "What could move it? Share plan results are due this week. Assays from ten new holes are pending. And a pre-feasibility study is due by March, then a decision to build."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Granted 20-year mining lease", "Contained lithium up 34%",
                                                 "Simple plan, ~80 km to port"]},
     "against": {"title": "Working against it", "points": ["A$87.7m to fund, ~A$17m value",
                                                          "Offtake and port deals non-binding",
                                                          "NT environmental approval pending"]},
     "say": "The catch: the offtake and port deals aren't binding, environmental approval is pending, and the money isn't there yet."},
]

CAPTION = """Lithium Plus Minerals (ASX:LPM) owns the Lei lithium deposit within its Bynoe project on the Cox Peninsula, south-west of Darwin in the Northern Territory, about 80 km by road from Darwin Port. It plans a small underground mine shipping crushed "direct shipping ore" (DSO) to China.

What's interesting
• Resource (Jul 2026): 5.22Mt at 1.50% Li2O for 78.4kt contained Li2O, up 34% on the 2023 estimate; 55% Indicated
• Scoping study (20 Oct 2026): A$87.7m upfront capex, 750ktpa underground mining, six-year life, a production target of 3.52Mt at 1.37% Li2O, assuming US$350/t for DSO delivered to China. A scoping study is preliminary and doesn't establish ore reserves
• A 20-year mining lease (ML33874) was granted in Oct 2025

What's coming
• Share purchase plan (up to A$1.0m) results by 4 Dec 2026
• Assays from 10 holes (8 RC at the Lei secondary pegmatite, 2 diamond holes at depth in the primary); timing not given
• Pre-feasibility study by the end of the Mar qtr 2027; the company targets a final investment decision in the Jun qtr 2027
• NT EPA assessment of the supplementary environmental report (lodged Sep 2026); no decision date given

What could go wrong
• Funding: A$87.7m of capex against a market value near A$17m and A$2.4m cash at 30 Jun 2026 (topped up by a A$1.66m placement at 10c in Nov), so more capital is needed and dilution is likely
• The Canmax offtake MOU (50% of production) and the Darwin Port heads of agreement are non-binding
• Environmental approval is still pending
• The plan depends on DSO prices; lithium prices have been volatile

Figures from ASX announcements to 9 Nov 2026. Market value is approximate (InvestSMART, 2 Dec 2026); we couldn't verify a dated closing price. Map location is approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in LPM. Do your own research.

#ASX #ASXstocks #lithium #NorthernTerritory #miningstocks #juniorminers #smallcaps #blackswanstocks"""

SOURCES = [
    "https://www.investsmart.com.au/investment-tools/shares/asx-price-sensitive-announcements/asx-lpm/2592570",  # 20 Oct 2026 scoping study: capex A$87.7m, 750ktpa, 6-yr life, 3.52Mt @ 1.37% production target, US$350/t DSO CIF China, PFS + FID Q2 CY2027, Canmax MOU 50% and Darwin Port HoA non-binding
    "https://www.miningweekly.com/article/australias-lithium-plus-outlines-simple-quick-returns-lithium-operation-for-bynoe-2026-10-20",  # 20 Oct 2026: capex, six-year life, FID Q2 2027, 20-yr mining lease
    "https://kalkinemedia.com/au/news/announcements/lithium-plus-minerals-boosts-lei-deposit-resource-by-34-as-bynoe-lithium-project-nears-production",  # Jul 2026 MRE 5.22Mt @ 1.50% Li2O, 78.42kt, +34% contained; 2.85Mt Indicated; cash A$2.409m at 30 Jun 2026; Cox Peninsula
    "https://smallcaps.com.au/article/lithium-plus-minerals-expands-lei-resource-and-development-base",  # 15 Jul 2026 MRE, 55% Indicated
    "https://www.investsmart.com.au/investment-tools/shares/asx-price-sensitive-announcements/asx-lpm/2599321",  # 2 Nov 2026 placement A$1.6575m at A$0.10; SPP up to A$1.0m; PFS end Q1 2027
    "https://discoveryalert.com/asx-stock-news/mining/lpm-lithium-plus-minerals-lei-placement-november-2026/",  # SPP closes 27 Nov, results 4 Dec 2026
    "https://discoveryalert.com/lpm-lithium-plus-minerals-lei-drilling-october-2026/",  # 12 Oct 2026: 10 holes (8 RC secondary, 2 diamond primary)
    "https://discoveryalert.com/asx-stock-news/mining/lpm-lithium-plus-minerals-lei-project-ser-submission-september-2026/",  # SER lodged Sep 2026; ML33874 granted 20 Oct 2025; ~80 km by road to Darwin Port
    "https://ntepa.nt.gov.au/your-business/public-registers/environmental-impact-assessments-register/assessments-in-progress-register/lei-lithium-project",  # NT EPA: in assessment, Cox Peninsula ~30 km south of Darwin
    "https://www.investsmart.com.au/security/asx/lpm/lithium-plus-minerals-ltd/announcements",  # market cap ~A$17m, price A$0.099 (viewed 2 Dec 2026); price at release 9 Nov A$0.095
    "https://rareearthexchanges.com/?p=189572",  # Aug 2026: Canmax and port arrangements non-binding; approvals in process
]
