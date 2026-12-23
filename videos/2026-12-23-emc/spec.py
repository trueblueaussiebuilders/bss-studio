"""Everest Metals (ASX:EMC): the Mt Edon rubidium project near Paynes Find, WA, plus Mt Dimer and Revere gold."""

META = {
    "kind": "stock",
    "date": "2026-12-23",
    "ticker": "EMC",
    "company": "Everest Metals",
    "commodity": "rubidium",
    "asof": "Price: close 23 Dec 2026",
    "cover": ["Nobody reported", "mining *rubidium*"],
}

SCENES = [
    {"type": "hook", "kicker": "ASX:EMC  ·  Rubidium  ·  WA",
     "title": "Nobody reported mining *rubidium* last year",
     "stat": {"value": 700, "prefix": "US$", "suffix": "/kg", "dp": 0,
              "caption": "price assumed in its study (no public benchmark)"},
     "chips": [{"label": "Resource", "text": "4.3Mt"},
               {"label": "Market value", "value": 20.0, "prefix": "A$", "suffix": "m", "dp": 1},
               {"label": "Next", "text": "Approval, Q1"}],
     "say": "Nobody reported mining rubidium last year. One WA study prices it at seven hundred US dollars a kilo."},

    {"type": "map", "label": "The project", "title": "Mt Edon, *Mid West* WA",
     "region": [113.6, -32.6, 120.8, -27.4],
     "pins": [{"name": "Mt Edon", "sub": "~5 km SW of Paynes Find", "lat": -29.29, "lon": 117.64,
               "kind": "project", "side": "right"},
              {"name": "Geraldton", "sub": "Plant site considered", "lat": -28.776, "lon": 114.615,
               "kind": "town", "side": "right"},
              {"name": "Perth", "lat": -31.953, "lon": 115.857, "kind": "town", "side": "right"}],
     "links": [{"from": "Mt Edon", "to": "Perth", "label": "~340 km"}],
     "say": "It's used in GPS atomic clocks. Everest Metals plans to mine it near Paynes Find, WA."},

    {"type": "big", "label": "The money", "title": "A small company, a *big* plan",
     "text": "~A$4.1m", "caption": "cash in the bank, 30 September 2026",
     "parts": [{"label": "Market value", "value": 20.0, "prefix": "A$", "suffix": "m", "dp": 1, "note": "close 23 Dec 2026", "highlight": True},
               {"label": "Share price", "value": 0.074, "prefix": "A$", "dp": 3, "note": "52 wks: 0.06 to 0.19"},
               {"label": "Mt Edon stake", "text": "51%", "note": "option to earn 100%"}],
     "say": "Everest is valued at about twenty million dollars, with about four million in cash."},

    {"type": "stats", "label": "The study", "title": "What the *scoping study* plans",
     "items": [{"label": "Resource", "text": "4.3Mt", "note": "0.23% Rb oxide, 63% Indicated"},
               {"label": "Output", "text": "200t", "note": "rubidium chloride a year", "highlight": True},
               {"label": "Upfront capex", "text": "~A$106m", "note": "plus ~A$51m working capital"},
               {"label": "Mine life", "text": "16 yrs", "note": "study, 15 Dec 2026"}],
     "say": "Its scoping study plans two hundred tonnes of rubidium chloride a year, for a hundred and six million upfront."},

    {"type": "bars", "label": "The price risk", "title": "The value *hangs* on one price",
     "bars": [{"label": "US$600/kg", "value": 724},
              {"label": "US$650/kg", "value": 855},
              {"label": "US$700/kg (base case)", "value": 986, "highlight": True},
              {"label": "US$750/kg", "value": 1117}],
     "fmt": {"prefix": "A$", "suffix": "m", "dp": 0},
     "note": "Study pre-tax NPV (7%) by rubidium chloride price. Scoping level, accuracy +50%/-35%.",
     "say": "There's no public price to check against. At six hundred dollars, the study's value falls about a quarter."},

    {"type": "catalysts", "label": "What's next", "title": "What could *move* it",
     "items": [{"when": "Jan 2027 (indicative)", "status": "Next up", "title": "Mt Dimer ore milled at Edna May",
                "why": "First gold from its stockpile through a mill"},
               {"when": "Feb 2027", "title": "Revere gold resource update",
                "why": "Its other project, ~261koz so far"},
               {"when": "Q1 2027 (indicative)", "title": "Mt Edon mining proposal decision",
                "why": "A key WA approval to start work on site"},
               {"when": "Q3 2027 (indicative)", "title": "Pilot plant development",
                "why": "First test of its extraction beyond the lab"}],
     "say": "What could move it? Mt Dimer gold is slated for a mill in January. A key Mt Edon approval is expected early next year, then a pilot plant."},

    {"type": "versus", "label": "Both sides", "title": "The *honest* scorecard",
     "for": {"title": "Going for it", "points": ["Mining lease and key permits granted",
                                                 "Study production uses Indicated only",
                                                 "Gold mined under a non-dilutive deal"]},
     "against": {"title": "Working against it", "points": ["Extraction proven only at bench scale",
                                                          "No public price, no sales deals",
                                                          "~A$106m capex against ~A$4.1m cash"]},
     "say": "Against it: extraction is only proven at bench scale, there are no sales deals, and building it needs far more money."},
]

