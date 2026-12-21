"""Chilwa Minerals (ASX:CHW, Nasdaq:CHWM): the Nakombe niobium target near Lake Chilwa, southern Malawi, plus mineral sands."""

META = {
    "kind": "stock",
    "date": "2026-12-21",
    "ticker": "CHW",
    "company": "Chilwa Minerals",
    "commodity": "niobium",
    "asof": "Price: close 21 Dec 2026",
    "cover": ["Almost all *niobium*", "comes from one country"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:CHW  ·  Niobium  ·  Malawi",
     "title": "Almost all *niobium* comes from one country",
     "stat": {"value": 93, "suffix": "%", "dp": 0, "caption": "of 2025 mine supply was Brazil's (est.)"},
     "chips": [{"label": "Best hit", "text": "161m"},
               {"label": "Market value", "value": 47.2, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Next", "text": "Drilling, Jan"}],
     "say": "One country mines ninety-three percent of the world's niobium. In Malawi, an ASX explorer just drilled its best hit yet."},

    {"type": "map", "label": "The project", "title": "Southern *Malawi*",
     "region": [33.2, -16.9, 37.2, -13.6],
     "pins": [{"name": "Nakombe", "sub": "Near Lake Chilwa", "lat": -15.407, "lon": 35.522,
               "kind": "project", "side": "right"},
              {"name": "Blantyre", "lat": -15.786, "lon": 35.006, "kind": "town", "side": "left"},
              {"name": "Lilongwe", "sub": "Capital", "lat": -13.963, "lon": 33.774, "kind": "town", "side": "right"}],
     "links": [{"from": "Nakombe", "to": "Blantyre", "label": "~70 km"}],
     "say": "The metal goes mostly into stronger steel. Chilwa Minerals is drilling about seventy kilometres from Blantyre."},

    {"type": "intercept", "label": "The drilling", "title": "Its *thickest* niobium hit",
     "holes": [{"id": "MPYDD017", "from": 278, "width": 161, "depth": 440,
                "headline": "161m @ 0.36%", "sub": "niobium oxide from 278m"},
               {"id": "MPYDD019", "from": 115.5, "width": 40.6, "depth": 200,
                "headline": "40.6m @ 0.33%", "sub": "niobium oxide from 115.5m"}],
     "dip": 66,
     "note": "Downhole lengths; true widths unknown. ASX, 17 Dec 2026.",
     "say": "One hole ran a hundred and sixty-one metres, at zero point three six percent niobium oxide."},

    {"type": "bars", "label": "The grade", "title": "Far below Brazil, *near* Canada",
     "bars": [{"label": "Araxá, Brazil (mine)", "value": 2.5},
              {"label": "Luni, WA (resource)", "value": 1.0},
              {"label": "Niobec, Canada (mine)", "value": 0.41},
              {"label": "Nakombe (one drill hit)", "value": 0.36, "highlight": True}],
     "fmt": {"suffix": "%", "dp": 2},
     "note": "Niobium oxide grades. A drill hit isn't a resource, so this is context, not like for like.",
     "say": "Brazil's biggest mine averages two point five percent. Canada's Niobec mines grades nearer this."},

    {"type": "big", "label": "The money", "title": "Nearly out of cash, *then* a listing",
     "text": "A$5,000", "caption": "cash in the bank, 30 September 2026",
     "parts": [{"label": "US listing", "text": "~A$4.5m", "note": "net, received 5 Oct", "highlight": True},
               {"label": "Market value", "value": 47.2, "prefix": "A$", "suffix": "m", "dp": 1, "note": "close 21 Dec 2026"},
               {"label": "Share price", "value": 0.45, "prefix": "A$", "dp": 2, "note": "52 wks: 0.38 to 1.01"}],
     "say": "It ended September with five thousand dollars in the bank, days before a US listing brought in about four and a half million."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Week of 4 Jan 2027", "status": "Next up", "title": "Drilling restarts",
                "why": "Last two holes in the resource grid"},
               {"when": "By 31 Jan 2027", "title": "December quarter report",
                "why": "Shows how much listing cash is left"},
               {"when": "Under way", "title": "Metallurgy in South Africa",
                "why": "Tests if the niobium can be recovered"},
               {"when": "May to June 2027", "title": "First resource, targeted",
                "why": "Would put tonnes and grade on Nakombe"}],
     "say": "What could move it? Drilling restarts the week of January the fourth. Then the December quarterly, and a first resource targeted for May or June."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["161m hit, open at depth",
                                                 "Supply is dominated by one country",
                                                 "Also holds a 171.8Mt mineral sands resource"]},
     "against": {"title": "Working against it", "points": ["No resource at Nakombe yet",
                                                          "Niobium recovery still being tested",
                                                          "Auditor flagged going-concern doubt"]},
     "say": "The catch: no niobium resource yet, recovery is unproven, and its auditor has flagged funding doubt."},
]

