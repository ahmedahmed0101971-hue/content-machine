from gen import F, K, Q, X, extend, photo

# 01 · 62 vs 67 vs 70  (+~250)
extend(1, [
    K("Inflation makes the gap bigger", "THE SAME 3.6% RAISE ON EACH CHECK",
      [("AT 62 · $1,400", "+$50.40 a month"), ("AT 67 · $2,000", "+$72.00 a month"), ("AT 70 · $2,480", "+$89.28 a month")],
      ("One more thing most calculators skip. Every cost-of-living raise is a percentage of your check. The 3.6% raise for "
       "2027 adds $50.40 to a $1,400 check, $72 to a $2,000 check, and $89.28 to a $2,480 check. So the dollar gap between "
       "early and late claimers doesn't stay fixed. It grows a little every single year, for as long as you live. Over a "
       "twenty or thirty year retirement, that quiet compounding is a big part of why waiting can pay off for people who "
       "live a long time.")),
    X("The worst reason to claim early", "DON'T CLAIM EARLY JUST BECAUSE…",
      ["A friend or coworker did", "You're afraid the system will vanish", "You want to 'get yours' first", "You never checked your numbers"],
      ("And here are the worst reasons to claim early. Because a friend or coworker did. Because you heard on the news that "
       "Social Security is going broke. Because you want to get your money before someone else does. Or because you never "
       "actually looked at your numbers. None of those is about your health, your savings, or your family. Make the "
       "decision on your own situation, because you'll live with it for the rest of your life.")),
], [F("3.6%", "cola27", "literal"), F("$50.40", "early", note="3.6% of 1,400"), F("$72.00", "delay", note="3.6% of 2,000"),
    F("$89.28", "delay", note="3.6% of 2,480"), F("$72", "delay", note="3.6% of 2,000")])

# 02 · COLA  (+~650)
extend(2, [
    K("A full example", "EXAMPLE · $1,850 CHECK IN 2026",
      [("3.6% RAISE", "+$66.60"), ("NEW GROSS", "$1,916.60"), ("PART B INCREASE", "−$6.50"), ("NET DEPOSIT CHANGE", "+$60.10")],
      ("Let's walk through one complete example. Say your gross Social Security in 2026 was $1,850 a month. A 3.6% raise "
       "adds $66.60, so your new gross benefit is $1,916.60. If your Part B premium comes out of your check, it goes up "
       "$6.50. So your deposit goes up by about $60.10 a month. That's a little over $720 more for the whole year. Social "
       "Security always rounds benefits down to the whole dollar, so your notice may show a few cents less than a "
       "calculator does.")),
    K("History of the COLA", "RECENT COST-OF-LIVING RAISES",
      [("WHY IT EXISTS", "Keeps pace with prices"), ("WHEN SET", "Every October"), ("STARTS", "January checks")],
      ("Why does the COLA exist at all? Before 1975, benefits only went up when Congress voted to raise them. Since then, "
       "the raise has been automatic, tied to inflation, so your check keeps up with prices without anyone having to vote. "
       "The new number is announced every October and starts with January payments. Some years it's large, some years it's "
       "small, and in a few years with no inflation it was zero. The point isn't to make you richer. It's to make sure "
       "your check buys about the same amount every year.")),
    Q("Does the COLA apply if I haven't claimed yet?", "Yes. Your future benefit grows too.",
      ("A great question: does the COLA help you if you haven't claimed yet? Yes. Once you turn 62, cost-of-living "
       "adjustments are applied to your benefit amount even if you're not collecting yet. So waiting doesn't mean missing "
       "out on these raises. They're built into whatever check you eventually start."), "Not claiming yet?"),
    Q("Why does my COLA notice say something different?", "Rounding, deductions, or a recalculation.",
      ("If your COLA notice doesn't match your own math, there are usually three reasons. Benefits are rounded down to the "
       "whole dollar. Deductions like Medicare premiums or tax withholding changed. Or your benefit was recalculated "
       "because you worked last year and had a new high-earning year. If none of those fit, call Social Security and ask "
       "them to explain the notice line by line."), "Notice doesn't match?"),
    X("How the raise affects other programs", "A RAISE CAN AFFECT…",
      ["SSI or Medicaid income limits", "Housing assistance rent", "SNAP food benefits", "How much of your benefit is taxed"],
      ("Here's something people rarely hear. A bigger Social Security check can affect other programs that look at "
       "income. Housing assistance may recalculate your rent. SNAP food benefits can change a little. Some Medicaid and "
       "Medicare Savings Program limits look at income. And a higher benefit can push a few more dollars into the taxable "
       "range. Usually the change is small, but if you're close to a limit, report your new amount when those programs "
       "ask, so you're not surprised later.")),
    K("Will benefits keep rising?", "LOOKING AHEAD",
      [("EVERY YEAR", "A new COLA in October"), ("DEPENDS ON", "Inflation from July to September"), ("PLAN WITH", "Today's real deposit")],
      ("Will benefits keep rising? There will be a new COLA announcement every October, and it will depend on inflation "
       "in July, August and September. Nobody can tell you the 2028 number today, so be careful with videos that promise a "
       "specific raise far in advance. The smart move is to budget with your real 2027 deposit, and treat any future raise "
       "as a bonus that helps you keep up with prices.")),
], [F("$1,850", "cola27", note="example"), F("$66.60", "cola27", note="3.6% of 1,850"), F("$1,916.60", "cola27", note="1,850 + 66.60"),
    F("$60.10", "cola27", note="66.60 - 6.50"), F("$720", "cola27", note="60.10 x 12"), F("1975", "cola27"),
    F("2028", "cola27"), F("62", "early")])

