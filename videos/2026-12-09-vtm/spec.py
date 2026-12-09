"""Victory Metals (ASX:VTM): North Stanmore heavy rare earth project, beside Cue in WA's Murchison."""

META = {
    "kind": "stock",
    "date": "2026-12-09",
    "ticker": "VTM",
    "company": "Victory Metals",
    "commodity": "rare earths",
    "asof": "Price: close 9 Dec 2026",
    "cover": ["Most rare earth mines", "dig light. This one", "*leans heavy*"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:VTM  ·  Rare earths  ·  WA",
     "title": "Most rare earth mines dig light. This one *leans heavy*",
     "stat": {"value": 40, "prefix": "~", "suffix": "%", "dp": 0,
              "caption": "heavy rare earths in pilot concentrate, Jun 2026"},
     "chips": [{"label": "Mining lease", "text": "Granted Sep 2026"},
               {"label": "Study capex", "text": "A$155m"},
               {"label": "Next", "text": "China, 10 Jan"}],
     "say": "Most rare earth mines dig light metals. This one leans heavy."},

    {"type": "map", "label": "The project", "title": "Rare earths in *gold country*",
     "region": [115.6, -29.0, 120.2, -25.9], "zoom_from": "WA",
     "pins": [{"name": "North Stanmore", "sub": "~6 km north-west of Cue", "lat": -27.38, "lon": 117.85,
               "kind": "project", "side": "right"},
              {"name": "Meekatharra", "lat": -26.59, "lon": 118.49, "kind": "town", "side": "right"},
              {"name": "Mount Magnet", "lat": -28.06, "lon": 117.85, "kind": "town", "side": "right"}],
     "say": "Victory Metals' North Stanmore sits six kilometres from Cue, in WA. Its mining lease came through in September."},

    {"type": "bars", "label": "Why heavies", "title": "Not all rare earths are *equal*",
     "bars": [{"label": "Terbium", "value": 2488, "highlight": True},
              {"label": "Dysprosium", "value": 1067},
              {"label": "Yttrium", "value": 453},
              {"label": "Neodymium", "value": 72}],
     "fmt": {"prefix": "US$", "suffix": "/kg", "dp": 0},
     "note": "PFS price assumptions (net payability), US$ per kg, Aug 2026. Not market quotes.",
     "say": "Why heavies? The company's study assumes terbium at about twenty-five hundred US dollars a kilo. Neodymium, seventy-two."},

    {"type": "big", "label": "The orebody", "title": "A *heavy-rich* reserve",
     "value": 47.0, "suffix": "Mt", "dp": 1, "caption": "maiden Probable ore reserve, Aug 2026",
     "parts": [{"label": "Reserve grade", "value": 692, "suffix": " ppm", "dp": 0, "note": "TREO"},
               {"label": "Of which heavies", "value": 248, "suffix": " ppm", "dp": 0, "note": "HREO", "highlight": True},
               {"label": "Total resource", "value": 278.8, "suffix": "Mt", "dp": 1, "note": "@ 483 ppm TREO"}],
     "say": "The maiden reserve is forty-seven million tonnes, and over a third of its rare earths are heavies."},

    {"type": "stats", "label": "The money", "title": "The build vs *the company*",
     "items": [{"label": "Market value", "value": 140.1, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 9 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 1.06, "prefix": "A$", "dp": 2, "note": "52 wks: A$1.00 to A$1.925"},
               {"label": "Plant capex", "value": 155, "prefix": "A$", "suffix": "m", "dp": 0,
                "note": "PFS, incl. 30% contingency"},
               {"label": "US EXIM interest", "text": "US$190m", "note": "non-binding letter"}],
     "say": "The plant is costed at a hundred and fifty-five million dollars, more than the company's value today."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "10 Jan 2027", "status": "Next up", "title": "China's export-control pause ends",
                "why": "Sets the tone for heavy rare earth prices"},
               {"when": "By 31 Jan 2027", "title": "December quarter report",
                "why": "Cash on hand and feasibility progress"},
               {"when": "Q1 2027", "title": "Long-lead orders (PFS schedule)",
                "why": "Tests whether a 2028 start holds"},
               {"when": "Ongoing", "title": "Customers testing its concentrate",
                "why": "The step before any offtake deal"}],
     "say": "What could move it? China's export pause ends on the tenth of January. Quarterly numbers land by the end of January. The plan has long-lead orders in early twenty twenty-seven. And customers are testing its concentrate."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Mining lease granted, Sep 2026",
                                                 "~40% heavies in pilot concentrate",
                                                 "Native title agreement signed"]},
     "against": {"title": "Working against it", "points": ["A$155m build, no funding locked in",
                                                          "No offtake: product still in testing",
                                                          "Low grade, prices hinge on China"]},
     "say": "The catch: no offtake or funding signed, a low grade, and prices that hinge on China."},
]

