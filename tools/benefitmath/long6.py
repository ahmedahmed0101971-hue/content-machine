from gen import F, K, Q, X, extend

# 21 (+370)
extend(21, [
    K("Two careers compared", "EXAMPLE · SAME PAY, DIFFERENT YEARS",
      [("ANNA", "35 years of work"), ("BEN", "28 years of work"), ("BEN'S AVERAGE", "Includes 7 zeros")],
      ("Two people earned the same salary every year they worked. Anna worked 35 years. Ben worked 28 years. Ben's 35-year "
       "average includes seven zero years, so it's about a fifth lower than Anna's, and his benefit is lower too, though not by "
       "a full fifth, because the 90% slice protects the first part of the average. If Ben works a few more years, even at "
       "lower pay, he replaces zeros and narrows the gap. This is the single most practical lesson of the formula.")),
    K("Late-career earnings", "WORKING IN YOUR 60s",
      [("NOT INDEXED", "After age 60"), ("STILL COUNTS", "If it beats a lower year"), ("AUTOMATIC", "Recalculated yearly")],
      ("What about earnings in your sixties? Earnings after 60 aren't indexed, so they count at face value, but they still "
       "replace a lower year if they're bigger. Social Security checks your record every year and raises your benefit "
       "automatically if a new year makes it into your top 35, even if you're already collecting.")),
    Q("Does the formula change every year?", "The percentages don't. The bend points do.",
      ("Does the formula change every year? The 90%, 32% and 15% percentages have stayed the same for decades. The bend "
       "points, the dollar lines between slices, are updated every year based on national wage growth, for people turning "
       "62 that year."), "Does it change?"),
    K("Why your statement says 'estimate'", "WHY IT'S AN ESTIMATE",
      [("ASSUMES", "Current earnings continue"), ("FUTURE", "Wage indexing not final"), ("COLA", "Added from 62")],
      ("Why does your statement call it an estimate? It assumes you keep earning about what you earn now until you claim. "
       "Wage indexing for future years isn't final yet. And cost-of-living adjustments starting at 62 aren't known in advance. "
       "The closer you get to claiming, the more accurate it becomes.")),
], [F("28", "calc", note="example"), F("35", "calc"), F("90%", "calc"), F("32%", "calc"), F("15%", "calc"), F("60", "calc"), F("62", "calc"),
    F("60s", "calc")])

# 22 (+440)
extend(22, [
    K("Medicare vs job plan: who pays", "WHO PAYS FIRST?",
      [("JOB PLAN, 20+ STAFF", "Pays first"), ("MEDICARE", "Pays second, if you have it"), ("SMALL EMPLOYER", "Medicare pays first")],
      ("Let's make the payer rules crystal clear. At an employer with 20 or more employees, the job plan pays first, and "
       "Medicare, if you have it, pays second. That's why delaying Part B can make sense there. At a smaller employer, "
       "Medicare pays first, and the job plan only fills in. In that case, without Part B, you'd be missing the main payer. "
       "If you're not sure which applies, ask your benefits office to confirm in writing.")),
    K("Taking Social Security while working", "SOCIAL SECURITY WHILE WORKING PAST 65",
      [("UNDER FULL AGE", "Earnings test applies"), ("AUTOMATIC PART A", "When you claim"), ("HSA", "Must stop contributions")],
      ("If you start Social Security while still working, two things happen. If you're under full retirement age, the "
       "earnings test applies. And you're automatically enrolled in Part A, which means you must stop HSA contributions. "
       "Many people who want to keep funding an HSA wait to claim Social Security until they retire for this reason.")),
    Q("Should I take premium-free Part A anyway?", "Usually yes, unless you use an HSA.",
      ("Should you take premium-free Part A at 65 even if you're working? Usually yes, since it costs nothing and can help "
       "pay hospital bills as secondary coverage. The main exception is if you want to keep contributing to an HSA."), "Part A anyway?"),
    K("Example: the HSA timeline", "EXAMPLE · RETIRING AT 67, HAS AN HSA",
      [("STOP HSA", "6 months before"), ("ENROLL", "Part A and B"), ("KEEP SPENDING", "HSA money is still tax-free")],
      ("Example. You plan to retire at 67 and have an HSA. Stop contributions six months before you enroll in Medicare, "
       "because Part A can be backdated up to six months. Then enroll in Parts A and B. You can still spend the money in your "
       "HSA tax-free on medical costs, including Medicare premiums, for the rest of your life.")),
    X("Common working-past-65 mistakes", "AVOID",
      ["Assuming any coverage lets you delay", "Missing the 8-month deadline", "Funding an HSA after enrolling", "Forgetting Part D proof"],
      ("Avoid these mistakes: assuming any coverage lets you delay Part B, missing the eight-month deadline, contributing to "
       "an HSA after Medicare starts, and not keeping proof of creditable drug coverage for Part D.")),
], [F("20", "mc_work"), F("65", "mc_work"), F("67", "fra")])

