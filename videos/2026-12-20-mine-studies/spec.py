"""Sunday brief: the study ladder. Scoping study, pre-feasibility, definitive feasibility, then a decision to build: what each one is, how accurate it is, the JORC and ASX rules around them, what to read when one lands, and four stocks we've covered that are on the ladder now."""

META = {
    "kind": "macro",
    "date": "2026-12-20",
    "chip": "SUNDAY BRIEF",
    "cover_word": "STUDY",
    "commodity": "commodities",
    "topic": "How it works",
    "glyph": "%",
    "asof": "Sources to 19 Dec 2026",
    "cover": ["Every mine is built", "*three times* on paper"],
}

SCENES = [
    {"type": "hook", "kicker": "Sunday brief  ·  How it works  ·  Mine studies",
     "title": "Every mine is built *three times* on paper first.",
     "stat": {"value": 35, "suffix": "%", "dp": 0,
              "caption": "how far a first study's costs can be out"},
     "chips": [{"label": "First pass", "text": "Scoping"},
               {"label": "Options", "text": "PFS"},
               {"label": "Final plan", "text": "DFS"}],
     "say": "Every mine is built three times on paper first."},

    {"type": "timeline", "label": "The ladder", "title": "From discovery to *decision*",
     "events": [{"when": "Step 1", "text": "Mineral resource: what's in the ground", "done": True},
                {"when": "Step 2", "text": "Scoping study: could it pay?"},
                {"when": "Step 3", "text": "Pre-feasibility: compare the options"},
                {"when": "Step 4", "text": "Definitive feasibility: the final plan"},
                {"when": "Step 5", "text": "Decision to build, and the funding"}],
     "say": "After a resource, a scoping study asks if it could pay. Pre-feasibility compares options. A definitive study locks the plan. Then a decision to build."},

    {"type": "bars", "label": "How sure", "title": "Each step *narrows* the error",
     "bars": [{"label": "Scoping study", "value": 35},
              {"label": "Pre-feasibility", "value": 25},
              {"label": "Definitive feasibility", "value": 15, "highlight": True}],
     "fmt": {"prefix": "±", "suffix": "%", "dp": 0},
     "note": "Typical cost accuracy, upper end. Ranges vary by company and consultant.",
     "say": "Each step narrows the error. Scoping can be thirty-five percent out. A definitive study, about fifteen."},

    {"type": "stats", "label": "The rules", "title": "What JORC and the ASX *require*",
     "items": [{"label": "Scoping study", "text": "No reserve", "note": "order of magnitude only"},
               {"label": "Scoping results", "text": "Warning", "note": "cautionary statement beside them", "highlight": True},
               {"label": "Ore reserve", "text": "PFS or better", "note": "JORC Code, clause 29"},
               {"label": "Feasibility study", "text": "Basis to build", "note": "or for a lender to finance"}],
     "say": "A scoping study can't support an ore reserve, and carries a warning. Reserves need pre-feasibility or better."},

    {"type": "list", "label": "When one lands", "title": "Five things to *check*",
     "items": ["Build cost (capex)",
               "Running cost per tonne or ounce",
               "NPV, and the metal price behind it",
               "Payback period",
               "How much of the plan is Inferred"],
     "say": "When one lands, check the build cost, the running cost, the metal price assumed, the payback, and how much is Inferred."},

    {"type": "catalysts", "label": "On the ladder", "title": "Studies we're *watching*",
     "items": [{"when": "Q4 2026", "status": "Targeted", "title": "Astron (ATR): decision to build",
                "why": "The last rung: committing to a A$450m build"},
               {"when": "Mar qtr 2027", "title": "Astral (AAR): Mandilla DFS",
                "why": "The full costing a build decision rests on"},
               {"when": "Mar qtr 2027", "title": "Lithium Plus (LPM): PFS",
                "why": "Tests its scoping numbers in more detail"},
               {"when": "Early 2027", "title": "Iltani (ILT): Orient scoping study",
                "why": "A first look at whether it could pay"}],
     "say": "Four stocks we've covered are climbing. Astron targets a build decision this quarter. Astral and Lithium Plus report by March, Iltani early next year."},

    {"type": "versus", "label": "Both sides", "title": "What a study *can* and *can't* do",
     "for": {"title": "It can", "points": ["Cut the guesswork step by step",
                                          "Turn resources into reserves (PFS+)",
                                          "Give lenders a basis to fund"]},
     "against": {"title": "It can't", "points": ["Lock in metal prices or costs",
                                                "Stop dates slipping",
                                                "Make an uneconomic deposit pay"]},
     "say": "But dates slip. Astron's target moved from June to December. And a study can show a mine doesn't pay."},
]

