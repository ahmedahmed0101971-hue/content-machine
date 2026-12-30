from gen import F, K, Q, X, extend

R = "RECAP"


def recap(n, items, vo, facts=()):
    extend(n, [X("Recap", "KEY POINTS", items, vo)], list(facts))


extend(12, [], [F("3,000", "mc_work", note="example")])

recap(3, ["Birthday 1st–10th: 2nd Wednesday", "11th–20th: 3rd Wednesday", "21st–31st: 4th Wednesday", "SSI: the 1st"],
      ("Quick recap. Birthday from the 1st to the 10th, second Wednesday. The 11th to the 20th, third Wednesday. The 21st to "
       "the 31st, fourth Wednesday. SSI arrives on the 1st, and early when the 1st is a weekend or holiday. Save this video, "
       "and check back each quarter for the new dates."))
recap(7, ["Part B: $209.40 a month", "Deductible: $292", "Then 20% with no cap", "Higher incomes pay more", "Help exists for low incomes"],
      ("Let's recap. The 2027 Part B premium is $209.40 a month. The deductible is $292. After that you usually pay 20%, with "
       "no yearly cap in Original Medicare. Higher incomes pay more through IRMAA. And if your income is limited, Medicare "
       "Savings Programs can pay your premium. Write these numbers down for your 2027 budget."),
      [F("$209.40", "partb27", "literal"), F("$292", "partb27", "literal"), F("20%", "mc_parts"), F("2027", "partb27", "literal")])
recap(8, ["Under full age: $25,560", "Year you reach it: $67,920", "After full age: no limit", "Withheld money comes back"],
      ("Recap. Under full retirement age, the 2027 limit is $25,560, with $1 withheld for every $2 over. In the year you reach "
       "full retirement age, $67,920, with $1 for every $3. After that, no limit at all. And withheld benefits come back to "
       "you through a higher monthly check later."),
      [F("$25,560", "cola27", "literal"), F("$67,920", "cola27", "literal"), F("2027", "cola27", "literal")])
recap(10, ["Up to 50% at your full age", "About 32.5% at 62", "No credits past full age", "Spouse must file first"],
      ("Let's recap spousal benefits. Up to 50% of your spouse's full benefit at your own full retirement age. About 32.5% if "
       "you claim at 62. Nothing extra for waiting past full retirement age. And your spouse must have filed first. Share this "
       "with your partner and look at both of your numbers together."),
      [F("50%", "spouse"), F("32.5%", "spouse"), F("62", "spouse")])
recap(12, ["+10% per full 12 months late", "Usually lasts for life", "Only current-job coverage protects you", "8 months to sign up later"],
      ("Recap. The Part B penalty is 10% for each full 12 months you go without Part B or job-based coverage, and it usually "
       "lasts for life. Only coverage from current work protects you; COBRA and retiree plans don't. And when that coverage "
       "ends, you have eight months to sign up. Share this with anyone turning 65 this year."),
      [F("10%", "mc_pen"), F("12", "mc_pen"), F("65", "mc_signup", "literal")])
recap(14, ["2027 work limit: $1,770 a month", "5-month wait for checks", "Medicare after 24 months", "Appeal within 60 days"],
      ("Recap. In 2027, earning more than $1,770 a month usually means you don't qualify for SSDI. There's a five-month wait "
       "before checks start, and Medicare comes after 24 months of benefits. If you're denied, appeal within 60 days, because "
       "many people win on appeal. And apply as soon as you can, since back pay is limited."),
      [F("2027", "cola27", "literal"), F("$1,770", "cola27", "literal"), F("24", "dib"), F("60", "dib")])
recap(15, ["+8% a year from full age to 70", "About 124% at 70", "Break-even around 82–83", "Protects a surviving spouse"],
      ("Recap. From your full retirement age to 70, your benefit grows 8% a year, to about 124% at 70. Compared with claiming at "
       "67, the break-even is around 82 or 83. And for married couples, waiting protects the surviving spouse. Waiting is "
       "powerful, but only if you can afford it and your health supports it."),
      [F("8%", "delay"), F("70", "delay"), F("124%", "delay"), F("82", "delay"), F("83", "delay"), F("67", "fra")])