# 23 (+460)
extend(23, [
    K("Example: living with family", "EXAMPLE · ROSA",
      [("ROSA · 68", "Lives with her daughter"), ("PAYS", "Her share of rent and food"), ("SSI", "Full $1,029")],
      ("An example. Rosa is 68, has almost no savings, and lives with her daughter. She pays her fair share of rent and "
       "household costs from her small pension, so her SSI isn't reduced for free housing. Her pension is counted after the "
       "$20 exclusion, and SSI fills the gap up to $1,029. She also qualifies for Medicaid, which helps pay her Medicare costs. "
       "Small details, like paying her share, make a real difference to her check.")),
    K("Spending down", "OVER $2,000?",
      [("ALLOWED", "Pay bills, buy needed items"), ("NOT ALLOWED", "Giving money away to qualify"), ("PENALTY", "Gifts can cause a wait")],
      ("What if you're over the $2,000 limit? You can spend down on things you need: pay bills, fix your car, buy furniture, "
       "or prepay a funeral within the rules. What you shouldn't do is give money away to qualify. Giving away resources can "
       "cause a period of ineligibility. If you're close to the limit, ask before you spend.")),
    Q("Will a part-time job end my SSI?", "Not right away. It's reduced gradually.",
      ("Will a part-time job end your SSI? Not immediately. Thanks to the earned income rules, SSI goes down gradually, and "
       "Medicaid can often continue even after SSI stops, under a special rule for people who work."), "Part-time job"),
    K("Children on SSI", "CHILDREN · SSI",
      [("PARENTS' INCOME", "Partly counted"), ("AT 18", "Redetermined as an adult"), ("ADULT RULES", "Own income only")],
      ("For children on SSI, part of the parents' income and resources counts. At 18, the case is reviewed under adult "
       "rules, and from then on only the young adult's own income and resources count. Many families should apply again at 18 "
       "even if they were denied as a child.")),
    X("Your SSI routine", "MONTHLY SSI ROUTINE",
      ["Check your bank balance on the 1st", "Report wages by the 10th", "Keep receipts for big purchases", "Open every letter"],
      ("A simple monthly routine: check your bank balance on the 1st, report wages by the 10th, keep receipts for big "
       "purchases, and open every letter from Social Security right away. This routine prevents almost every overpayment.")),
], [F("68", "ssi", note="example"), F("$20", "ssi"), F("$1,029", "cola27", "literal"), F("$2,000", "cola27", "literal"), F("18", "ssi")])

# 24 (+220)
extend(24, [
    K("Example timeline", "EXAMPLE · CLAIMING AT 67 IN OCTOBER 2027",
      [("JUNE 2027", "Apply online"), ("OCTOBER", "First benefit month"), ("NOVEMBER", "First payment arrives")],
      ("An example timeline. You want benefits starting October 2027, when you reach your full retirement age. You apply "
       "online in June. You pick October as your start month. Your award letter arrives over the summer, and your first "
       "payment, for October, arrives in November on your birthday Wednesday. Plan your budget for that first month.")),
    Q("Should I apply for Medicare separately?", "Only if you're not claiming yet.",
      ("If you're claiming Social Security at 65 or later, you can sign up for Medicare in the same application. If you're "
       "delaying Social Security past 65, apply for Medicare separately during your seven-month window."), "Medicare"),
], [F("67", "fra"), F("2027", "apply"), F("65", "mc_signup", "literal")])

