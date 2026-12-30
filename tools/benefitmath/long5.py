from gen import F, K, Q, X, extend

# 11 (+250)
extend(11, [
    K("Real people, real ages", "WHO TURNS WHAT IN 2027",
      [("BORN 1965", "Turns 62 · full age 67 in 2032"), ("BORN 1962", "Turns 65 · Medicare in 2027"), ("BORN 1960", "Reaches full age 67")],
      ("Let's tie this to 2027. If you were born in 1965, you turn 62 this year, the earliest age to claim, and your full "
       "retirement age of 67 arrives in 2032. Born in 1962? You turn 65 in 2027, so your Medicare window opens this year, "
       "even though full retirement age is still two years away. And born in 1960? You reach your full retirement age of 67 "
       "in 2027, so the earnings limit disappears for you this year and delayed credits start building if you wait.")),
    X("What to do in the year before full age", "THE YEAR BEFORE FULL AGE",
      ["Review your estimate at full age and at 70", "Decide: claim, or keep waiting", "Medicare already set up?", "Plan taxes for the new income"],
      ("In the year before your full retirement age, do four things. Look at your estimate at full age and at 70. Decide "
       "whether you'll claim at full age or keep waiting for credits. Make sure Medicare is already set up from 65. And plan "
       "for taxes on the new income, because Social Security plus other income can make part of your benefit taxable.")),
    Q("If I'm already collecting early, does full age matter?", "Yes. Withholding ends and credits can apply.",
      ("If you already claimed early, does reaching full retirement age matter? Yes. The earnings test stops, and if any "
       "benefits were withheld because of work, your monthly amount is recalculated upward to give you credit for those "
       "months."), "Already collecting?"),
], [F("1965", "fra"), F("1962", "fra"), F("1960", "fra"), F("2032", "fra"), F("2027", "fra"), F("62", "early"), F("65", "mc_signup", "literal"),
    F("67", "fra"), F("70", "delay")])

# 12 (+290)
extend(12, [
    K("Two people who avoided it", "EXAMPLES · NO PENALTY",
      [("MARIA · 66", "Works at a hospital · 3,000 staff"), ("DELAYS PART B", "Job plan pays first"), ("RETIRES AT 68", "Signs up in month 1")],
      ("Here's the right way, as an example. Maria is 66 and works at a hospital with thousands of employees. Her job "
       "health plan pays first, so she delays Part B with no penalty. When she retires at 68, she asks HR for form CMS-L564 "
       "on her last week and signs up for Part B in the first month after her job ends. No penalty, no gap. Compare that with "
       "David from earlier, who relied on COBRA and pays 20% more for life. Same idea, different coverage type, very "
       "different result.")),
    K("Part A penalty too?", "PART A · ONLY IF YOU PAY A PREMIUM",
      [("MOST PEOPLE", "Premium-free · no penalty"), ("IF YOU BUY PART A", "10% penalty possible"), ("LENGTH", "Twice the years you waited")],
      ("Is there a Part A penalty? Only for people who have to buy Part A because they don't have enough work credits. For "
       "them, a 10% penalty can apply, and it lasts for twice the number of years they could have had Part A but didn't sign "
       "up. Most people get Part A premium-free and never face this.")),
    Q("Can Medicare waive the penalty?", "Sometimes, if you were misinformed.",
      ("Can the penalty ever be waived? In some cases, yes, for example if you were given wrong information by a federal "
       "employee, or in certain special situations. You can ask for equitable relief. Keep any written proof of what you were "
       "told."), "Waivers"),
], [F("66", "mc_work", note="example"), F("68", "mc_work", note="example"), F("564", "mc_work"), F("20%", "mc_pen"), F("10%", "mc_pen")])