# 03 · payment schedule  (+~700)
extend(3, [
    K("Find your exact day", "EXAMPLES",
      [("BORN MARCH 4", "2nd Wednesday · Jan 13"), ("BORN JULY 15", "3rd Wednesday · Jan 20"), ("BORN OCT 28", "4th Wednesday · Jan 27")],
      ("Let's do a few examples so you can find yourself. If you were born on March 4th, you're in the 1st to 10th group, "
       "so you're paid on the second Wednesday: January 13. Born on July 15th? You're in the 11th to 20th group, the third "
       "Wednesday: January 20. Born October 28th? The fourth Wednesday: January 27. Only the day of the month matters, not "
       "the month or the year you were born.")),
    K("Why some people are paid on the 3rd", "THE 3RD OF THE MONTH",
      [("BEFORE MAY 1997", "Paid on the 3rd"), ("SSI + SOCIAL SECURITY", "Social Security on the 3rd"), ("SOME OTHERS", "e.g. living abroad")],
      ("Why are some people always paid on the 3rd? Before June 1997, everyone got Social Security on the 3rd of the month. "
       "When the Wednesday schedule started, people already getting benefits kept the 3rd. That's why the pre-May-1997 group "
       "still has it. People who get both SSI and Social Security are also paid on the 3rd, and so are some people who live "
       "outside the United States. If your date doesn't match the birthday rule, one of these is probably why.")),
    X("Direct deposit timing", "MONEY NOT IN YOUR ACCOUNT YET?",
      ["Banks post at different times", "Some credit unions post early", "Check after midday", "Weekend? Next business day"],
      ("Another common worry: it's payment day and the money isn't there at 6 a.m. Social Security sends payments to banks "
       "for the scheduled day, but each bank posts deposits on its own timing. Some post at midnight, some later in the "
       "morning, and some credit unions even post a day early. Wait until the afternoon before you worry. If a full business "
       "day passes, then contact your bank first, and then Social Security.")),
    Q("Can I change my payment date?", "Usually no. It's set by the rules.",
      ("Can you ask to change your payment date to match your rent? Usually not. The date is set by your birthday or by when "
       "you started benefits. What you can do is set up automatic bill payments a few days after your usual date, so you "
       "never get caught short."), "Change my date?"),
    K("Rest of 2027 at a glance", "OTHER 2027 MONTHS · WHAT TO WATCH",
      [("MAY SSI", "Paid early on April 30"), ("AUGUST SSI", "Paid early on July 30"), ("BIRTHDAY GROUPS", "Always on Wednesdays")],
      ("A quick look at the rest of 2027. In two months, the SSI payment moves earlier because the 1st falls on a weekend: "
       "the May payment arrives on Friday, April 30, and the August payment on Friday, July 30. Those months will look like "
       "you got two payments, and then none. The birthday groups keep their Wednesdays all year, and we'll post the next "
       "quarter's dates before April.")),
    X("Protect your payment", "PROTECT YOUR PAYMENT",
      ["Never give out your bank login", "Change bank info only at ssa.gov", "Turn on bank alerts", "Report a missing payment fast"],
      ("Finally, protect your payment. Scammers try to redirect benefits by changing bank details. Never give anyone your "
       "bank login or a sign-in code. Only change direct deposit through your my Social Security account or by calling "
       "Social Security directly. Turn on deposit alerts with your bank so you know the minute money arrives. And if a "
       "payment is missing, report it quickly. The sooner you report it, the faster it can be traced.")),
], [F("1997", "pay27", "literal"), F("13", "pay27"), F("15", "pay27"), F("28", "pay27"), F("30", "pay27"),
    F("2027", "pay27", "literal")])