# 25 (+350)
extend(25, [
    K("Example budget", "EXAMPLE · COUPLE, BOTH 62",
      [("COBRA", "18 months, same doctors"), ("THEN", "Marketplace plan"), ("AT 65", "Each switches to Medicare")],
      ("An example. A couple retires together at 62. They use COBRA for 18 months to finish ongoing treatments with the same "
       "doctors, then move to a Marketplace plan with tax credits for the remaining year and a half. They keep their taxable "
       "income moderate by using savings first. When each turns 65, that person moves to Medicare, and the other stays on "
       "the Marketplace plan until their own birthday. Planning it in advance kept them covered every single month.")),
    K("Spouses of different ages", "ONE SPOUSE TURNS 65 FIRST",
      [("OLDER SPOUSE", "Moves to Medicare"), ("YOUNGER SPOUSE", "Needs their own plan"), ("PLAN", "For the younger one's gap")],
      ("If one spouse turns 65 first, remember that Medicare is individual. There's no family coverage. The older spouse "
       "moves to Medicare, and the younger spouse needs their own coverage until they turn 65. Plan for that gap too.")),
    Q("Are short-term plans a good idea?", "Be careful. Many don't cover much.",
      ("What about short-term health plans? Be careful. They can exclude pre-existing conditions and have big limits. "
       "For most early retirees, a Marketplace plan is safer."), "Short-term plans"),
], [F("62", "early"), F("18", "mc_work"), F("65", "mc_signup", "literal")])

# 26 (+240)
extend(26, [
    K("Example: a dental surprise", "EXAMPLE · A CROWN",
      [("NEED", "A crown"), ("ORIGINAL MEDICARE", "Pays nothing"), ("PLAN", "Dental plan or savings")],
      ("An example. You need a crown on a tooth. Original Medicare pays nothing for routine dental work, so the full cost is "
       "yours unless you have dental coverage. Many retirees set aside a dental fund or buy a dental plan before they retire, "
       "while they still have a paycheck. Check waiting periods, because many dental plans won't cover major work right "
       "away.")),
    Q("Does Medicare cover glasses after cataract surgery?", "Yes, one pair.",
      ("Here's a nice exception. After cataract surgery with an implanted lens, Medicare Part B helps pay for one pair of "
       "glasses or contact lenses."), "Glasses exception"),
], [])

# 27 (+410)
extend(27, [
    K("When the lower earner should claim", "THE LOWER EARNER",
      [("OWN BENEFIT", "Can start early"), ("SPOUSAL TOP-UP", "Starts when higher earner files"), ("NO GAIN", "Waiting past full age")],
      ("Let's look at the lower earner more closely. Their own benefit can start as early as 62, and if half of the higher "
       "earner's full benefit is bigger, a spousal top-up is added once the higher earner files. Because spousal benefits don't "
       "grow after full retirement age, there's no point in the lower earner waiting past that age for a spousal benefit.")),
    K("Bridging with savings", "HOW COUPLES BRIDGE TO 70",
      [("LOWER EARNER'S CHECK", "Covers part of the bills"), ("SAVINGS", "Cover the rest"), ("RESULT", "Biggest survivor benefit")],
      ("How do couples afford waiting? Often the lower earner's check covers part of the bills, savings cover the rest, and "
       "the higher earner's check keeps growing until 70. It's a planned trade: spend some savings now to lock in the biggest "
       "possible income for the second half of retirement, and for the survivor.")),
    Q("Should we see a financial planner?", "A fee-only planner can help.",
      ("Should you see a planner? For couples with savings to coordinate, a fee-only planner who doesn't sell products can "
       "model your options. Ask them to include taxes, Medicare premiums and survivor income in the comparison."), "Getting advice"),
    X("Our couple checklist", "COUPLE CHECKLIST",
      ["Both estimates at every age", "Who is the higher earner?", "Health and family history", "Savings to bridge", "Survivor income goal"],
      ("Here's the couple checklist: both of your estimates at every age, who is the higher earner, an honest look at health "
       "and family history, how much savings you can use as a bridge, and a goal for the survivor's income. Fill this in "
       "together, and the right strategy usually becomes clear.")),
], [F("62", "early"), F("70", "delay")])