# 13 (+190)
extend(13, [
    K("Survivor benefits and work", "WORKING WHILE ON SURVIVOR BENEFITS",
      [("UNDER FULL AGE", "Earnings test applies"), ("2027 LIMIT", "$25,560"), ("AFTER FULL AGE", "No limit")],
      ("If you're a widow or widower under full retirement age and still working, the earnings test applies to survivor "
       "benefits too. In 2027 the limit is $25,560 a year, with $1 withheld for every $2 over. After full retirement age, "
       "there's no limit. Many younger survivors wait to claim until they stop working, or until full retirement age.")),
    Q("Does the survivor get the COLA too?", "Yes. Survivor checks rise every year.",
      ("Do survivor benefits get the yearly raise? Yes. Survivor benefits rise with every cost-of-living adjustment, "
       "including the 3.6% raise for 2027."), "Yearly raise"),
    Q("What if my spouse never claimed and was young?", "Benefits are based on their work record.",
      ("What if your spouse died young, before ever claiming? Survivor benefits are based on their work record, calculated "
       "as if they had reached full retirement age. Even people with fairly short careers can leave meaningful survivor "
       "benefits for a spouse and children."), "Young spouse"),
], [F("$25,560", "cola27", "literal"), F("2027", "cola27", "literal"), F("3.6%", "cola27", "literal")])

# 14 (+280)
extend(14, [
    K("Example check", "EXAMPLE · MARK, 54",
      [("WORKED", "30 years as a mechanic"), ("CONDITION", "Severe back injury"), ("SSDI", "≈ his full retirement benefit")],
      ("An example. Mark is 54 and worked thirty years as a mechanic before a severe back injury. He can't stand for long or "
       "lift. Because he's over 50, his age and work history count in step five. If approved, his SSDI would be roughly equal "
       "to the full retirement benefit he'd get at full retirement age, with no early-claiming reduction. After 24 months of "
       "SSDI, he'd get Medicare. And at 67, SSDI simply turns into his retirement benefit.")),
    K("Compassionate allowances", "FASTER DECISIONS",
      [("COMPASSIONATE ALLOWANCES", "Serious conditions, fast"), ("TERMINAL ILLNESS", "Expedited"), ("VETERANS", "Some faster rules")],
      ("Some cases move much faster. Social Security has a list of serious conditions called Compassionate Allowances, like "
       "certain cancers and ALS, where decisions can come in weeks. Terminal illness cases are expedited, and some veterans "
       "with high VA disability ratings get faster processing too.")),
    Q("Can my family get benefits too?", "Children and some spouses can.",
      ("Can your family get benefits on your SSDI? Yes. Children under 18, or 19 in high school, and a spouse caring for "
       "your child under 16, or a spouse 62 or older, may qualify, up to a family maximum."), "Family benefits"),
], [F("54", "dib", note="example"), F("30", "dib", note="example"), F("50", "dib"), F("24", "dib"), F("67", "fra"), F("18", "dib"),
    F("19", "dib"), F("16", "dib"), F("62", "dib")])

# 15 (+400)
extend(15, [
    K("Three people, three answers", "WHO SHOULD WAIT?",
      [("SARAH · SINGLE, HEALTHY", "Has savings → waits to 70"), ("JOE · MARRIED, HIGHER EARNER", "Waits for his wife's sake"),
       ("PAM · HEALTH ISSUES", "Claims at 64")],
      ("Three examples. Sarah is single, healthy, with good savings and family who lived into their nineties. She waits to "
       "70 to get the biggest income for a long life. Joe is married and the higher earner. He waits mainly because his "
       "wife may live many years on his check as a survivor. Pam has serious health issues and modest savings. For her, "
       "claiming at 64 makes more sense. None of them is wrong. Each fits their own situation.")),
    K("Waiting vs. buying an annuity", "WHY SOME CALL IT THE BEST ANNUITY",
      [("RISES WITH INFLATION", "Every year"), ("LASTS", "For life"), ("BACKED BY", "The federal government")],
      ("Why do planners call delaying Social Security the best annuity you can buy? Because each year you wait buys more "
       "lifetime income that rises with inflation every year, lasts as long as you live, protects a surviving spouse, and is "
       "backed by the federal government. Private annuities with inflation protection are expensive and hard to find. Waiting "
       "costs you only the checks you skip.")),
    Q("What if I change my mind at 68?", "Claim any month. Credits stop there.",
      ("What if you planned to wait to 70 but change your mind at 68? No problem. You can claim any month. Your benefit "
       "includes the credits you earned up to then. You can even ask for up to six months of retroactive benefits after full "
       "retirement age, though that reduces the credits."), "Change your mind"),
    X("Decide in 4 questions", "SHOULD YOU WAIT? ASK…",
      ["Am I healthy, with long-lived parents?", "Can I cover the years without the check?", "Am I the higher earner in a marriage?",
       "Would waiting make me anxious or in debt?"],
      ("Decide with four questions. Am I healthy, and did my parents live long? Can I cover the waiting years without "
       "stress? Am I the higher earner in a marriage? And would waiting make me anxious or push me into debt? Yes to the "
       "first three and no to the last usually points to waiting.")),
], [F("70", "delay"), F("64", "early"), F("68", "delay")])