CAPTION = """Victory Metals (ASX:VTM) is developing North Stanmore, a heavy rare earth project about 6 km north-west of Cue in WA's Murchison.

What's interesting
• Heavy-rich: pilot flotation (Jun 2026) made a ~7.1% TREO concentrate, a 59-fold upgrade, with heavy rare earths ~40% of the total
• Pre-feasibility study (18 Aug 2026): maiden Probable reserve 47.0Mt at 692 ppm TREO and 248 ppm HREO; resource 278.8Mt at 483 ppm TREO; A$155m initial capex (incl. 30% contingency); 2.4Mtpa for ~20 years
• The study's price assumptions (US$/kg, net payability): terbium 2,488, dysprosium 1,067, yttrium 453, neodymium and praseodymium 72
• Mining lease granted 11 Sep 2026, after a native title agreement (Jun 2026)

What's coming
• 10 Jan 2027: China's extended pause on its wider rare earth export controls ends
• By 31 Jan 2027: December quarter report
• Q1 2027: long-lead procurement starts in the PFS schedule (processing from Q3 2028), subject to funding and approvals
• Ongoing: concentrate samples with potential offtake partners; no offtake agreed

What could go wrong
• Funding: A$155m capex against a market value of about A$140m (132.2m shares at A$1.06). US EXIM's letter of interest (up to US$190m) is non-binding
• No offtake or customer qualification yet
• Low grade (692 ppm TREO), and the economics rest on the study's heavy rare earth price assumptions
• Rare earth prices and export policy are driven by China

Figures from ASX announcements to 1 Dec 2026. Price: ASX close, 9 Dec 2026. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in VTM. Do your own research.

#ASX #ASXstocks #rareearths #criticalminerals #WesternAustralia #miningstocks #smallcaps #blackswanstocks"""

SOURCES = [
    "https://announcements.asx.com.au/asxpdf/20260818/pdf/072w8qbl7kfy0n.pdf",  # 18 Aug 2026 PFS: reserve 47.0Mt Probable @ 692 ppm TREO, 248 ppm HREO; resource 278.8Mt @ 483 ppm TREO (154.8Mt M&I), HG 53.3Mt @ 1,024 ppm; capex A$155m incl 30% contingency; 2.4Mtpa, ~20 yrs; prices US$/kg Dy 1,067, Tb 2,488, Y 453, Nd/Pr 72; ~6 km NW of Cue; long-lead procurement Q1 2027, mining Q2 2028, processing Q3 2028; EXIM LOI up to US$190m
    "https://www.listcorp.com/asx/vtm/victory-metals-limited/news/victory-scales-heavy-rare-earth-pilot-plant-3445550.html",  # 1 Dec 2026: 1,800 L continuous circuit; prior pilot ~7.1% TREO, 59-fold upgrade from 1,195 ppm, HREO ~40% of TREO; Core Resources and Curtin C4P MREC trials; offtake talks, none committed
    "https://grafa.com/en/news/australia/victory-metals-granted-mining-lease-for-north-stanmore-project",  # mining lease granted 11 Sep 2026, 2,006 ha; native title agreement with Wajarri Yamaji Aboriginal Corporation in June
    "https://kalkinemedia.com/au/news/announcements/victory-metals-reports-fy26-annual-results-featuring-maiden-ore-reserve-and-pfs-highlights-for-north-stanmore-rare-earth-project",  # 25 Sep 2026 annual report: PFS figures, near Cue
    "https://www.investsmart.com.au/security/asx/vtm/victory-metals-limited/announcements",  # announcement list: Sep qtr report 30 Oct 2026, MREC access 11 Nov 2026, pilot scale-up 1 Dec 2026
    "https://www.spglobal.com/energy/en/news-research/latest-news/metals/110926-china-extends-rare-earth-export-suspension-to-january-2027",  # China's suspension extended to 10 Jan 2027
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/vtm/header",  # via quote.yml run 48238381174 -> data/quotes/VTM.json: close A$1.06 on 9 Dec 2026, 132.2m shares, mkt cap A$140.1m, 52 wks A$1 to A$1.925
]
