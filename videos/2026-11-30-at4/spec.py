"""American Tungsten & Antimony (ASX:AT4): Antimony Canyon (Utah) drilling, the Del Sol refinery (Nevada), Tennessee Mountain tungsten (Nevada)."""

META = {
    "kind": "stock",
    "date": "2026-11-30",
    "ticker": "AT4",
    "company": "American Tungsten & Antimony",
    "commodity": "antimony",
    "asof": "Data to 9 Nov 2026",
    "cover": ["One Utah drill sample", "came back *this* rich"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:AT4  ·  Antimony  ·  Utah and Nevada",
     "title": "One Utah sample came back *68%* antimony",
     "stat": {"value": 68.1, "suffix": "% Sb", "dp": 1, "caption": "0.36m in hole ACP26DD023, Oct 2026"},
     "chips": [{"label": "Holes assayed", "value": 30, "dp": 0},
               {"label": "Refinery", "text": "Nevada"},
               {"label": "Next", "text": "Assays, Mar qtr"}],
     "say": "One sample from this Utah drill hole was sixty-eight percent antimony."},

    {"type": "map", "label": "The projects", "title": "Antimony and tungsten in *the American West*",
     "region": [-121.0, 32.6, -107.5, 43.2], "zoom_from": "USA", "highlight": ["United States of America"],
     "areas": ["Nevada", "Utah"], "inset": True,
     "pins": [{"name": "Antimony Canyon", "sub": "Garfield County, Utah", "lat": 38.12, "lon": -112.00,
               "kind": "project", "side": "right"},
              {"name": "Tennessee Mountain", "sub": "Tungsten, Elko County", "lat": 41.75, "lon": -115.85,
               "kind": "mine", "side": "left"},
              {"name": "Las Vegas", "lat": 36.17, "lon": -115.14, "kind": "town", "side": "left"}],
     "say": "American Tungsten and Antimony explores the American West: antimony in Utah, tungsten in Nevada."},

    {"type": "intercept", "label": "The drilling", "title": "Rich, but *narrow*",
     "holes": [{"id": "ACP26DD026", "from": 3.35, "width": 10.37, "depth": 45,
                "headline": "10.37m @ 3.98% Sb", "sub": "incl. 4.57m @ 8.56% Sb"},
               {"id": "ACP26DD023", "from": 28.35, "width": 1.49, "depth": 45,
                "headline": "1.49m @ 18.23% Sb", "sub": "incl. 0.36m @ 68.1% Sb"}],
     "note": "Little Emma prospect. Downhole widths; true widths not confirmed. ASX, Jun and Oct 2026.",
     "say": "All thirty holes at Antimony Canyon are back. The best: one and a half metres at eighteen percent."},

    {"type": "big", "label": "The refinery", "title": "It now owns a *US refinery*",
     "value": 99.8, "suffix": "%", "dp": 1, "caption": "purity of the first antimony ingot from Del Sol, Nevada",
     "sub": "Purchase completed 30 Oct 2026. Permit: ~16,800 t of feed a year.",
     "say": "In October it took over a Nevada refinery that has made ninety-nine point eight percent pure antimony."},

    {"type": "stats", "label": "The numbers", "title": "A *big* share register",
     "items": [{"label": "Shares on issue", "value": 1.85, "suffix": "bn", "dp": 2, "note": "30 Oct 2026"},
               {"label": "New performance rights", "value": 804, "suffix": "m", "dp": 0, "note": "issued for Del Sol"},
               {"label": "Cash", "value": 19.5, "prefix": "A$", "suffix": "m", "dp": 1, "note": "30 Jun 2026", "highlight": True},
               {"label": "Quoted options", "value": 316, "suffix": "m", "dp": 0, "note": "expire Oct 2028"}],
     "say": "There are one point eight five billion shares, plus eight hundred million performance rights from that deal. June cash was nineteen and a half million."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Mar qtr 2027", "status": "Next up", "title": "Tennessee Mountain tungsten assays",
                "why": "First modern test of 1956 drill results"},
               {"when": "Pending", "title": "US Department of Energy award, up to US$18m",
                "why": "Selected for talks; funding isn't committed"},
               {"when": "Pending", "title": "Nasdaq listing (draft filed Sep 2026)",
                "why": "Would add a US market, if regulators approve"}],
     "say": "What could move it? Nevada tungsten assays are due early next year. A US Department of Energy award of up to eighteen million is being negotiated. And a Nasdaq listing is planned."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Peak sample 68.1% Sb", "Owns a permitted US refinery",
                                                 "In DoE funding talks"]},
     "against": {"title": "Working against it", "points": ["No JORC resource yet", "Best grades over narrow widths",
                                                          "1.85bn shares, plus rights"]},
     "say": "The catch: there's no resource yet, the richest grades are narrow, and that federal money isn't locked in."},
]