# 28 (+410)
extend(28, [
    K("QCD example", "EXAMPLE · QUALIFIED CHARITABLE DISTRIBUTION",
      [("GIVES", "$5,000 a year to church"), ("FROM IRA DIRECTLY", "Not counted as income"), ("RESULT", "Lower combined income")],
      ("A QCD example. A 72-year-old gives $5,000 a year to her church. Instead of withdrawing the money, paying tax and then "
       "writing a check, she has her IRA send $5,000 directly to the church. That $5,000 isn't in her income, so her combined "
       "income is $5,000 lower, which can reduce how much of her Social Security is taxed. It also counts toward her required "
       "withdrawal once those begin.")),
    K("Timing capital gains", "SELLING INVESTMENTS",
      [("GAINS", "Raise combined income"), ("SPREAD", "Sales across years"), ("HARVEST", "Losses to offset")],
      ("Selling investments with big gains raises combined income for that year. Spreading sales across years, and using "
       "losses to offset gains, can keep income steadier. If you plan to sell a large position, look at how it affects both "
       "your Social Security tax and Medicare premiums first.")),
    Q("Should I stop working to avoid the tax?", "Usually not.",
      ("Should you stop working to avoid tax on benefits? Usually not. Even if more of your benefit becomes taxable, you "
       "still keep most of your extra earnings. Don't turn down income just to avoid a tax on part of it."), "Stop working?"),
    X("Year-end tax check", "EVERY NOVEMBER",
      ["Estimate this year's combined income", "Check room under the thresholds", "Adjust withdrawals or conversions", "Plan QCDs before Dec 31"],
      ("A simple year-end tax check every November: estimate this year's combined income, see how much room you have under "
       "the thresholds, adjust IRA withdrawals or Roth conversions, and make any charitable distributions before December "
       "31.")),
], [F("72", "p915", note="example age"), F("$5,000", "p915", note="example"), F("31", "p915")])

# 29 (+480)
extend(29, [
    K("Step by step: creating the account", "STEP BY STEP",
      [("1", "Type ssa.gov/myaccount"), ("2", "Create a Login.gov account"), ("3", "Verify with photo ID"), ("4", "Link your record")],
      ("Let's go step by step. One: type ssa.gov slash myaccount into your browser. Two: choose create an account and sign up "
       "with Login.gov, using your email and a strong password. Three: verify your identity, usually by taking photos of your "
       "driver's license or state ID and a selfie, or by visiting a post office. Four: link your Social Security record by "
       "answering a few questions. If any step fails, you can usually try another verification method.")),
    K("Who can't sign up online", "CAN'T SIGN UP ONLINE?",
      [("FROZEN CREDIT", "May need to lift temporarily"), ("NO PHOTO ID", "Try in person"), ("BLOCKED ACCESS", "Contact Social Security")],
      ("Some people can't finish online. If your credit is frozen, verification may fail until you temporarily lift it. If "
       "you don't have a photo ID, in-person verification may be needed. And if someone blocked electronic access to your "
       "record, contact Social Security to remove the block.")),
    Q("What if I already get benefits?", "The account is even more useful.",
      ("If you already get benefits, the account is even more useful. You can get benefit letters, change your address and "
       "direct deposit, download tax forms, and see your payment history without waiting on hold."), "Already on benefits"),
    K("Use it to plan", "PLAN WITH YOUR ACCOUNT",
      [("COMPARE AGES", "62 vs full age vs 70"), ("CHECK RECORD", "Every year"), ("SHARE", "With your spouse or planner")],
      ("Use your account to plan: compare your estimates at 62, full age and 70, check your earnings every year, and share the "
       "numbers with your spouse or a planner. It turns every video on this channel from general advice into your own "
       "personal numbers.")),
], [F("62", "early"), F("70", "delay")])

# 30 (+420)
extend(30, [
    K("Real Social Security contacts", "HOW TO CONTACT THE REAL SOCIAL SECURITY",
      [("WEBSITE", "ssa.gov · typed yourself"), ("PHONE", "Number listed on ssa.gov"), ("OFFICE", "Find it on ssa.gov")],
      ("Here's how to reach the real Social Security, safely. Type ssa.gov into your browser yourself. Use the phone number "
       "listed on that website, not a number from a text, email or caller ID. And find your local office through the same "
       "website. If anyone pressures you to stay on the line instead of calling back, that pressure is the red flag.")),
    Q("What if I gave my Social Security number?", "Act now: freeze credit and report.",
      ("What if you already gave your number to a scammer? Act now. Freeze your credit with the three credit bureaus, report "
       "it at IdentityTheft.gov, consider blocking electronic access to your Social Security record, and watch your bank and "
       "credit statements closely."), "Gave your number?"),
    X("Scam-proof habits", "5 SCAM-PROOF HABITS",
      ["Let unknown calls go to voicemail", "Never click links in texts", "Hang up and call back yourself", "Talk to family before paying",
       "Never pay with gift cards"],
      ("Five habits that stop almost every scam. Let unknown calls go to voicemail. Never click links in unexpected texts. "
       "Hang up and call back using a number you look up yourself. Talk to family before paying anyone who contacted you. "
       "And never, ever pay with gift cards.")),
], [])
