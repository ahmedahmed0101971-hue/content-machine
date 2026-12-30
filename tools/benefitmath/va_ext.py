from gen import C, F, I, L, Q, extend

# ---------------------------------------------------------------- 01 · 62/67/70
extend(1, [
    {"type": "cards", "chapter": "Three real-life cases", "label": "THREE PEOPLE, THREE ANSWERS",
     "cards": [C("LINDA · 62", "Laid off, savings thin · claims at 62", "alert", "Linda"),
               C("MARK · 67", "Works till 67 · claims full benefit", "accent", "Mark"),
               C("RUTH · 70", "Healthy, has savings · waits to 70", "accent2", "Ruth")],
     "vo": ("Let's make this concrete with three people. These are examples, not real cases. Linda is 62. She was laid "
            "off, her savings are thin, and she has no other income. For Linda, claiming at 62 can be the right call, "
            "because protecting her savings matters more than a bigger check later. Mark keeps working until 67, enjoys "
            "his job, and claims his full benefit then. Ruth is healthy, her parents lived into their 90s, and she has "
            "enough savings to bridge a few years. For Ruth, waiting to 70 buys the biggest lifetime income. Same rules, "
            "three different right answers.")},
    Q("Will Social Security run out?", "Payroll taxes keep coming in. Benefits don't go to zero.",
      ("A question people ask all the time: will Social Security run out, so I should grab it early? Social Security "
       "is paid mostly by the payroll taxes of people who are working right now, and those keep coming in. Even the "
       "official long-range projections that worry people describe a partial cut if nothing changes, not benefits "
       "going to zero. Claiming early out of fear locks in a smaller check for life, so make the decision on your "
       "own numbers, not on headlines."), "Will it run out?"),
    Q("Can I change my mind?", "Yes, within 12 months, but you repay everything.",
      ("Another common question: what if I claim and regret it? You have one chance to undo it. Within 12 months of "
       "starting benefits, you can withdraw your application, but you must repay everything you and your family "
       "received. After you reach full retirement age, you can also voluntarily suspend your benefit to earn delayed "
       "credits until 70. Neither is something to plan on, but it's good to know the door isn't completely closed."),
      "Can I undo it?"),
    Q("What about the years between 67 and 70?", "Each month adds about two-thirds of 1%.",
      ("And what if you don't want to wait all the way to 70? You don't have to pick only 62, 67 or 70. Every single "
       "month counts. After full retirement age, each month you wait adds about two-thirds of 1%. So claiming at 68 "
       "gives you about 108%, and at 69 about 116%. You can choose any month that fits your plan."), "Any month counts"),
], [F("100%", "fra"), F("90s", "delay", note="family longevity example"), F("90", "delay"), F("12", "early", note="withdraw within 12 months"),
    F("108%", "delay"), F("116%", "delay"), F("68", "delay"), F("69", "delay"), F("1%", "delay")])

# ---------------------------------------------------------------- 02 · COLA
extend(2, [
    {"type": "cards", "chapter": "Other 2027 changes", "label": "OTHER 2027 CHANGES",
     "cards": [C("EARNINGS LIMIT", "$25,560 under full age", "accent", "earnings limit"),
               C("TAXABLE MAX", "$192,300 of wages", "accent2", "192,300"),
               C("ONE WORK CREDIT", "$1,970 of earnings", "accent", "1,970")],
     "vo": ("The raise isn't the only number that changed. If you work while collecting before full retirement age, the "
            "earnings limit rises to $25,560. Workers pay Social Security tax on wages up to $192,300, up from $184,500. "
            "And it now takes $1,970 of earnings to get one work credit, with a maximum of four credits a year.")},
    {"type": "big_number", "chapter": "The maximum benefit", "label": "MAXIMUM AT FULL RETIREMENT AGE · 2027",
     "value": 4188, "prefix": "$", "color": "accent2", "caption": "per month",
     "cards": [C("2026", "$4,152", "muted", "2026")],
     "vo": ("And for someone retiring at full retirement age in 2027 with maximum earnings for many years, the highest "
            "possible monthly benefit is $4,188, up from $4,152. Most people get far less, which is why the average of "
            "$2,170 is the more useful number.")},
    Q("Why does my raise look smaller?", "Medicare, taxes, or other deductions.",
      ("A question we get a lot: why is my raise smaller than 3.6%? Usually it's one of three things. The Medicare Part "
       "B premium went up. You have federal tax withheld, so more of the bigger check is withheld too. Or another "
       "deduction, like a Medicare drug plan premium, comes out of your check. Your COLA notice lists each one."),
      "Why is mine smaller?"),
    Q("How is the COLA decided?", "Inflation from July to September.",
      ("How is the COLA decided? It's set by a formula, not a vote. Social Security compares the average consumer "
       "price index for urban wage earners in July, August and September with the same months a year earlier. That "
       "percentage becomes the next year's COLA, announced every October."), "How it's calculated"),
], [F("$192,300", "cola27", "literal"), F("$184,500", "cola27", "literal"), F("$1,970", "cola27", "literal"),
    F("$4,188", "cola27", "literal"), F("$25,560", "cola27", "literal"), F("$4,152", "cola27", "literal"), F("$75.00", "cola27", note="2,170 - 2,095")])