CAPTION = """Sunday brief: the study ladder. Before a mine is built it is costed on paper, usually three times, and each study is a catalyst for the companies going through it.

What's interesting
• The ladder: a Mineral Resource, then a scoping study ("an order of magnitude technical and economic study", JORC clause 38), a pre-feasibility study ("a comprehensive study of a range of options", clause 39), a definitive feasibility study (a basis for a final decision to proceed with or finance the project, clause 40), then a decision to build
• Typical cost accuracy: scoping about 30 to 35% (some accept ±50%), pre-feasibility 20 to 25%, definitive feasibility 10 to 15%. Ranges vary by consultant
• Ore Reserves need pre-feasibility level or better (JORC clause 29). A scoping study can't support a reserve and needs a cautionary statement beside its results (ASX guidance)
• When a study lands, check capex, operating cost, NPV and the metal price behind it, payback, and how much of the plan is Inferred

On the ladder (as last reported by each company)
• Astron (ATR): Donald Phase 1 investment decision targeted Q4 2026, subject to financing and JV approval
• Astral Resources (AAR): Mandilla definitive feasibility study, March quarter 2027
• Lithium Plus Minerals (LPM): pre-feasibility study, March quarter 2027
• Iltani Resources (ILT): Orient scoping study, early 2027

What could go wrong
• Costs and prices move between studies
• Timetables slip: Astron's investment decision target moved from Q2 2026 to Q3 2026 to Q4 2026 over the year
• A study can show a deposit doesn't pay at the assumed prices

Sources: JORC Code 2012; ASX mining reporting FAQs and scoping study guidance; AMC Consultants; company ASX announcements. Figures to 19 Dec 2026.

General information only, not financial advice. It doesn't consider your objectives, finances or needs. Speculative stocks can lose most or all of their value. Do your own research.

#ASX #ASXstocks #mining #miningstocks #juniorminers #feasibilitystudy #blackswanstocks"""

SOURCES = [
    "https://jorc.org/docs/jorc_code2012.pdf",  # JORC Code 2012 cl. 38 scoping study "order of magnitude technical and economic study of the potential viability of Mineral Resources"; cl. 39 PFS "a comprehensive study of a range of options"; cl. 40 FS results "may reasonably serve as the basis for a final decision by a proponent or financial institution to proceed with, or finance, the development of the project"
    "https://www.asx.com.au/content/dam/asx/about/mining-reporting-faqs.pdf",  # JORC cl. 29: Ore Reserves "defined by studies at Pre-Feasibility or Feasibility level as appropriate that include application of Modifying Factors"
    "https://www.asx.com.au/content/dam/asx/about/compliance/asx-guidance-on-reporting-scoping-studies-with-checklist.pdf",  # cautionary statement in the same paragraph as or immediately following scoping study results; scoping study "not sufficient to support the estimation of ore reserves"; LR 5.16-5.17, 15.5 limits on production targets based on Inferred resources / exploration targets
    "https://www.ausimm.com/bulletin/bulletin-articles/feasibility-studies-for-mining-projects/",  # AMC (P. McCarthy): scoping study "intended estimation accuracy is usually 30 to 35 per cent, though some companies accept +/- 50 per cent"
    "https://amcconsultants.com/experience/feasibility-studies-for-mining-projects/",  # AMC: scoping 30 to 35%; pre-feasibility "Study accuracy 20% to 25%", usually results in an Ore Reserve; FFS basis for detailed design, construction and finance
    "https://en.wikipedia.org/wiki/Mining_feasibility_study",  # detailed feasibility studies "accurate to within 10-15%" (citing De la Vergne, Hard Rock Miner's Handbook, 2014, pp. 54-65)
    "https://smallcaps.com.au/article/astron-completes-donald-project-bfs-targets-q2-2026-fid-amid-advanced-financing-talks",  # Mar 2026: Astron completes Donald BFS, targets Q2 2026 FID
    "https://kalkine.com.au/news/announcements/astron-limited-targets-q3-2026-final-investment-decision-as-donald-project-financing-advances",  # Astron targets Q3 2026 FID
    "https://announcements.asx.com.au/asxpdf/20261030/pdf/0760gk0252vmgl.pdf",  # ATR Sep qtr 2026 report (30 Oct 2026): Phase 1 capex A$450m; FID Q4 2026 subject to JV approval and financing (as used in 2026-12-18-atr)
    "https://www.investsmart.com.au/security/asx/aar/astral-resources-nl/announcements",  # AAR Sep qtr 2026 report (29 Oct 2026): Mandilla DFS Mar qtr 2027 then FID (as used in 2026-11-27-aar)
    "https://www.investsmart.com.au/investment-tools/shares/asx-price-sensitive-announcements/asx-lpm/2599321",  # LPM 2 Nov 2026: PFS end Q1 2027 (as used in 2026-12-02-lpm)
    "https://discoveryalert.com/asx-stock-news/mining/ilt-iltani-resources-orient-project-drilling-program-november-2026/",  # ILT ASX 24 Nov 2026: Orient scoping study early 2027 (as used in 2026-12-11-ilt)
]