CAPTION = """American Tungsten & Antimony (ASX:AT4, formerly Trigg Minerals) explores for antimony at Antimony Canyon in Garfield County, Utah, and tungsten at Tennessee Mountain in Elko County, Nevada. On 30 Oct 2026 it completed its acquisition of the Del Sol refinery in Nevada.

What's interesting
• Little Emma drilling at Antimony Canyon: all 30 holes (1,970m) assayed. ACP26DD023: 1.49m @ 18.23% Sb from 28.35m, incl. 0.36m @ 68.1% Sb; ACP26DD026: 10.37m @ 3.98% Sb, incl. 4.57m @ 8.56% Sb (downhole widths)
• Del Sol produced antimony ingot at 99.8% purity in Sep 2026, from White Spar (Arizona) material; it is permitted for ~16,800 tonnes of feed a year
• Selected for negotiations on a US Department of Energy award of up to US$18m (ASCEND-Sb)

What's coming
• Tennessee Mountain: ~3,000m maiden diamond drilling runs to Dec 2026, assays expected in the Mar qtr 2027
• DoE award negotiations; selection isn't a funding commitment
• Proposed Nasdaq listing (draft Form F-1 submitted confidentially, Sep 2026), subject to SEC and Nasdaq approval
• Metso study on adding tungsten (APT) processing at Del Sol

What could go wrong
• No JORC mineral resource or reserve on any project yet
• The best grades are over short widths; one visually strong hole assayed well below expectations
• 1.85bn shares on issue, plus 804m performance rights for Del Sol and 316m quoted options, so dilution matters
• The White Spar mine purchase is still subject to conditions; refining, permits and funding all carry execution risk

Figures from ASX announcements and company releases to 9 Nov 2026. Cash is at 30 Jun 2026 (we couldn't verify the Sep quarter figures). No share price is shown because we couldn't verify a recent close. Map locations are approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in AT4. Do your own research.

#ASX #ASXstocks #antimony #criticalminerals #miningstocks #juniorminers #smallcaps #blackswanstocks"""

SOURCES = [
    "https://discoveryalert.com/asx-stock-news/mining/at4-american-tungsten-antimony-white-spar-results-october-2026/",  # 15 Oct 2026: Little Emma complete, 30 holes 1,970m all assayed; ACP26DD023 1.49m @ 18.23% Sb from 28.35m incl 0.79m @ 33.95% incl 0.36m @ 68.10% Sb from 29.05m; 0.1% Sb cut-off, downhole
    "https://smallcaps.com.au/article/american-tungsten-antimony-extends-antimony-canyon-system-with-high-grade-drill-hits",  # 5 Jun 2026: ACP26DD026 10.37m @ 3.98% Sb incl 4.57m @ 8.56% Sb; Antimony Canyon, Garfield County, Utah; ACP26DD002 assayed below visual; no resource
    "https://kalkinemedia.com/au/news/market-updates/american-tungsten-antimony-discovers-high-grade-antimony-in-utah",  # ACP26DD026 from 3.35m
    "https://kalkinemedia.com/au/news/announcements/american-tungsten-antimony-finalizes-del-sol-refinery-acquisition-achieves-998-purity-antimony-ingot-in-q3-2026",  # 30 Oct 2026: acquisition completed 30 Oct; 99.8% ingot, ASTM B237 Grade A; DoE up to US$18m ASCEND-Sb, selection isn't a funding commitment; draft F-1 Sep 2026, Nasdaq subject to approvals; Metso APT FEL1
    "https://kalkinemedia.com/au/news/announcements/american-tungsten-antimony-issues-8036-million-performance-rights-for-nexus-metals-and-del-sol-refinery-acquisition",  # 30 Oct 2026: 803,644,968 performance rights; 1,853,664,739 quoted shares; 315,700,065 quoted options exp 17 Oct 2028
    "https://www.miningweekly.com/article/american-tungsten-and-antimony-completes-acquisition-of-us-refinery-2026-10-30",  # White Spar still subject to conditions
    "https://kalkinemedia.com/au/news/announcements/american-tungsten-antimony-ltd-acquires-nevada-del-sol-refinery-to-boost-us-critical-metals-supply",  # 28 Jul 2026: permitted for 18,500 tons of feed a year (US short tons -> ~16,783 t)
    "https://www.investsmart.com.au/security/asx/at4/american-tungsten-and-antimony-ltd/announcements?page=2",  # Jun 2026 quarterly (31 Jul 2026): cash A$19.5m
    "https://www.investsmart.com.au/security/asx/at4/american-tungsten-and-antimony-ltd/financials",  # FY2026 cash A$19.49m
    "https://discoveryalert.com/asx-stock-news/mining/at4-american-tungsten-antimony-tennessee-mountain-drilling-november-2026/",  # 9 Nov 2026: Tennessee Mountain, Alder district, Elko County NV; ~3,000m to Dec 2026; assays Q1 2027; historic 1956 Union Carbide holes unverified
    "https://www.miningweekly.com/article/american-tungsten-subsidiary-engages-us-department-of-energy-for-potential-18m-funding-2026-08-20",  # DoE ASCEND, up to US$18m, negotiation
]