CAPTION = """Chilwa Minerals (ASX:CHW, Nasdaq:CHWM) is exploring for niobium, rare earths and mineral sands around Lake Chilwa in southern Malawi. Niobium goes mostly into high-strength steel, and Brazil mined about 93% of it in 2025 (USGS estimate).

What's interesting
• Its best niobium hit so far at the Nakombe target: 161m at 0.36% niobium oxide from 278m (MPYDD017), open at depth, plus 40.6m at 0.33% from 115.5m (MPYDD019)
• For context, Brazil's Araxá averages about 2.5%, WA1's Luni resource in WA is 1.0%, and Canada's Niobec, mined underground since 1976, had a reserve grade of 0.41% in 2012. Nakombe's figure is one drill hit, not a resource
• Early mineralogy on one of three samples found the niobium mainly in pyrochlore, the main niobium ore mineral
• It also has a mineral sands resource of 171.8Mt at 3.44% heavy minerals across its Lake Chilwa deposits

What's coming
• Week of 4 January 2027: drilling restarts, with two holes left in the Nakombe resource grid
• By 31 January 2027: December quarter report
• Under way: metallurgical testing in South Africa
• May to June 2027: targeted first (Inferred) resource for Nakombe

What could go wrong
• No resource at Nakombe yet, and the company says there's no certainty drilling will lead to one. True widths are unknown
• Whether the niobium can be recovered economically isn't established
• Cash was A$5,000 at 30 September 2026. A Nasdaq listing then brought in about A$4.5m net on 5 October, used first to pay overdue creditors. The 2026 audit report flags material uncertainty about going concern, so more raising and dilution are possible
• Permitting, policy and currency risk in Malawi

Figures from ASX and SEC filings to 17 Dec 2026. Price: ASX close, 21 Dec 2026. Distances are straight-line and approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in CHW. Do your own research.

#ASX #ASXstocks #niobium #criticalminerals #Malawi #juniorminers #miningstocks #blackswanstocks"""

SOURCES = [
    "https://www.stocktitan.net/news/CHWM/chilwa-minerals-reports-161-meters-at-0-36-nb2o5-at-nakombe-2xg1gmnw5du7.html",  # company release 17 Dec 2026: MPYDD017 161.0m @ 0.36% Nb2O5 from 278m (hole 440m, dip -66); MPYDD019 40.6m @ 0.33% from 115.5m (hole 200m); true widths unknown; two grid holes from week of 4 Jan 2027; first Inferred MRE targeted May-June 2027; pyrochlore in 1 of 3 composites; metallurgy at LightDeepEarth, South Africa
    "https://discoveryalert.com/asx-stock-news/mining/chw-chilwa-minerals-nakombe-niobium-intercept-december-2026/",  # 17 Dec 2026: mineralisation to 439m, open at depth; 7,046m in 34 holes
    "https://www.stocktitan.net/sec-filings/CHWM/6-k-chilwa-minerals-ltd-current-report-foreign-issuer-b7be029691d6.html",  # Sep qtr 2026 report and Appendix 5B: cash A$5 thousand at 30 Sep 2026; US IPO net ~A$4.49m received 5 Oct 2026, used first to repay accrued creditors; going-concern material uncertainty in FY2026 audit; 171.8Mt @ 3.44% THM; 104.9m shares
    "https://www.sec.gov/Archives/edgar/data/2113605/000121390026127831/ea0314776-posam2_chilwa.htm",  # 9 Dec 2026 F-1 amendment: going-concern explanatory paragraph; cash plus proceeds expected to fund operations to 31 Jul 2027
    "https://cdn-api.markitdigital.com/apiman-gateway/ASX/asx-research/1.0/file/2924-03097602-6A1328446&v=undefined",  # ASX 5 Jun 2026: collar MPYDD017 770641E 8295054N, WGS84 UTM 36S (about -15.407, 35.522); ~69 km straight line from Blantyre
    "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-niobium.pdf",  # USGS 2026: 2025e mine production Brazil 104,000t of 112,000t (93%); mostly used in steel
    "https://announcements.asx.com.au/asxpdf/20260119/pdf/06vcjmyfq646nq.pdf",  # WA1 Resources, Jan 2026: Araxa average 2.5% Nb2O5 and ~80% of world supply; Luni 220Mt @ 1.0% Nb2O5; Niobec ~0.4%
    "https://www.sec.gov/Archives/edgar/data/0001203464/000119312514010943/d654919dex993.htm",  # IAMGOLD: Niobec underground mine operating since 1976; probable reserve 416.4Mt @ 0.41% Nb2O5 (31 Dec 2012)
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/chw/header",  # via quote.yml run 50737795151 -> data/quotes/CHW.json: close A$0.45 on 21 Dec 2026, 104.9m shares, mkt cap A$47.2m, 52 wks A$0.38 to A$1.01
]