# 04 · Medicare 7-month window  (+~650)
extend(4, [
    K("Three examples", "WHEN COVERAGE STARTS · EXAMPLES",
      [("SIGN UP IN APRIL", "June birthday → starts June 1"), ("SIGN UP IN JUNE", "Starts July 1"), ("SIGN UP IN AUGUST", "Starts September 1")],
      ("Let's run three examples for someone turning 65 in June. If they sign up in April, before the birthday month, "
       "coverage starts June 1, right on time. If they sign up in June, their birthday month, coverage starts July 1. And if "
       "they wait until August, coverage starts September 1. All three avoid the penalty, but only the first one avoids a "
       "gap. If you have no other insurance, that gap could mean paying full price for a doctor visit or a hospital stay.")),
    X("How to sign up", "HOW TO SIGN UP",
      ["Online at ssa.gov", "By phone with Social Security", "At a local office", "Railroad workers: the RRB"],
      ("How do you actually sign up? The easiest way is online through Social Security's website. It takes about ten "
       "minutes, and you don't have to apply for retirement benefits at the same time. You can also call Social Security or "
       "visit a local office. If you worked for a railroad, you sign up through the Railroad Retirement Board instead. "
       "Keep the confirmation, and watch the mail for your red, white and blue Medicare card.")),
    K("Your card and your first bill", "AFTER YOU SIGN UP",
      [("CARD", "Arrives by mail"), ("NOT ON SOCIAL SECURITY?", "Part B bill comes by mail"), ("ON SOCIAL SECURITY", "Taken from your check")],
      ("What happens after you sign up? Your Medicare card arrives by mail. If you're already getting Social Security, the "
       "Part B premium is taken out of your check automatically. If you're not, Medicare sends you a bill, often for a few "
       "months at once at first. Don't ignore it. If you don't pay, your Part B coverage can end, and getting it back can "
       "be hard.")),
    Q("Do I need to do anything if I get it automatically?", "Check the card and decide on Part B and drugs.",
      ("If you're enrolled automatically, is there anything to do? Yes, two things. Check that your card arrived and the "
       "dates are right. And decide whether you need Part B now, if you're still covered by a large employer, and which drug "
       "plan or Medicare Advantage plan you want. Automatic enrollment covers A and B, but not drug coverage."),
      "Automatic enrollment"),
    X("Choices to make in the window", "DECIDE DURING YOUR WINDOW",
      ["Original Medicare or Advantage?", "Medigap? (6-month window starts with Part B)", "Which Part D plan?", "Keep your doctors?"],
      ("Your seven-month window is also when you make the big choices. Original Medicare or a Medicare Advantage plan? If "
       "Original Medicare, do you want a Medigap policy? Remember, your best Medigap window is the six months after Part B "
       "starts. Which drug plan covers your prescriptions at the lowest cost? And do your doctors accept the plan you're "
       "considering? We have separate videos on each of these.")),
    K("Common mistakes", "TOP 3 MISTAKES AT 65",
      [("WAITING ON SOCIAL SECURITY", "And forgetting Medicare"), ("ASSUMING COBRA COUNTS", "It doesn't"), ("SKIPPING PART D", "Penalty later")],
      ("The three most common mistakes at 65. One: delaying Social Security and forgetting that Medicare doesn't start by "
       "itself. Two: thinking COBRA or a retiree plan lets you delay Part B. It doesn't. Three: skipping drug coverage "
       "because you don't take many prescriptions today, and then paying a permanent penalty later. Avoid these three and "
       "you're ahead of most people.")),
], [F("10", "mc_signup")])

