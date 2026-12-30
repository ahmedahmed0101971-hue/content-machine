from gen import C, F, I, L, Q, video

# ---------------------------------------------------------------- 16
video(16, "ssdi-vs-ssi",
      title="SSDI vs SSI: The Difference Explained (2027 Amounts)",
      hook=("SSDI and SSI both help people with disabilities, but they work completely differently. Here's who each one "
            "is for, how much they pay in 2027, the asset limits, and whether you can get both."),
      bullets=["SSDI: based on your work record", "SSI: based on financial need", "2027 payment amounts and limits",
               "Medicare vs Medicaid, and getting both"],
      tags=["ssdi vs ssi", "difference between ssdi and ssi", "ssi 2027", "ssdi 2027", "ssi asset limit",
            "supplemental security income", "social security disability insurance"],
      hashtags=["#SSI", "#SSDI", "#BenefitMath"], series="Disability",
      thumb={"theme": "A", "chip": "DISABILITY BENEFITS", "hook": "SSDI OR SSI?", "mood": "thinking",
             "left": {"label": "SSDI", "value": "$1,701", "sub": "average · work record"},
             "right": {"label": "SSI", "value": "$1,029", "sub": "max · financial need"},
             "band": "YOU MAY QUALIFY FOR BOTH", "note": "SSA 2027 fact sheet"},
      ticker=["SSDI average · $1,701 a month", "SSI maximum · $1,029 individual", "SSI couple · $1,544",
              "SSI resource limit · $2,000 / $3,000"],
      sources=["dib", "ssi", "cola27"], nxt="Social Security Work Credits: How Many You Need",
      facts=[F("$1,701", "cola27", "literal"), F("$1,029", "cola27", "literal"), F("$1,544", "cola27", "literal"),
             F("$2,000", "cola27", "literal"), F("$3,000", "cola27", "literal"), F("2027", "cola27", "literal"),
             F("24", "dib"), F("65", "ssi"), F("$1,770", "cola27", "literal"), F("$600", "ssi", note="example SSDI"),
             F("$429", "ssi", note="1,029 - 600 (simplified, before the $20 exclusion)"), F("$20", "ssi"), F("$449", "ssi", note="429 + 20")],
      scenes=[
          {"type": "headline", "chapter": "Two different programs", "pill": "DISABILITY",
           "lines": [L("SSDI and SSI"), L("are not the same", "accent", "not the same")],
           "sub": {"text": "One is earned. One is need-based.", "color": "accent2", "cue": "one is"},
           "vo": ("SSDI and SSI sound alike, and both are run by Social Security, but they're completely different "
                  "programs. One is insurance you earned by working. The other is help based on financial need. Mixing "
                  "them up leads to wrong applications and lost money. Let's make the difference crystal clear, with "
                  "2027 amounts.")},
          {"type": "cards", "chapter": "SSDI in one minute", "label": "SSDI · DISABILITY INSURANCE",
           "cards": [C("BASED ON", "Your work and payroll taxes", "accent", "work"), C("ASSETS", "No limit", "accent2", "no limit"),
                     C("2027 AVERAGE", "$1,701 a month", "accent", "1,701")],
           "vo": ("SSDI, Social Security Disability Insurance, is based on your work history. You qualify through work "
                  "credits from jobs where you paid Social Security tax. There's no limit on savings or assets. The "
                  "amount depends on your past earnings, and in 2027 the average is about $1,701 a month.")},
          {"type": "cards", "chapter": "SSI in one minute", "label": "SSI · SUPPLEMENTAL SECURITY INCOME",
           "cards": [C("BASED ON", "Low income and few assets", "accent", "low income"), C("FOR", "Disabled, blind, or 65+", "accent2", "65"),
                     C("2027 MAXIMUM", "$1,029 a month", "accent", "1,029")],
           "vo": ("SSI, Supplemental Security Income, doesn't require any work history. It's for people with very low "
                  "income and few assets who are disabled, blind, or age 65 or older. It's paid from general tax "
                  "revenue. In 2027 the maximum federal payment is $1,029 a month for one person and $1,544 for a "
                  "couple, and many states add a supplement.")},
          {"type": "before_after", "chapter": "The SSI asset limit", "label": "SSI RESOURCE LIMIT",
           "before": "$2,000", "after": "$3,000", "after_color": "accent2", "badge": "INDIVIDUAL · COUPLE",
           "note": "Your home and one car usually don't count.", "before_cue": "individual", "after_cue": "couple",
           "badge_cue": "limit", "note_cue": "home",
           "vo": ("SSI has a strict resource limit: $2,000 for an individual and $3,000 for a couple. That limit hasn't "
                  "changed in decades. Your home and usually one car don't count, but bank accounts, cash and "
                  "investments do. Going over at the start of a month can stop your payment for that month.")},
          {"type": "cards", "chapter": "Health coverage", "label": "HEALTH COVERAGE",
           "cards": [C("SSDI", "Medicare after 24 months", "accent", "Medicare"), C("SSI", "Medicaid, usually right away", "accent2", "Medicaid")],
           "vo": ("Health coverage differs too. SSDI leads to Medicare after 24 months of benefits. SSI usually comes with "
                  "Medicaid right away in most states. That alone can make a huge difference to someone with high "
                  "medical bills.")},
          {"type": "cards", "chapter": "Getting both", "label": "EXAMPLE · SMALL SSDI CHECK",
           "cards": [C("SSDI", "$600", "accent", "600"), C("SSI TOP-UP", "≈ $449", "accent2", "449"),
                     C("CALLED", "Concurrent benefits", "accent", "concurrent")],
           "vo": ("Can you get both? Yes, if your SSDI is small. SSI counts most of your SSDI as income, after a $20 "
                  "exclusion, and pays the difference up to its maximum. Example: with $600 of SSDI and no other "
                  "income, SSI could add about $449. This is called receiving concurrent benefits.")},
          {"type": "checklist", "chapter": "Working with each one", "title": "IF YOU WORK",
           "items": [I("SSDI: earning over $1,770 can end eligibility", "SSDI"), I("SSI: reduced gradually, about $1 per $2", "SSI"),
                     I("Always report earnings", "report")],
           "vo": ("If you work: with SSDI, earnings above the 2027 limit of $1,770 a month can end eligibility after the "
                  "trial work period. With SSI, payments drop gradually, roughly $1 for every $2 you earn after small "
                  "exclusions. Either way, report your earnings every month to avoid overpayments.")},
          Q("Which should I apply for?", "Apply once. Social Security checks both.",
            ("Which should you apply for? You don't have to guess. When you apply for disability, Social Security looks "
             "at whether you qualify for SSDI, SSI, or both. The medical rules are the same for adults."), "Which one?"),
          Q("Can SSI pay a child?", "Yes, based on the parents' income too.",
            ("Can a child get SSI? Yes. Children with qualifying disabilities can get SSI, but the parents' income and "
             "resources are counted. SSDI can also pay benefits to the children of a disabled worker."), "Children"),
          {"type": "outro", "kicker": "APPLY AT", "domain": "ssa.gov/disability", "cta": "Next: work credits explained",
           "vo": ("Both programs are explained at ssa.gov, linked below. Next: Social Security work credits, and how many "
                  "you need.")},
      ])

