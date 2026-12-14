"""Elevate Uranium (ASX:EL8): the Marenica and Koppies uranium projects in Namibia's Erongo region, and the U-pgrade beneficiation pilot plant."""

META = {
    "kind": "stock",
    "date": "2026-12-14",
    "ticker": "EL8",
    "company": "Elevate Uranium",
    "commodity": "uranium",
    "asof": "Price: close 14 Dec 2026",
    "cover": ["Most of the ore", "is *waste*"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:EL8  ·  Uranium  ·  Namibia",
     "title": "Most of this ore is waste. *Bin it* first.",
     "stat": {"value": 88, "suffix": "%", "dp": 0, "caption": "of ore mass rejected in the pilot plant"},
     "chips": [{"label": "Namibia resource", "text": "129Mlb"},
               {"label": "Market value", "value": 126.5, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Next", "text": "Pilot assays, Jan"}],
     "say": "Most of this uranium ore is waste rock. Elevate wants to bin it before processing."},

    {"type": "map", "label": "The project", "title": "Namibia's *uranium country*",
     "region": [14.1, -23.25, 15.9, -21.55], "inset": True,
     "pins": [{"name": "Marenica", "sub": "Elevate 90%", "lat": -21.91, "lon": 14.91,
               "kind": "project", "side": "right"},
              {"name": "Arandis", "lat": -22.42, "lon": 14.97, "kind": "town", "side": "right"},
              {"name": "Swakopmund", "lat": -22.68, "lon": 14.53, "kind": "town", "side": "left"},
              {"name": "Walvis Bay", "lat": -22.96, "lon": 14.51, "kind": "town", "side": "left"},
              {"name": "Langer Heinrich", "sub": "Paladin's mine", "lat": -22.82, "lon": 15.33,
               "kind": "mine", "side": "left", "dy": -40}],
     "say": "Elevate Uranium's Marenica project sits in Namibia's Erongo region, home to Paladin's Langer Heinrich mine."},

    {"type": "big", "label": "The resource", "title": "Big, but *low grade*",
     "value": 129, "suffix": "Mlb", "dp": 0, "caption": "U3O8 in Elevate's Namibian resources",
     "parts": [{"label": "Koppies", "value": 76.2, "suffix": " Mlb", "dp": 1, "note": "@ 186 ppm, 100%"},
               {"label": "Marenica", "value": 52.8, "suffix": " Mlb", "dp": 1, "note": "@ 180 ppm, 90% owned"},
               {"label": "Avg grade", "value": 183, "suffix": " ppm", "dp": 0, "note": "U3O8", "highlight": True}],
     "split": [{"label": "Indicated", "value": 51.1}, {"label": "Inferred", "value": 77.9}],
     "split_label": "BY JORC CATEGORY, MLB",
     "say": "Across Namibia it holds about a hundred and twenty-nine million pounds of uranium in resource, at under two hundred parts per million."},

    {"type": "bars", "label": "The process", "title": "The upgrade, *in the pilot*",
     "bars": [{"label": "Pilot feed", "value": 89},
              {"label": "After stages 1 to 4", "value": 590, "highlight": True}],
     "fmt": {"suffix": " ppm", "dp": 0},
     "callout": {"text": "~7x", "caption": "grade lift, 79% of uranium kept"},
     "note": "ppm U. Pilot feed was 2012 stockpile ore. Stage 5 untested at pilot scale. ASX, Oct 2026.",
     "say": "In the pilot, four stages lifted the grade about seven times, keeping seventy-nine percent of the uranium."},

    {"type": "stats", "label": "The money", "title": "Funded for *now*",
     "items": [{"label": "Market value", "value": 126.5, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 14 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.265, "prefix": "A$", "dp": 3, "note": "52 wks: A$0.165 to A$0.485"},
               {"label": "Cash", "value": 22.2, "prefix": "A$", "suffix": "m", "dp": 1, "note": "30 Sep 2026"},
               {"label": "Exploration spend", "value": 4.08, "prefix": "A$", "suffix": "m", "dp": 2, "note": "Sep quarter 2026"}],
     "say": "It's valued near a hundred and twenty-seven million dollars, with twenty-two million in cash at September."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Mid-Jan to early Feb", "status": "Next up", "title": "Independent pilot assays",
                "why": "First five-stage numbers, after an analyser fault"},
               {"when": "Dec qtr (guided)", "title": "Updated Marenica resource",
                "why": "Shows how much moves from Inferred to Indicated"},
               {"when": "By 31 Jan 2027", "title": "December quarter report",
                "why": "Cash left after a five-rig drilling push"},
               {"when": "Mar qtr 2027", "title": "Koppies ore through the pilot",
                "why": "Tests the process on a second deposit"}],
     "say": "What could move it? Pilot assays are due from mid-January, after an analyser fault. A Marenica resource update is due. Then the December quarterly. And Koppies ore goes through the pilot."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["129Mlb U3O8 across two Namibian projects",
                                                 "Pilot: 88% of mass out, 79% of uranium kept",
                                                 "A$22.2m cash at 30 Sep 2026"]},
     "against": {"title": "Working against it", "points": ["Low grade: ~180 ppm U3O8",
                                                          "Stage 5 not yet proven at pilot scale",
                                                          "60% Inferred, no cost study yet"]},
     "say": "The catch: low grades, a fifth stage not yet proven in the pilot, and a resource that's mostly Inferred."},
]