# 16 (+140)
extend(16, [
    X("Your next step", "YOUR NEXT STEP",
      ["Check your work credits", "List income and assets", "Gather medical records", "Apply once for both"],
      ("Your next step: check your work credits in your my Social Security account to see whether SSDI is possible. List "
       "your income and assets to see whether SSI is possible. Gather your medical records. And apply once, because Social "
       "Security checks both programs at the same time. Then follow up on every letter, and appeal if you're denied, because "
       "many people win on appeal.")),
])

# 17 (+280)
extend(17, [
    K("Example: a stay-at-home parent", "EXAMPLE · BACK TO WORK AT 50",
      [("WORKED", "8 years before kids"), ("CREDITS", "32"), ("NEEDS", "8 more · 2 years of work")],
      ("An example. Jenny worked eight years before raising her children, earning 32 credits. At 50 she wonders if she can "
       "get her own Social Security. She needs 40, so eight more credits, which is just two years of earning at least $7,880 "
       "a year at 2027 levels. Even a part-time job gets her there. And every year of work also replaces a zero in her "
       "35-year average. Even with her own benefit, she may still get a spousal top-up if half her husband's is bigger.")),
    K("Immigrants and credits", "WORKED IN ANOTHER COUNTRY?",
      [("AGREEMENTS", "Totalization with many countries"), ("COMBINE", "Credits from both"), ("ASK", "Social Security")],
      ("If you worked in another country, the U.S. has totalization agreements with many countries. They can let you "
       "combine work periods to qualify for benefits in one or both countries, and avoid paying Social Security tax twice. "
       "Ask Social Security which agreement applies to you.")),
    Q("Do credits from a past marriage help me?", "No, but the record might.",
      ("Do your ex-spouse's credits count toward your own 40? No, credits belong to each worker. But if the marriage lasted "
       "ten years, you might get benefits on your ex's record instead."), "Credits and marriage"),
], [F("32", "calc", note="8 years x 4"), F("50", "calc", note="example age"), F("$7,880", "cola27", note="4 x 1,970"),
    F("2027", "cola27", "literal"), F("35", "calc"), F("40", "calc")])

# 18 (+320)
extend(18, [
    K("A first-year example", "EXAMPLE · SUSAN'S FIRST YEAR",
      [("PARTS A + B", "At 65"), ("MEDIGAP PLAN G", "Fills the gaps"), ("PART D", "Covers her 3 prescriptions")],
      ("Here's an example of how it fits together. Susan turns 65. She signs up for Parts A and B during her window. She "
       "chooses Original Medicare with a Medigap Plan G, because she wants to keep her specialists anywhere, and a Part D plan "
       "that covers her three prescriptions. Her monthly costs are the Part B premium, the Medigap premium and the drug plan "
       "premium. After the $292 Part B deductible, Plan G pays nearly everything else for covered care.")),
    K("Advantage version", "EXAMPLE · TOM'S FIRST YEAR",
      [("PARTS A + B", "At 65"), ("ADVANTAGE PLAN", "Includes drugs and dental"), ("COSTS", "Copays up to a yearly cap")],
      ("Now Tom. He also signs up for Parts A and B, then joins a Medicare Advantage plan that includes drug coverage and "
       "some dental. He pays his Part B premium, a low or zero plan premium, and copays when he uses care, up to the plan's "
       "yearly limit. He must use the plan's network for most care. Both paths are valid. They just trade premium against "
       "freedom and predictability.")),
    Q("Can I switch later?", "Every fall, yes. Medigap is the tricky part.",
      ("Can you switch paths later? Every fall, from October 15 to December 7, you can switch between Original Medicare and "
       "Advantage, or change plans. The catch is Medigap: outside your first window, insurers in most states can use health "
       "questions."), "Switching"),
], [F("65", "mc_signup", "literal"), F("$292", "partb27", "literal"), F("15", "mc_ma")])

