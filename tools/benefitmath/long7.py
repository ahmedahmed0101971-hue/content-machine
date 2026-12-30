from gen import F, K, Q, X, extend

extend(2, [
    Q("Is the 2027 raise taxed?", "Only if your benefit is already partly taxable.",
      ("Is the raise itself taxed? Only if part of your Social Security is already taxable because of your other income. "
       "For many people who live mainly on Social Security, the raise adds nothing to their tax bill."), "Taxes on the raise"),
])

extend(3, [
    K("If you get a paper check", "STILL GET A PAPER CHECK?",
      [("SLOWER", "Mail can take days"), ("RISK", "Theft and loss"), ("SWITCH", "Direct deposit or card")],
      ("If you still get a paper check, consider switching. Mail can take days, checks can be stolen or lost, and the "
       "government is moving away from paper payments. Direct deposit or a Direct Express card puts the money in your hands "
       "on the payment day. You can switch through your my Social Security account or by calling.")),
    Q("Why did I get paid on a Tuesday?", "Holiday rule: the day before.",
      ("Why might you get paid on a Tuesday or a Friday? When your normal payment day falls on a federal holiday, the payment "
       "moves to the business day before. It's the same money, just early. The next month goes back to normal."), "Odd day?"),
])

extend(4, [
    Q("What if I'm on SSDI before 65?", "You may already have Medicare.",
      ("If you've been on SSDI for 24 months, you already have Medicare before 65. At 65 you get a new chance to enroll in "
       "parts you skipped, and a new Medigap window."), "On SSDI"),
], [F("24", "dib")])

extend(5, [
    K("Married filing separately", "MARRIED, FILING SEPARATELY?",
      [("LIVED TOGETHER", "Threshold is $0"), ("RESULT", "Up to 85% taxable"), ("CHECK", "Before choosing this status")],
      ("A special warning for married couples who file separately and lived together during the year. Your threshold is "
       "zero, so up to 85% of your benefits can be taxable no matter how small your other income is. Talk to a tax preparer "
       "before choosing that status.")),
    Q("Does the state count the same way?", "No. Each state has its own rules.",
      ("Do states use the same formula? No. States that tax benefits have their own rules, often with income limits or age "
       "exemptions. Check your state revenue website."), "State formula"),
])

extend(6, [
    Q("Is it too late if I'm already 70?", "Not for checking your record or taxes.",
      ("Is it too late if you're already 70 or older? Not at all. You can still fix earnings errors, check your withholding, "
       "and make sure a spouse understands survivor benefits. Those can still be worth thousands of dollars."), "Already 70?"),
], [F("70", "delay")])

extend(7, [
    K("Medigap or Advantage costs", "ADD ONE OF THESE",
      [("MEDIGAP", "Monthly premium · few bills"), ("ADVANTAGE", "Low premium · copays · yearly cap"), ("PART D", "Separate with Medigap")],
      ("On top of Part B, most people add one of two things. A Medigap policy, with a monthly premium and very few bills "
       "afterward, plus a separate Part D plan. Or a Medicare Advantage plan, often with a low premium, copays when you use "
       "care, and a yearly cap on costs. Compare total yearly costs, not just premiums.")),
    Q("When are 2028 amounts announced?", "Usually in the fall.",
      ("When will you know next year's amounts? The new premium and deductible are usually announced in the fall, before "
       "open enrollment. We'll cover them when they're official."), "Next year's amounts"),
], [F("2028", "partb27")])

extend(8, [
    K("Early retirement example", "EXAMPLE · RETIRED IN JULY AT 64",
      [("JAN–JUNE WAGES", "$40,000 · over the yearly limit"), ("JULY–DECEMBER", "No wages"), ("MONTHLY RULE", "Benefits for Jul–Dec")],
      ("One more example of the first-year rule. You retire in July 2027 at 64, after earning $40,000 from January to June, "
       "well over the yearly limit. Under the monthly rule, you can still get full benefits for July through December, "
       "because you earn nothing in those months. Tell Social Security your retirement date when you apply.")),
    Q("Does a pension count?", "No. Only work earnings count.",
      ("Does a pension or a 401k withdrawal count toward the limit? No. Only wages and net self-employment income count. You "
       "can have a large pension and still get full Social Security."), "Pensions"),
], [F("64", "work", note="example"), F("$40,000", "work", note="example"), F("401k", "work")])

extend(10, [
    K("Spouse with a big benefit of their own", "WHEN YOUR OWN IS BIGGER",
      [("YOUR OWN", "More than half of spouse's"), ("SPOUSAL", "Nothing extra"), ("STILL", "Survivor benefit may matter")],
      ("What if your own benefit is already more than half of your spouse's? Then there's no spousal top-up. You simply get "
       "your own. But the survivor benefit can still matter a lot, because if your spouse dies first, you may step up to "
       "their larger check.")),
    Q("Can both spouses get spousal benefits?", "No. Only the lower one can.",
      ("Can both spouses get a spousal benefit from each other? No. Only the spouse whose own benefit is less than half of the "
       "other's can get a top-up."), "Both spouses?"),
])

extend(7, [], [F("12", "partb27")])
extend(10, [], [F("12", "spouse"), F("25", "spouse", note="25/36 of 1%")])
extend(21, [], [F("100", "calc", note="percent")])
extend(24, [], [F("100", "fra", note="percent")])
