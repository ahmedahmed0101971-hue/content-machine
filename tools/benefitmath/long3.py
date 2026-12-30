from gen import F, K, Q, X, extend, photo

# 16 · SSDI vs SSI
extend(16, [
    K("Who each program is really for", "TYPICAL PEOPLE",
      [("SSDI", "Worked 20+ years, then got sick"), ("SSI", "Little or no work history"), ("BOTH", "Low earner with a small SSDI")],
      ("Let's picture who each program is really for. SSDI usually fits someone who worked for many years, paid payroll "
       "taxes, and then developed a condition that stopped them from working, like a construction worker with a serious back "
       "injury. SSI usually fits someone with little or no work history, for example a person disabled since childhood, or "
       "an older adult who spent most of their life caring for family. And people with low lifetime earnings can end up with "
       "a small SSDI check topped up by SSI.")),
    K("Disabled since childhood", "DISABLED BEFORE AGE 22?",
      [("CHILDHOOD DISABILITY", "Benefits on a parent's record"), ("WHEN", "Parent retires, is disabled, or dies"),
       ("BONUS", "Often Medicare later")],
      ("There's a third path many families miss. An adult who became disabled before age 22 may get childhood disability "
       "benefits on a parent's work record, once that parent starts retirement or disability benefits, or dies. This benefit "
       "is part of Social Security, not SSI, so it has no asset limit, and it often leads to Medicare. If you care for an adult "
       "child with a disability, ask about it when you claim your own benefits.")),
    Q("Can I keep a savings account on SSI?", "Yes, under $2,000, or use an ABLE account.",
      ("Can you save money on SSI? Yes, but countable resources must stay under $2,000 for one person. Many people use an "
       "ABLE account, a special savings account for people whose disability started before a certain age, where savings up "
       "to a large limit don't count against SSI. It's one of the most useful tools for families."), "Saving on SSI"),
    K("Marriage and SSI", "MARRIAGE CHANGES SSI",
      [("COUPLE RATE", "$1,544 for both"), ("RESOURCES", "$3,000 for the couple"), ("SPOUSE INCOME", "Usually counts")],
      ("Marriage changes SSI. Two people on SSI who marry get the couple rate, $1,544 a month together, which is less than two "
       "individual payments. The resource limit becomes $3,000 for the couple. And if only one spouse is on SSI, part of the "
       "other spouse's income usually counts. SSDI isn't affected by marriage in the same way, because it's based on your own "
       "work record.")),
    X("Before you apply", "BEFORE YOU APPLY",
      ["Get your medical records together", "List all jobs for 15 years", "Know your bank balances", "Apply as soon as you can"],
      ("Before you apply for either program, get organized. Gather medical records and a list of every doctor and hospital. "
       "List the jobs you've had in the last fifteen years and what you did in each. Know your bank balances and any other "
       "assets, especially for SSI. And apply as soon as you can, because the application date affects when payments can "
       "start.")),
    K("What happens at 65", "TURNING 65 ON SSI OR SSDI",
      [("SSDI", "Becomes retirement at full age"), ("SSI", "Continues as SSI for 65+"), ("MEDICARE + MEDICAID", "Can have both")],
      ("What happens as you get older? SSDI becomes a retirement benefit at full retirement age, usually with no change. SSI "
       "simply continues, because age 65 is one of the ways to qualify anyway. And people with low income can have both "
       "Medicare and Medicaid, called dual eligibility, which can cover most out-of-pocket costs.")),
    Q("Can SSI be taken for debts?", "Generally protected, with exceptions.",
      ("Can creditors take your SSI or SSDI? These benefits are generally protected from most private debt collectors. "
       "Federal debts, like back taxes or student loans, and child support can be exceptions for Social Security benefits. "
       "SSI has even stronger protection."), "Debts"),
], [F("20", "dib"), F("22", "dib"), F("15", "dib"), F("65", "ssi"), F("$1,544", "cola27", "literal"), F("$2,000", "cola27", "literal"),
    F("$3,000", "cola27", "literal")])