extend(15, [Q("Is there any reason to wait past 70?", "No. Credits stop at 70.",
              ("Is there ever a reason to wait past 70? No. Delayed credits stop at 70, so claim no later than the month you turn "
               "70. If you forget, you can usually get up to six months of back benefits, but don't count on it."), "Past 70?")])
recap(17, ["One credit: $1,970 in 2027", "Max 4 credits a year", "40 credits for retirement", "35 best years set the amount"],
      ("Recap. In 2027 one credit takes $1,970 of earnings, and you can earn up to four a year. You need 40 credits for "
       "retirement benefits. And your 35 best years of earnings decide how big the check is. Check your record today, because "
       "fixing a missing year is easier now than later."),
      [F("$1,970", "cola27", "literal"), F("2027", "cola27", "literal"), F("40", "calc"), F("35", "calc")])
extend(17, [Q("Can I buy credits?", "No. Credits come only from work.",
              ("Can you buy Social Security credits? No. Unlike Part A, which some people can buy, Social Security credits only "
               "come from work with reported earnings."), "Buying credits")])
recap(18, ["A: hospital", "B: doctors · $209.40 a month", "C: Advantage plans", "D: drugs", "Medigap fills gaps"],
      ("Recap. Part A is hospital coverage, usually premium-free. Part B is doctors and outpatient care, $209.40 a month in "
       "2027. Part C is Medicare Advantage, a private alternative. Part D is drug coverage. And Medigap fills gaps in Original "
       "Medicare. If you remember these five lines, you understand Medicare better than most people."),
      [F("$209.40", "partb27", "literal"), F("2027", "partb27", "literal")])
extend(18, [Q("Is Medicare the same as Medicaid?", "No. Different programs.",
              ("Is Medicare the same as Medicaid? No. Medicare is mainly for people 65 and older or on SSDI, whatever their "
               "income. Medicaid is for people with limited income and assets, run with the states. Some people have both."),
              "Medicaid?")], [F("65", "mc_signup", "literal")])
recap(19, ["Married 10+ years", "Currently unmarried", "Both at least 62", "Up to 50%, ex not notified"],
      ("Recap. If you were married at least ten years, you're unmarried now, and you're both at least 62, you may get up to "
       "50% of your ex's full benefit. Your ex isn't notified and loses nothing. And if your ex has died, survivor benefits "
       "can be up to 100%. Please share this. Many divorced people never hear about it."),
      [F("10", "spouse"), F("62", "spouse"), F("50%", "spouse"), F("100%", "surv")])
extend(19, [Q("Does it matter who filed for divorce?", "No.",
              ("Does it matter who filed for divorce, or why? No. The rules only look at the length of the marriage, your age, "
               "and whether you're currently married."), "Who filed?")])
recap(20, ["Single: above $112,000", "Joint: above $224,000", "Uses income from 2 years ago", "Appeal with SSA-44"],
      ("Recap. In 2027, IRMAA starts above $112,000 for single filers and $224,000 for joint filers. It uses your tax return "
       "from two years earlier. One dollar over the line triggers the full surcharge. And if your income dropped because of a "
       "life change, appeal with form SSA-44."),
      [F("2027", "partb27", "literal"), F("$112,000", "partb27", "literal"), F("$224,000", "partb27", "literal"), F("44", "partb27")])
extend(20, [Q("Can a financial advisor help?", "Yes, especially with conversions.",
              ("Can an advisor help with IRMAA? Yes, especially if you're planning Roth conversions or large sales. Ask them to "
               "show the Medicare premium effect, not just the income tax effect."), "Advisor help")])
recap(21, ["Best 35 years, indexed", "90% · 32% · 15% formula", "Then adjusted for claiming age", "Replace zeros to raise it"],
      ("Recap. Social Security takes your 35 best years of indexed earnings, runs the average through the 90, 32 and 15 "
       "percent formula, and then adjusts for the age you claim. The simplest ways to raise your number: replace zero years, "
       "fix errors, and wait if you can."),
      [F("35", "calc"), F("90", "calc"), F("32", "calc"), F("15", "calc")])