# ---------------------------------------------------------------- 03 · payment schedule
extend(3, [
    {"type": "cards", "chapter": "Why your date might differ", "label": "WHY YOUR DATE MIGHT BE DIFFERENT",
     "cards": [C("SPOUSE BENEFIT", "Paid on the worker's birthday schedule", "accent", "spouse"),
               C("BEFORE MAY 1997", "Always the 3rd", "accent2", "1997"),
               C("BOTH SSI + SS", "1st and 3rd", "accent", "both")],
     "vo": ("A few situations change your date. If you get benefits on a spouse's record, your payment date usually "
            "follows the worker's birthday, not yours. If you started benefits before May 1997, you're always paid on "
            "the 3rd. And if you get both SSI and Social Security, you're paid on the 1st and the 3rd.")},
    {"type": "checklist", "chapter": "Get paid faster and safer", "title": "GET PAID FASTER AND SAFER",
     "items": [I("Use direct deposit", "direct deposit"), I("Or a Direct Express card", "direct express"),
               I("Update your bank info only through Social Security", "update")],
     "vo": ("To get paid on time every time, use direct deposit to a bank account, or a Direct Express debit card if you "
            "don't have one. Paper checks are being phased out, and they're the ones most likely to be late or stolen. "
            "And only change your bank details through Social Security directly, never through a link in a text or "
            "email.")},
    Q("Will the 2027 raise be in January's payment?", "Yes. The 3.6% COLA starts with January payments.",
      ("Will the 3.6% raise be in your January payment? Yes. The 2027 cost-of-living adjustment starts with the "
       "benefits paid in January 2027, and for SSI, with the payment that arrived December 31."), "Is the raise included?"),
    Q("Two SSI payments in one month?", "It's next month's money, paid early.",
      ("And if you ever see two SSI payments in one month, don't spend it as a bonus. It always means next month's "
       "payment came early because the 1st fell on a weekend or holiday, and the following month will have none. In "
       "2027 that happens with the May payment on April 30, and the August payment on July 30."), "Two in one month?"),
], [F("3.6%", "cola27", "literal"), F("30", "pay27", note="April 30 and July 30"), F("65", "mc_signup")])

# ---------------------------------------------------------------- 04 · Medicare window
extend(4, [
    {"type": "cards", "chapter": "Parts you sign up for", "label": "WHAT YOU'RE SIGNING UP FOR",
     "cards": [C("PART A", "Hospital · usually no premium", "accent", "part A"), C("PART B", "Doctors · monthly premium", "accent2", "part B"),
               C("PART D", "Drugs · separate plan", "accent", "part D")],
     "vo": ("When you sign up, here's what you're choosing. Part A is hospital coverage, and most people pay no premium "
            "for it if they or a spouse worked at least 10 years. Part B covers doctors and outpatient care and has a "
            "monthly premium, $209.40 in 2027. And Part D is drug coverage, which you get through a separate private "
            "plan or inside a Medicare Advantage plan. Part D has its own late penalty, so don't skip it unless you have "
            "other drug coverage that's as good.")},
    {"type": "cards", "chapter": "If you already missed it", "label": "MISSED IT? GENERAL ENROLLMENT",
     "cards": [C("WHEN", "January 1 – March 31", "accent", "January"), C("COVERAGE", "Starts the month after you sign up", "accent2", "starts"),
               C("PENALTY", "May still apply", "alert", "penalty")],
     "vo": ("If you already missed your window and don't have job-based coverage, there's the General Enrollment Period, "
            "every year from January 1 to March 31. Coverage starts the month after you sign up, but the late penalty "
            "may still apply. It's a fix, not a free pass.")},
    Q("Still working at 65?", "You may be able to wait with job coverage.",
      ("Still working at 65 with health insurance from your job? If your employer has 20 or more employees, you can "
       "often delay Part B without a penalty, and sign up later during a special eight-month window after the job or "
       "coverage ends. Smaller employers are different, so ask your benefits office before you decide."), "Working at 65?"),
    Q("Is retiree or COBRA coverage enough?", "No. It doesn't protect you from the penalty.",
      ("Is COBRA or retiree coverage enough to delay Part B? No. That's one of the most expensive misunderstandings in "
       "Medicare. Only coverage based on current employment counts for the special enrollment period. If you're on "
       "COBRA or a retiree plan, sign up for Medicare on time."), "COBRA doesn't count"),
], [F("67", "fra"), F("70", "delay"), F("10", "mc_parts"), F("$209.40", "partb27", "literal"), F("20", "mc_work"),
    F("31", "mc_signup"), F("2027", "partb27", "literal")])