CAPTION = """Everest Metals (ASX:EMC) wants to start Australia's first rubidium industry at Mt Edon, about 5 km south-west of Paynes Find, WA. Rubidium goes into specialty glass and the atomic clocks used for GPS timing. The USGS says no rubidium production was reported anywhere in 2025.

What's interesting
• A Dec 2026 scoping study plans 200t a year of rubidium chloride over 16 years for about A$106m upfront. Pre-tax NPV (7%) A$986m at an assumed US$700/kg, from Indicated resources only
• Resource: 4.3Mt at 0.23% rubidium oxide, 63% Indicated. Mining lease and key permits granted
• Gold too: Mt Dimer ore is mined under a non-dilutive right-to-mine deal, and Revere has about 260,780oz

What's coming
• Jan 2027 (indicative): Mt Dimer ore processed at Edna May
• Feb 2027: Revere resource update
• Q1 2027 (indicative): Mt Edon mining proposal decision
• Q3 2027 (indicative): pilot plant development

What could go wrong
• No published rubidium chloride price and no sales deals. At US$600/kg the study's pre-tax NPV is A$724m
• Extraction only tested at bench and batch scale
• Scoping level (+50%/-35%), no decision to build. About A$106m to fund against about A$4.1m cash at 30 Sep, so more raising and dilution are possible
• Everest holds 51% of the Mt Edon lease, with an option to earn 100%

Figures from ASX announcements to 22 Dec 2026 and USGS. Price: ASX close, 23 Dec 2026. Distances straight-line, approximate.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. We hold no position in EMC. Do your own research.

#ASX #ASXstocks #rubidium #criticalminerals #WesternAustralia #juniorminers #miningstocks #blackswanstocks"""

SOURCES = [
    "https://www.marketindex.com.au/asx/emc/announcements/mt-edon-critical-minerals-project-scoping-study-6A1360501",  # ASX 15 Dec 2026, Mt Edon Critical Minerals Project Scoping Study (41 pages)
    "https://discoveryalert.com/asx-stock-news/mining/emc-everest-metals-mt-edon-rubidium-scoping-study-december-2026/",  # summary of the 15 Dec study: pre-tax NPV7 A$986m, post-tax A$672m, IRR ~74%, capex A$105.5m, WC ~A$51m, 200tpa RbCl, 16 yrs, US$700/kg base; sensitivity US$600 A$724m / 650 A$855m / 750 A$1,117m; production target 100% Indicated; AACE Class 5 +50/-35%; no offtake, no published benchmark; DRE bench/batch only; ML, NVCP, groundwater licence granted; M59/714 EMC 51% / Entelechy 49% with option to 100%, expires 26 Oct 2030; MDCP approval expected early 2027; pilot 2027; Geraldton-Narngulu considered for processing
    "https://discoveryalert.com/asx-stock-news/mining/emc-everest-metals-corporation-2026-achievements-review-december-2026/",  # ASX 22 Dec 2026 year review: Edna May processing Jan 2027 (indicative); Revere MRE update Feb 2027; Revere scoping Q1 CY2027; Mt Edon MDCP decision Q1 2027 (indicative); pilot plant development Q3 2027 (indicative); Revere 15.0Mt @ 0.54 g/t, ~260,780oz
    "https://kalkinemedia.com/au/news/announcements/everest-metals-reports-first-260780oz-gold-resource-at-revere-and-mt-edon-resource-expands-20-to-43mt",  # June qtr 2026: Mt Edon 4.3Mt @ 0.23% Rb2O, 0.10% Li2O, 63% Indicated
    "https://www.investsmart.com.au/investment-tools/shares/asx-price-sensitive-announcements/asx-emc/2596899",  # Sep qtr 2026 activities report (29 Oct 2026): cash about A$4.1m at 30 Sep 2026; >142,000t ROM at Mt Dimer; non-dilutive Right to Mine Agreement with MEGA Resources and Bain
    "https://businessnews.com.au/article/Everest-sniffs-world-class-rubidium-hits-at-Mt-Edon",  # Mt Edon about 5 km south-west of Paynes Find (pin approx. -29.29, 117.64); straight-line ~300 km to Geraldton
    "https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rubidium.pdf",  # USGS MCS 2026: no rubidium production reported globally in 2025; uses incl. atomic clocks for GPS/telecom; refined compounds mainly China, Germany, Russia (est.)
    "https://asx.api.markitdigital.com/asx-research/1.0/companies/emc/header",  # via quote.yml run 51259319913 -> data/quotes/EMC.json: close A$0.074 on 23 Dec 2026, 270.7m shares, mkt cap A$20.0m, 52 wks A$0.06 to A$0.19
]
