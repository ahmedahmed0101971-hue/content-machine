from gen import C, F, I, L, Q, video

# ---------------------------------------------------------------- 11
video(11, "full-retirement-age-by-birth-year",
      title="Your Full Retirement Age by Birth Year (And Why It Matters So Much)",
      hook=("Your full retirement age isn't 65 anymore. Find yours by birth year, see exactly how much claiming early "
            "costs month by month, and learn the three things your full retirement age controls."),
      bullets=["The full retirement age chart by birth year", "How the early-claiming reduction is calculated",
               "Three rules that change at your full retirement age", "Why 65 is still a key age for Medicare"],
      tags=["full retirement age", "full retirement age chart", "what is my full retirement age", "social security retirement age",
            "retirement age by birth year", "social security age 67", "claiming social security early reduction"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"], series="When to claim",
      thumb={"theme": "B", "chip": "SOCIAL SECURITY", "hook": "IT'S NOT 65", "mood": "thinking",
             "big": "AGE 67", "line": "full retirement age if born 1960 or later", "strip": 0, "note": "Find yours by birth year"},
      ticker=["Born 1943–1954 · 66", "Born 1955–1959 · 66 + 2 to 10 months", "Born 1960 or later · 67",
              "Medicare still starts at 65"],
      sources=["fra", "early", "work"], nxt="Medicare Part B Late Penalty: The 10% That Never Goes Away",
      facts=[F("65", "fra"), F("67", "fra"), F("1960", "fra"), F("1943", "fra"), F("1954", "fra"), F("1955", "fra"),
             F("1959", "fra"), F("66", "fra"), F("1956", "fra"), F("1957", "fra"), F("1958", "fra"), F("10", "fra"),
             F("62", "early"), F("30%", "early"), F("36", "early"), F("1965", "fra", note="turning 62 in 2027"),
             F("2027", "cola27", "literal"), F("$25,560", "cola27", "literal"), F("70", "delay"), F("1983", "fra"),
             F("20%", "early", note="36 months x 5/9 of 1%"), F("60", "early", note="months early at 62 with FRA 67"),
             F("24", "early", note="60 - 36"), F("10%", "early", note="24 x 5/12 of 1%"), F("100%", "fra"), F("12", "early"), F("13.3%", "early", note="100 - 86.7"), F("50%", "spouse"), F("1954", "fra"), F("1958", "fra"), F("86.7%", "early", note="24 months x 5/9%")],
      scenes=[
          {"type": "headline", "chapter": "It's not 65 anymore", "pill": "RETIREMENT AGE",
           "lines": [L("Your full retirement age"), L("isn't 65", "alert", "isn't")],
           "sub": {"text": "For most people today, it's 67.", "color": "accent2", "cue": "67"},
           "vo": ("Ask most people when you can retire with full Social Security, and they'll say 65. That hasn't been "
                  "true for a long time. For anyone born in 1960 or later, full retirement age is 67. Get this one "
                  "number wrong and you can lose money every month for life. Let's find yours, see exactly how the "
                  "early reduction is calculated, and cover three rules that change the moment you reach it.")},
          {"type": "date_list", "chapter": "The chart by birth year", "title": "FULL RETIREMENT AGE",
           "rows": [{"date": "1943–1954", "weekday": "BORN", "text": "Age 66", "color": "accent", "cue": "1943"},
                    {"date": "1955", "weekday": "BORN", "text": "66 and 2 months", "color": "accent", "cue": "1955"},
                    {"date": "1956–1958", "weekday": "BORN", "text": "66 + 4, 6 or 8 months", "color": "accent", "cue": "1956"},
                    {"date": "1959", "weekday": "BORN", "text": "66 and 10 months", "color": "accent", "cue": "1959"},
                    {"date": "1960+", "weekday": "BORN", "text": "Age 67", "color": "accent2", "cue": "1960"}],
           "vo": ("Here's the chart. Born from 1943 through 1954: full retirement age is 66. Born in 1955: 66 and 2 "
                  "months. 1956: 66 and 4 months. 1957: 66 and 6 months. 1958: 66 and 8 months. 1959: 66 and 10 "
                  "months. And born in 1960 or later: 67. This schedule was set by Congress in 1983 and phased in "
                  "slowly. Anyone turning 62 in 2027 was born in 1965, so their full retirement age is 67.")},
          {"type": "headline", "chapter": "January 1st birthdays", "pill": "BORN ON JAN 1?",
           "lines": [L("Social Security uses"), L("the previous year", "accent", "previous")],
           "sub": {"text": "Born January 1, 1960? You count as 1959.", "color": "accent2", "cue": "count"},
           "vo": ("A small quirk: Social Security treats you as reaching an age the day before your birthday. So if you "
                  "were born on January 1st, you're treated as born the previous year. Born January 1, 1960? Use the "
                  "1959 row.")},
          {"type": "big_number", "chapter": "What early claiming costs", "label": "CLAIM AT 62 · FULL AGE 67",
           "value": 30, "suffix": "%", "color": "alert", "caption": "smaller check, permanently",
           "cards": [C("FIRST 36 MONTHS", "5/9 of 1% per month", "alert", "first 36"), C("EXTRA MONTHS", "5/12 of 1% per month", "accent", "extra")],
           "vo": ("How is the early reduction calculated? For each of the first 36 months you claim before full "
                  "retirement age, your benefit drops by five-ninths of 1%. Beyond 36 months, by five-twelfths of 1% "
                  "per month. At 62 with a full age of 67, you're 60 months early. The first 36 months cost 20%, the "
                  "other 24 months cost 10%. Total: 30%, for life.")},
          {"type": "cards", "chapter": "Rule 1 · The earnings limit ends", "label": "AT FULL RETIREMENT AGE · RULE 1",
           "cards": [C("BEFORE", "2027 limit $25,560", "alert", "before"), C("AFTER", "No earnings limit", "accent2", "after")],
           "vo": ("Three rules change at your full retirement age. Rule one: the earnings limit disappears. Before it, "
                  "working can cause some benefits to be withheld, with a 2027 limit of $25,560. From your full "
                  "retirement age on, you can earn any amount with no withholding.")},
          {"type": "cards", "chapter": "Rule 2 · Delayed credits start", "label": "AT FULL RETIREMENT AGE · RULE 2",
           "cards": [C("FROM FULL AGE", "+8% a year you wait", "accent2", "8%"), C("UNTIL", "Age 70", "accent", "70")],
           "vo": ("Rule two: delayed retirement credits begin. Every year you wait past full retirement age, up to 70, "
                  "adds 8% to your benefit. Before full retirement age, waiting only avoids a reduction. After it, "
                  "waiting actually grows your check.")},
          {"type": "cards", "chapter": "Rule 3 · Spousal and survivor amounts", "label": "AT FULL RETIREMENT AGE · RULE 3",
           "cards": [C("SPOUSAL", "Full 50% only at your full age", "accent", "spousal"), C("SURVIVOR", "Full 100% at survivor full age", "accent2", "survivor")],
           "vo": ("Rule three: spousal and survivor benefits reach their full amount. A spousal benefit is only the full "
                  "50% if you claim at your own full retirement age. A survivor benefit is only the full 100% at your "
                  "full retirement age for survivors, which can be slightly different from the retirement one.")},
          {"type": "headline", "chapter": "65 still matters", "pill": "DON'T FORGET",
           "lines": [L("Medicare still"), L("starts at 65", "accent", "65")],
           "sub": {"text": "Full retirement age moved. Medicare didn't.", "color": "alert", "cue": "didn't"},
           "vo": ("And here's the trap. Full retirement age moved to 67, but Medicare eligibility did not. It still "
                  "starts at 65. If you're waiting until 67 to claim Social Security, you must sign up for Medicare "
                  "yourself at 65, or risk lifetime penalties.")},
          Q("Can I retire at 65 and still get full benefits?", "No. At 65 you'd get about 86.7% if your full age is 67.",
            ("A question people ask a lot: can I retire at 65 with full benefits? Not if your full retirement age is "
             "67. Claiming at 65 means you're 24 months early, which gives you about 86.7% of your full benefit. That's "
             "still a 13.3% permanent cut."), "Retiring at 65?"),
          {"type": "checklist", "chapter": "Your next step", "title": "YOUR NEXT STEP",
           "items": [I("Find your row on the chart", "row"), I("Mark your full retirement age date", "mark"),
                     I("Check estimates at ssa.gov/myaccount", "estimates")],
           "vo": ("Your next step: find your row, put your full retirement age date on the calendar, and look at your "
                  "personal estimates at each age in your my Social Security account.")},
          {"type": "outro", "kicker": "OFFICIAL CHART", "domain": "ssa.gov", "cta": "Next: the Part B penalty",
           "vo": ("The official chart is linked below. Next: the Medicare Part B penalty, and how it quietly adds up.")},
      ])

# ---------------------------------------------------------------- 12
video(12, "part-b-late-penalty",
      title="Medicare Part B Late Penalty: The 10% That Can Last for Life",
      hook=("Sign up for Medicare Part B late and you may pay 10% more for every 12 months you waited, for as long as "
            "you have Part B. Here's how it's calculated with 2027 numbers, and how to make sure it never applies to you."),
      bullets=["How the Part B penalty is calculated", "A 2027 example in dollars",
               "Who can delay Part B without a penalty", "What doesn't count as coverage"],
      tags=["medicare part b late enrollment penalty", "part b penalty", "medicare penalty", "late enrollment penalty 2027",
            "medicare special enrollment period", "delay medicare part b", "medicare penalty calculator"],
      hashtags=["#Medicare", "#Turning65", "#BenefitMath"], series="Medicare",
      thumb={"theme": "B", "chip": "MEDICARE PENALTY", "hook": "THIS NEVER ENDS", "mood": "worried",
             "big": "+10%", "line": "for each 12 months you waited", "strip": 12, "strip_mark": 12,
             "note": "Usually for as long as you have Part B"},
      ticker=["+10% per full 12 months without Part B", "Based on the standard premium · $209.40 in 2027",
              "Special enrollment · 8 months after job coverage ends", "COBRA and retiree plans don't count"],
      sources=["mc_pen", "partb27", "mc_work"], nxt="Survivor Benefits: What Widows and Widowers Must Know",
      facts=[F("10%", "mc_pen"), F("12", "mc_pen"), F("$209.40", "partb27", "literal"), F("2027", "partb27", "literal"),
             F("20%", "mc_pen", note="2 x 10%"), F("$41.88", "mc_pen", note="20% of 209.40"), F("$251.28", "mc_pen", note="209.40 + 41.88"),
             F("$502.56", "mc_pen", note="41.88 x 12"), F("$5,025.60", "mc_pen", note="502.56 x 10 years"),
             F("65", "mc_signup", "literal"), F("20", "mc_work"), F("31", "mc_signup"), F("67", "fra"),
             F("24", "mc_pen", note="months without coverage in example"), F("30%", "mc_pen", note="3 x 10%"), F("36", "mc_pen"),
             F("$62.82", "mc_pen", note="30% of 209.40"), F("$5,025", "mc_pen", note="502.56 x 10"), F("62.82", "mc_pen"), F("63", "mc_pen", note="Part D 63-day gap"), F("62", "early")],
      scenes=[
          {"type": "headline", "chapter": "A penalty that doesn't end", "pill": "MEDICARE PART B",
           "lines": [L("A penalty that"), L("can last for life", "alert", "for life")],
           "sub": {"text": "+10% for each full 12 months late.", "color": "accent", "cue": "10"},
           "vo": ("Most penalties end. This one usually doesn't. If you sign up for Medicare Part B late, without other "
                  "qualifying coverage, your premium goes up 10% for every full 12 months you could have had Part B "
                  "but didn't, and you usually pay that extra for as long as you have Part B. Let's see how it's "
                  "calculated with 2027 numbers, and exactly how to avoid it.")},
          {"type": "cards", "chapter": "How it's calculated", "label": "HOW THE PENALTY WORKS",
           "cards": [C("COUNT", "Full 12-month periods without Part B", "accent", "count"),
                     C("MULTIPLY", "10% for each one", "alert", "10%"),
                     C("APPLY TO", "The standard premium each year", "accent2", "standard")],
           "vo": ("Here's the formula. Count the full 12-month periods between the end of your enrollment window and "
                  "when you finally signed up, when you didn't have qualifying coverage. Multiply by 10%. That "
                  "percentage is added to the standard premium, which is $209.40 a month in 2027. Because the standard "
                  "premium usually rises every year, the dollar amount of your penalty rises too.")},
          {"type": "cards", "chapter": "A 2027 example", "label": "EXAMPLE · 24 MONTHS LATE",
           "cards": [C("PENALTY", "2 × 10% = 20%", "alert", "20%"), C("EXTRA EACH MONTH", "$41.88", "alert", "41.88"),
                     C("YOU PAY", "$251.28 a month", "accent", "251")],
           "vo": ("Example. You went 24 months without Part B and without job-based coverage. That's two full 12-month "
                  "periods, so a 20% penalty. 20% of $209.40 is $41.88. So instead of $209.40, you pay $251.28 a "
                  "month. That's $502.56 extra a year, and over 10 years, more than $5,025, and it keeps going.")},
          {"type": "before_after", "chapter": "Three years late", "label": "WAIT 36 MONTHS?",
           "before": "+20%", "after": "+30%", "after_color": "alert", "badge": "≈ $62.82 MORE EVERY MONTH IN 2027",
           "note": "Each extra year adds another 10%.", "before_cue": "two years", "after_cue": "three", "badge_cue": "62",
           "note_cue": "each extra",
           "vo": ("Make it 36 months and the penalty is 30%, about $62.82 more every month at 2027 prices. Each extra "
                  "year without coverage adds another 10%.")},
          {"type": "headline", "chapter": "Who can delay safely", "pill": "NO PENALTY",
           "lines": [L("Covered by a"), L("current job?", "accent2", "current job")],
           "sub": {"text": "Yours or your spouse's, at an employer with 20+ employees.", "color": "accent", "cue": "20"},
           "vo": ("Who can delay Part B without any penalty? People covered by a group health plan based on current "
                  "employment, either their own job or their spouse's. If the employer has 20 or more employees, that "
                  "plan pays first, and you can usually wait. When the job or the coverage ends, you get a special "
                  "enrollment period of eight months to sign up, with no penalty.")},
          {"type": "checklist", "chapter": "What doesn't count", "title": "THESE DON'T PROTECT YOU",
           "items": [I("COBRA", "COBRA"), I("Retiree health plans", "retiree"), I("Marketplace (ACA) coverage", "marketplace"),
                     I("VA benefits alone", "VA")],
           "vo": ("And here are the coverage types that do not protect you from the penalty, and they catch a lot of "
                  "people. COBRA. Retiree health plans. Marketplace or Affordable Care Act plans. And VA health "
                  "benefits on their own. If this is your only coverage at 65, sign up for Part B on time.")},
          {"type": "cards", "chapter": "Small employer warning", "label": "FEWER THAN 20 EMPLOYEES?",
           "cards": [C("WHO PAYS FIRST", "Medicare, usually", "alert", "medicare"), C("RISK", "Your job plan may pay very little", "alert", "risk"),
                     C("DO THIS", "Ask HR in writing", "accent2", "ask")],
           "vo": ("Work for a small employer with fewer than 20 employees? Then Medicare usually pays first, and your job "
                  "plan may pay very little if you skip Part B. Ask your benefits office in writing how their plan works "
                  "with Medicare before you decide to wait.")},
          {"type": "checklist", "chapter": "Signing up later", "title": "WHEN YOUR JOB COVERAGE ENDS",
           "items": [I("Sign up within 8 months", "8 months"), I("Get form CMS-L564 from your employer", "L564"),
                     I("Apply online or by mail through Social Security", "apply")],
           "vo": ("When your job coverage ends, sign up within eight months. Ask your employer to fill out form CMS-L564, "
                  "which proves you had coverage. Then apply online or by mail through Social Security. Don't wait "
                  "until the last month: the earlier you apply, the smaller the chance of a gap.")},
          Q("I'm already paying the penalty. Can I fix it?", "Maybe, if Medicare made a mistake.",
            ("Already paying a penalty you think is wrong? You can ask for a reconsideration, especially if you had job "
             "coverage you weren't credited for. And if your income is limited, a Medicare Savings Program can pay your "
             "Part B premium, which often removes the penalty along with it."), "Already paying it?"),
          Q("Is there a Part D penalty too?", "Yes. It's separate and also lasts.",
            ("Is there a Part D penalty too? Yes, it's separate. If you go 63 days or more without creditable drug "
             "coverage after your window, a permanent penalty is added to your drug plan premium. Same lesson: don't "
             "leave a gap."), "Part D penalty"),
          {"type": "outro", "kicker": "OFFICIAL RULES", "domain": "medicare.gov", "cta": "Next: survivor benefits",
           "vo": ("The official penalty rules are linked below. Next: survivor benefits, what widows and widowers must "
                  "know.")},
      ])

# ---------------------------------------------------------------- 13
video(13, "survivor-benefits-guide",
      title="Social Security Survivor Benefits: What Widows and Widowers Must Know",
      hook=("When a spouse dies, the survivor can receive up to 100% of what the deceased was getting. Here's who "
            "qualifies, how much it pays at each age, the remarriage rule, and the call to make first."),
      bullets=["Who qualifies for survivor benefits", "How much: from 71.5% at 60 to 100% at full age",
               "The remarriage rule after 60", "Benefits for children and the one-time payment"],
      tags=["social security survivor benefits", "widow social security benefits", "survivor benefits explained",
            "social security when spouse dies", "widower benefits", "remarriage social security survivor"],
      hashtags=["#SocialSecurity", "#Widow", "#BenefitMath"], series="Spouses and survivors",
      thumb={"theme": "C", "chip": "SURVIVOR BENEFITS", "hook": "UP TO 100% FOR YOU", "hl": "100%", "mood": "thinking",
             "bar": 100, "bar_label": "SURVIVOR", "line": "of what your spouse was getting", "cta": "KNOW YOUR RIGHTS"},
      ticker=["Up to 100% at survivor full retirement age", "As early as 60 · about 71.5%", "Disabled survivor · from 50",
              "Remarry after 60 · benefits continue"],
      sources=["surv", "spouse"], nxt="SSDI Explained: Who Qualifies and How Much It Pays",
      facts=[F("100%", "surv"), F("71.5%", "surv"), F("60", "surv"), F("50", "surv"), F("$255", "surv"), F("75%", "surv"),
             F("16", "surv"), F("18", "surv"), F("19", "surv"), F("$2,005", "cola27", "literal"), F("2027", "cola27", "literal"),
             F("$2,400", "surv", note="example"), F("$1,500", "surv", note="example"), F("$1,716", "surv", note="71.5% of 2,400"),
             F("70", "delay"), F("62", "early"), F("67", "fra"), F("10", "spouse"), F("82.5%", "surv", note="widow limit")],
      scenes=[
          {"type": "headline", "chapter": "The benefit nobody explains", "pill": "SURVIVOR BENEFITS",
           "lines": [L("When a spouse dies,"), L("the check can continue", "accent2", "continue")],
           "sub": {"text": "Up to 100% of what they were getting.", "color": "accent", "cue": "100"},
           "vo": ("Losing a spouse is hard enough without money worries. What many people don't know is that Social "
                  "Security survivor benefits can pay a widow or widower up to 100% of what the deceased spouse was "
                  "receiving. Here's who qualifies, how much it pays at each age, the remarriage rule, and the first "
                  "call to make.")},
          {"type": "checklist", "chapter": "Who qualifies", "title": "WHO CAN GET SURVIVOR BENEFITS",
           "items": [I("Widow or widower, 60 or older", "60"), I("Disabled widow or widower, 50 or older", "50"),
                     I("Any age, caring for their child under 16", "16"), I("Divorced, if married 10+ years", "divorced")],
           "vo": ("Who qualifies? A widow or widower age 60 or older. A disabled widow or widower from age 50. A surviving "
                  "spouse of any age who is caring for the deceased's child under 16 or disabled. And a divorced "
                  "spouse, if the marriage lasted at least 10 years. Unmarried children under 18, or up to 19 if still "
                  "in high school, can also qualify.")},
          {"type": "cards", "chapter": "How much at each age", "label": "SURVIVOR BENEFIT BY AGE",
           "cards": [C("AT 60", "About 71.5%", "alert", "60"), C("BETWEEN", "Rises each month", "accent", "rises"),
                     C("AT SURVIVOR FULL AGE", "100%", "accent2", "100")],
           "vo": ("How much? At your full retirement age for survivors, you can get 100% of what your spouse was getting, "
                  "or was entitled to. You can start as early as 60, but then it's about 71.5%. In between, it rises a "
                  "little each month you wait. Unlike your own retirement benefit, waiting past full retirement age "
                  "adds nothing to a survivor benefit.")},
          {"type": "cards", "chapter": "Example", "label": "EXAMPLE · SPOUSE GOT $2,400",
           "cards": [C("YOUR OWN", "$1,500", "accent", "own"), C("SURVIVOR AT FULL AGE", "$2,400", "accent2", "2,400"),
                     C("SURVIVOR AT 60", "≈ $1,716", "alert", "1,716")],
           "vo": ("Example. Your husband was getting $2,400 a month, and your own benefit is $1,500. You don't get both. "
                  "You get the larger one. At your full retirement age, that's the $2,400 survivor benefit. If you "
                  "claim the survivor benefit at 60, it's about $1,716. For reference, the average widow or widower "
                  "living alone gets about $2,005 a month in 2027.")},
          {"type": "headline", "chapter": "A powerful strategy", "pill": "STRATEGY",
           "lines": [L("Take one now,"), L("switch to the other later", "accent", "switch")],
           "sub": {"text": "Survivor and retirement benefits can be claimed separately.", "color": "accent2", "cue": "separately"},
           "vo": ("Here's a strategy most people never hear about. Unlike spousal benefits, survivor and retirement "
                  "benefits can be claimed separately. You might take a reduced survivor benefit at 60, and let your own "
                  "retirement benefit grow until 70, then switch if yours is bigger. Or the reverse: take your own "
                  "reduced benefit at 62 and switch to the full survivor benefit at full retirement age. The right order "
                  "depends on which one is larger, so ask Social Security to compare both.")},
          {"type": "cards", "chapter": "The remarriage rule", "label": "THE REMARRIAGE RULE",
           "cards": [C("REMARRY BEFORE 60", "Usually lose survivor benefits", "alert", "before"),
                     C("REMARRY AT 60 OR LATER", "Keep them", "accent2", "60 or later"),
                     C("DISABLED", "Age 50 or later", "accent", "50")],
           "vo": ("The remarriage rule matters. If you remarry before 60, you generally can't get survivor benefits on "
                  "your late spouse's record while that marriage lasts. Remarry at 60 or later, or 50 or later if "
                  "you're disabled, and your survivor benefits continue.")},
          {"type": "cards", "chapter": "Children and the one-time payment", "label": "OTHER SURVIVOR PAYMENTS",
           "cards": [C("CHILDREN", "Up to 75% each", "accent", "children"), C("CARING PARENT", "75% with a child under 16", "accent2", "caring"),
                     C("ONE-TIME", "$255 lump sum", "accent", "255")],
           "vo": ("Children can get up to 75% of the deceased parent's basic benefit each, subject to a family maximum. "
                  "A surviving parent caring for a child under 16 can get 75% too, at any age. And there's a one-time "
                  "death payment of $255 to a surviving spouse or child who qualifies. It hasn't changed in decades, "
                  "but it's yours, so claim it.")},
          {"type": "checklist", "chapter": "The first call to make", "title": "WHAT TO DO FIRST",
           "items": [I("The funeral home usually reports the death", "funeral home"), I("Call Social Security to apply", "call"),
                     I("Don't spend a payment for the month of death", "month of death"), I("Bring the death and marriage certificates", "certificates")],
           "vo": ("What to do first. The funeral home usually reports the death to Social Security. You still need to "
                  "contact Social Security yourself to apply for survivor benefits. You generally can't apply online "
                  "for these. Important: Social Security doesn't pay for the month of death, so a payment received the "
                  "following month must usually be returned. Have the death certificate and marriage certificate "
                  "ready.")},
          Q("Does my spouse's early claiming hurt me?", "It can. The survivor gets what they were getting.",
            ("Does your spouse's early claiming affect you? It can. If your spouse claimed early, the survivor benefit is "
             "usually based on that reduced amount, with a floor of 82.5% of their full benefit. That's why the higher "
             "earner waiting longer protects the survivor."), "Early claiming impact"),
          {"type": "outro", "kicker": "OFFICIAL RULES", "domain": "ssa.gov/survivors", "cta": "Next: SSDI explained",
           "vo": ("The official survivor rules are linked below. Please share this with someone who might need it. Next: "
                  "SSDI, Social Security disability, explained.")},
      ])

# ---------------------------------------------------------------- 14
video(14, "ssdi-2027-explained",
      title="SSDI Explained 2027: Who Qualifies, How Much It Pays, and the $1,770 Rule",
      hook=("Social Security disability, SSDI, pays an average of $1,701 a month in 2027. Here's who qualifies, the "
            "$1,770 earnings rule, the 5-month wait, when Medicare starts, and how to apply the right way."),
      bullets=["What SSDI is and the work credits you need", "The 2027 substantial gainful activity limit",
               "The 5-month waiting period and 24-month Medicare wait", "Working while on SSDI: the trial work period"],
      tags=["ssdi 2027", "social security disability", "ssdi explained", "how to qualify for ssdi", "ssdi substantial gainful activity 2027",
            "ssdi trial work period", "ssdi waiting period", "ssdi medicare"],
      hashtags=["#SSDI", "#SocialSecurity", "#BenefitMath"], series="Disability",
      thumb={"theme": "B", "chip": "SSDI 2027", "hook": "THE $1,770 RULE", "mood": "thinking",
             "big": "$1,770", "line": "a month · the 2027 work limit", "strip": 0, "note": "Blind: $2,950 · SSA 2027 fact sheet"},
      ticker=["Average disabled worker · $1,701 a month", "Substantial gainful activity · $1,770 a month",
              "Blind · $2,950 a month", "Trial work month · $1,270"],
      sources=["dib", "cola27"], nxt="Should You Wait Until 70? Who Wins and Who Loses",
      facts=[F("$1,701", "cola27", "literal"), F("$1,770", "cola27", "literal"), F("$2,950", "cola27", "literal"),
             F("$1,270", "cola27", "literal"), F("2027", "cola27", "literal"), F("$1,642", "cola27", "literal"),
             F("12", "dib"), F("24", "dib"), F("40", "dib"), F("20", "dib"), F("10", "dib"), F("60", "dib"), F("36", "dib"),
             F("31", "dib"), F("67", "fra"), F("70", "delay")],
      scenes=[
          {"type": "headline", "chapter": "What SSDI is", "pill": "SSDI 2027",
           "lines": [L("Can't work because"), L("of a disability?", "accent", "disability")],
           "sub": {"text": "SSDI is insurance you already paid for.", "color": "accent2", "cue": "insurance"},
           "vo": ("If a medical condition keeps you from working, Social Security Disability Insurance, SSDI, may pay you "
                  "a monthly check. It's not welfare. It's insurance you paid for through payroll taxes. In 2027 the "
                  "average disabled worker gets about $1,701 a month, up from $1,642. Let's go through who qualifies, "
                  "the key 2027 numbers, the waiting periods, and how to apply the right way.")},
          {"type": "checklist", "chapter": "Who qualifies", "title": "TO QUALIFY FOR SSDI",
           "items": [I("Enough recent work credits", "credits"), I("Can't do substantial work", "substantial"),
                     I("Condition lasts 12+ months or is terminal", "12"), I("Under full retirement age", "under")],
           "vo": ("To qualify, you need enough work credits, and recent ones. Most people need 40 credits, with 20 earned "
                  "in the last 10 years, though younger workers need fewer. Your condition must keep you from doing "
                  "substantial work, must be expected to last at least 12 months or result in death, and you must be "
                  "under full retirement age. At full retirement age, SSDI simply turns into retirement benefits.")},
          {"type": "big_number", "chapter": "The $1,770 rule", "label": "SUBSTANTIAL GAINFUL ACTIVITY · 2027",
           "value": 1770, "prefix": "$", "color": "accent", "caption": "a month in gross earnings",
           "cards": [C("IF BLIND", "$2,950 a month", "accent2", "blind")],
           "vo": ("The key number is substantial gainful activity. In 2027, if you're earning more than $1,770 a month "
                  "from work, Social Security generally considers you able to work, and you won't qualify. For people "
                  "who are blind, the limit is $2,950 a month.")},
          {"type": "cards", "chapter": "The waiting periods", "label": "TWO WAITING PERIODS",
           "cards": [C("FIRST CHECK", "After a 5-month wait", "alert", "5-month"), C("MEDICARE", "After 24 months of SSDI", "alert", "24 months"),
                     C("EXCEPTIONS", "ALS and some others", "accent2", "exception")],
           "vo": ("There are two waiting periods. First, SSDI doesn't pay for the first five full months after your "
                  "disability begins. Second, Medicare starts only after you've been entitled to SSDI for 24 months. "
                  "There are exceptions: people with ALS get Medicare as soon as SSDI starts, and those with "
                  "end-stage kidney disease have their own rules.")},
          {"type": "cards", "chapter": "Back pay", "label": "BACK PAY",
           "cards": [C("RETROACTIVE", "Up to 12 months before you applied", "accent", "12"), C("SO", "Apply as soon as possible", "accent2", "apply")],
           "vo": ("Because decisions can take months, SSDI can pay back benefits. It can go back up to 12 months before "
                  "the month you applied, after the waiting period. Waiting to apply can mean losing months you'll "
                  "never get back, so apply as soon as you think you qualify.")},
          {"type": "cards", "chapter": "Working while on SSDI", "label": "TRIAL WORK PERIOD",
           "cards": [C("TRIAL MONTH", "Earn over $1,270 in 2027", "accent", "1,270"), C("YOU GET", "9 trial months", "accent2", "9"),
                     C("WITHIN", "A rolling 60-month window", "accent", "60")],
           "vo": ("Want to try working again? The trial work period lets you test it without losing benefits. In 2027, "
                  "any month you earn more than $1,270 counts as a trial month. You get nine of them within a rolling "
                  "60-month window, and you keep your full check during all nine. After that, there's a 36-month "
                  "period when benefits can restart if earnings drop below the limit.")},
          {"type": "checklist", "chapter": "Apply the right way", "title": "STRONGER APPLICATION",
           "items": [I("List every doctor and hospital", "every doctor"), I("Describe what you can't do, day to day", "day to day"),
                     I("Keep copies of everything", "copies"), I("Appeal within 60 days if denied", "60 days")],
           "vo": ("Apply the right way. List every doctor, clinic and hospital, with dates. Describe what you can't do day "
                  "to day, not just your diagnosis. Keep copies of everything you send. And if you're denied, which "
                  "happens to many first applications, appeal within 60 days. Many people win on appeal.")},
          Q("Can I get SSDI and a private disability policy?", "Usually yes, but the policy may reduce its payment.",
            ("Can you get SSDI and private disability insurance at the same time? Usually yes, but many private and "
             "employer policies reduce their own payment by the amount of your SSDI. Read your policy carefully."),
            "Private policies"),
          Q("What happens at full retirement age?", "SSDI becomes retirement benefits. Same amount.",
            ("What happens when you reach full retirement age, 67 for most people today? Your SSDI automatically becomes "
             "a retirement benefit, usually for the same amount. Nothing to apply for."), "At full retirement age"),
          {"type": "outro", "kicker": "APPLY AT", "domain": "ssa.gov/disability", "cta": "Next: should you wait to 70?",
           "vo": ("You can apply online at ssa.gov. Next: should you wait until 70? Who wins and who loses.")},
      ])

# ---------------------------------------------------------------- 15
video(15, "should-you-wait-until-70",
      title="Should You Wait Until 70 for Social Security? Who Wins and Who Loses",
      hook=("Waiting until 70 gives you the biggest Social Security check, about 124% of your full benefit. But it "
            "isn't right for everyone. Here's the math, the hidden advantages, and the costs nobody mentions."),
      bullets=["The 8% a year that waiting adds", "Why future raises are bigger on a bigger check",
               "How to bridge the gap with savings", "Who should not wait"],
      tags=["social security at 70", "should i wait until 70 for social security", "delayed retirement credits",
            "maximize social security", "social security 8 percent", "when to take social security"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"], series="When to claim",
      thumb={"theme": "A", "chip": "SOCIAL SECURITY", "hook": "WAIT TO 70?", "mood": "thinking",
             "left": {"label": "AT 67", "value": "$2,000", "sub": "per month"},
             "right": {"label": "AT 70", "value": "$2,480", "sub": "per month"},
             "band": "+8% FOR EACH YEAR", "note": "Example · full retirement age 67"},
      ticker=["+8% for each year past full retirement age", "At 70 · about 124% of your full benefit",
              "Nothing extra for waiting past 70", "Medicare still starts at 65"],
      sources=["delay", "fra", "cola27"], nxt="SSDI vs SSI: The Difference Explained",
      facts=[F("70", "delay"), F("124%", "delay"), F("8%", "delay"), F("67", "fra"), F("$2,000", "delay", note="example"),
             F("$2,480", "delay", note="124% of 2,000"), F("$480", "delay", note="2,480 - 2,000"), F("3.6%", "cola27", "literal"),
             F("$89.28", "delay", note="3.6% of 2,480"), F("$72", "delay", note="3.6% of 2,000"), F("$50.40", "delay", note="3.6% of 1,400"),
             F("$1,400", "early", note="70% of 2,000"), F("$72,000", "delay", note="2,000 x 36"), F("$5,760", "delay", note="480 x 12"),
             F("82", "delay", note="break-even 67 vs 70 ~82-83"), F("83", "delay"), F("65", "mc_signup", "literal"),
             F("62", "early"), F("2027", "cola27", "literal"), F("36", "delay"), F("$72.00", "delay", note="3.6% of 2,000")],
      scenes=[
          {"type": "headline", "chapter": "The biggest check", "pill": "AGE 70",
           "lines": [L("Waiting to 70 gets you"), L("the biggest check", "accent2", "biggest")],
           "sub": {"text": "But it isn't right for everyone.", "color": "alert", "cue": "isn't"},
           "vo": ("Financial experts often say: wait until 70 for Social Security. It does give you the biggest check "
                  "possible. But it isn't right for everyone, and it has costs that rarely get mentioned. Let's look at "
                  "the math, the hidden advantages, the real costs, and a simple test to see if waiting fits you.")},
          {"type": "big_number", "chapter": "8% a year", "label": "DELAYED RETIREMENT CREDITS", "value": 8, "prefix": "+",
           "suffix": "%", "color": "accent2", "caption": "for each year past full retirement age",
           "cards": [C("AT 70", "About 124%", "accent2", "124"), C("AFTER 70", "Nothing more", "alert", "after 70")],
           "vo": ("For every year you wait past your full retirement age, your benefit grows 8%. With a full age of 67, "
                  "waiting to 70 adds three years of credits, for about 124% of your full benefit. After 70, nothing "
                  "more is added, so there's no reason to wait longer.")},
          {"type": "cards", "chapter": "In dollars", "label": "EXAMPLE · FULL BENEFIT $2,000",
           "cards": [C("AT 67", "$2,000 a month", "accent", "2,000"), C("AT 70", "$2,480 a month", "accent2", "2,480"),
                     C("DIFFERENCE", "+$480 a month, for life", "accent", "480")],
           "vo": ("In dollars: if your full benefit at 67 is $2,000, waiting to 70 makes it about $2,480. That's $480 "
                  "more every month, $5,760 a year, for the rest of your life.")},
          {"type": "cards", "chapter": "Bigger raises too", "label": "THE SAME 3.6% RAISE ON…",
           "cards": [C("$1,400 (AT 62)", "+$50.40", "alert", "50"), C("$2,000 (AT 67)", "+$72.00", "accent", "72"),
                     C("$2,480 (AT 70)", "+$89.28", "accent2", "89")],
           "vo": ("And here's a hidden advantage. Cost-of-living raises are percentages. The same 3.6% raise in 2027 is "
                  "$50.40 on a $1,400 check, $72 on a $2,000 check, and $89.28 on a $2,480 check. Year after year, the "
                  "gap keeps growing.")},
          {"type": "before_after", "chapter": "The real cost of waiting", "label": "THE COST OF WAITING 67 → 70",
           "before": "36 CHECKS SKIPPED", "after": "≈ $72,000", "after_color": "alert", "badge": "BREAK-EVEN ≈ AGE 82–83",
           "note": "You need savings or work to cover those years.", "before_cue": "skip", "after_cue": "72,000",
           "badge_cue": "break-even", "note_cue": "you need",
           "vo": ("Now the cost. Waiting from 67 to 70 means skipping 36 checks of $2,000, about $72,000. At $480 more a "
                  "month, it takes until around age 82 or 83 to catch up. And you need money to live on during those "
                  "three years, from work or from savings.")},
          {"type": "checklist", "chapter": "Bridge with savings", "title": "THE BRIDGE STRATEGY",
           "items": [I("Live on savings from 67 to 70", "savings"), I("Spend down IRA money first", "IRA"),
                     I("Lower required withdrawals later", "required"), I("Bigger guaranteed income for life", "guaranteed")],
           "vo": ("Many planners suggest a bridge strategy: live on savings or IRA withdrawals for a few years, and let "
                  "Social Security grow. You use some savings now, but you buy a bigger lifetime income that rises with "
                  "inflation, and you may lower future required withdrawals from your IRA. Think of it as buying the "
                  "best annuity available, from the government.")},
          {"type": "headline", "chapter": "The survivor advantage", "pill": "MARRIED",
           "lines": [L("Your $2,480 can become"), L("your spouse's check", "accent", "spouse")],
           "sub": {"text": "The survivor keeps the larger benefit.", "color": "accent2", "cue": "survivor"},
           "vo": ("For married couples, waiting may matter even more. When one spouse dies, the survivor keeps the larger "
                  "check. If the higher earner waits to 70, that bigger amount can protect the surviving spouse for "
                  "decades. It's life insurance built into Social Security.")},
          {"type": "checklist", "chapter": "Who should not wait", "title": "DON'T WAIT IF…",
           "items": [I("You'd go into debt to wait", "debt"), I("Serious health problems", "health"),
                     I("No savings to bridge the gap", "no savings"), I("You're the lower earner with a spousal plan", "lower earner")],
           "vo": ("Who should not wait? If waiting means going into credit card debt. If you have serious health problems. "
                  "If you have no savings to cover the gap. Or if you're the lower earner in a marriage, where claiming "
                  "earlier can sometimes make sense while the higher earner waits.")},
          Q("Do I need to sign up for Medicare even if I wait?", "Yes. Medicare still starts at 65.",
            ("Waiting until 70 for Social Security? You still need to sign up for Medicare at 65, on your own. You won't "
             "be enrolled automatically if you're not yet collecting Social Security."), "Medicare reminder"),
          {"type": "outro", "kicker": "SEE YOUR AGE-70 ESTIMATE", "domain": "ssa.gov/myaccount", "cta": "Next: SSDI vs SSI",
           "vo": ("Your estimate at 70 is in your my Social Security account. Next: SSDI versus SSI, the difference "
                  "explained.")},
      ])
