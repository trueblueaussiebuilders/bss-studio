"""Sunday brief: what a JORC resource is. The three confidence levels, the hard rules between a resource and an ore reserve, who signs it off, and the new code in the works."""

META = {
    "kind": "macro",
    "date": "2026-12-06",
    "chip": "SUNDAY BRIEF",
    "cover_word": "JORC",
    "commodity": "commodities",
    "asof": "Sources to 5 Dec 2026",
    "cover": ["How *sure* is a", "mine's resource?"],
}

SCENES = [
    {"type": "hook", "kicker": "Sunday brief  ·  How to read  ·  JORC resources",
     "title": "A miner's biggest number often carries *the least* certainty",
     "stat": {"value": 61, "suffix": "%", "dp": 0, "caption": "of one ASX tin resource is Inferred"},
     "chips": [{"label": "Lowest confidence", "text": "Inferred"},
               {"label": "Middle", "text": "Indicated"},
               {"label": "Highest", "text": "Measured"}],
     "say": "A miner's biggest number often carries the least certainty."},

    {"type": "list", "label": "The ladder", "title": "Five rungs, *one* code",
     "items": ["Exploration target: a range, not a resource",
               "Inferred: the lowest confidence",
               "Indicated: enough to plan a mine",
               "Measured: the highest confidence",
               "Ore reserve: the economically mineable part"],
     "say": "Under Australia's JORC Code, a resource has three levels of confidence: Inferred, Indicated and Measured. An exploration target sits below them, and isn't a resource at all."},

    {"type": "bars", "label": "A real example", "title": "Most of this one is *Inferred*",
     "bars": [{"label": "Inferred", "value": 19.9, "highlight": True},
              {"label": "Indicated + Measured", "value": 12.8}],
     "fmt": {"suffix": "Mt", "dp": 1},
     "callout": {"text": "61%", "caption": "of tonnes Inferred"},
     "note": "Sky Metals (ASX:SKY), Tallebung resource, Jul 2026: 32.7Mt in total.",
     "say": "Take Sky Metals' tin resource. Sixty-one percent of its tonnes are Inferred, the least certain level."},

    {"type": "list", "label": "The hard rules", "title": "What the code *won't* allow",
     "items": ["Inferred can never become an ore reserve",
               "A Proved reserve comes only from Measured",
               "Indicated can't jump straight to Proved",
               "A resource needs reasonable prospects of extraction"],
     "say": "The rules are strict. Inferred tonnes can never become an ore reserve, and a Proved reserve comes only from Measured."},

    {"type": "big", "label": "Who signs it", "title": "A named *Competent Person*",
     "value": 5, "suffix": " years", "dp": 0,
     "caption": "minimum relevant experience to sign off",
     "sub": "A member of AusIMM, AIG or a recognised professional body. JORC Code 2012, Clause 11.",
     "say": "Every estimate is signed off by a competent person, with at least five years of relevant experience."},

    {"type": "timeline", "label": "What's changing", "title": "A new code is *coming*",
     "events": [{"when": "2012", "text": "Current JORC Code edition", "done": True},
                {"when": "Aug 2024", "text": "Draft new code released for comment", "done": True},
                {"when": "Mar 2026", "text": "Provisional code being finalised", "done": True},
                {"when": "Aug 2026", "text": "Committee update on the review", "done": True},
                {"when": "Next", "text": "ASX consultation, then a transition", "done": False}],
     "say": "And the rules are being rewritten. A new code was being finalised this year, with ASX consultation and a transition to follow."},

    {"type": "versus", "label": "Both sides", "title": "What a resource *tells* you",
     "for": {"title": "It tells you", "points": ["How much material, at what grade",
                                                "How confident the geologists are",
                                                "Who signed it off"]},
     "against": {"title": "It doesn't tell you", "points": ["Whether it can be mined at a profit",
                                                           "What a mine would cost",
                                                           "Whether funding is in place"]},
     "say": "So check the split. More Indicated and Measured tonnes means more data stands behind the number."},
]

CAPTION = """Sunday brief: what's actually in a mining company's "resource"? Australia's JORC Code sorts every estimate by how confident the geologists are, and the difference matters when you read an ASX announcement.

What's interesting
• The JORC Code (2012 edition) classifies Mineral Resources in increasing geological confidence as Inferred, Indicated and Measured
• An Exploration Target is not a resource: it's a conceptual range, and the announcement has to say so in the same paragraph
• An Ore Reserve is the economically mineable part of a resource. Inferred material can't be converted to an Ore Reserve; a Proved reserve comes only from Measured, and Indicated can never become Proved directly
• A resource needs "reasonable prospects for eventual economic extraction" (the code's guidance: more likely than not)
• Every estimate is signed off by a Competent Person: a member or fellow of AusIMM, AIG or a recognised professional organisation with at least five years of relevant experience
• Example: Sky Metals' (ASX:SKY) Tallebung resource (Jul 2026) is 32.7Mt, of which 19.9Mt (61%) is Inferred

What's coming
• A new JORC Code: a provisional version was being finalised in 2026, and the JORC Committee gave an update on 20 August 2026. Once final, the ASX will consult on Listing Rule changes, and there'll be a transition period. No start date has been set

What could go wrong
• A big resource with a high Inferred share has less data behind it, and may change as drilling continues
• A resource doesn't show that a mine would be profitable, what it would cost or how it would be funded

Sources: JORC Code 2012; JORC Committee code update page; Sky Metals ASX announcements. Figures to 5 Dec 2026.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. Do your own research.

#ASX #ASXstocks #mining #miningstocks #juniorminers #geology #blackswanstocks"""

SOURCES = [
    "https://www.jorc.org/docs/JORC_code_2012.pdf",  # Clause 11 Competent Person (AusIMM/AIG/RPO, min 5 years relevant experience); Clause 17 Exploration Target (conceptual, cautionary statement, not to be construed as a resource); Clause 20 Inferred/Indicated/Measured in increasing geological confidence, RPEEE ("more likely than not"); Clause 21 Inferred must not be converted to an Ore Reserve; Clause 22 Indicated supports mine planning; Clauses 30-32 Probable from Indicated (sometimes Measured), Proved only from Measured, Indicated never directly to Proved
    "https://www.jorc.org/code-update",  # Mar 2026: provisional JORC Code 2026 being finalised for review by CRIRSCO, ASX, ASIC and parent bodies; 20 Aug 2026 update webinar; once final, mandatory ASX consultation on Listing Rule changes and an agreed transition period; no release date given
    "https://jorc.org/docs/Draft_JORC_Code_01Aug2024_readonly.pdf",  # draft new code released 1 Aug 2024 for public comment
    "https://announcements.asx.com.au/asxpdf/20260810/pdf/072lf54hxm8yvq.pdf",  # Sky Metals PFS 10 Aug 2026: MRE 32.7Mt @ 0.16% SnEq
    "https://smallcaps.com.au/article/sky-metals-outlines-tallebung-economics-with-completed-pfs",  # 19.9Mt of the 32.7Mt resource is Inferred (61%); Indicated + Measured = 12.8Mt by subtraction
]