# 05 · Is Social Security taxable  (+~650)
extend(5, [
    K("Above the second threshold", "EXAMPLE · SINGLE · COMBINED $40,000",
      [("OVER $34,000", "$6,000 → 85% = $5,100"), ("PLUS", "the smaller of $4,500 or half the benefits"),
       ("ROUGHLY", "≈ $9,600 taxable")],
      ("What about above the second threshold? Say you're single with combined income of $40,000 and benefits of $24,000. "
       "Over $34,000 you're $6,000 above the line, and 85% of that is $5,100. Then you add the smaller of $4,500 or half "
       "your benefits, which is $4,500. So roughly $9,600 of your benefits is taxable income. That's still well under the "
       "85% maximum, which would be $20,400. The IRS worksheet does this math for you, but now you know what it's doing.")),
    X("Where to find your numbers", "WHAT YOU NEED",
      ["Form SSA-1099 · total benefits", "Your other income on Form 1040", "Tax-exempt interest", "IRS worksheet or tax software"],
      ("Where do you find the numbers? Every January, Social Security sends Form SSA-1099, showing the total benefits you "
       "received last year. You'll also find it in your my Social Security account. Your other income comes from your tax "
       "return, plus any tax-exempt interest. Tax software and the worksheet in IRS Publication 915 do the rest. You don't "
       "need to memorize the formula, but checking it once can show you whether withholding makes sense.")),
    Q("Is the benefit taxed if it's my only income?", "Usually no.",
      ("If Social Security is your only income, is it taxed? Usually not. Half of your benefit alone is rarely above the "
       "thresholds, so many people who live only on Social Security owe no federal tax on it at all, and often don't need "
       "to file a federal return."), "Only income?"),
    Q("Are survivor and disability benefits taxed too?", "Same rules apply.",
      ("Are survivor benefits and SSDI taxed the same way? Yes. The same combined-income rules apply to retirement, "
       "survivor and disability benefits. For children who receive benefits, the benefits count as the child's income, not "
       "the parent's."), "Survivors and SSDI"),
    K("Lump-sum back pay", "GOT A BIG BACK PAYMENT?",
      [("LUMP SUM", "Can belong to earlier years"), ("IRS OPTION", "Lump-sum election"), ("RESULT", "Often lower tax")],
      ("Got a big back payment, for example after a disability approval? Part of it may belong to earlier years. The IRS "
       "has a lump-sum election that lets you figure the tax as if you'd received the money in those years, which often "
       "lowers the bill. It's explained in Publication 915, and tax software can handle it.")),
    X("Your quick action plan", "ACTION PLAN",
      ["Estimate combined income now", "Decide on Form W-4V withholding", "Keep your SSA-1099", "Check your state's rules"],
      ("Your action plan. Estimate your combined income for the year. Decide whether to have tax withheld with Form W-4V, "
       "or to make quarterly payments. Keep your SSA-1099 when it arrives in January. And check whether your state taxes "
       "benefits. Fifteen minutes now can save you a stressful April. In our later video, we cover four legal ways to "
       "lower this tax.")),
], [F("$40,000", "p915", note="example"), F("$6,000", "p915", note="40,000 - 34,000"), F("$5,100", "p915", note="85% of 6,000"),
    F("$4,500", "p915"), F("$9,600", "p915", note="5,100 + 4,500"), F("$20,400", "p915", note="85% of 24,000"),
    F("$24,000", "p915", note="example"), F("1099", "p915"), F("1040", "p915")])