# ---------------------------------------------------------------- 17
video(17, "work-credits-explained",
      title="Social Security Work Credits Explained: How Many You Need in 2027",
      hook=("You need 40 work credits to qualify for Social Security retirement. In 2027, one credit takes $1,970 of "
            "earnings. Here's how credits work, what they unlock, and what to do if you're short."),
      bullets=["What a work credit is and the 2027 amount", "Why 40 credits matters",
               "Credits vs. your benefit amount", "What to do if you don't have enough"],
      tags=["social security work credits", "how many credits for social security", "40 credits social security",
            "quarters of coverage 2027", "social security eligibility", "medicare part a 40 quarters"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"], series="Basics",
      thumb={"theme": "B", "chip": "SOCIAL SECURITY BASICS", "hook": "DO YOU HAVE 40?", "mood": "thinking",
             "big": "40", "line": "work credits to qualify for retirement", "strip": 0, "note": "One credit = $1,970 of earnings in 2027"},
      ticker=["One credit · $1,970 of earnings in 2027", "Maximum · 4 credits a year", "Retirement · 40 credits",
              "Premium-free Part A · 40 quarters"],
      sources=["calc", "cola27", "mc_parts"], nxt="Medicare 101: Parts A, B, C and D in Plain English",
      facts=[F("40", "calc"), F("$1,970", "cola27", "literal"), F("2027", "cola27", "literal"), F("$7,880", "cola27", note="4 x 1,970"),
             F("10", "calc"), F("35", "calc"), F("62", "early"), F("$1,890", "cola27", note="2026 amount"), F("2026", "cola27", "literal"),
             F("$192,300", "cola27", "literal"), F("20", "dib"), F("67", "fra"), F("30", "calc"), F("101", "mc_parts", note="series name")],
      scenes=[
          {"type": "headline", "chapter": "Do you qualify?", "pill": "WORK CREDITS",
           "lines": [L("Social Security starts"), L("with 40 credits", "accent", "40")],
           "sub": {"text": "Here's how to know if you have them.", "color": "accent2", "cue": "know"},
           "vo": ("Before you think about how much Social Security you'll get, there's a more basic question: do you "
                  "qualify at all? That depends on work credits. Most people need 40. Here's what a credit is, the 2027 "
                  "amount, what credits unlock, and what to do if you're short.")},
          {"type": "big_number", "chapter": "One credit in 2027", "label": "ONE WORK CREDIT · 2027", "value": 1970, "prefix": "$",
           "color": "accent", "caption": "of earnings",
           "cards": [C("MAXIMUM", "4 credits a year", "accent2", "4"), C("FOR 4 CREDITS", "$7,880 in 2027", "accent", "7,880")],
           "vo": ("In 2027, you earn one credit for each $1,970 of wages or self-employment income, up from $1,890 in "
                  "2026. You can earn at most four credits a year. So earning $7,880 in 2027 gets you the full four "
                  "credits, whether you earn it in one month or spread over the whole year.")},
          {"type": "cards", "chapter": "What credits unlock", "label": "WHAT CREDITS UNLOCK",
           "cards": [C("RETIREMENT", "40 credits · about 10 years", "accent", "retirement"), C("DISABILITY", "Fewer if young · must be recent", "accent2", "disability"),
                     C("MEDICARE PART A", "Premium-free with 40", "accent", "Part A")],
           "vo": ("Credits unlock three things. Retirement benefits need 40 credits, which is about 10 years of work. "
                  "Disability benefits need fewer credits for younger workers, but some must be recent, usually 20 in "
                  "the last 10 years for older workers. And premium-free Medicare Part A usually needs 40 credits, from "
                  "you or a spouse.")},
          {"type": "headline", "chapter": "Credits don't set the amount", "pill": "IMPORTANT",
           "lines": [L("40 credits qualify you."), L("Earnings set the amount.", "accent", "earnings")],
           "sub": {"text": "Your highest 35 years are what count.", "color": "accent2", "cue": "35"},
           "vo": ("Here's a common misunderstanding. Having more than 40 credits doesn't raise your benefit. Credits just "
                  "get you in the door. The amount is based on your highest 35 years of earnings, adjusted for wage "
                  "growth. Years with no earnings count as zeros, which pulls your average down.")},
          {"type": "checklist", "chapter": "Check your credits", "title": "CHECK YOUR CREDITS",
           "items": [I("Sign in to my Social Security", "sign in"), I("Open your earnings record", "record"),
                     I("Look for missing years", "missing"), I("Report errors with W-2s or tax returns", "errors")],
           "vo": ("To check your credits, sign in to my Social Security and look at your earnings record. Look for years "
                  "with missing or obviously wrong earnings. If you find one, report it with your W-2 or tax return. "
                  "The sooner you fix it, the easier it is.")},
          {"type": "checklist", "chapter": "Short on credits?", "title": "SHORT ON CREDITS?",
           "items": [I("Keep working, even part-time", "part-time"), I("Self-employed? Report and pay SE tax", "self-employed"),
                     I("Married? Check spousal benefits", "spousal"), I("Worked abroad? Look for an agreement", "abroad")],
           "vo": ("Short on credits? You can keep working, even part-time, since $7,880 of earnings in a year gives you four "
                  "credits. If you're self-employed, make sure you report your income and pay self-employment tax, "
                  "because unreported cash work earns no credits. If you're married, you may qualify for spousal "
                  "benefits on your partner's record. And if you worked in another country, a totalization agreement "
                  "may let you combine credits.")},
          Q("Do credits ever expire?", "No. They stay on your record.",
            ("Do credits expire? No. Once earned, retirement credits stay on your record for life, even if you stop "
             "working for 30 years. But disability needs recent work, so long gaps can affect disability eligibility."),
            "Do they expire?"),
          Q("Is there a maximum taxed?", "Yes. $192,300 of wages in 2027.",
            ("Is there a cap? Yes. In 2027, Social Security tax applies to wages up to $192,300. Earnings above that "
             "aren't taxed for Social Security and don't raise your benefit."), "The wage cap"),
          {"type": "outro", "kicker": "CHECK YOUR RECORD", "domain": "ssa.gov/myaccount", "cta": "Next: Medicare 101",
           "vo": ("Check your record at ssa.gov slash myaccount. Next: Medicare 101, parts A, B, C and D in plain "
                  "English.")},
      ])

# ---------------------------------------------------------------- 18
video(18, "medicare-101-abcd",
      title="Medicare 101: Parts A, B, C and D Explained in Plain English (2027)",
      hook=("Medicare has four parts and a lot of confusing words. Here's what Parts A, B, C and D each cover, what "
            "they cost in 2027, and the two basic ways to put them together."),
      bullets=["Part A: hospital", "Part B: doctors and outpatient care, $209.40 in 2027",
               "Part C: Medicare Advantage", "Part D: prescription drugs"],
      tags=["medicare explained", "medicare parts a b c d", "medicare 101", "what does medicare cover",
            "medicare for beginners", "medicare 2027", "original medicare vs medicare advantage"],
      hashtags=["#Medicare", "#Turning65", "#BenefitMath"], series="Medicare",
      thumb={"theme": "B", "chip": "MEDICARE 101", "hook": "A · B · C · D", "mood": "happy",
             "big": "4 PARTS", "line": "explained in plain English", "strip": 0, "note": "2027 amounts from Medicare's official notice"},
      ticker=["Part A · hospital", "Part B · doctors · $209.40 a month in 2027", "Part C · Medicare Advantage",
              "Part D · prescription drugs"],
      sources=["mc_parts", "partb27", "mc_ma"], nxt="Divorced? You May Get Social Security From Your Ex",
      facts=[F("$209.40", "partb27", "literal"), F("$292", "partb27", "literal"), F("2027", "partb27", "literal"),
             F("20%", "mc_parts"), F("40", "mc_parts"), F("65", "mc_signup", "literal"), F("10", "mc_parts"), F("101", "mc_parts", note="series name")],
      scenes=[
          {"type": "headline", "chapter": "Four parts", "pill": "MEDICARE 101",
           "lines": [L("Medicare in"), L("plain English", "accent", "plain")],
           "sub": {"text": "Four parts. Two ways to combine them.", "color": "accent2", "cue": "four"},
           "vo": ("Medicare can feel like alphabet soup. Part A, Part B, Part C, Part D, Medigap, Advantage. Let's make it "
                  "simple. Four parts, what each one covers, what they cost in 2027, and the two basic ways people put "
                  "them together.")},
          {"type": "cards", "chapter": "Part A · Hospital", "label": "PART A · HOSPITAL INSURANCE",
           "cards": [C("COVERS", "Hospital stays · skilled nursing · hospice", "accent", "covers"),
                     C("COST", "Usually no premium", "accent2", "no premium"), C("NEED", "About 40 work credits", "accent", "40")],
           "vo": ("Part A is hospital insurance. It covers inpatient hospital stays, limited skilled nursing care after a "
                  "hospital stay, hospice, and some home health care. Most people pay no premium for Part A, because "
                  "they or a spouse paid Medicare taxes for at least 40 quarters, about 10 years. You still pay a "
                  "deductible each time you're admitted.")},
          {"type": "cards", "chapter": "Part B · Medical", "label": "PART B · MEDICAL INSURANCE",
           "cards": [C("COVERS", "Doctors · tests · outpatient · equipment", "accent", "doctors"),
                     C("2027 PREMIUM", "$209.40 a month", "alert", "209"), C("DEDUCTIBLE", "$292 · then 20%", "accent2", "292")],
           "vo": ("Part B is medical insurance. Doctor visits, lab tests, outpatient care, preventive screenings, and "
                  "medical equipment like walkers. In 2027 the standard premium is $209.40 a month and the deductible "
                  "is $292. After that, you usually pay 20% of the approved amount.")},
          {"type": "cards", "chapter": "Part C · Medicare Advantage", "label": "PART C · MEDICARE ADVANTAGE",
           "cards": [C("WHAT", "A private plan that replaces A and B", "accent", "private"),
                     C("OFTEN INCLUDES", "Drugs · dental · vision extras", "accent2", "extras"), C("USUALLY", "A network of doctors", "alert", "network")],
           "vo": ("Part C, Medicare Advantage, isn't extra coverage on top. It's a different way to get your Part A and Part "
                  "B, through a private plan approved by Medicare. Most include drug coverage, and many add extras like "
                  "dental or vision. Most use a network of doctors and have copays and a yearly out-of-pocket limit.")},
          {"type": "cards", "chapter": "Part D · Drugs", "label": "PART D · PRESCRIPTION DRUGS",
           "cards": [C("FROM", "Private plans", "accent", "private"), C("CHOOSE BY", "Your exact prescriptions", "accent2", "prescriptions"),
                     C("SKIP IT?", "Late penalty may apply", "alert", "penalty")],
           "vo": ("Part D is prescription drug coverage, sold by private plans. Each plan has its own list of covered drugs "
                  "and prices, so you should choose based on your exact prescriptions. If you skip Part D without other "
                  "creditable drug coverage, a late penalty may be added later.")},
          {"type": "before_after", "chapter": "Two ways to combine", "label": "TWO WAYS TO GET MEDICARE",
           "before": "A + B + D + MEDIGAP", "after": "ADVANTAGE (C)", "after_color": "accent2", "badge": "PICK ONE PATH",
           "note": "You can't combine Medigap with Advantage.", "before_cue": "original", "after_cue": "advantage",
           "badge_cue": "pick", "note_cue": "can't",
           "vo": ("So there are two basic paths. Path one: Original Medicare, Parts A and B, plus a Part D drug plan, and "
                  "often a Medigap policy to cover what Medicare doesn't. Path two: a Medicare Advantage plan that "
                  "bundles everything. You pick one path. Medigap and Advantage don't work together.")},
          {"type": "checklist", "chapter": "Where Medigap fits", "title": "MEDIGAP IN ONE LINE",
           "items": [I("Private insurance that fills Original Medicare's gaps", "fills"), I("Pays much of the 20%", "20%"),
                     I("Works only with Original Medicare", "only")],
           "vo": ("Where does Medigap fit? It's private insurance that fills the gaps in Original Medicare, like the 20% "
                  "coinsurance and deductibles. It only works with Original Medicare, not with Advantage.")},
          Q("Do I have to sign up for all of them?", "A and B at 65, usually. D and Medigap are choices.",
            ("Do you need all four? Most people sign up for Parts A and B at 65. Part D or an Advantage plan with drug "
             "coverage is strongly recommended to avoid a penalty. Medigap is optional but popular."), "Do I need all?"),
          Q("Does Medicare cover dental and long-term care?", "Mostly no. That's a big gap.",
            ("Does Medicare cover dental, hearing aids, or long-term nursing home care? Original Medicare mostly doesn't. "
             "We'll cover all the gaps in a later video, because they surprise a lot of people."), "The big gaps"),
          {"type": "outro", "kicker": "OFFICIAL GUIDE", "domain": "medicare.gov", "cta": "Next: divorced spouse benefits",
           "vo": ("The official Medicare guide is linked below. Next: divorced? You may be able to get Social Security on "
                  "your ex's record.")},
      ])

# ---------------------------------------------------------------- 19
video(19, "divorced-spouse-benefits",
      title="Divorced? You May Get Social Security From Your Ex (The 10-Year Rule)",
      hook=("If your marriage lasted at least 10 years, you may get up to 50% of your ex-spouse's Social Security, and "
            "they'll never know. Here's who qualifies, how much, and the rules about remarriage."),
      bullets=["The 10-year rule and other requirements", "How much a divorced spouse can get",
               "Why your ex doesn't need to have claimed", "Survivor benefits after divorce"],
      tags=["divorced spouse social security", "social security ex spouse benefits", "10 year marriage rule social security",
            "divorce social security benefits", "can i get my ex husband's social security", "divorced survivor benefits"],
      hashtags=["#SocialSecurity", "#Divorce", "#BenefitMath"], series="Spouses and survivors",
      thumb={"theme": "B", "chip": "DIVORCED?", "hook": "YOUR EX'S BENEFIT", "mood": "thinking",
             "big": "10 YEARS", "line": "of marriage can mean up to 50%", "strip": 10, "strip_mark": 10,
             "note": "Your ex is not notified · their check doesn't change"},
      ticker=["Married at least 10 years", "Currently unmarried", "Both at least 62", "Up to 50% of the ex's full benefit"],
      sources=["spouse", "surv"], nxt="IRMAA 2027: The Income Cliff That Raises Your Medicare Premium",
      facts=[F("10", "spouse"), F("50%", "spouse"), F("62", "spouse"), F("60", "surv"), F("100%", "surv"),
             F("$2,600", "spouse", note="example"), F("$1,300", "spouse", note="50% of 2,600"), F("$900", "spouse", note="example own"),
             F("$400", "spouse", note="1,300 - 900"), F("50", "surv"), F("1954", "spouse"), F("16", "surv")],
      scenes=[
          {"type": "headline", "chapter": "The 10-year rule", "pill": "DIVORCED?",
           "lines": [L("Married 10 years?"), L("You may qualify", "accent2", "qualify")],
           "sub": {"text": "Up to 50% of your ex's full benefit.", "color": "accent", "cue": "50"},
           "vo": ("If you're divorced and your marriage lasted at least 10 years, you may be able to collect Social Security "
                  "on your ex-spouse's record, up to half of their full benefit. It doesn't reduce their check, it "
                  "doesn't affect their new spouse, and they're not notified. Here's who qualifies and how much.")},
          {"type": "checklist", "chapter": "Who qualifies", "title": "YOU MAY QUALIFY IF…",
           "items": [I("Marriage lasted 10+ years", "10"), I("You're currently unmarried", "unmarried"),
                     I("You're at least 62", "62"), I("Your own benefit is smaller", "smaller")],
           "vo": ("You may qualify if the marriage lasted at least 10 years, you're currently unmarried, you're 62 or "
                  "older, your ex is entitled to Social Security, and the benefit on their record is more than your own. "
                  "Ten years means ten full years. Nine years and eleven months doesn't count.")},
          {"type": "headline", "chapter": "Your ex doesn't have to claim", "pill": "GOOD NEWS",
           "lines": [L("Divorced 2+ years?"), L("Your ex needn't have filed", "accent", "needn't")],
           "sub": {"text": "They just need to be at least 62.", "color": "accent2", "cue": "62"},
           "vo": ("Here's an important difference from married couples. A married spouse can't collect until the worker "
                  "files. But if you've been divorced for at least two years, you can collect even if your ex hasn't "
                  "applied yet, as long as they're at least 62 and qualify.")},
          {"type": "cards", "chapter": "How much", "label": "EXAMPLE · EX'S FULL BENEFIT $2,600",
           "cards": [C("UP TO 50%", "$1,300 at your full age", "accent2", "1,300"), C("YOUR OWN", "$900", "accent", "900"),
                     C("YOU GET", "$900 + $400 top-up", "accent", "400")],
           "vo": ("How much? Up to 50% of your ex's full retirement benefit if you claim at your own full retirement age, "
                  "less if you claim earlier. If your ex's full benefit is $2,600, that's up to $1,300. If your own "
                  "benefit is $900, you'd get your $900 plus a $400 top-up. Deemed filing applies to anyone born after "
                  "January 1, 1954, so you'll be considered for both at once.")},
          {"type": "cards", "chapter": "If your ex dies", "label": "DIVORCED SURVIVOR BENEFITS",
           "cards": [C("UP TO", "100% of what your ex got", "accent2", "100"), C("FROM AGE", "60 (50 if disabled)", "accent", "60"),
                     C("REMARRIED AFTER 60", "Still eligible", "accent2", "after 60")],
           "vo": ("And if your ex dies, you may be able to get survivor benefits as a divorced spouse, up to 100% of what "
                  "they were getting, starting as early as 60, or 50 if you're disabled. If you remarry after 60, you "
                  "can still get it. Caring for your ex's child under 16? The 10-year rule doesn't even apply.")},
          {"type": "checklist", "chapter": "Remarriage rules", "title": "REMARRIAGE RULES",
           "items": [I("You remarry: spousal benefit on your ex usually stops", "you remarry"), I("Your ex remarries: no effect on you", "ex remarries"),
                     I("Several ex-spouses can all claim", "several")],
           "vo": ("Remarriage rules. If you remarry, your divorced spouse benefit on your ex's record usually stops. If "
                  "your ex remarries, it doesn't affect you at all. And if your ex had several marriages that each "
                  "lasted 10 years, every ex-spouse can collect, without reducing anyone else's check.")},
          {"type": "checklist", "chapter": "How to apply", "title": "WHAT YOU'LL NEED",
           "items": [I("Your ex's Social Security number, if possible", "number"), I("Marriage and divorce papers", "papers"),
                     I("Apply by phone or at an office", "phone")],
           "vo": ("To apply, have your marriage certificate and divorce decree, and your ex's Social Security number if you "
                  "have it. If you don't, their full name, date of birth and parents' names can help Social Security "
                  "find the record.")},
          Q("Will my ex find out?", "No. Social Security doesn't notify them.",
            ("Will your ex find out? No. Social Security doesn't notify the ex-spouse, and it doesn't change their "
             "benefit or their current spouse's benefit in any way."), "Will they know?"),
          {"type": "outro", "kicker": "OFFICIAL RULES", "domain": "ssa.gov", "cta": "Next: the IRMAA income cliff",
           "vo": ("The official rules are linked below. Next: IRMAA, the income cliff that can raise your Medicare premium.")},
      ])

# ---------------------------------------------------------------- 20
video(20, "irmaa-2027-income-cliff",
      title="IRMAA 2027: The $112,000 Income Cliff That Raises Your Medicare Premium",
      hook=("Earn just $1 over $112,000 single, or $224,000 married, and your 2027 Medicare Part B premium jumps by "
            "$83.70 a month. Here's how IRMAA works, the two-year lookback, and how to appeal it."),
      bullets=["How IRMAA brackets work in 2027", "The $1 cliff and what it costs", "The two-year lookback",
               "How to appeal with form SSA-44"],
      tags=["irmaa 2027", "medicare irmaa", "irmaa brackets 2027", "irmaa appeal", "ssa-44", "medicare premium income",
            "irmaa life changing event"],
      hashtags=["#Medicare", "#IRMAA", "#BenefitMath"], series="Medicare",
      thumb={"theme": "C", "chip": "MEDICARE 2027", "hook": "$1 OVER = $1,004", "hl": "$1,004", "mood": "worried",
             "bar": 40, "bar_label": "MORE", "line": "a year in Part B premiums above $112K", "cta": "CHECK YOUR BRACKET"},
      ticker=["Single · above $112,000", "Married jointly · above $224,000", "Based on your 2025 tax return",
              "Appeal with form SSA-44"],
      sources=["partb27", "mc_parts"], nxt="How Your Social Security Benefit Is Calculated",
      facts=[F("$112,000", "partb27", "literal"), F("$224,000", "partb27", "literal"), F("$209.40", "partb27", "literal"),
             F("$293.10", "partb27", "literal"), F("$83.70", "partb27", note="293.10 - 209.40"), F("$1,004.40", "partb27", note="83.70 x 12"),
             F("$1,004", "partb27", note="83.70 x 12"), F("$2,008.80", "partb27", note="x 2 spouses"), F("$711.80", "partb27", "literal"),
             F("2027", "partb27", "literal"), F("2025", "partb27"), F("$141,000", "partb27", "literal"), F("44", "partb27"),
             F("$1", "partb27"), F("70", "p915", note="QCD age 70.5"), F("112", "partb27")],
      scenes=[
          {"type": "headline", "chapter": "The income cliff", "pill": "IRMAA 2027",
           "lines": [L("$1 too much income"), L("can cost $1,004", "alert", "1,004")],
           "sub": {"text": "Medicare's income cliff, explained.", "color": "accent2", "cue": "cliff"},
           "vo": ("One dollar of extra income can cost you more than a thousand dollars in Medicare premiums. It's called "
                  "IRMAA, the income-related monthly adjustment amount, and it works like a cliff, not a slope. Let's look "
                  "at the 2027 brackets, the two-year lookback, and how to appeal if your income has dropped.")},
          {"type": "cards", "chapter": "How it works", "label": "IRMAA · PART B · 2027",
           "cards": [C("SINGLE ≤ $112,000", "$209.40 a month", "accent", "standard"), C("JOINT ≤ $224,000", "$209.40 a month", "accent", "joint"),
                     C("ONE DOLLAR MORE", "$293.10 a month", "alert", "one dollar")],
           "vo": ("If your income was $112,000 or less as a single filer, or $224,000 or less filing jointly, you pay the "
                  "standard $209.40 for Part B in 2027. Go even one dollar over, and you're in the next bracket at "
                  "$293.10. The brackets go up from there, to as much as $711.80 a month.")},
          {"type": "big_number", "chapter": "What the cliff costs", "label": "$1 OVER THE LINE", "value": 1004.40, "prefix": "$",
           "decimals": 2, "color": "alert", "caption": "more a year, per person",
           "cards": [C("PER MONTH", "+$83.70", "alert", "83.70"), C("MARRIED, BOTH ON MEDICARE", "+$2,008.80 a year", "alert", "2,008")],
           "vo": ("The jump from $209.40 to $293.10 is $83.70 a month, $1,004.40 a year. For a married couple who are both "
                  "on Medicare, it's $2,008.80 a year. And there's a separate IRMAA surcharge on Part D drug premiums "
                  "too.")},
          {"type": "headline", "chapter": "The two-year lookback", "pill": "LOOKBACK",
           "lines": [L("2027 premiums use"), L("your 2025 tax return", "accent", "2025")],
           "sub": {"text": "Modified AGI plus tax-exempt interest.", "color": "accent2", "cue": "modified"},
           "vo": ("IRMAA looks back two years. Your 2027 premium is based on your 2025 tax return, specifically your "
                  "modified adjusted gross income, which is your AGI plus tax-exempt interest. So a big decision in one "
                  "year shows up as a premium increase two years later.")},
          {"type": "checklist", "chapter": "What triggers it", "title": "COMMON IRMAA TRIGGERS",
           "items": [I("Selling a home or stocks at a big gain", "selling"), I("Large IRA withdrawals or Roth conversions", "Roth"),
                     I("Your last full year of salary", "salary"), I("Required minimum distributions", "required")],
           "vo": ("Common triggers: selling a house or investments at a big gain, a large IRA withdrawal or Roth conversion, "
                  "your final year of a full salary, and required minimum distributions. If you're near a line, even a "
                  "small change in timing can keep you under it.")},
          {"type": "checklist", "chapter": "How to appeal", "title": "APPEAL WITH FORM SSA-44",
           "items": [I("Marriage, divorce, or death of a spouse", "marriage"), I("You stopped or cut back work", "stopped"),
                     I("Lost a pension or income property", "pension"), I("Send proof with the form", "proof")],
           "vo": ("If your income dropped because of a life-changing event, you can appeal with form SSA-44. Qualifying "
                  "events include marriage, divorce, the death of a spouse, stopping or reducing work, and losing a "
                  "pension or income-producing property. Send proof, such as a retirement letter, and ask Social "
                  "Security to use your more recent, lower income. A new retiree is the classic case.")},
          {"type": "checklist", "chapter": "Planning ideas", "title": "WAYS PEOPLE STAY UNDER",
           "items": [I("Spread big withdrawals over years", "spread"), I("Time Roth conversions carefully", "conversions"),
                     I("Give from an IRA after 70½ (QCD)", "QCD")],
           "vo": ("Planning ideas people use: spreading big IRA withdrawals or Roth conversions across several years, timing "
                  "the sale of investments, and for people over 70 and a half, giving to charity directly from an IRA, "
                  "called a qualified charitable distribution, which doesn't count in your income. Talk to a tax "
                  "professional before making big moves.")},
          Q("Is IRMAA permanent?", "No. It's recalculated every year.",
            ("Is IRMAA permanent? No. It's recalculated every year based on your newest tax return. One high-income year "
             "means one year of higher premiums, not forever."), "Is it permanent?"),
          {"type": "outro", "kicker": "OFFICIAL BRACKETS", "domain": "medicare.gov", "cta": "Next: how benefits are calculated",
           "vo": ("The official 2027 brackets are linked below. Next: how your Social Security benefit is actually "
                  "calculated.")},
      ])