# ---------------------------------------------------------------- 05 · taxable
extend(5, [
    {"type": "cards", "chapter": "Married example", "label": "EXAMPLE · MARRIED FILING JOINTLY",
     "cards": [C("PENSIONS + IRA", "$28,000", "accent", "28,000"), C("BOTH BENEFITS", "$40,000 → half = $20,000", "accent2", "half"),
               C("COMBINED", "$48,000 · above $44,000", "alert", "48,000")],
     "vo": ("A married example. A couple filing jointly has $28,000 from pensions and IRA withdrawals, and $40,000 a year "
            "in Social Security between them. Half of the benefits is $20,000. Combined income: $48,000. That's above the "
            "$44,000 line, so up to 85% of their benefits can be taxable. The worksheet in Publication 915 works out the "
            "exact amount, and for many couples in this range it ends up well under the maximum.")},
    {"type": "checklist", "chapter": "What raises combined income", "title": "THESE CAN PUSH YOU OVER",
     "items": [I("Big IRA or 401(k) withdrawals", "withdrawals"), I("Required minimum distributions", "required"),
               I("Selling investments at a gain", "selling"), I("A part-time job", "part-time")],
     "vo": ("Watch out for things that push combined income up in one year: a big IRA or 401(k) withdrawal, required "
            "minimum distributions, selling investments at a gain, or starting a part-time job. Spreading large "
            "withdrawals over several years can keep more of your benefit tax-free.")},
    Q("Are Roth withdrawals counted?", "Qualified Roth withdrawals don't count.",
      ("Do Roth IRA withdrawals count? Qualified withdrawals from a Roth IRA are tax-free and are not included in "
       "combined income, which is why many retirees use Roth savings to cover big expenses without making more of "
       "their Social Security taxable."), "Roth withdrawals"),
    Q("Does SSI get taxed?", "No. SSI is not taxable.",
      ("And SSI? Supplemental Security Income is not taxable at all. This whole formula applies to Social Security "
       "retirement, survivor and disability benefits, not SSI."), "What about SSI?"),
], [F("1993", "tax"), F("915", "p915"), F("$28,000", "p915", note="example"), F("$40,000", "p915", note="example"),
    F("$48,000", "p915", note="28,000 + 20,000"), F("401(k)", "p915")])

# ---------------------------------------------------------------- 06 · mistakes
extend(6, [
    Q("I already made one of these. Now what?", "Some can still be fixed.",
      ("If you've already made one of these mistakes, don't panic. Some can still be fixed. An error in your earnings "
       "record can be corrected, usually with old W-2s or tax returns. If you claimed within the last 12 months, you "
       "can withdraw your application and repay what you received. And if you're past full retirement age, you can "
       "suspend your benefit to earn delayed credits until 70."), "Already made one?"),
    {"type": "cards", "chapter": "A bonus mistake", "label": "BONUS MISTAKE",
     "cards": [C("THE MISTAKE", "Not reporting changes", "alert", "reporting"),
               C("EXAMPLES", "Marriage · divorce · moving · new job", "accent", "marriage"),
               C("THE FIX", "Report within 10 days", "accent2", "report")],
     "vo": ("And a bonus mistake: not reporting changes. If you get benefits, especially SSI or disability, you must "
            "tell Social Security about things like a marriage, a divorce, moving, or starting work. Report changes "
            "promptly, generally within 10 days after the end of the month. Late reporting is one of the most common "
            "reasons people get an overpayment letter asking for money back.")},
    Q("Does claiming early hurt my spouse's benefit?", "It can lower the survivor check.",
      ("Does claiming early hurt your spouse? It doesn't lower their spousal benefit, which is based on your full "
       "benefit amount. But it can lower what they get as a survivor, because a widow or widower generally gets what "
       "you were actually receiving. That's the hidden cost of mistake number two."), "Spouse impact"),
    Q("What's the single most important step?", "Open your account and look at your numbers.",
      ("If you only do one thing after this video, open your my Social Security account and look at two pages: your "
       "estimated benefits at each age, and your earnings history. Those two pages prevent most of the mistakes on "
       "this list."), "Do this today"),
], [F("2027", "cola27", "literal"), F("85", "tax"), F("12", "early", note="withdraw within 12 months")])