# 06 · 7 mistakes  (+~600)
extend(6, [
    K("Mistake 1 in numbers", "MISTAKE 1 · WHAT IT COSTS",
      [("FULL BENEFIT", "$2,000 at 67"), ("CLAIM AT 62", "$1,400 · −$600 a month"), ("OVER 20 YEARS", "≈ $144,000 less")],
      ("Let's put mistake one in numbers. With a $2,000 full benefit, claiming at 62 gives about $1,400. That's $600 less "
       "every month. Over twenty years of checks, that's about $144,000, before counting cost-of-living raises. Sometimes "
       "claiming early is still the right call. But it should be a choice you make with that number in front of you, not "
       "an accident.")),
    K("Mistake 3 in real life", "AN EARNINGS ERROR · EXAMPLE",
      [("MISSING YEAR", "$45,000 never recorded"), ("REPLACED BY", "A low year"), ("FIX", "W-2 + call within the year")],
      ("Here's mistake three in real life. Imagine a year when you earned $45,000, but an employer reported it wrong, so "
       "your record shows almost nothing. That year might be one of your 35 best, and now a low year takes its place. Your "
       "benefit is lower for life. Errors happen more than people think, especially with job changes, name changes after "
       "marriage, or self-employment. If you spot one, gather your W-2 or tax return and contact Social Security.")),
    Q("Can I stop my benefits if I go back to work?", "Before full age: withdraw within 12 months. After: suspend.",
      ("If you claimed early and then got a great job offer, can you stop? Within 12 months you can withdraw and repay. "
       "After full retirement age, you can voluntarily suspend to earn delayed credits. In between, the earnings test may "
       "withhold benefits for you, and you get credit back at full retirement age."), "Going back to work"),
    X("Mistakes with paperwork", "PAPERWORK MISTAKES",
      ["Ignoring mail from Social Security", "Not keeping copies", "Missing appeal deadlines", "Using unofficial websites"],
      ("A few paperwork mistakes cost people too. Ignoring letters from Social Security, which often have deadlines. Not "
       "keeping copies of what you send. Missing the 60-day window to appeal a decision. And using unofficial websites that "
       "charge for free services. Everything you need is free at ssa.gov.")),
    K("The mindset that avoids all 7", "THINK OF IT AS…",
      [("INSURANCE", "Against living a long time"), ("A JOINT ASSET", "If you're married"), ("A DECISION", "Made once, with data")],
      ("Here's the mindset that avoids all seven mistakes. Think of Social Security as insurance against living a long "
       "time, not as a pot of money to grab. If you're married, treat it as a joint asset that also protects your spouse. "
       "And treat claiming as a one-time decision you make with real data from your own account.")),
    K("Which mistake is most common?", "MOST COMMON IN OUR COMMENTS",
      [("#1", "Claiming without checking"), ("#2", "Medicare timing"), ("#3", "Earnings test surprises")],
      ("If we had to pick the most common of all, it's claiming without checking the numbers, followed closely by Medicare "
       "timing mistakes, and surprise withholding from the earnings test. Tell us in the comments which one you almost "
       "made, because your story might save someone else a lot of money.")),
], [F("$2,000", "early", note="example"), F("$1,400", "early", note="70% of 2,000"), F("$600", "early", note="2,000 - 1,400"),
    F("$144,000", "early", note="600 x 12 x 20"), F("$45,000", "calc", note="example"), F("67", "fra"), F("60", "acct"),
    F("20", "early", note="years in example")])

# 07 · Medicare costs  (+~700)
extend(7, [
    K("A full-year example", "EXAMPLE · ONE YEAR ON ORIGINAL MEDICARE",
      [("PREMIUMS", "$209.40 × 12 = $2,512.80"), ("DEDUCTIBLE", "$292"), ("20% OF $3,000", "$600"), ("TOTAL", "≈ $3,404.80")],
      ("Let's add up a full year for someone on Original Medicare without a supplement. Twelve months of Part B premiums "
       "at $209.40 is $2,512.80. Add the $292 deductible. Then say they have $3,292 of covered doctor care during the year. "
       "After the deductible, 20% of the remaining $3,000 is $600. Total: about $3,404.80 for the year, before drug costs "
       "and any hospital deductible. That's why planning for Medicare costs matters even though Medicare is a great deal.")),
    K("Why premiums rise each year", "WHY THE PREMIUM GOES UP",
      [("HEALTH COSTS", "Rise most years"), ("FORMULA", "About 25% of Part B costs"), ("RESULT", "A new amount each fall")],
      ("Why does the premium go up most years? By law, the standard premium is set to cover about a quarter of the cost of "
       "Part B for people 65 and older. The government pays the rest. When doctor and outpatient costs rise, the premium "
       "rises too. The new amount is announced each fall, usually around the same time as the Social Security COLA.")),
    Q("Can my premium be more than my COLA increase?", "There's a protection for many people.",
      ("Can the Part B increase eat your whole raise? For many people, a rule called hold harmless protects them: if your "
       "Social Security check would go down because of a Part B increase, your premium is limited so your check doesn't "
       "shrink. It doesn't apply to everyone, for example people paying IRMAA or new enrollees, but it protects most "
       "long-time retirees."), "Hold harmless"),
    X("Who might qualify for help", "YOU MAY QUALIFY FOR HELP IF…",
      ["Income is limited", "Savings are modest", "You get SSI or Medicaid", "Your state has generous rules"],
      ("Who might get help with these costs? People with limited income and modest savings, people on SSI or Medicaid, and "
       "people in states with more generous rules. Each state sets some details of its Medicare Savings Programs, and some "
       "states don't count assets at all. If money is tight, apply. The worst answer is no.")),
    K("Part B costs compared", "STANDARD vs IRMAA · MONTHLY PART B",
      [("STANDARD", "$209.40"), ("FIRST IRMAA TIER", "$293.10"), ("TOP TIER", "$711.80")],
      ("To see the range, here are the monthly Part B amounts side by side. Most people pay the standard $209.40. The first "
       "income tier pays $293.10. And the very top tier pays $711.80 a month, more than three times the standard amount. "
       "Remember that these are per person, so a married couple both on Medicare pays twice.")),
    X("Your 2027 Medicare budget", "BUDGET THESE FOR 2027",
      ["Part B premium · $209.40 a month", "Part B deductible · $292", "Drug plan premium and copays", "Medigap or Advantage costs"],
      ("Build your 2027 Medicare budget with these lines: the Part B premium of $209.40 a month, the $292 deductible, your "
       "drug plan premium and copays, and either your Medigap premium or your Advantage plan's copays. Write them down once "
       "and your health costs stop being a mystery.")),
], [F("$2,512.80", "partb27", note="209.40 x 12"), F("$3,292", "mc_parts", note="example"), F("$3,000", "mc_parts", note="3,292 - 292"),
    F("$600", "mc_parts", note="20% of 3,000"), F("$3,404.80", "mc_parts", note="2,512.80 + 292 + 600"), F("25%", "mc_parts"),
    F("65", "mc_signup", "literal")])

