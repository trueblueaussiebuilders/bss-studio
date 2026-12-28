"""Felix Gold (ASX:FXG): the Treasure Creek antimony-gold project (NW Array) just north of Fairbanks, Alaska."""

META = {
    "kind": "stock",
    "date": "2026-12-28",
    "ticker": "FXG",
    "company": "Felix Gold",
    "commodity": "antimony",
    "asof": "Price: close 24 Dec 2026",
    "cover": ["An *antimony* mine", "for America?"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:FXG  ·  Antimony + gold  ·  Alaska",
     "title": "America imports *91%* of its antimony",
     "stat": {"value": 91, "suffix": "%", "dp": 0,
              "caption": "US import reliance, 2025 (USGS estimate)"},
     "chips": [{"label": "Market value", "value": 46.8, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Project", "text": "Alaska, USA"},
               {"label": "Mine target", "text": "June 2027"}],
     "say": "America imports ninety-one percent of its antimony."},

    {"type": "map", "label": "The project", "title": "Treasure Creek, *Alaska*",
     "region": [-153.5, 60.3, -144.0, 66.3],
     "zoom_from": [-172.0, 52.0, -130.0, 72.0],
     "pins": [{"name": "NW Array", "sub": "Treasure Creek, north of Fairbanks", "lat": 65.002, "lon": -147.810,
               "kind": "project"},
              {"name": "Anchorage", "lat": 61.218, "lon": -149.900, "kind": "town"}],
     "links": [{"from": "NW Array", "to": "Anchorage"}],
     "inset": True,
     "say": "Felix Gold plans a small open pit at Treasure Creek, just north of Fairbanks, Alaska."},

    {"type": "bars", "label": "Who mines it", "title": "China and Russia *lead*",
     "bars": [{"label": "China", "value": 40000, "highlight": True},
              {"label": "Russia", "value": 32000},
              {"label": "Tajikistan", "value": 22000},
              {"label": "Australia", "value": 1300}],
     "fmt": {"suffix": "t", "dp": 0},
     "note": "Mine production, 2025 estimates, tonnes of antimony. US output withheld. USGS, Jan 2026.",
     "say": "It's used in flame retardants and ammunition. China and Russia mine most of it."},

    {"type": "big", "label": "The drilling", "title": "Antimony from *surface*",
     "text": "5.22%", "caption": "antimony over 3.93m from surface, hole 26TCDD005",
     "parts": [{"label": "Antimony hit", "text": "3.93m", "note": "from surface", "highlight": True},
               {"label": "Gold nearby", "text": "24.38m", "note": "at 2.87 g/t, to end of hole"},
               {"label": "2026 holes", "text": "80", "note": "assays still coming"}],
     "sub": "ASX, 2 Dec 2026. True widths unknown.",
     "say": "This month, drilling hit nearly four metres at five point two percent antimony, right from surface."},

    {"type": "stats", "label": "The numbers", "title": "A *forty-seven million dollar* explorer",
     "items": [{"label": "Market value", "value": 46.8, "prefix": "A$", "suffix": "m", "dp": 1,
                "note": "close 24 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.081, "prefix": "A$", "dp": 3, "note": "52 wks: 0.073 to 0.44"},
               {"label": "Gold resource", "text": "831koz", "note": "all Inferred, 0.84 g/t"},
               {"label": "Nov placement", "text": "A$7.25m", "note": "at A$0.12 a share"}],
     "say": "Felix is valued at about forty-seven million dollars, with eight hundred and thirty-one thousand ounces of Inferred gold."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Pending (no date)", "status": "Next up", "title": "Antimony assays, 28 holes",
                "why": "Mostly infill: the base for a first antimony resource"},
               {"when": "By 31 Jan 2027", "title": "December quarterly report",
                "why": "Shows the cash after the November raise"},
               {"when": "Under negotiation", "title": "US DOE award, up to US$18m",
                "why": "Selected Aug 2026; terms not final"},
               {"when": "Target June 2027", "title": "Mining starts at NW Array",
                "why": "Needs Alaska mine, water and air permits first"}],
     "say": "What could move it? Antimony assays from twenty-eight holes are pending, toward a first antimony resource. Terms on up to eighteen million US dollars of Energy Department funding are being negotiated. And mining is targeted for June twenty twenty-seven, if permits land."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["US imports 91% of its antimony",
                                                 "High-grade antimony from surface",
                                                 "Mine permit lodged, DOE selection"]},
     "against": {"title": "Working against it", "points": ["No antimony resource or study yet",
                                                          "Shares below the 12c Nov placement",
                                                          "Mine and refinery need more money"]},
     "say": "Against it: no antimony resource or study yet, shares below November's twelve cent raise, and a mine and refinery need more money."},
]

