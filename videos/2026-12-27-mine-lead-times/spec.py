"""Sunday brief: why a new mine takes so long. S&P Global's lead-time research (discovery to production), where the years go, how much it varies by country, the Resolution Copper example, Australia's EPBC overhaul, and what a long wait means for explorers."""

META = {
    "kind": "macro",
    "date": "2026-12-27",
    "chip": "SUNDAY BRIEF",
    "cover_word": "WAIT",
    "commodity": "commodities",
    "topic": "How it works",
    "glyph": "yrs",
    "asof": "Sources to 26 Dec 2026",
    "cover": ["Why a new mine", "takes *so long*"],
}

SCENES = [
    {"type": "hook", "kicker": "Sunday brief  ·  How it works  ·  Lead times",
     "title": "New mines now take *nearly 18 years* from discovery.",
     "stat": {"value": 17.8, "suffix": " yrs", "dp": 1,
              "caption": "discovery to production, mines opened 2020 to 2024"},
     "chips": [{"label": "Opened", "text": "2020 to 2024"},
               {"label": "vs the 1990s", "text": "~3x"}],
     "say": "New mines now take nearly eighteen years from discovery."},

    {"type": "bars", "label": "Getting slower", "title": "Lead times have *tripled*",
     "bars": [{"label": "Mines opened in the 1990s", "value": 6, "fmt": {"prefix": "~", "dp": 0}},
              {"label": "Mines opened 2020 to 2024", "value": 17.8, "highlight": True},
              {"label": "20 projects still in studies", "value": 28, "fmt": {"dp": 0}}],
     "fmt": {"suffix": " yrs", "dp": 1},
     "note": "Average years from discovery to production. S&P Global Market Intelligence, Apr 2025. 1990s figure approximate.",
     "say": "Mines opened in the nineties took about six years. Twenty projects still in studies now average twenty-eight."},

    {"type": "timeline", "label": "Where the years go", "title": "Five *slow* steps",
     "events": [{"when": "Step 1", "text": "Discovery and drilling", "done": True},
                {"when": "Step 2", "text": "Resource estimate"},
                {"when": "Step 3", "text": "Studies: scoping to feasibility"},
                {"when": "Step 4", "text": "Approvals and permits"},
                {"when": "Step 5", "text": "Funding, then construction"}],
     "say": "The years go into exploration, studies, permits and funding. Most juniors we cover sit in the middle."},

    {"type": "bars", "label": "Where you dig", "title": "Some countries are *far* slower",
     "bars": [{"label": "Zambia", "value": 34},
              {"label": "United States", "value": 29, "highlight": True},
              {"label": "Canada", "value": 27}],
     "fmt": {"suffix": " yrs", "dp": 0},
     "note": "Critical minerals mines, discovery to production. S&P Global for the US NMA, Jul 2024. Undeveloped mines assumed to start in 2030.",
     "say": "Where you dig matters. For critical minerals mines, the United States averaged twenty-nine years, Canada twenty-seven, Zambia thirty-four."},

    {"type": "big", "label": "The long one", "title": "Resolution Copper, *Arizona*",
     "value": 35, "suffix": " yrs", "dp": 0,
     "caption": "discovery to production if it starts in the mid-2030s",
     "parts": [{"label": "Permit delays", "text": "Up to 5 yrs", "note": "added to a start date"},
               {"label": "Loma Larga, Ecuador", "text": "4 months", "note": "licence issued, then revoked", "highlight": True}],
     "say": "Resolution Copper in Arizona may not start until the mid-2030s. That's about thirty-five years from discovery."},

    {"type": "stats", "label": "Closer to home", "title": "Australia *rewrote* its approval law",
     "items": [{"label": "EPBC reforms passed", "text": "Nov 2025", "note": "final sitting week of 2025"},
               {"label": "New regulator", "text": "National EPA", "highlight": True},
               {"label": "New pathway", "text": "Streamlined", "note": "assessment, not for fossil fuels"},
               {"label": "Forest exemption ends", "text": "1 Jul 2027", "note": "regional forest agreements"}],
     "say": "Australia overhauled its national environment law in late 2025, adding a federal EPA and a streamlined assessment pathway."},

    {"type": "versus", "label": "Both sides", "title": "Time *cuts both ways*",
     "for": {"title": "Scarcity", "points": ["Fewer new mines reach production",
                                            "Approved projects are rarer",
                                            "Reforms aim to cut the wait"]},
     "against": {"title": "Cost", "points": ["Years of cash burn, then raises",
                                            "More dilution while you wait",
                                            "Dates slip, licences get challenged"]},
     "say": "For explorers, time cuts both ways. Slow approvals mean fewer new mines. But every extra year burns cash, and dates slip."},
]