recap(22, ["20+ employees: you can usually delay B", "Fewer than 20: sign up", "8 months after job ends", "Stop HSA 6 months before"],
      ("Recap. At an employer with 20 or more employees, you can usually delay Part B. With fewer than 20, sign up at 65. "
       "When the job or coverage ends, you have eight months. And stop HSA contributions six months before Medicare starts."),
      [F("20", "mc_work"), F("65", "mc_work")])
extend(22, [Q("Does a union or government plan count?", "Yes, if it's from current work.",
              ("Do union plans or government employer plans count? Yes, if the coverage is based on current employment, the "
               "same rules apply. Retiree coverage from those plans does not."), "Union plans")])
recap(23, ["Up to $1,029 a month", "Couple: $1,544", "Resources under $2,000 / $3,000", "Report changes by the 10th"],
      ("Recap. SSI pays up to $1,029 a month for one person in 2027 and $1,544 for a couple. Resources must stay under $2,000, "
       "or $3,000 for a couple. Report changes by the 10th of the next month. And apply even if you think the amount would be "
       "small, because SSI can unlock Medicaid and other help."),
      [F("$1,029", "cola27", "literal"), F("2027", "cola27", "literal"), F("$1,544", "cola27", "literal"),
       F("$2,000", "cola27", "literal"), F("$3,000", "cola27", "literal")])
extend(23, [Q("Can I get SSI if I live abroad?", "Generally no.",
              ("Can you get SSI if you move abroad? Generally no. SSI usually stops if you're outside the U.S. for a full "
               "calendar month or 30 days in a row."), "Living abroad")], [F("30", "ssi")])
recap(24, ["Apply up to 4 months early", "Pick your start month carefully", "Have bank and work info ready", "Only use ssa.gov"],
      ("Recap. Apply up to four months before you want benefits. Choose your start month carefully, because it's mostly "
       "permanent. Have your bank and work information ready. And only use ssa.gov, typed in yourself. Applying is free."))
recap(25, ["COBRA: same plan, often costly", "Marketplace: income-based help", "Spouse or retiree plan", "Switch to Medicare at 65"],
      ("Recap. COBRA keeps your plan but often costs the most. Marketplace plans offer income-based help. A spouse's plan or "
       "retiree coverage can be the best deal if available. Part-time work can bring benefits too. And at 65, switch to "
       "Medicare on time."), [F("65", "mc_signup", "literal")])
extend(25, [K("Your gap-year plan", "WRITE YOUR PLAN",
              [("YEARS UNTIL 65", "Count them"), ("COST PER YEAR", "Premium + max out-of-pocket"), ("SOURCE", "Which savings pays")],
              ("Write a simple plan on one page. How many years until 65. The cost per year, using premiums plus the "
               "out-of-pocket maximum as a worst case. And which savings account will pay for it. People who write it down "
               "rarely get surprised."))])
recap(26, ["Dental, vision, hearing", "Long-term care", "Care abroad", "No cap in Original Medicare", "Most pharmacy drugs without D"],
      ("Recap. Original Medicare generally doesn't cover routine dental, vision or hearing aids, long-term custodial care, or "
       "care outside the U.S. It has no yearly cap, and without Part D it doesn't cover most pharmacy drugs. Plan for each gap "
       "before you need it."))
recap(27, ["Higher earner waits", "Both at full age", "Both wait to 70", "Both early if needed"],
      ("Recap of the four strategies. The split, where the higher earner waits and the lower earner claims earlier. Both at "
       "full retirement age. Both waiting to 70. And both claiming early when health or money requires it. In every case, "
       "remember that the larger check is the one that survives."), [F("70", "delay")])
extend(27, [Q("What if we're divorced and remarried?", "More records to compare.",
              ("If one of you was married before for ten years or more, there may be another record to compare. Ask Social "
               "Security to check all records when you apply."), "Previous marriages"),
            K("Second marriages", "SECOND MARRIAGES",
              [("NEW SPOUSE", "1 year for spousal benefits"), ("EX-SPOUSE RECORD", "Ends when you remarry"), ("SURVIVOR", "Remarry after 60 OK")],
              ("A note on second marriages. Spousal benefits on a new spouse usually require one year of marriage. Remarrying "
               "usually ends benefits on an ex-spouse's record. But remarrying after 60 keeps survivor benefits. Timing a "
               "wedding can matter more than people think."))], [F("60", "surv")])
