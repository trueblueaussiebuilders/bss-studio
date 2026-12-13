"""Sunday brief: how a capital raise works. Placements, share purchase plans and entitlement offers, the ASX limits, the dilution maths, five real raises from miners we've covered, and the warning sign in the quarterly cash report."""

META = {
    "kind": "macro",
    "date": "2026-12-13",
    "chip": "SUNDAY BRIEF",
    "cover_word": "RAISE",
    "commodity": "commodities",
    "topic": "How it works",
    "glyph": "A$",
    "asof": "Sources to 12 Dec 2026",
    "cover": ["How a *capital raise*", "really works"],
}

SCENES = [
    {"type": "hook", "kicker": "Sunday brief  ·  How it works  ·  Capital raises",
     "title": "Most explorers *earn nothing*. So they issue new shares.",
     "stat": {"value": 25, "suffix": "%", "dp": 0, "caption": "new shares a year a small ASX miner can place"},
     "chips": [{"label": "Fastest", "text": "Placement"},
               {"label": "Small holders", "text": "SPP"},
               {"label": "Every holder", "text": "Entitlement"}],
     "say": "Most explorers earn nothing. So they issue new shares."},

    {"type": "list", "label": "Three ways", "title": "How a miner *raises* money",
     "items": ["Placement: new shares to big investors, fast",
               "Share purchase plan: holders apply for up to A$30,000",
               "Entitlement offer: every holder offered shares pro rata"],
     "say": "Three main ways. A placement sells shares to big investors, fast. A share purchase plan lets holders apply for up to thirty thousand dollars. An entitlement offer covers every holder, pro rata."},

    {"type": "stats", "label": "The limits", "title": "The ASX *caps* placements",
     "items": [{"label": "Rule 7.1, any company", "text": "15%", "note": "of shares, per 12 months", "highlight": True},
               {"label": "Rule 7.1A, under A$300m", "text": "+10%", "note": "with an AGM vote"},
               {"label": "7.1A price floor", "text": "75%", "note": "of 15-day average price"},
               {"label": "Entitlement offers", "text": "Exempt", "note": "outside these limits"}],
     "say": "ASX rules cap placements at fifteen percent of shares a year. Companies under three hundred million can add ten percent, with holder approval."},

    {"type": "big", "label": "Dilution maths", "title": "Your slice *shrinks*",
     "value": 20, "prefix": "-", "suffix": "%", "dp": 0,
     "caption": "your share of the company after a 25% share issue, if you sit out",
     "parts": [{"label": "Before", "text": "1.0%", "note": "of 100m shares"},
               {"label": "New shares", "text": "25m", "note": "sold to others"},
               {"label": "After", "text": "0.8%", "note": "of 125m shares", "highlight": True}],
     "say": "The catch: issue twenty-five percent more shares, and anyone who doesn't take part owns a fifth less."},

    {"type": "bars", "label": "Real raises", "title": "Five miners, *five raises*",
     "bars": [{"label": "Andean Silver (ASL), Sep", "value": 40, "highlight": True},
              {"label": "Alligator Energy (AGE), Aug", "value": 15},
              {"label": "QMines (QML), Nov", "value": 5.5},
              {"label": "Iltani Resources (ILT), Oct", "value": 4.6},
              {"label": "Lithium Plus (LPM), Nov", "value": 1.66}],
     "fmt": {"prefix": "A$", "suffix": "m", "dp": 1},
     "note": "Placements in 2026, from ASX announcements and company releases.",
     "say": "Five miners we've covered raised between one point seven and forty million dollars since August."},

    {"type": "big", "label": "The warning sign", "title": "Check the *quarterly* cash report",
     "value": 2, "suffix": " quarters", "dp": 0,
     "caption": "of funding left: below this, a company has to explain its plan",
     "sub": "ASX Appendix 5B, items 8.7 and 8.8: whether it plans to raise cash, and how likely that is to succeed.",
     "say": "The warning sign: below two quarters of funding, a company has to explain how it'll keep going."},

    {"type": "versus", "label": "Both sides", "title": "What a raise *does*",
     "for": {"title": "It can", "points": ["Pay for drilling and studies",
                                          "Bring in strategic holders",
                                          "Give small holders a turn (SPP)"]},
     "against": {"title": "It costs", "points": ["A smaller slice if you sit out",
                                                "Can be priced below market",
                                                "Repeat raises add up"]},
     "say": "A raise keeps the drills turning. The cost is a smaller slice for anyone who sits it out."},
]