CAPTION = """Elevate Uranium (ASX:EL8) owns uranium projects in Namibia's Erongo region: Marenica (90%) and Koppies (100%, including Hirabeb and Namib IV), plus projects in Australia. It is also piloting U-pgrade, its own process to reject most of the ore before leaching.

What's interesting
• Namibian resources: 320.7Mt at 183 ppm U3O8 for 129 Mlb (100% basis); 51.1 Mlb Indicated, 77.9 Mlb Inferred. Marenica 52.8 Mlb at 180 ppm (after a 31% increase in June 2026), Koppies project 76.2 Mlb at 186 ppm
• U-pgrade pilot, stages 1 to 4 on Marenica ore: about 88% of the ore mass rejected, grade lifted from 89 to 590 ppm U (about 7x), 79% of the uranium recovered. The leach runs at ambient temperature for 4 to 6 hours
• Stage 5 (uranium flotation) was commissioned in August 2026; bench tests reached about 4,240 ppm U after stage 5, which the continuous pilot hasn't yet matched

What's coming
• Mid-January to early February 2027: independent lab assays from the pilot plant (delayed by an on-site analyser fault and the Christmas shutdown, 18 Dec to 13 Jan)
• Updated Marenica resource estimate (company guidance: December quarter 2026)
• By 31 January 2027: December quarter report
• March quarter 2027: Koppies ore through the pilot plant, and the start of a Marenica scoping study

What could go wrong
• Low grade: around 180 ppm U3O8 on average
• The process is still at pilot stage and stage 5 hasn't been proven at pilot scale; results so far used older, lower-grade stockpile ore
• About 60% of the Namibian resource is Inferred, and there's no study yet on the cost to build
• Uranium prices: spot was about US$89/lb at the end of November 2026 (TradeTech)

Figures from ASX announcements to 11 Dec 2026. Price: ASX close, 14 Dec 2026. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in EL8. Do your own research.

#ASX #ASXstocks #uranium #nuclear #Namibia #miningstocks #blackswanstocks"""

SOURCES = [
    "https://discoveryalert.com/asx-stock-news/energy/el8-elevate-uranium-u-pgrade-pilot-plant-update-december-2026/",  # ASX 11 Dec 2026 "U-pgrade Pilot Plant Update": analyser failure, parts on order; shutdown 18 Dec 2026 to 13 Jan 2027; independent assays mid-Jan to early Feb 2027; Marenica 90% owned
    "https://miningandenergy.com.na/elevate-to-test-higher-grade-marenica-uranium-ore-in-december-quarter/",  # Sep qtr 2026 report (31 Oct 2026): stages 1-4 88% mass rejected, 89 -> 590 ppm U (~7x), 79% recovery; 4-6 h ambient leach vs 24-36 h >92C; 718 holes / 31,115 m at Marenica; 191 holes at Namib IV; A$4.08m exploration; cash A$22.2m; four to five rigs; updated Marenica MRE and five-stage results in Dec qtr; scoping study and Koppies ore test Mar qtr 2027
    "https://kalkine.com.au/news/mining/elevate-uranium-limited-asxel8-namibian-uranium-drilling-and-elevates-u-pgrade-pilot-results",  # 11 Nov 2026: cash A$22.2m at Sep qtr end; stage 5 commissioned Aug
    "https://smallcaps.com.au/article/elevate-uranium-advances-namibian-projects-and-u-pgrade-process-amid-resource-expansion",  # 18 Nov 2026: updated Marenica resource planned for the next quarter; Koppies ore test Mar qtr 2027
    "https://theextractormagazine.com/2026/09/09/elevate-sets-q1-2027-marenica-study-as-namibia-uranium-resource-reaches-123-7mlb/",  # Namibia 320.7Mt @ 183 ppm, 129 Mlb (Ind 51.1, Inf 77.9); Marenica 134.5Mt @ 180 ppm, 52.8 Mlb; Koppies 76.2 Mlb; pilot feed 2012 ore; bench ~4,240 ppm U after stage 5
    "https://bulletin.webull.com/qbd/announcement/20260610/499501822/8c9ccbc2e44137c694774cedd5585d7b.pdf",  # ASX 10 Jun 2026 Marenica resource +31%: resource table; Koppies project 186.2Mt @ 186 ppm, 76.2 Mlb; Marenica MRE extent UTM 33S 486,400-495,200E, 7,571,800-7,581,900N (pin at its centre, ~21.91S 14.91E)
    "https://wisevoter.com/world/2026/12/01/uranium-spot-price-slips-paladin-target-cut",  # TradeTech spot US$89/lb, week to ~28 Nov 2026; Langer Heinrich is Paladin's
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/el8/header",  # via quote.yml run 49222026307 -> data/quotes/EL8.json: close A$0.265 on 14 Dec 2026, 477.3m shares, mkt cap A$126.5m, 52 wks A$0.165 to A$0.485
]
