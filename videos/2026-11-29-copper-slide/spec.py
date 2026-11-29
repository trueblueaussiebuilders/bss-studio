"""Sunday brief: LME copper fell about a fifth from its September record by 25 Nov 2026. Why, the physical-market signal pulling the other way, and what to watch."""

META = {
    "kind": "macro",
    "date": "2026-11-29",
    "chip": "SUNDAY BRIEF",
    "cover_word": "COPPER",
    "commodity": "copper",
    "asof": "LME prices to 25 Nov 2026",
    "cover": ["Copper lost *a fifth*", "in eleven weeks"],
}

SCENES = [
    {"type": "hook", "kicker": "Sunday brief  ·  Copper  ·  The AI selloff",
     "title": "Copper lost *a fifth* of its value in eleven weeks",
     "stat": {"value": 21, "prefix": "-", "suffix": "%", "dp": 0, "caption": "LME copper, 10 Sep record to 25 Nov"},
     "chips": [{"label": "LME, 25 Nov", "value": 11738, "prefix": "US$", "suffix": "/t", "dp": 0},
               {"label": "Record, 10 Sep", "text": "~US$14,875/t"},
               {"label": "Fed decision", "text": "9 Dec (US)"}],
     "say": "Copper lost a fifth of its value in eleven weeks."},

    {"type": "bars", "label": "The fall", "title": "From record to *an eight-month low*",
     "bars": [{"label": "Record, 10 Sep 2026 (approx.)", "value": 14875},
              {"label": "18 Nov 2026", "value": 12763},
              {"label": "25 Nov 2026", "value": 11738, "highlight": True}],
     "fmt": {"prefix": "US$", "suffix": "/t", "dp": 0},
     "note": "LME three-month copper, US$ per tonne. Latin Times; The Private Banker; Wisevoter (The Edge).",
     "say": "In September it hit a record near fourteen thousand nine hundred US dollars a tonne. By late November, it was under eleven thousand eight hundred."},

    {"type": "list", "label": "Why it fell", "title": "Four *pressures* at once",
     "items": ["Doubts over AI and data-centre spending",
               "Bets on a US rate hike, and a strong US dollar",
               "Softer demand in China",
               "US tariff fears fading"],
     "say": "Why? Doubts about the AI boom, since data centres use lots of copper. Bets on a US rate hike. Softer demand in China."},

    {"type": "big", "label": "The miners", "title": "Copper stocks *felt it*",
     "value": 141, "prefix": "US$", "suffix": "bn", "dp": 0,
     "caption": "market value lost by 11 major copper miners in a month",
     "sub": "To 19 Nov 2026. Freeport down ~20%, Ivanhoe ~30%. Latin Times.",
     "say": "Big copper miners lost a hundred and forty-one billion US dollars in a month."},

    {"type": "stats", "label": "The other signal", "title": "Physical copper still looks *tight*",
     "items": [{"label": "China import premium", "text": "~US$500/t", "note": "a record, mid Nov", "highlight": True},
               {"label": "Shanghai warehouse stocks", "text": "< 1 day", "note": "of Chinese use"},
               {"label": "US price vs London", "text": "Discount", "note": "was a premium"},
               {"label": "Exchange stocks held in US", "text": "> 90%", "note": "of LME + CME total"}],
     "say": "But real copper looks tight. Chinese buyers paid a record premium, and Shanghai's warehouses held less than a day's use."},

    {"type": "catalysts", "label": "What to watch", "title": "What could *move* it next",
     "items": [{"when": "9 Dec 2026 (US)", "status": "Next up", "title": "Fed rate decision",
                "why": "A hike lifts the US dollar and borrowing costs"},
               {"when": "From Jan 2027", "title": "US tariff decision",
                "why": "Decides whether copper flows back into the US"},
               {"when": "By 31 Jan 2027", "title": "December quarter reports",
                "why": "First costs and sales at lower prices"}],
     "say": "What to watch: the Fed on the ninth of December. A US tariff call, possibly in January. Then quarterly reports from copper miners."},

    {"type": "versus", "label": "Both sides", "title": "Two *signals* at once",
     "for": {"title": "Holding it up", "points": ["Record premiums paid in China",
                                                 "Shanghai stocks under a day's use",
                                                 "ING: mostly a financial-market move"]},
     "against": {"title": "Weighing on it", "points": ["AI spending doubts",
                                                      "US rate hike bets, strong dollar",
                                                      "Softer Chinese demand"]},
     "say": "The catch for explorers: if prices stay lower, drilling money gets harder to raise."},
]