CAPTION = """Sunday brief: how a capital raise works. Most ASX explorers have no revenue, so drilling and studies are paid for by issuing new shares.

What's interesting
• Three main ways: a placement (new shares to institutional and sophisticated investors, fast), a share purchase plan (each holder can apply for up to A$30,000 in any 12 months under ASIC's instrument) and a pro rata entitlement offer
• ASX Listing Rule 7.1: up to 15% of shares in any 12 months without holder approval
• Listing Rule 7.1A: companies under A$300m (and outside the S&P/ASX 300) can issue another 10% if holders approve it at the AGM, priced no lower than 75% of the 15-day VWAP
• Pro rata entitlement offers sit outside these limits
• Dilution maths: after a 25% share issue, a holder who doesn't take part owns a fifth less (1.0% of 100m shares becomes 0.8% of 125m)
• 2026 placements from miners we've covered: Andean Silver A$40m (Sep), Alligator Energy A$15m (Aug), QMines A$5.5m (Nov), Iltani A$4.6m (Oct), Lithium Plus A$1.66m (Nov)

What to watch
• December quarter cash reports (Appendix 5B). Under two quarters of funding (item 8.7), a company has to say whether it plans to raise cash and how likely that is to succeed (item 8.8)

What could go wrong
• Holders who don't take part are diluted
• Placements can be priced below the market
• Explorers often raise more than once before any revenue

Sources: ASX Listing Rules Ch 7; ASX Appendix 5B; ASIC Instrument 2019/547; company ASX announcements. Figures to 12 Dec 2026.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. Do your own research.

#ASX #ASXstocks #mining #miningstocks #juniorminers #capitalraising #blackswanstocks"""

SOURCES = [
    "https://www.asx.com.au/content/dam/asx/listings-compliance/asx-listing-rules-compliance-course/module-3-issue-of-equity-securities.pdf",  # LR 7.1: 15% of fully paid ordinary capital in any 12 months without holder approval; LR 7.1A: extra 10% for entities with market cap < $300m and not in S&P/ASX 300, approved by special resolution at the AGM, issue price not less than 75% of the 15-trading-day VWAP; LR 7.2 exception 1: pro rata issues fall outside 7.1/7.1A
    "https://asic.gov.au/about-asic/news-centre/find-a-media-release/2019-releases/19-233mr-asic-remakes-sunsetting-class-order-facilitating-the-offer-of-share-and-interest-purchase-plans/",  # ASIC Corporations (Share and Interest Purchase Plans) Instrument 2019/547: limit per registered holder in a 12-month period raised from $15,000 to $30,000
    "https://asx.com.au/documents/regulation/appendix-5b-01-12-19.pdf",  # Appendix 5B items 8.6-8.8: estimated quarters of funding available = total available funding / relevant outgoings; if below 2, answer whether it will raise further cash, how likely, and whether it expects to continue operations
    "https://mining.com.au/andean-extends-mineralisation-drilling/",  # Andean Silver (ASL): A$40m placement, Sep 2026 (as used in 2026-11-25-asl)
    "https://www.marketopen.com.au/alligator-energy-asx-age-raises-a-15m-placement-and-launches-a-3m-share-purchase-plan",  # Alligator Energy (AGE): A$15m placement at 4.5c plus A$3m SPP, Aug 2026 (as used in 2026-11-18-age)
    "https://discoveryalert.com/asx-stock-news/mining/qml-qmines-mt-chalmers-placement-november-2026/",  # QMines (QML): A$5.5m placement at 5.2c, 3 Nov 2026
    "https://smallcaps.com.au/article/iltani-resources-advances-orient-project-with-high-grade-drilling-and-ore-sorting",  # Iltani Resources (ILT): A$4.6m placement at A$0.39, Oct 2026; QIC critical minerals fund A$1.5m
    "https://www.investsmart.com.au/investment-tools/shares/asx-price-sensitive-announcements/asx-lpm/2599321",  # Lithium Plus Minerals (LPM): A$1.6575m placement at A$0.10, 2 Nov 2026; SPP up to A$1.0m
]