# 17 · Work credits
extend(17, [
    K("Credits for disability by age", "DISABILITY · CREDITS NEEDED",
      [("BEFORE 24", "6 credits in the last 3 years"), ("AGE 24–30", "Half the time since 21"), ("31 AND OLDER", "Usually 20 in the last 10 years")],
      ("Disability credits work differently by age. Before 24, you generally need six credits earned in the three years "
       "before you became disabled. Between 24 and 31, you need credits for about half the time between age 21 and when you "
       "became disabled. From 31 on, most people need at least 20 credits in the last ten years, plus enough total credits "
       "for their age. That 'recent work' rule is why a long gap from work can make you lose disability protection.")),
    K("Survivors need fewer", "SURVIVOR BENEFITS · CREDITS",
      [("FOR SURVIVORS", "Fewer credits needed"), ("SPECIAL RULE", "6 credits in last 3 years"), ("PROTECTS", "Young families")],
      ("Survivor benefits can require fewer credits. A worker's children and the parent caring for them can get benefits if "
       "the worker had at least six credits in the three years before death, even if they had far fewer than 40 overall. "
       "That rule protects young families when a parent dies early.")),
    Q("Do military service and government jobs count?", "Military: yes. Some government jobs: no.",
      ("Does military service earn credits? Yes. Active duty since 1957 counts like regular earnings, and some service "
       "earns extra credit. But some state and local government jobs, and federal jobs under the older system, didn't pay "
       "Social Security tax, so they earned no credits."), "Military and government"),
    K("Household workers and gig work", "SPECIAL TYPES OF WORK",
      [("HOUSEHOLD WORKERS", "Count if employer reports"), ("GIG / APP WORK", "Count if you file SE tax"), ("CASH JOBS", "Only if reported")],
      ("Special types of work. Nannies, caregivers and other household workers earn credits only if their wages are "
       "reported. Rideshare, delivery and other app-based work counts only if you report it and pay self-employment tax on "
       "your return. Unreported cash work earns nothing toward your future benefits, even if it feels like saving money "
       "today.")),
    X("Fix a problem with your record", "FIX YOUR RECORD",
      ["Find the year that looks wrong", "Collect W-2, pay stubs or tax return", "Call or visit Social Security", "Check it updated"],
      ("To fix a problem: find the year that looks wrong, collect your W-2, pay stubs or tax return for that year, and contact "
       "Social Security. After they correct it, check your record again in a few months to make sure it updated. Fixing "
       "even one missing year can raise your benefit for life.")),
    K("Credits vs. amount, again", "REMEMBER",
      [("40 CREDITS", "The door to benefits"), ("35 BEST YEARS", "The size of the check"), ("MORE WORK", "Can still raise it")],
      ("Remember the big picture. Forty credits open the door to retirement benefits. Your 35 best years decide the size of "
       "the check. And more work, even after 62, can still raise your benefit if it replaces a lower year.")),
], [F("24", "dib"), F("31", "dib"), F("21", "dib"), F("1957", "calc"), F("40", "calc"), F("35", "calc"), F("62", "early")])