recap(28, ["Use Roth money", "QCDs after 70½", "Smooth withdrawals", "Convert before claiming"],
      ("Recap. Use Roth money for big expenses. Give to charity through qualified charitable distributions after 70 and a half. "
       "Smooth your withdrawals across years. And consider Roth conversions before claiming. Combined, these can keep "
       "thousands of dollars of your benefits tax-free over a retirement."), [F("70", "p915")])
extend(28, [K("A full example", "EXAMPLE · BEFORE AND AFTER",
              [("BEFORE", "$20,000 IRA + $24,000 SS"), ("TAXABLE SS", "About $3,500"), ("AFTER", "$10,000 IRA + $10,000 Roth"),
               ("TAXABLE SS", "$0")],
              ("Let's tie it together. A single retiree takes $20,000 from an IRA and gets $24,000 in Social Security. Combined "
               "income is $32,000, and about $3,500 of benefits is taxable. If instead they take $10,000 from the IRA and $10,000 "
               "from a Roth, combined income drops to $22,000, below $25,000, and none of their Social Security is taxable."))],
       [F("$20,000", "p915"), F("$24,000", "p915"), F("$3,500", "p915"), F("$10,000", "p915"), F("$32,000", "tax"),
        F("$22,000", "p915", note="10,000 + 12,000"), F("$25,000", "tax")])
recap(29, ["Create it at ssa.gov/myaccount", "Check estimates 62 to 70", "Check your earnings record", "Keep two-step on"],
      ("Recap. Create your account at ssa.gov slash myaccount, typed in yourself. Check your estimates from 62 to 70. Review "
       "your earnings record every year. And keep two-step verification on. It's the single most useful ten minutes you can "
       "spend on your retirement."), [F("62", "early"), F("70", "delay")])
extend(29, [Q("Is my information safe there?", "It's protected, and you add a layer.",
              ("Is your information safe in the account? It's protected by identity verification and two-step sign-in. Your "
               "part is a strong password and never sharing codes. That combination makes it very hard for anyone else to get "
               "in."), "Safety"),
            K("Help for a parent", "HELPING A PARENT",
              [("SIT TOGETHER", "They sign in themselves"), ("DON'T SHARE", "Their password with you"), ("REP PAYEE", "If they can't manage")],
              ("Helping a parent? Sit with them while they create and use their own account. Don't take over their password, "
               "because it's their identity. If a parent can no longer manage their benefits, ask Social Security about "
               "becoming a representative payee."))])
recap(30, ["Threats = scam", "Gift cards or crypto = scam", "Asking for codes = scam", "Fake proof is easy", "Pressure and secrecy = scam"],
      ("Recap of the five red flags. Threats of arrest or a suspended number. Payment by gift card, crypto or wire. Requests "
       "for sign-in codes or your full number. Fake badges, letters and caller ID. And pressure to act now and keep it secret. "
       "Any one of these means hang up."))
extend(30, [K("Real stories", "HOW PEOPLE GET CAUGHT",
              [("FEAR", "'You'll be arrested today'"), ("HOPE", "'You qualify for a bonus'"), ("TRUST", "'I'm from Social Security'")],
              ("Scammers use three emotions: fear, like a threat of arrest; hope, like a promise of a bonus payment; and trust, "
               "by claiming to be from Social Security. Smart, careful people get caught every day because these calls are "
               "designed by professionals. There's no shame in it. The shame belongs to the scammer. If it happens, report it "
               "and tell your family, so it doesn't happen to them.")),
            Q("Does Social Security ever text me?", "Rarely, and never asking for money.",
              ("Does Social Security send texts? Sometimes, if you signed up, but those messages won't ask for money, payments "
               "or sign-in codes, and won't threaten you. When in doubt, ignore the link and sign in at ssa.gov yourself."),
              "Texts")])


# Recaps go last, just before the outro.
from gen import VIDEOS  # noqa: E402
for _p in VIDEOS:
    body, outro = _p["scenes"][:-1], _p["scenes"][-1]
    rec = [s for s in body if s.get("chapter") == "Recap"]
    _p["scenes"] = [s for s in body if s.get("chapter") != "Recap"] + rec + [outro]