# ---------------------------------------------------------------- 07 · Medicare costs
extend(7, [
    {"type": "cards", "chapter": "All the IRMAA brackets", "label": "2027 PART B BY INCOME · SINGLE",
     "cards": [C("UP TO $112,000", "$209.40", "accent", "standard"), C("$112,000 – $141,000", "$293.10", "accent2", "141,000"),
               C("$141,000 – $177,000", "$418.80", "alert", "177,000"), C("$177,000 – $212,000", "$544.40", "alert", "212,000")],
     "vo": ("Here are the brackets for single filers in 2027. Up to $112,000, you pay the standard $209.40. From $112,000 "
            "to $141,000, $293.10. From $141,000 to $177,000, $418.80. From $177,000 to $212,000, $544.40. Above that it "
            "keeps climbing. For married couples filing jointly, each income line is doubled.")},
    Q("Can one big IRA withdrawal raise my premium?", "Yes, two years later.",
      ("Can one big IRA withdrawal or a home sale push you into a higher bracket? Yes, and it shows up two years later, "
       "because Medicare looks back at your tax return from two years earlier. If you're planning a large withdrawal "
       "or sale, it's worth checking the brackets first. Sometimes splitting it across two tax years keeps you under "
       "the line."), "One big withdrawal"),
    Q("Do I pay Part A?", "Usually not, if you worked 10 years.",
      ("Do you pay a premium for Part A? Usually not. If you or your spouse worked and paid Medicare taxes for about 10 "
       "years, Part A hospital coverage is premium-free. Part A does have its own deductible when you're admitted to a "
       "hospital, which is another gap that Medigap or an Advantage plan helps cover."), "Part A cost"),
    Q("What about drug costs?", "Part D has a yearly out-of-pocket cap.",
      ("And prescription drugs? Part D plans set their own premiums, but there's now a yearly cap on what you pay out "
       "of pocket for covered drugs, which has been a big relief for people with expensive prescriptions. Compare "
       "plans every fall, because drug lists and prices change each year."), "Drug costs"),
], [F("$141,000", "partb27", "literal"), F("$177,000", "partb27", "literal"), F("$212,000", "partb27", "literal"),
    F("$418.80", "partb27", "literal"), F("$544.40", "partb27", "literal"), F("2026", "partb27", "literal"), F("10", "mc_parts")])

# ---------------------------------------------------------------- 08 · earnings limit
extend(8, [
    {"type": "cards", "chapter": "Year you reach full age example", "label": "EXAMPLE · TURNING 67 IN SEPTEMBER 2027",
     "cards": [C("EARNED JAN–AUG", "$70,920", "accent", "70,920"), C("OVER $67,920", "$3,000", "alert", "3,000"),
               C("WITHHELD (1 PER 3)", "$1,000", "alert", "1,000")],
     "vo": ("Another example, for the year you reach full retirement age. You turn 67 in September 2027 and earn $70,920 "
            "from January through August. Only those months count. You're $3,000 over the $67,920 limit, and at $1 for "
            "every $3, that's just $1,000 withheld. From September on, you can earn any amount.")},
    {"type": "headline", "chapter": "The first-year monthly rule", "pill": "FIRST YEAR RULE",
     "lines": [L("Retired mid-year?"), L("There's a monthly test", "accent", "monthly")],
     "sub": {"text": "$2,130 a month in 2027, under full retirement age.", "color": "accent2", "cue": "2,130"},
     "vo": ("There's also a special rule for your first year of retirement. If you retire in the middle of the year and "
            "already earned more than the annual limit, Social Security can still pay you for any whole month you earn "
            "under $2,130 and don't do substantial self-employment work. So a big paycheck in spring doesn't cancel "
            "your benefits for the fall.")},
    Q("Does my spouse's benefit get withheld too?", "It can, if it's on your record.",
      ("If your spouse gets benefits on your record and you go over the limit, their benefit can be withheld too. "
       "But if your spouse is the one working, their earnings only affect their own benefit."), "Family benefits"),
    Q("Do I have to report my earnings?", "Yes. Report changes to avoid an overpayment.",
      ("Do you have to report your earnings? Yes. Give Social Security an estimate when you apply and update it if it "
       "changes. If you don't, they'll find out from your tax records later and send you a bill for the overpayment, "
       "which is much harder on your budget than adjusting in advance."), "Report earnings"),
], [F("401(k)", "work"), F("$70,920", "work", note="example"), F("$3,000", "work", note="70,920 - 67,920"),
    F("$1,000", "work", note="3,000 / 3")])