# 18 · Medicare 101
extend(18, [
    K("A hospital stay example", "WHO PAYS FOR A HOSPITAL STAY?",
      [("ROOM, NURSING, MEALS", "Part A"), ("DOCTOR VISITS IN HOSPITAL", "Part B"), ("PRESCRIPTIONS AFTER", "Part D")],
      ("Here's how the parts work together in one hospital stay. Your room, nursing care and meals while admitted are Part "
       "A. The doctors who see you in the hospital bill under Part B. And the prescriptions you take home afterward are "
       "covered by Part D. That's why people with only Part A can still get big bills after a hospital visit.")),
    K("Observation status", "ADMITTED OR 'OBSERVATION'?",
      [("ADMITTED", "Inpatient · Part A"), ("OBSERVATION", "Outpatient · Part B"), ("ASK", "Which one am I?")],
      ("A detail that surprises families: you can stay in a hospital bed overnight and still not be admitted. If you're under "
       "observation, you're an outpatient, so Part B applies, and it can affect whether a later nursing facility stay is "
       "covered. If you're in the hospital, ask: am I admitted, or under observation?")),
    K("Preventive care", "FREE PREVENTIVE CARE",
      [("WELCOME TO MEDICARE", "Visit in your first year"), ("YEARLY WELLNESS", "Every year"), ("SCREENINGS", "Many at no cost")],
      ("Now the good news. Part B covers many preventive services at no cost when your doctor accepts Medicare: a Welcome to "
       "Medicare visit in your first year, a yearly wellness visit after that, many cancer screenings, flu shots and more. "
       "Use them. They're already paid for by your premium.")),
    Q("What does 'accepts assignment' mean?", "The doctor takes Medicare's price.",
      ("What does it mean when a doctor accepts assignment? It means they agree to Medicare's approved amount as full "
       "payment, so you only pay your deductible and 20%. Doctors who don't accept assignment can charge a bit more. Ask "
       "before your visit."), "Assignment"),
    X("Your first-year checklist", "FIRST YEAR ON MEDICARE",
      ["Carry your card, not your Social Security card", "Book the Welcome to Medicare visit", "Check your drug plan works",
       "Review plans each October"],
      ("Your first-year checklist. Carry your Medicare card, never your Social Security card. Book your Welcome to Medicare "
       "visit. Fill a prescription early to make sure your drug plan works. And mark October on your calendar, because every "
       "year you can review and change plans during open enrollment.")),
    K("Where to get answers", "FREE, RELIABLE HELP",
      [("MEDICARE.GOV", "Plan Finder"), ("1-800-MEDICARE", "24/7 phone line"), ("SHIP", "Free local counselors")],
      ("Where can you get reliable answers? Medicare.gov and its Plan Finder. The official 1-800-MEDICARE phone line, open "
       "around the clock. And your state's SHIP program, with free counselors who don't sell anything. Those three sources "
       "beat any sales call.")),
], [F("1-800", "mc_parts"), F("24", "mc_parts")])

# 19 · Divorced
extend(19, [
    K("Timing your claim", "WHEN TO CLAIM AS A DIVORCED SPOUSE",
      [("AT 62", "About 32.5% of ex's full benefit"), ("AT YOUR FULL AGE", "Full 50%"), ("AFTER", "No extra for waiting")],
      ("When should you claim as a divorced spouse? At 62, you'd get about 32.5% of your ex's full benefit, if your full "
       "retirement age is 67. At your full retirement age, the full 50%. Waiting longer than that doesn't increase a divorced "
       "spouse benefit. But your own benefit may still grow until 70, which matters for the next strategy.")),
    K("Survivor strategy after divorce", "IF YOUR EX HAS DIED",
      [("SURVIVOR FIRST", "From 60, reduced"), ("OWN BENEFIT", "Grows to 70"), ("THEN SWITCH", "To the larger one")],
      ("If your ex has died, a divorced survivor can sometimes take one benefit first and switch later. For example, take the "
       "divorced survivor benefit as early as 60, let your own retirement benefit grow until 70, and then switch if your own "
       "is larger. Or the reverse. Deemed filing doesn't apply to survivor benefits, which is what makes this possible.")),
    Q("I remarried, then divorced again. Now what?", "You may choose the best record.",
      ("What if you remarried and that marriage also ended? Once you're unmarried again, you may be able to claim on whichever "
       "former spouse's record pays more, as long as each marriage lasted ten years. Social Security will look at all "
       "eligible records."), "Married twice"),
    K("What your ex can't do", "YOUR EX CAN'T…",
      [("BLOCK IT", "No permission needed"), ("SEE IT", "Not notified"), ("LOSE MONEY", "Their check doesn't change")],
      ("To be clear about what your ex can't do. They can't block your claim, because no permission is needed. They won't be "
       "notified. And their check, and their new spouse's check, don't change at all. The benefit comes from the rules, not "
       "from your ex's pocket.")),
    X("Mistakes divorced spouses make", "COMMON MISTAKES",
      ["Not knowing this benefit exists", "Missing the 10-year mark by months", "Remarrying without checking", "Not asking for both numbers"],
      ("Common mistakes. Not knowing this benefit exists at all. Finalizing a divorce a few months before the ten-year mark, "
       "when waiting could have protected this benefit. Remarrying without understanding it usually ends the divorced "
       "spouse benefit. And not asking Social Security to compare your own benefit with the one on your ex's record.")),
    K("Checklist", "YOUR NEXT STEP",
      [("CHECK DATES", "Marriage and divorce"), ("GET ESTIMATE", "Your own benefit"), ("CALL", "Ask about your ex's record")],
      ("Your next step: check the exact dates of your marriage and divorce, get your own estimate from my Social Security, "
       "and call Social Security to ask what you could get on your ex's record. You don't need anything from your ex to "
       "ask.")),
], [F("32.5%", "spouse"), F("67", "fra"), F("70", "delay"), F("60", "surv")])