# 19 (+340)
extend(19, [
    K("How Social Security finds the record", "NO SOCIAL SECURITY NUMBER FOR YOUR EX?",
      [("FULL NAME", "As used during marriage"), ("DATE OF BIRTH", "Or an approximate age"), ("PARENTS' NAMES", "Helpful")],
      ("Many people don't have their ex's Social Security number. That's okay. Give Social Security your ex's full name as "
       "used during the marriage, their date of birth or approximate age, and if possible the names of their parents. Your "
       "marriage certificate and divorce decree help too. Social Security can usually find the record with that.")),
    K("Example with numbers", "EXAMPLE · CAROL",
      [("MARRIED", "14 years · divorced at 45"), ("HER OWN AT 67", "$1,050"), ("HALF OF EX'S", "$1,400"), ("SHE GETS", "$1,400")],
      ("Another example. Carol was married for fourteen years and divorced at 45. She never remarried. At her full retirement "
       "age of 67, her own benefit is $1,050. Her ex's full benefit is $2,800, so half is $1,400. Carol gets her own $1,050 "
       "plus a $350 top-up, $1,400 in total. If her ex dies later, she may step up to a survivor benefit of up to 100% of "
       "what he was getting.")),
    Q("Does my ex's new spouse lose anything?", "No. Each benefit is separate.",
      ("Does your ex's new spouse lose anything when you claim? No. Each spouse's benefit is calculated separately, and "
       "neither reduces the other or your ex's own check. The family maximum doesn't apply to divorced spouses."), "New spouse"),
], [F("14", "spouse", note="example"), F("45", "spouse", note="example"), F("67", "fra"), F("$1,050", "spouse", note="example"),
    F("$2,800", "spouse", note="example"), F("$1,400", "spouse", note="50% of 2,800"), F("$350", "spouse", note="1,400 - 1,050"),
    F("100%", "surv")])

# 20 (+340)
extend(20, [
    K("Example near the line", "EXAMPLE · $114,000 SINGLE",
      [("INCOME", "$114,000 → over by $2,000"), ("COST", "$1,004.40 a year"), ("FIX", "Lower income by $2,000+")],
      ("Here's why the cliff matters. A single retiree has income of $114,000, just $2,000 over the line. That costs them "
       "$1,004.40 a year in extra Part B premiums, plus the Part D surcharge. If they could have shifted $2,000 of income to "
       "another year, for example by delaying an IRA withdrawal or giving through a qualified charitable distribution, they'd "
       "have saved more than the $2,000 itself in premiums. Near the line, every dollar matters.")),
    K("The notice and what to do", "YOUR IRMAA NOTICE",
      [("ARRIVES", "Late in the year"), ("SAYS", "Income used and your amount"), ("CHECK", "Is the tax year right?")],
      ("Social Security usually sends an IRMAA notice late in the year for the coming year. It shows which tax year's income "
       "was used and your new amount. Check it. If the income is wrong, for example an amended return, or you had a life "
       "change, you can ask for a new decision.")),
    Q("Do both spouses pay?", "Yes, each one on Medicare.",
      ("If you're married and both on Medicare, does each of you pay IRMAA? Yes. It's based on your joint income, and each "
       "spouse on Medicare pays the surcharge, so it doubles for the household."), "Both spouses"),
], [F("$114,000", "partb27", note="example"), F("$2,000", "partb27", note="114,000 - 112,000"), F("$1,004.40", "partb27", note="83.70 x 12")])
