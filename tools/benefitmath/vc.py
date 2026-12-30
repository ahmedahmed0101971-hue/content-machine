from gen import C, F, I, L, Q, video

# ---------------------------------------------------------------- 21
video(21, "how-benefits-are-calculated",
      title="How Your Social Security Benefit Is Calculated (The 35-Year Formula)",
      hook=("Your Social Security check comes from a formula: your highest 35 years, indexed for wages, run through "
            "three percentages. Here's how it works in plain English, and three ways to raise your number."),
      bullets=["Your highest 35 years and why zeros hurt", "Wage indexing in plain English",
               "The 90% · 32% · 15% formula", "Three ways to raise your benefit"],
      tags=["how social security is calculated", "social security formula", "35 years social security", "aime pia",
            "social security bend points", "increase social security benefit", "social security zeros"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"], series="Basics",
      thumb={"theme": "C", "chip": "THE FORMULA", "hook": "YOUR BEST 35 YEARS", "hl": "35", "mood": "thinking",
             "bar": 35, "bar_label": "YEARS", "line": "of earnings decide your check", "cta": "SEE THE MATH"},
      ticker=["Highest 35 years of indexed earnings", "Zeros count if you worked fewer years",
              "Formula · 90% · 32% · 15%", "Wages above $192,300 aren't counted in 2027"],
      sources=["calc", "cola27"], nxt="Working Past 65? The 8-Month Medicare Rule",
      facts=[F("35", "calc"), F("90%", "calc"), F("32%", "calc"), F("15%", "calc"), F("12", "calc"), F("420", "calc"),
             F("$192,300", "cola27", "literal"), F("2027", "cola27", "literal"), F("30", "calc"), F("60", "calc"),
             F("62", "calc"), F("65", "mc_work"), F("$50,000", "calc", note="example"), F("$40,000", "calc", note="example"), F("70", "delay")],
      scenes=[
          {"type": "headline", "chapter": "The formula behind your check", "pill": "THE FORMULA",
           "lines": [L("Your check comes from"), L("your best 35 years", "accent", "35")],
           "sub": {"text": "Here's the math in plain English.", "color": "accent2", "cue": "plain"},
           "vo": ("Your Social Security check isn't random. It comes from a formula, and once you understand it, you'll "
                  "see exactly what helps your benefit and what hurts it. Three steps: your best 35 years, wage indexing, "
                  "and three percentages. Let's go.")},
          {"type": "cards", "chapter": "Step 1 · Your best 35 years", "label": "STEP 1",
           "cards": [C("TAKE", "Your 35 highest-earning years", "accent", "35"), C("ONLY 30 YEARS?", "5 zeros are added", "alert", "zeros")],
           "vo": ("Step one: Social Security takes your 35 highest-earning years. If you only worked 30 years, five years "
                  "of zero are averaged in. Those zeros pull your benefit down. So every year of work that replaces a "
                  "zero raises your check.")},
          {"type": "cards", "chapter": "Step 2 · Wage indexing", "label": "STEP 2 · INDEXING",
           "cards": [C("OLD EARNINGS", "Adjusted to today's wage levels", "accent", "adjusted"), C("UNTIL", "The year you turn 60", "accent2", "60")],
           "vo": ("Step two: indexing. A $40,000 salary decades ago was worth much more than $40,000 today. So Social "
                  "Security adjusts your past earnings to reflect how much average wages have grown, up to the year you "
                  "turn 60. Earnings after 60 count at face value. Then it averages those 35 years and divides by 420 "
                  "months, 35 times 12, to get your average indexed monthly earnings.")},
          {"type": "cards", "chapter": "Step 3 · 90% · 32% · 15%", "label": "STEP 3 · THE FORMULA",
           "cards": [C("FIRST SLICE", "90%", "accent2", "90"), C("SECOND SLICE", "32%", "accent", "32"), C("ABOVE THAT", "15%", "alert", "15")],
           "vo": ("Step three: the formula. Your average monthly earnings are split into three slices. You get 90% of the "
                  "first slice, 32% of the second, and 15% of anything above that. The slice boundaries are called bend "
                  "points and are updated every year. The result is your full benefit at full retirement age.")},
          {"type": "headline", "chapter": "What it means", "pill": "WHY IT MATTERS",
           "lines": [L("Lower earners get"), L("a higher percentage back", "accent2", "higher")],
           "sub": {"text": "The formula is built to be progressive.", "color": "accent", "cue": "progressive"},
           "vo": ("This formula is progressive on purpose. Lower earners get back a bigger share of what they earned, "
                  "because the 90% slice matters most to them. Higher earners get a bigger check, but a smaller share. "
                  "And wages above the taxable maximum, $192,300 in 2027, aren't counted at all.")},
          {"type": "checklist", "chapter": "3 ways to raise your benefit", "title": "3 WAYS TO RAISE IT",
           "items": [I("Replace zero or low years with work", "replace"), I("Fix errors in your earnings record", "errors"),
                     I("Delay claiming, up to 70", "delay")],
           "vo": ("Three ways to raise your number. One: replace zero or low years. Even a few more years of work late in "
                  "your career can knock out a zero. Two: fix any errors in your earnings record. Three: delay claiming, "
                  "because every year past full retirement age adds 8%, up to 70.")},
          Q("Does working after 62 still raise my benefit?", "Yes, if it beats one of your 35 years.",
            ("Does working after 62 or even after claiming raise your benefit? Yes, if that year's earnings beat one of "
             "your 35 highest years. Social Security recalculates automatically every year."), "Working later"),
          {"type": "outro", "kicker": "SEE YOUR RECORD", "domain": "ssa.gov/myaccount", "cta": "Next: working past 65",
           "vo": ("Your full earnings record is in your my Social Security account. Next: working past 65, and the "
                  "eight-month Medicare rule.")},
      ])

# ---------------------------------------------------------------- 22
video(22, "working-past-65-medicare",
      title="Working Past 65? The 8-Month Medicare Rule You Need to Know",
      hook=("Still working at 65 with health insurance from your job? You may be able to delay Medicare Part B, but "
            "only if you follow the rules. Here's the 20-employee test, the 8-month window, and the HSA trap."),
      bullets=["When you can delay Part B safely", "The 20-employee rule", "The 8-month special enrollment period",
               "The HSA contribution trap"],
      tags=["working past 65 medicare", "delay medicare part b", "medicare special enrollment period", "8 month rule medicare",
            "medicare and employer insurance", "hsa and medicare", "cms-l564"],
      hashtags=["#Medicare", "#Turning65", "#BenefitMath"], series="Medicare",
      thumb={"theme": "B", "chip": "STILL WORKING AT 65?", "hook": "THE 8-MONTH RULE", "mood": "thinking",
             "big": "8 MONTHS", "line": "to sign up after job coverage ends", "strip": 8, "strip_mark": 8,
             "note": "Only for coverage from current work"},
      ticker=["20+ employees · job plan usually pays first", "8 months to sign up after work or coverage ends",
              "COBRA doesn't count", "Stop HSA contributions 6 months before Part A"],
      sources=["mc_work", "mc_pen"], nxt="SSI 2027: Who Qualifies and How Much It Pays",
      facts=[F("65", "mc_work"), F("20", "mc_work"), F("10%", "mc_pen"), F("12", "mc_pen"), F("2027", "partb27", "literal"), F("40", "mc_work", note="form CMS-40B")],
      scenes=[
          {"type": "headline", "chapter": "Still working at 65", "pill": "WORKING AT 65",
           "lines": [L("Still working"), L("at 65?", "accent", "65")],
           "sub": {"text": "You may be able to delay Part B, safely.", "color": "accent2", "cue": "safely"},
           "vo": ("More Americans are working past 65, and many have good health insurance from their job. Do you still "
                  "need Medicare? Sometimes not yet, but only if your situation meets the rules. Here's how to delay "
                  "Part B without a penalty, and one trap that catches people with health savings accounts.")},
          {"type": "cards", "chapter": "The 20-employee test", "label": "THE 20-EMPLOYEE TEST",
           "cards": [C("20 OR MORE", "Job plan pays first · can delay B", "accent2", "20 or more"),
                     C("FEWER THAN 20", "Medicare pays first · sign up", "alert", "fewer")],
           "vo": ("The key test is employer size. If your employer, or your spouse's, has 20 or more employees, the job "
                  "plan usually pays first, and you can generally delay Part B. With fewer than 20 employees, Medicare "
                  "usually pays first, so you should normally sign up for Part B at 65, or your job plan may pay very "
                  "little.")},
          {"type": "cards", "chapter": "Part A anyway?", "label": "PART A AT 65?",
           "cards": [C("OFTEN FREE", "Many people take Part A", "accent", "free"), C("BUT", "Not if you use an HSA", "alert", "HSA")],
           "vo": ("Many working people take premium-free Part A at 65 and delay only Part B. It can act as secondary "
                  "hospital coverage. But there's an exception that matters a lot.")},
          {"type": "headline", "chapter": "The HSA trap", "pill": "HSA WARNING",
           "lines": [L("Enrolled in Medicare?"), L("No more HSA deposits", "alert", "no more")],
           "sub": {"text": "Part A can be backdated up to 6 months.", "color": "accent", "cue": "backdated"},
           "vo": ("If you contribute to a health savings account, an HSA, you can't keep contributing once you're enrolled "
                  "in any part of Medicare. And when you sign up for Part A after 65, coverage is usually backdated up to "
                  "six months. So stop HSA contributions about six months before you enroll, or you may owe tax "
                  "penalties.")},
          {"type": "cards", "chapter": "The 8-month window", "label": "WHEN WORK OR COVERAGE ENDS",
           "cards": [C("WINDOW", "8 months", "accent2", "8 months"), C("STARTS", "When work or coverage ends, whichever first", "accent", "whichever"),
                     C("PENALTY", "None, if you use it", "accent2", "none")],
           "vo": ("When your job or your job coverage ends, whichever happens first, you get a special enrollment period "
                  "of eight months to sign up for Part B with no penalty. Don't count COBRA as extending it. The eight "
                  "months start when the job ends, even if COBRA continues.")},
          {"type": "checklist", "chapter": "Paperwork", "title": "PAPERWORK TO SIGN UP LATER",
           "items": [I("Form CMS-40B · application for Part B", "40B"), I("Form CMS-L564 · proof of job coverage", "L564"),
                     I("Submit online, by fax or mail", "submit")],
           "vo": ("The paperwork: form CMS-40B, the application for Part B, and form CMS-L564, which your employer fills out "
                  "to prove you had coverage based on current work. You can submit them online through Social Security, "
                  "or by fax or mail.")},
          Q("What if I miss the 8 months?", "Then the 10% penalty and a waiting period can apply.",
            ("What if you miss the eight months? Then you'd have to wait for the General Enrollment Period, January to "
             "March, and the Part B penalty of 10% for each 12 months without coverage may apply. Put the deadline on "
             "your calendar the day you retire."), "Missed it?"),
          {"type": "outro", "kicker": "OFFICIAL RULES", "domain": "medicare.gov", "cta": "Next: SSI 2027",
           "vo": ("The official rules are linked below. Next: SSI in 2027, who qualifies and how much it pays.")},
      ])

# ---------------------------------------------------------------- 23
video(23, "ssi-2027-guide",
      title="SSI 2027: Who Qualifies, How Much It Pays, and the Rules That Cut Checks",
      hook=("SSI pays up to $1,029 a month to an individual in 2027 and $1,544 to a couple. Here's who qualifies, how "
            "other income reduces it, the $2,000 asset limit, and the reporting rules that prevent overpayments."),
      bullets=["Who can get SSI", "2027 maximum payments", "How income reduces the check",
               "The asset limit and what doesn't count"],
      tags=["ssi 2027", "supplemental security income", "ssi payment amount 2027", "ssi asset limit", "ssi income rules",
            "who qualifies for ssi", "ssi overpayment"],
      hashtags=["#SSI", "#SocialSecurity", "#BenefitMath"], series="Disability",
      thumb={"theme": "B", "chip": "SSI 2027", "hook": "UP TO $1,029", "mood": "happy",
             "big": "$1,029", "line": "a month for one person in 2027", "strip": 0, "note": "Couple: $1,544 · SSA 2027 fact sheet"},
      ticker=["SSI individual · $1,029", "SSI couple · $1,544", "Resources · $2,000 / $3,000", "First $20 of most income ignored"],
      sources=["ssi", "cola27"], nxt="How to Apply for Social Security Online, Step by Step",
      facts=[F("$1,029", "cola27", "literal"), F("$1,544", "cola27", "literal"), F("$994", "cola27", "literal"),
             F("$2,000", "cola27", "literal"), F("$3,000", "cola27", "literal"), F("2027", "cola27", "literal"),
             F("$20", "ssi"), F("$65", "ssi"), F("65", "ssi"), F("$300", "ssi", note="example"), F("$280", "ssi", note="300 - 20"),
             F("$749", "ssi", note="1,029 - 280"), F("10", "ssi"), F("2024", "ssi")],
      scenes=[
          {"type": "headline", "chapter": "What SSI is", "pill": "SSI 2027",
           "lines": [L("Up to $1,029"), L("a month", "accent", "month")],
           "sub": {"text": "For people with very limited income and assets.", "color": "accent2", "cue": "limited"},
           "vo": ("Supplemental Security Income, SSI, is a monthly payment for people with very limited income and assets "
                  "who are 65 or older, blind, or disabled. In 2027, it pays up to $1,029 a month for one person, up from "
                  "$994, and $1,544 for a couple. Here's who qualifies, how other income reduces it, and the rules that "
                  "trip people up.")},
          {"type": "checklist", "chapter": "Who qualifies", "title": "WHO CAN GET SSI",
           "items": [I("65+, blind, or disabled", "65"), I("Very low income", "income"), I("Resources under $2,000 ($3,000 couple)", "resources"),
                     I("U.S. resident, with citizenship or qualifying status", "resident")],
           "vo": ("To qualify, you must be 65 or older, blind, or disabled, with very low income, and resources under $2,000 "
                  "for one person or $3,000 for a couple. You must live in the U.S. and be a citizen or have a qualifying "
                  "immigration status. No work history is required.")},
          {"type": "cards", "chapter": "How income reduces it", "label": "EXAMPLE · $300 OF UNEARNED INCOME",
           "cards": [C("IGNORED", "First $20", "accent2", "20"), C("COUNTED", "$280", "alert", "280"), C("SSI PAYS", "$749", "accent", "749")],
           "vo": ("How does other income affect SSI? Social Security ignores the first $20 of most income each month. "
                  "Example: you get a $300 pension. The first $20 is ignored, so $280 counts, and SSI pays $1,029 minus "
                  "$280, which is $749.")},
          {"type": "cards", "chapter": "Earned income rules", "label": "IF YOU WORK",
           "cards": [C("IGNORED", "$65 more, then half the rest", "accent2", "65"), C("RESULT", "Work always leaves you ahead", "accent", "ahead")],
           "vo": ("Work income is treated more generously. After the $20, another $65 of wages is ignored, and then only "
                  "half of the rest counts. So working always leaves you with more total money than not working.")},
          {"type": "checklist", "chapter": "What doesn't count as assets", "title": "USUALLY NOT COUNTED",
           "items": [I("The home you live in", "home"), I("One vehicle", "vehicle"), I("Household goods", "household"),
                     I("Burial funds up to a limit", "burial")],
           "vo": ("What doesn't count toward the asset limit? The home you live in, usually one car, household goods and "
                  "personal belongings, and burial funds up to a limit. Bank balances, cash and investments do count, "
                  "measured on the first of each month.")},
          {"type": "headline", "chapter": "Food help no longer counts", "pill": "RULE CHANGE",
           "lines": [L("Help with food"), L("no longer cuts SSI", "accent2", "no longer")],
           "sub": {"text": "Since September 2024.", "color": "accent", "cue": "September"},
           "vo": ("A helpful change: since September 2024, food that family or friends give you no longer reduces your "
                  "SSI. Help with rent or housing can still reduce it, so report it.")},
          {"type": "checklist", "chapter": "Avoid overpayments", "title": "REPORT BY THE 10TH",
           "items": [I("Wages every month", "wages"), I("Changes in who lives with you", "lives"), I("Bank balances over the limit", "balances"),
                     I("Moving or a hospital stay", "moving")],
           "vo": ("To avoid overpayment letters, report changes by the 10th of the following month: wages, changes in who "
                  "lives with you, bank balances that go over the limit, moving, or a long hospital or nursing home stay.")},
          {"type": "outro", "kicker": "APPLY AT", "domain": "ssa.gov/ssi", "cta": "Next: applying online",
           "vo": ("You can start an SSI application at ssa.gov. Next: how to apply for Social Security online, step by step.")},
      ])

# ---------------------------------------------------------------- 24
video(24, "apply-online-step-by-step",
      title="How to Apply for Social Security Retirement Online (Step by Step)",
      hook=("You can apply for Social Security retirement online in about 15 to 30 minutes. Here's when to apply, what "
            "to have ready, each step of the application, and what happens after you submit."),
      bullets=["When to apply: up to 4 months early", "What you'll need before you start",
               "The application step by step", "After you submit"],
      tags=["apply for social security online", "how to apply for social security", "social security application",
            "social security retirement application", "when to apply for social security"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"], series="How to",
      thumb={"theme": "B", "chip": "HOW TO APPLY", "hook": "APPLY ONLINE", "mood": "happy",
             "big": "4 MONTHS", "line": "before you want benefits to start", "strip": 4, "strip_mark": 4,
             "note": "Most people finish in under 30 minutes"},
      ticker=["Apply up to 4 months before you want benefits", "Have your bank details ready",
              "Choose the month benefits start", "Track your status online"],
      sources=["apply", "acct"], nxt="Retiring Before 65? How to Cover Health Insurance",
      facts=[F("15", "apply"), F("30", "apply"), F("62", "apply"), F("61", "apply"), F("65", "mc_signup", "literal")],
      scenes=[
          {"type": "headline", "chapter": "Apply from home", "pill": "HOW TO APPLY",
           "lines": [L("Apply for Social Security"), L("from your kitchen table", "accent", "kitchen")],
           "sub": {"text": "Most people finish in 15 to 30 minutes.", "color": "accent2", "cue": "15"},
           "vo": ("You don't need an appointment to apply for Social Security retirement. You can do it online from home, "
                  "and most people finish in 15 to 30 minutes. Here's when to apply, what to have ready, each step, and "
                  "what happens after you hit submit.")},
          {"type": "cards", "chapter": "When to apply", "label": "WHEN TO APPLY",
           "cards": [C("EARLIEST", "4 months before you want benefits", "accent2", "4 months"), C("MINIMUM AGE", "61 and 9 months", "accent", "61"),
                     C("YOU CHOOSE", "The month benefits start", "accent", "choose")],
           "vo": ("You can apply up to four months before you want your benefits to start. So if you want benefits at 62, "
                  "you can apply at 61 and 9 months. On the application, you choose the month benefits begin, so "
                  "applying early doesn't mean starting early.")},
          {"type": "checklist", "chapter": "What to have ready", "title": "HAVE THESE READY",
           "items": [I("Birth date and place, Social Security number", "birth"), I("Marriage and divorce dates", "marriage"),
                     I("Last year's W-2 or tax return", "W-2"), I("Bank routing and account number", "bank")],
           "vo": ("Have these ready: your Social Security number, date and place of birth, dates of marriages and divorces, "
                  "your W-2 or self-employment tax return from last year, and your bank details for direct deposit. You "
                  "usually don't need to mail original documents unless Social Security asks.")},
          {"type": "checklist", "chapter": "Step by step", "title": "THE STEPS",
           "items": [I("Sign in to my Social Security", "sign in"), I("Start the retirement application", "start"),
                     I("Answer the questions about work and family", "questions"), I("Pick your start month and submit", "submit")],
           "vo": ("Step by step: sign in to your my Social Security account, start the retirement application, answer "
                  "questions about your work history, marriages and children, enter your direct deposit, pick the month "
                  "you want benefits to start, review everything, and submit. Save the confirmation number.")},
          {"type": "cards", "chapter": "After you submit", "label": "AFTER YOU SUBMIT",
           "cards": [C("TRACK", "Check status online", "accent", "status"), C("LETTER", "Award letter by mail", "accent2", "letter"),
                     C("QUESTIONS", "They may call you", "accent", "call")],
           "vo": ("After you submit, you can check your status online. Social Security may call if they need more "
                  "information. When it's approved, you'll get an award letter showing your monthly amount and your "
                  "first payment date.")},
          Q("Can I apply for Medicare at the same time?", "Yes, or just Medicare if you're delaying.",
            ("Can you sign up for Medicare at the same time? Yes. And if you're delaying Social Security, you can apply "
             "for Medicare only, online, in the same place."), "Medicare too?"),
          {"type": "outro", "kicker": "START HERE", "domain": "ssa.gov/apply", "cta": "Next: retiring before 65",
           "vo": ("You can start at ssa.gov slash apply. Next: retiring before 65, and how to cover health insurance until "
                  "Medicare.")},
      ])

# ---------------------------------------------------------------- 25
video(25, "retire-before-65-health-insurance",
      title="Retiring Before 65? 5 Ways to Cover Health Insurance Until Medicare",
      hook=("Medicare doesn't start until 65, so retiring earlier leaves a health insurance gap. Here are five common "
            "ways people cover it, and the pros and cons of each."),
      bullets=["Why the gap exists", "COBRA", "Marketplace (ACA) plans", "A spouse's plan, retiree plans, and part-time jobs"],
      tags=["retire before 65 health insurance", "health insurance before medicare", "early retirement health insurance",
            "cobra vs aca", "marketplace insurance early retirement"],
      hashtags=["#Retirement", "#Medicare", "#BenefitMath"], series="Planning",
      thumb={"theme": "B", "chip": "RETIRE EARLY?", "hook": "MIND THE GAP", "mood": "worried",
             "big": "BEFORE 65", "line": "5 ways to cover health insurance", "strip": 0, "note": "Medicare starts at 65"},
      ticker=["Medicare starts at 65", "COBRA · usually up to 18 months", "Marketplace · income-based help",
              "Losing job coverage opens a special enrollment period"],
      sources=["mc_signup", "mc_work"], nxt="What Medicare Doesn't Cover",
      facts=[F("65", "mc_signup", "literal"), F("18", "mc_work"), F("60", "mc_work"), F("62", "early")],
      scenes=[
          {"type": "headline", "chapter": "The gap before 65", "pill": "EARLY RETIREMENT",
           "lines": [L("Retire at 62,"), L("Medicare at 65", "accent", "65")],
           "sub": {"text": "Three years of health insurance to plan.", "color": "alert", "cue": "three"},
           "vo": ("Social Security can start at 62, but Medicare doesn't start until 65. Retire early and you may have years "
                  "with no job-based health insurance. That gap is one of the biggest costs of early retirement. Here are "
                  "five common ways people cover it.")},
          {"type": "cards", "chapter": "1 · COBRA", "label": "OPTION 1 · COBRA",
           "cards": [C("WHAT", "Keep your job plan", "accent", "keep"), C("HOW LONG", "Usually up to 18 months", "accent2", "18"),
                     C("COST", "Often the full premium", "alert", "full")],
           "vo": ("Option one: COBRA. You keep your employer's plan, same doctors, usually for up to 18 months. The catch is "
                  "cost: you usually pay the full premium plus a small fee, with no employer help.")},
          {"type": "cards", "chapter": "2 · Marketplace plans", "label": "OPTION 2 · MARKETPLACE (ACA)",
           "cards": [C("WHERE", "HealthCare.gov or your state", "accent", "healthcare"), C("HELP", "Premium tax credits based on income", "accent2", "credits"),
                     C("WHEN", "Losing job coverage opens a window", "accent", "window")],
           "vo": ("Option two: a Marketplace plan through HealthCare.gov or your state's exchange. Premium tax credits are "
                  "based on your income, and early retirees often have low taxable income, so help can be significant. "
                  "Losing job coverage gives you a special enrollment window, usually 60 days.")},
          {"type": "cards", "chapter": "3 · A spouse's plan", "label": "OPTION 3 · SPOUSE'S PLAN",
           "cards": [C("IF", "Your spouse still works", "accent", "spouse"), C("WHEN", "Join after losing your coverage", "accent2", "join")],
           "vo": ("Option three: join a working spouse's employer plan. Losing your own coverage is a qualifying event that "
                  "lets you enroll outside the usual open enrollment.")},
          {"type": "cards", "chapter": "4 · Retiree coverage", "label": "OPTION 4 · RETIREE PLAN",
           "cards": [C("SOME EMPLOYERS", "Offer coverage until 65", "accent", "until 65"), C("ASK", "Before you give notice", "alert", "ask")],
           "vo": ("Option four: retiree health coverage. Some employers and many public jobs offer it. Ask before you give "
                  "notice, because eligibility can depend on age and years of service.")},
          {"type": "cards", "chapter": "5 · A part-time job", "label": "OPTION 5 · PART-TIME WORK",
           "cards": [C("SOME EMPLOYERS", "Insure part-time staff", "accent", "part-time"), C("BONUS", "Earnings may replace a zero year", "accent2", "bonus")],
           "vo": ("Option five: a part-time job with benefits. Some large employers offer health coverage to part-time "
                  "workers. Bonus: those earnings may replace a low year in your Social Security record.")},
          Q("Should I claim Social Security early to pay for insurance?", "Run the numbers first.",
            ("Should you claim Social Security early to pay for insurance? Run the numbers first. Claiming early "
             "permanently cuts your check, and in some cases the extra income can also reduce Marketplace tax credits. "
             "Sometimes using savings for a few years is the better trade."), "Claim early for it?"),
          {"type": "outro", "kicker": "COMPARE PLANS", "domain": "healthcare.gov", "cta": "Next: what Medicare doesn't cover",
           "vo": ("You can compare Marketplace plans at healthcare.gov. Next: what Medicare doesn't cover.")},
      ])