# 20 · IRMAA
extend(20, [
    K("Part D IRMAA", "PART D ALSO HAS IRMAA",
      [("WHO", "Same income brackets"), ("HOW", "Extra amount added to drug premium"), ("PAID", "To Medicare, not the plan")],
      ("Don't forget Part D. If your income is above the same brackets, you pay an extra amount on top of your drug plan "
       "premium. It's paid to Medicare, usually deducted from your Social Security check, not to your plan. People in "
       "Medicare Advantage plans with drug coverage pay it too.")),
    K("A real retiree example", "EXAMPLE · NEW RETIREE",
      [("2025", "Final salary · $160,000"), ("2027 NOTICE", "Higher premium"), ("SSA-44", "Retired in 2026 → appeal")],
      ("Here's the classic case. A single person earned $160,000 in their final working year, 2025. In 2027, Medicare uses "
       "that income, so they get a notice with a higher Part B premium. But they retired in 2026 and now live on about "
       "$70,000 a year. They file form SSA-44 for work stoppage, with proof of retirement, and Social Security can use their "
       "new, lower estimate. Their premium can drop back to the standard amount.")),
    Q("What counts as income for IRMAA?", "Modified AGI, including tax-exempt interest.",
      ("What income counts? It's your adjusted gross income from your tax return, plus tax-exempt interest. That includes "
       "wages, pensions, IRA withdrawals, taxable Social Security, capital gains and interest. Qualified Roth withdrawals "
       "don't count."), "What counts?"),
    Q("Married filing separately?", "Different, harsher brackets.",
      ("If you're married but file separately and lived with your spouse during the year, IRMAA uses much harsher "
       "brackets. It's worth checking with a tax professional before choosing that filing status."), "Filing separately"),
    X("Plan two years ahead", "PLAN TWO YEARS AHEAD",
      ["Big sale coming? Check the brackets", "Spread Roth conversions", "Time capital gains", "Keep a buffer below the line"],
      ("Because of the two-year lookback, plan two years ahead. If a big sale or Roth conversion is coming, check the "
       "brackets first. Spread conversions across years. Time capital gains when you can. And leave a small buffer below "
       "each line, because one extra dollar can trigger the whole surcharge.")),
    K("Big picture", "KEEP IT IN PERSPECTIVE",
      [("IRMAA", "Affects higher-income retirees"), ("MOST PEOPLE", "Pay the standard $209.40"), ("IF YOU PAY IT", "It's per year, not forever")],
      ("Keep it in perspective. Most retirees never pay IRMAA and pay the standard $209.40. If you do, it's recalculated every "
       "year, and a life change can lower it. Knowing the lines lets you plan instead of being surprised.")),
], [F("$160,000", "partb27", note="example"), F("2026", "partb27"), F("$70,000", "partb27", note="example"),
    F("$209.40", "partb27", "literal"), F("44", "partb27")])