CAPTION = """Sunday brief: why a new mine takes so long. The gap between finding a deposit and producing from it has roughly tripled since the 1990s, and it shapes every junior miner's story.

What's interesting
• S&P Global Market Intelligence: mines that began production from 2020 to 2024 averaged 17.8 years from discovery, nearly three times the 1990s. Twenty projects still in feasibility studies average 28 years
• A wider S&P study of 232 assets (Jul 2026) found an average of 16 years, 14 for operating mines and nearly 30 for those still in studies. Permitting delays can push a start date back by up to five years
• Country matters: for critical minerals mines, S&P's 2024 study for the US National Mining Association put the average at 34 years in Zambia, 29 in the United States and 27 in Canada (undeveloped mines assumed to start in 2030)
• Resolution Copper (Arizona) may slip to the mid-2030s, about 35 years from discovery. Ecuador revoked Loma Larga's environmental licence in October 2025, four months after it was issued
• Australia passed its EPBC Act overhaul in the final sitting week of 2025: a National Environmental Protection Agency, new assessment pathways including a streamlined assessment (not open to fossil fuel projects), and national environmental standards to follow. The regional forest agreement exemption ends on 1 July 2027

What could go wrong
• Every extra year is more cash spent before any revenue, usually funded by issuing shares
• Timetables slip, and approvals can be challenged or revoked
• Reforms take time to bed in, and their effect on approval times isn't known yet

Sources: S&P Global Market Intelligence (Apr 2025, Jul 2026); S&P Global for the National Mining Association (Jul 2024); Pinsent Masons; Environmental Defenders Office. Figures to 26 Dec 2026.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. Do your own research.

#ASX #ASXstocks #mining #miningstocks #juniorminers #criticalminerals #blackswanstocks"""

SOURCES = [
    "https://www.spglobal.com/market-intelligence/en/news-insights/research/from-6years-to-18years-the-increasing-trend-of-mine-lead-times",  # S&P Global MI (P. Manalo, 11 Apr 2025): average lead time 17.8 years for mines that became operational 2020-2024, "nearly three times longer" than mines starting 1990-1999 (headline "From 6 years to 18 years"); 20 non-operating mines in feasibility studies average 28 years, "nearly five times the lead time observed in the 1990s"
    "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/07/mine-permitting-delays-discovery-to-production-timeline",  # S&P Global MI (8 Jul 2026): 232 assets discovered and brought into production 1990-2025, average 16 years; operating 14 years; non-operating nearly 30 years; permitting delays can push a start back "by up to 5 years"; Resolution may slip to the mid-2030s, "a 35-year timeline from discovery to production"; Loma Larga environmental license "revoked in October 2025", four months after it was issued
    "https://press.spglobal.com/2024-07-18-United-States-Ranks-Next-to-Last-in-Development-Time-for-New-Mines-that-Produce-Critical-Minerals-for-Energy-Transition,-S-P-Global-Finds",  # S&P Global for NMA (18 Jul 2024): 268 critical minerals mines; US 29 years, Zambia 34, Canada 27; non-operating mines assumed to start up in 2030
    "https://www.pinsentmasons.com/out-law/analysis/epbc-act-passes",  # EPBC reforms passed on the final sitting day of parliament in 2025; National Environmental Protection Agency immediately; new assessment pathways incl. streamlined assessment after six months; fossil fuel actions excluded from streamlined assessment
    "https://www.edo.org.au/2025/11/28/historic-environment-reforms-what-happened-in-parliament-and-what-comes-next/",  # EDO (28 Nov 2025): bills passed in the final sitting week for 2025; National EPA; RFA exemption ends 1 July 2027; fossil fuels excluded from the streamlined pathway
]