CAPTION = """Sunday brief: LME copper fell about 20% from its September record to an eight-month low this week. Here's what's behind the slide, why the physical market is sending the opposite signal, and what to watch.

What's interesting
• LME three-month copper hit a record of about US$14,875/t on 10 September 2026 (Latin Times). It fell to US$12,763/t on 18 November and US$11,738/t on 25 November, about 21% below the record
• Reasons cited: doubts over AI and data-centre spending, bets on a US rate hike in December, a US dollar near a 19-month high, softer demand in China, and fading fears of US copper tariffs
• Eleven major copper-exposed miners lost a combined US$141bn in market value over the month to 19 November (Latin Times)
• Physical signals point the other way: China's Yangshan import premium hit a record of around US$500/t, Shanghai warehouse stocks fell to less than a day of Chinese use, and the US price premium over London flipped to a discount (investingLive)
• ING called the weakness largely a financial-market story rather than a broad deterioration in copper fundamentals
• Copper bounced late in the week on Friday 27 November

What's coming
• US Federal Reserve rate decision, 9 December 2026 (US time)
• A US tariff decision that could take effect as early as January 2027
• December quarter reports from ASX copper producers and explorers, due by 31 January 2027

What could go wrong
• Further cuts to AI and data-centre spending plans
• Higher US rates and a stronger US dollar
• Weaker Chinese demand
• For explorers, a lower copper price can make raising money harder

Figures from industry and news sources to 25 Nov 2026. Prices move daily.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. Do your own research.

#ASX #copper #commodities #miningstocks #criticalminerals #juniorminers #blackswanstocks"""

SOURCES = [
    "https://www.latintimes.com/copper-plunges-ai-trade-peru-mining-pipeline-601563",  # 19 Nov 2026: LME record ~US$14,875/t on 10 Sep; 11 copper miners lost US$141bn in a month; Ivanhoe -30%, Southern Copper -22%, Freeport -20%; dollar near 19-month high; tariff could take effect as early as Jan 2027
    "https://leprivatebanker.com/2026/11/20/copper-slides-about-14-from-its-september-record-as-the-ai-selloff-spreads-into-industrial-metals/",  # 20 Nov 2026: LME 3M fell 3.6% to US$12,763/t on 18 Nov; strong dollar, Fed hike bets, data-centre doubts; China Oct data soft
    "https://leprivatebanker.com/2026/11/25/copper-slides-to-the-edge-of-a-bear-market-as-the-ai-selloff-spreads-from-chips-to-industrial-metals/",  # 25 Nov 2026: LME fell >5% on Tue 24 Nov to lowest since 23 Mar, ~20% below Sep record; Fed expected to hike in Dec; China demand softening
    "https://wisevoter.com/world/2026/11/25/copper-aluminium-tin-prices-fall-lme",  # 25 Nov 2026 (The Edge): three-month copper fell 0.7% to US$11,738/t; quarter-point Fed hike fully priced
    "https://investinglive.com/commodities/copper-sends-two-signals-a-20-slide-on-the-lme-record-premiums-in-china/",  # ~20% slide; Yangshan premium record ~US$500/t; Shanghai stocks < 1 day of Chinese consumption; US premium over London flipped to a discount; ING: financial market story
    "https://tradingeconomics.com/commodity/copper",  # 27 Nov 2026: copper rebounded ~3% from 11-month lows
    "https://thriveinmarkets.com/es/calendar/indicator/fomc/",  # next FOMC decision Wed 9 Dec 2026
]