# 21 · Benefit calculation
extend(21, [
    K("A simple worked example", "EXAMPLE · THE FORMULA IN ACTION",
      [("AVERAGE EARNINGS", "Indexed monthly average"), ("90% · 32% · 15%", "Applied in slices"), ("RESULT", "Your full benefit")],
      ("Let's see it in action with a simple idea instead of exact bend points. Imagine your average indexed monthly "
       "earnings are split so that the first slice is about a thousand dollars and the rest falls in the second slice. You'd "
       "get 90% of that first slice, about nine hundred dollars, plus 32% of the rest. That sum is your full benefit at full "
       "retirement age, before any reduction for claiming early or credits for waiting.")),
    K("Your age changes the result", "THEN YOUR CLAIMING AGE",
      [("AT 62", "About 70%"), ("AT FULL AGE", "100%"), ("AT 70", "About 124%")],
      ("Then your claiming age is applied. With a full retirement age of 67, claiming at 62 gives about 70% of that full "
       "benefit, and waiting to 70 gives about 124%. So two people with the same earnings can have very different checks, "
       "just because of when they claimed.")),
    Q("Why is my estimate different from my friend's?", "Different years, different earnings.",
      ("Why is your estimate so different from a friend who earned about the same? It could be the number of years worked, "
       "zero years, timing of high-earning years, or the age each of you plans to claim. The formula is the same for "
       "everyone, but the inputs are personal."), "Why different?"),
    K("Earnings above the cap", "HIGH EARNERS",
      [("WAGE CAP 2027", "$192,300"), ("ABOVE IT", "No tax, no credit"), ("MAX BENEFIT AT FULL AGE", "$4,188 a month")],
      ("For high earners: only wages up to the cap count, $192,300 in 2027. Above that, no Social Security tax and no extra "
       "benefit. Someone who earned at the cap for most of a career and claims at full retirement age in 2027 gets the "
       "maximum of $4,188 a month.")),
    X("How to estimate yours", "ESTIMATE YOURS",
      ["Use your my Social Security estimate", "Try the official online calculators", "Update after big earnings changes"],
      ("How to estimate yours. The most accurate number is the estimate in your my Social Security account, which uses your "
       "real record. Social Security also offers official online calculators for what-if scenarios. Update your estimate "
       "after any big change in earnings.")),
    K("Myths", "MYTHS ABOUT THE FORMULA",
      [("MYTH", "It uses your last 5 years"), ("MYTH", "More than 40 credits raises it"), ("TRUTH", "35 best indexed years")],
      ("Two myths to drop. It does not use your last five years or your highest salary. And having more than 40 credits "
       "doesn't raise your benefit by itself. What counts is your 35 best years of indexed earnings.")),
], [F("90%", "calc"), F("32%", "calc"), F("70%", "early"), F("124%", "delay"), F("67", "fra"), F("$192,300", "cola27", "literal"),
    F("$4,188", "cola27", "literal"), F("2027", "cola27", "literal"), F("40", "calc")])

# 22 · Working past 65
extend(22, [
    K("Small employer", "FEWER THAN 20 EMPLOYEES",
      [("PAYS FIRST", "Medicare"), ("SO", "Sign up for Part B at 65"), ("ELSE", "Job plan may pay little")],
      ("If your employer has fewer than 20 employees, things are different. Medicare usually pays first and the job plan "
       "second. If you skip Part B, the job plan may only pay as if Medicare had paid, leaving you with big bills. In that "
       "case, sign up for Part B at 65.")),
    K("Spouse coverage", "COVERED BY YOUR SPOUSE'S JOB",
      [("SPOUSE STILL WORKING", "Counts"), ("SPOUSE RETIRED", "Doesn't count"), ("CHECK", "The 20-employee rule")],
      ("Covered by your spouse's job? That counts too, as long as your spouse is still working there and the employer has 20 "
       "or more employees. But if your spouse retired and the coverage is a retiree plan, it no longer counts for delaying "
       "Part B.")),
    Q("Should I compare costs?", "Yes. Medicare can be cheaper.",
      ("Should you compare costs even if you can delay? Yes. Some people find Medicare plus a supplement is cheaper than "
       "their share of the employer premium, especially for a spouse. Compare premiums, deductibles and drug costs before "
       "deciding."), "Compare costs"),
    K("Drug coverage while working", "PART D WHILE WORKING",
      [("JOB DRUG COVERAGE", "Ask if it's 'creditable'"), ("IF YES", "You can delay Part D"), ("KEEP", "The yearly notice")],
      ("What about drug coverage? Your employer must tell you each year whether its drug coverage is creditable, meaning at "
       "least as good as Medicare's. If it is, you can delay Part D without a penalty. Keep those notices.")),
    X("Your retirement-day checklist", "THE DAY YOU RETIRE",
      ["Ask HR for form CMS-L564", "File CMS-40B for Part B", "Choose Medigap or Advantage", "Pick a Part D plan"],
      ("On the day you retire, use this checklist. Ask HR for form CMS-L564. File CMS-40B to enroll in Part B. Choose between "
       "Medigap and Medicare Advantage. And pick a drug plan. Do it in the first month, not the eighth.")),
    K("Example timeline", "EXAMPLE · RETIRING AT 67 IN JUNE",
      [("JUNE 30", "Job and coverage end"), ("BY MAY 1", "Apply for Part B starting July 1"), ("DEADLINE", "End of February")],
      ("Example timeline. Your job and coverage end June 30. Apply in May for Part B to start July 1, with no gap. Your "
       "eight-month special enrollment period would run through the end of February, but there's no reason to wait that long.")),
], [F("20", "mc_work"), F("30", "mc_work"), F("67", "fra"), F("564", "mc_work"), F("40", "mc_work")])