# 08 · Earnings limit  (+~700)
extend(8, [
    K("Self-employed?", "SELF-EMPLOYED · HOW IT COUNTS",
      [("COUNTS", "Net earnings, not gross sales"), ("MONTHLY TEST", "Hours and services matter"), ("PROOF", "Your tax return")],
      ("If you're self-employed, the earnings test looks at your net earnings from self-employment, not your gross sales. "
       "In your first year of retirement, Social Security also looks at how much work you actually do in the business. As a "
       "rule of thumb, more than about 45 hours a month is usually considered substantial, and less than 15 hours usually "
       "isn't. Your tax return is what Social Security uses to check the final numbers.")),
    K("When wages count", "WHEN DO WAGES COUNT?",
      [("WAGES", "When earned, not when paid"), ("BONUS", "Counts when earned"), ("VACATION PAYOUT", "Special rules")],
      ("When do wages count? Wages count in the year you earn them, not necessarily the year you're paid. That matters for "
       "a year-end bonus or a final paycheck that arrives in January. Some payments, like certain vacation payouts or "
       "deferred compensation, have special rules. If you're retiring mid-year, tell Social Security exactly which money was "
       "earned before you stopped working.")),
    Q("If I'm over the limit, should I stop working?", "Usually no. You still come out ahead.",
      ("If you're over the limit, should you quit working? Usually not. You always keep your full paycheck, and only part of "
       "your benefit is withheld. Plus your benefit is increased later to make up for withheld months. Working longer can "
       "also replace a low year in your record."), "Stop working?"),
    K("A couple example", "EXAMPLE · ONLY ONE SPOUSE WORKS",
      [("HUSBAND", "62 · claimed · earns $45,560"), ("WITHHELD", "$10,000 from his record"), ("WIFE ON HIS RECORD", "Can be withheld too")],
      ("A couple example. A husband is 62, claimed early, and earns $45,560 at work in 2027. That's $20,000 over the limit, "
       "so $10,000 of benefits on his record is withheld. If his wife gets a spousal benefit on his record, her checks can be "
       "withheld too, because the withholding applies to all benefits on the worker's record. If she gets benefits on her own "
       "record, hers are not affected.")),
    X("How to report", "HOW TO REPORT EARNINGS",
      ["Call or visit Social Security", "Give your estimate for the year", "Update if it changes", "Send pay stubs if asked"],
      ("How do you report? Call or visit Social Security, tell them your expected earnings for the year, and update them "
       "whenever that estimate changes. Keep your pay stubs. If you're not sure, it's better to overestimate slightly. Too "
       "little withheld means an overpayment notice later; too much withheld is returned to you after the year ends.")),
    K("Bottom line", "THE BOTTOM LINE",
      [("UNDER FULL AGE", "Limits apply"), ("THE YEAR YOU REACH IT", "Higher limit"), ("AFTER FULL AGE", "No limit at all")],
      ("Bottom line: if you're under full retirement age, the earnings limits apply. In the year you reach it, the limit is "
       "much higher. After that, there's no limit at all. And nothing is truly lost, because your benefit is adjusted "
       "later. Know the rule, report your earnings, and decide with eyes open.")),
], [F("45", "work"), F("15", "work"), F("62", "early"), F("$45,560", "work", note="example"), F("$20,000", "work", note="45,560 - 25,560"),
    F("$10,000", "work", note="half of 20,000"), F("2027", "cola27", "literal")])

for n, name in [(4, "doctor"), (7, "doctor"), (8, "working")]:
    photo(n, name)