CAPTION = """Felix Gold (ASX:FXG) is exploring Treasure Creek in the Fairbanks mining district of Alaska, where its NW Array deposit carries both gold and high-grade antimony. In November it applied to the state for a small open-pit antimony mine there.

What's interesting
• The US relied on imports for an estimated 91% of its antimony in 2025, and China banned antimony exports to the US in December 2024 (USGS)
• Drilling (2 Dec 2026): 3.93m at 5.22% antimony from surface in 26TCDD005, and 24.38m at 2.87 g/t gold to the end of hole in 26TCRC035
• Gold resource of 30.8Mt at 0.84 g/t for 831,000oz, all Inferred (467,000oz of it at NW Array, June 2024)
• Selected by the US Department of Energy (Aug 2026) for up to US$18m of antimony funding, terms still being negotiated

What's coming
• Pending (no date given): gold assays for 18 holes and antimony assays for 28, mostly infill in the planned pit, toward an updated gold resource and a first antimony resource
• By 31 Jan 2027: December quarterly report and cash position
• Under negotiation: the DOE award
• Target June 2027: mining at NW Array, subject to Alaska mine, reclamation, water and air permits. A US refinery is targeted for H1 2028

What could go wrong
• No antimony resource and no economic study yet, and the gold resource is all Inferred
• Shares last closed at A$0.081, below November's A$0.12 placement price
• A mine and a refinery will need more funding: more raising and dilution are possible
• Antimony prices have swung widely since 2024, and permits may take longer than targeted

Figures from ASX announcements to 2 Dec 2026, USGS Mineral Commodity Summaries 2026 and North of 60 Mining News. Price: ASX close, 24 Dec 2026. Map positions approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in FXG. Do your own research.

#ASX #ASXstocks #antimony #gold #Alaska #criticalminerals #juniorminers #blackswanstocks"""

SOURCES = [
    "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-antimony.pdf",  # USGS MCS 2026 antimony: import reliance 91% (2025e); 2025e mine production China 40,000t, Russia 32,000, Tajikistan 22,000, Bolivia 5,000, Australia 1,300, world 110,000, US withheld; uses: flame retardants (metal products incl.) 49%, antimonial lead and ammunition 40%; China export restrictions Aug 2024, ban on exports to the US Dec 2024; price US$25/lb avg 2025
    "https://www.sharecafe.com.au/2026/12/02/felix-gold-reports-significant-gold-extensions-and-high-grade-antimony-at-treasure-creek/",  # ASX 2 Dec 2026: 24.38m @ 2.87 g/t Au to end of hole; 3.93m @ 5.22% Sb from surface (26TCDD005); 80-hole 2026 program; true widths unknown
    "https://www.miningnewsnorth.com/story/2026/12/04/news-nuggets/felix-outlines-broad-nw-array-gold-zone/9983.html",  # 4 Dec 2026: 26TCRC035 from 76.2m; pending gold assays 18 holes, antimony 28, mostly infill in the proposed mining area; mine target June 2027; refinery H1 2028
    "https://www.miningnewsnorth.com/story/2026/11/13/news-nuggets/felix-files-for-nw-array-mining-permit/9954.html",  # 13 Nov 2026: Plan of Operations to Alaska DNR for a small open-pit antimony mine at NW Array; still needs reclamation plan and bond, ADEC water and air permits; operations targeted June 2027
    "https://mining.com.au/felix-gold-eyes-treasure-creek-mining-pending-permit-approval/",  # 12 Nov 2026: application lodged 11 Nov; June 2027 mine target, refinery H1 2028
    "https://www.investsmart.com.au/investment-tools/shares/asx-price-sensitive-announcements/asx-fxg/2562225",  # ASX 19 Aug 2026: selected for US DOE antimony funding, up to US$18m
    "https://www.felixgold.com.au/announcements/2AKaA2-felix-receives-firm-commitments-for-7-25m-placement",  # ASX 4 Nov 2026: A$7.25m placement at A$0.12; A$1M SPP; uses incl. DOE award negotiation, mine permitting, resource update and antimony resource; 576.8m shares after tranche 2
    "https://announcements.asx.com.au/asxpdf/20240620/pdf/064rnl19j45xrk.pdf",  # ASX 20 Jun 2024: NW Array 25Mt @ 0.58 g/t, 467,000oz Inferred; Fairbanks total 30.8Mt @ 0.84 g/t, 831,000oz Inferred (Grant Mine + NW Array)
    "https://announcements.asx.com.au/asxpdf/20260402/pdf/06y34szy0td44r.pdf",  # ASX 2 Apr 2026: 831koz @ 0.84 g/t Inferred; NW Array collars NAD83 UTM 6N ~E461,784 N7,208,949 (pin 65.002, -147.810)
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/fxg/header",  # via quote.yml run 52234142999 -> data/quotes/FXG.json: close A$0.081 (24 Dec 2026), 577.2m shares, mkt cap A$46.8m, 52 wks A$0.073 to A$0.44
]