# ---------------------------------------------------------------- 09 · Advantage vs Medigap
extend(9, [
    {"type": "cards", "chapter": "Costs side by side", "label": "HOW THE BILLS LOOK",
     "cards": [C("ADVANTAGE", "Low premium · copays · yearly cap", "accent", "advantage"),
               C("MEDIGAP", "Higher premium · small or no bills", "accent2", "medigap"),
               C("BOTH", "You still pay the Part B premium", "alert", "both")],
     "vo": ("Here's how the bills feel. With Advantage, you pay a low premium and then copays when you use care, up to the "
            "plan's yearly out-of-pocket limit. With Medigap, you pay a higher premium every month and then small or no "
            "bills when you see a doctor. With both, you still pay your Part B premium. A healthy person who rarely "
            "sees a doctor often pays less with Advantage. Someone with frequent care often pays less with Medigap.")},
    Q("Can I have both?", "No. Medigap doesn't work with Advantage.",
      ("Can you have both? No. Medigap policies only work with Original Medicare. If you join a Medicare Advantage plan, "
       "a Medigap policy won't pay anything, so don't pay for both."), "Can I have both?"),
    Q("What about the 20% under Original Medicare?", "That's the main gap Medigap fills.",
      ("Remember the 20% coinsurance under Original Medicare? There's no yearly cap on it. A serious illness can mean "
       "thousands of dollars in bills. Filling that gap is the main reason people buy Medigap."), "The 20% gap"),
    Q("Who can help me choose for free?", "Your state's SHIP counselors.",
      ("Who can help you choose without a sales pitch? Every state has a State Health Insurance Assistance Program, "
       "called SHIP, with free, unbiased counselors. They don't sell plans, and they can compare options for your "
       "doctors and prescriptions."), "Free help"),
], [F("20%", "mc_parts"), F("72", "mc_gap", note="example age")])

# ---------------------------------------------------------------- 10 · spousal
extend(10, [
    {"type": "cards", "chapter": "Divorced and widowed spouses", "label": "NOT MARRIED ANYMORE?",
     "cards": [C("DIVORCED", "Married 10+ years · may still qualify", "accent", "divorced"),
               C("WIDOWED", "Survivor benefits can be up to 100%", "accent2", "widowed")],
     "vo": ("If you're no longer married, you may still qualify. A divorced spouse can get benefits on an ex's record if "
            "the marriage lasted at least 10 years and you haven't remarried. And if your spouse has died, survivor "
            "benefits can be up to 100% of what they were getting. We cover both in their own videos.")},
    Q("Does my spousal benefit lower my spouse's check?", "No. Not by a single dollar.",
      ("Does your spousal benefit take anything from your spouse? No. Not a single dollar. It's paid on top. Their check "
       "stays exactly the same."), "Does it cost my spouse?"),
    Q("What if I'm younger than my spouse?", "You can't claim until you're 62.",
      ("What if you're much younger than your spouse? You still have to be at least 62 to claim a spousal benefit, "
       "unless you're caring for their child who is under 16 or disabled. Your spouse can claim first, and you join "
       "later."), "Age gap"),
    Q("Does a government pension reduce it?", "Not anymore. The rule was repealed.",
      ("And if you have a pension from a job that didn't pay Social Security taxes, like some teachers or police? The "
       "rule that used to cut spousal and survivor benefits for those pensions was repealed by Congress in 2025, "
       "for benefits payable from January 2024 on. So that reduction no longer applies."), "Government pensions"),
], [F("10", "spouse"), F("100%", "surv"), F("16", "spouse"), F("2024", "spouse"), F("2025", "spouse")])