# 23 · SSI
extend(23, [
    K("Living with someone", "WHO YOU LIVE WITH MATTERS",
      [("PAY YOUR SHARE", "Usually no reduction"), ("FREE RENT", "Can reduce SSI"), ("LIVING ALONE", "Full rate")],
      ("Who you live with can change your SSI. If you live with family and pay your fair share of rent and household costs, "
       "your SSI usually isn't reduced. If someone gives you free rent, it can be counted as support and reduce your payment, "
       "by up to about one third in some cases. Paying your share, even a small agreed amount, can protect your check.")),
    K("Things that don't count as income", "NOT COUNTED AS INCOME",
      [("SNAP", "Food stamps"), ("TAX REFUNDS", "Not counted"), ("SMALL GIFTS", "Some are excluded"), ("FOOD FROM FAMILY", "Since 2024")],
      ("Some things don't count as income at all: SNAP food benefits, tax refunds, most home energy assistance, and food "
       "given to you by family or friends. Knowing what doesn't count helps you avoid worrying about things that won't "
       "affect your check.")),
    Q("Can I own a house on SSI?", "Yes. The home you live in doesn't count.",
      ("Can you own a home and get SSI? Yes. The home you live in doesn't count toward the resource limit, no matter its "
       "value. A second property usually does count."), "Owning a home"),
    K("Overpayments", "GOT AN OVERPAYMENT LETTER?",
      [("READ IT", "Check the amount and reason"), ("APPEAL", "If it's wrong"), ("WAIVER", "If it's not your fault"), ("PLAN", "Small monthly repayment")],
      ("If you get an overpayment letter, don't panic. Read why. If it's wrong, you can appeal. If it isn't your fault and "
       "you can't afford to repay, you can ask for a waiver. And you can ask for a small monthly repayment plan instead of a "
       "big cut. Respond before the deadline in the letter.")),
    X("Apply for SSI", "HOW TO APPLY",
      ["Call Social Security or start online", "Bring ID, proof of income and bank statements", "Medical records if disabled",
       "Ask about your state supplement"],
      ("To apply, call Social Security or start online. Have your ID, proof of income, bank statements and, if you're "
       "applying because of disability, your medical records. Ask about your state supplement and Medicaid at the same time.")),
    K("SSI and other help", "SSI CAN OPEN OTHER DOORS",
      [("MEDICAID", "In most states"), ("SNAP", "Often easier"), ("MEDICARE SAVINGS", "Help with Part B")],
      ("SSI can open other doors: Medicaid in most states, easier access to SNAP food benefits, and help paying Medicare "
       "costs if you're also on Medicare. It's worth applying even if the SSI amount itself would be small.")),
], [F("2024", "ssi")])

for n, name in [(16, "disability"), (18, "doctor"), (19, "couple"), (20, "doctor"), (22, "working"), (23, "disability")]:
    photo(n, name)
