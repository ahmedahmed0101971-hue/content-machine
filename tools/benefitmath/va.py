from gen import C, F, I, L, video

# ---------------------------------------------------------------- 01
video(1, "62-67-70-real-math",
      title="Social Security at 62 vs 67 vs 70: The Real Math (2027)",
      hook=("Should you claim Social Security at 62, 67 or 70? We run the real numbers on one example, show the "
            "break-even ages, and give you a simple way to decide for your own situation."),
      bullets=["How much smaller your check is at 62, and how much bigger at 70",
               "The break-even age where waiting starts to pay off",
               "Who should usually claim early, and who should usually wait",
               "The one question married couples must ask first"],
      tags=["social security at 62 vs 67 vs 70", "when to claim social security", "best age to take social security",
            "social security break even", "full retirement age", "delayed retirement credits", "social security 2027",
            "claim social security early", "social security explained", "retirement planning"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"],
      series="When to claim",
      thumb={"theme": "A", "chip": "SOCIAL SECURITY", "hook": "62 OR 70?", "mood": "thinking",
             "left": {"label": "CLAIM AT 62", "value": "$1,400", "sub": "per month"},
             "right": {"label": "WAIT TO 70", "value": "$2,480", "sub": "per month"},
             "band": "+$1,080 EVERY MONTH", "note": "Example: $2,000 full benefit at 67"},
      ticker=["Claim at 62 · about 70% of your full benefit", "Full retirement age · 67 if born 1960 or later",
              "Wait to 70 · about 124% of your full benefit", "Delayed credits stop at 70"],
      sources=["early", "delay", "fra"],
      nxt="7 Social Security Mistakes That Shrink Your Check for Life",
      facts=[F("62", "early", "literal"), F("67", "fra"), F("70", "delay"), F("1960", "fra"),
             F("70%", "early", note="62 with full retirement age 67: 30% reduction"),
             F("30%", "early"), F("124%", "delay", note="8% a year for 3 years past 67"),
             F("$2,000", "early", note="example full benefit"), F("$1,400", "early", note="70% of $2,000"),
             F("$2,480", "delay", note="124% of $2,000"), F("$1,080", "delay", note="2,480 - 1,400"),
             F("$600", "early", note="2,000 - 1,400"), F("$480", "delay", note="2,480 - 2,000"),
             F("$84,000", "early", note="1,400 x 12 x 5"), F("$134,400", "early", note="1,400 x 12 x 8"),
             F("$7,200", "early", note="600 x 12"), F("$12,960", "delay", note="1,080 x 12"),
             F("78", "early", note="break-even 62 vs 67 ~78-79"), F("79", "early"), F("80", "delay", note="break-even 62 vs 70 ~80"),
             F("2027", "fra")],
      scenes=[
          {"type": "headline", "chapter": "The big question", "pill": "SOCIAL SECURITY",
           "lines": [L("62, 67 or 70?"), L("The real math", "accent", "real math")],
           "sub": {"text": "One example. Real numbers.", "color": "accent2", "cue": "one example"},
           "vo": ("Should you claim Social Security at 62, at 67, or wait all the way to 70? It's one of the biggest "
                  "money decisions you'll ever make, and you only get to make it once. So in the next few minutes "
                  "we're going to run the real math on one simple example, find the age where waiting starts to "
                  "pay off, and give you a clear way to decide. Stay to the end, because there's one question "
                  "married couples have to ask first, and most people never do.")},
          {"type": "cards", "chapter": "The three ages", "label": "THREE AGES, THREE CHECKS",
           "cards": [C("AGE 62", "Earliest · reduced", "alert", "earliest"), C("AGE 67", "Full retirement age", "accent", "full retirement age"),
                     C("AGE 70", "Maximum · credits stop", "accent2", "maximum")],
           "vo": ("Here are the three ages that matter. 62 is the earliest you can claim retirement benefits, and "
                  "your check is permanently reduced. 67 is your full retirement age if you were born in 1960 or "
                  "later. That's when you get 100% of the benefit you earned. And 70 is the maximum. Every year "
                  "you wait past 67 adds delayed retirement credits, and at 70 those credits stop. Waiting past "
                  "70 gives you nothing extra.")},
          {"type": "big_number", "chapter": "How much you lose at 62", "label": "CLAIM AT 62", "value": 70, "suffix": "%",
           "color": "alert", "caption": "of your full benefit · for life",
           "cards": [C("REDUCTION", "30% smaller check", "alert", "30%"), C("LASTS", "For the rest of your life", "accent2", "rest of your life")],
           "vo": ("Start with 62. If your full retirement age is 67, claiming at 62 gives you about 70% of your full "
                  "benefit. That's a 30% smaller check, and it's not temporary. It stays reduced for the rest of "
                  "your life, and every cost-of-living raise is calculated on that smaller amount.")},
          {"type": "big_number", "chapter": "How much you gain at 70", "label": "WAIT TO 70", "value": 124, "suffix": "%",
           "color": "accent2", "caption": "of your full benefit",
           "cards": [C("PER YEAR", "8% more for each year", "accent", "8%"), C("STOPS AT", "Age 70", "accent2", "stop")],
           "vo": ("Now the other end. For each year you wait past your full retirement age, your benefit grows by "
                  "8%. Wait from 67 to 70 and you get about 124% of your full benefit. Again, for life, and every "
                  "future raise is calculated on that bigger number.")},
          {"type": "cards", "chapter": "One example in dollars", "label": "EXAMPLE · $2,000 FULL BENEFIT AT 67",
           "cards": [C("CLAIM AT 62", "$1,400 / month", "alert", "1,400"), C("CLAIM AT 67", "$2,000 / month", "accent", "2,000 a month"),
                     C("CLAIM AT 70", "$2,480 / month", "accent2", "2,480")],
           "vo": ("Let's make it real. Say your full benefit at 67 is $2,000 a month. Claim at 62 and you get about "
                  "$1,400. Claim at 67, you get the full $2,000. Wait until 70, and it's about $2,480. That's a "
                  "difference of $1,080 every single month between the earliest and the latest choice.")},
          {"type": "before_after", "chapter": "The break-even age", "label": "WHEN DOES WAITING PAY OFF?",
           "before": "62 vs 67", "after": "≈ AGE 78–79", "after_color": "accent2", "badge": "62 vs 70 ≈ AGE 80",
           "note": "Live past the break-even age and waiting wins.", "before_cue": "compare", "after_cue": "around 78",
           "badge_cue": "and 62 against 70", "note_cue": "if you live",
           "vo": ("So when does waiting pay off? Compare 62 with 67. By claiming early you collect $1,400 a month for "
                  "five extra years, about $84,000, before the person who waited gets a single check. But the "
                  "person who waited gets $600 more every month, $7,200 a year. They catch up at around 78 or 79. "
                  "And 62 against 70? The early claimer is ahead by about $134,400 at 70, the later claimer gets "
                  "$12,960 more a year, and they catch up at around age 80. If you live past the break-even age, "
                  "waiting wins. If not, claiming earlier wins.")},
          {"type": "checklist", "chapter": "Who should claim early", "title": "CLAIMING EARLIER CAN MAKE SENSE IF…",
           "items": [I("You need the money now to pay basic bills", "need the money"), I("Your health suggests a shorter life", "health"),
                     I("You're single and have no survivor to protect", "single"), I("You stopped working and savings are thin", "savings")],
           "vo": ("So who should usually claim earlier? If you need the money now to cover basic bills, that matters "
                  "more than any spreadsheet. If your health or family history suggests a shorter life, early "
                  "claiming often comes out ahead. If you're single with no spouse depending on your check, the "
                  "trade-off is only about you. And if you've stopped working and your savings are thin, an "
                  "earlier check can keep you from drawing down too fast.")},
          {"type": "checklist", "chapter": "Who should wait", "title": "WAITING USUALLY WINS IF…",
           "items": [I("You're healthy and longevity runs in your family", "healthy"), I("You can live on work or savings for now", "live on"),
                     I("You're the higher earner in a marriage", "higher earner"), I("You want the biggest inflation-protected income", "inflation")],
           "vo": ("And waiting usually wins if you're healthy and people in your family live into their late 80s or "
                  "90s. If you can live on a paycheck or savings for a few more years. If you're the higher earner "
                  "in a marriage, which we'll come back to in a second. And if you want the biggest possible income "
                  "that rises with inflation for the rest of your life. Social Security is one of the only incomes "
                  "that does exactly that.")},
          {"type": "headline", "chapter": "The question couples must ask", "pill": "MARRIED?",
           "lines": [L("Your check can become"), L("your spouse's check", "accent", "spouse")],
           "sub": {"text": "The higher benefit is the one that survives.", "color": "accent2", "cue": "survives"},
           "vo": ("Here's the question married couples must ask first: who will need this check after one of us is "
                  "gone? When a spouse dies, the survivor keeps the larger of the two benefits, not both. So if "
                  "the higher earner waits until 70, that bigger check can become the survivor's income for "
                  "decades. Claiming early as the higher earner doesn't just shrink your check. It can shrink your "
                  "spouse's income for the rest of their life.")},
          {"type": "checklist", "chapter": "How to decide in 3 steps", "title": "DECIDE IN 3 STEPS",
           "items": [I("Get your real numbers at ssa.gov/myaccount", "real numbers"), I("Pick a realistic life expectancy", "realistic"),
                     I("Married? Plan around the survivor", "survivor")],
           "vo": ("Here's how to decide in three steps. One: get your real numbers. Your my Social Security account "
                  "shows your estimated check at every age from 62 to 70. Two: be honest about health and family "
                  "history, and pick a realistic life expectancy. Three: if you're married, plan around the "
                  "survivor, not just yourself. Do those three things and the right age usually becomes obvious.")},
          {"type": "outro", "kicker": "CHECK YOUR OWN NUMBERS", "domain": "ssa.gov",
           "cta": "Next: 7 mistakes that shrink your check",
           "vo": ("Your estimates are free at ssa.gov. In the next video we'll cover seven Social Security mistakes "
                  "that shrink your check for life, and number four catches a lot of people who keep working. "
                  "Subscribe so you don't miss it.")},
      ])

# ---------------------------------------------------------------- 02
video(2, "cola-2027-what-it-means",
      title="Social Security COLA 2027: What the 3.6% Raise Means for Your Check",
      hook=("Social Security benefits rise 3.6% in January 2027. Here's what that means in dollars, when it shows up, "
            "how Medicare's new premium changes your net raise, and how to see your exact new amount."),
      bullets=["The 2027 cost-of-living adjustment and when it starts",
               "Average checks before and after the raise",
               "How the 2027 Part B premium affects your net increase",
               "Where to see your personal COLA notice"],
      tags=["social security cola 2027", "social security raise 2027", "cola 2027", "social security increase",
            "ssi 2027", "medicare part b 2027", "social security january 2027", "average social security check 2027"],
      hashtags=["#SocialSecurity", "#COLA2027", "#BenefitMath"],
      series="2027 changes",
      thumb={"theme": "B", "chip": "SOCIAL SECURITY 2027", "hook": "YOUR 2027 RAISE", "mood": "happy",
             "big": "+3.6%", "line": "about $75 more a month on average", "strip": 0,
             "note": "Average retired worker · SSA 2027 fact sheet"},
      ticker=["2027 COLA · 3.6%", "Average retired worker · $2,095 → $2,170", "SSI individual · $1,029 a month",
              "Part B premium 2027 · $209.40"],
      sources=["cola27", "partb27", "acct"],
      nxt="Social Security Payment Schedule 2027: January to March Dates",
      facts=[F("3.6%", "cola27", "literal"), F("2027", "cola27", "literal"), F("$2,095", "cola27", "literal"),
             F("$2,170", "cola27", "literal"), F("$75", "cola27", note="2,170 - 2,095"),
             F("$3,238", "cola27", "literal"), F("$3,355", "cola27", "literal"), F("$1,642", "cola27", "literal"),
             F("$1,701", "cola27", "literal"), F("$1,936", "cola27", "literal"), F("$2,005", "cola27", "literal"),
             F("$994", "cola27", "literal"), F("$1,029", "cola27", "literal"), F("$1,491", "cola27", "literal"),
             F("$1,544", "cola27", "literal"), F("$202.90", "partb27", "literal"), F("$209.40", "partb27", "literal"),
             F("$6.50", "partb27", note="209.40 - 202.90"), F("$68.50", "cola27", note="75 - 6.50"),
             F("$1,500", "cola27", note="example"), F("$54", "cola27", note="3.6% of 1,500"),
             F("$47.50", "partb27", note="54 - 6.50"), F("2026", "cola27", "literal"), F("31", "pay27")],
      scenes=[
          {"type": "headline", "chapter": "The 2027 raise", "pill": "2027 COLA",
           "lines": [L("Social Security"), L("goes up 3.6%", "accent", "3.6")],
           "sub": {"text": "Starting with January 2027 payments.", "color": "accent2", "cue": "January"},
           "vo": ("Social Security checks go up 3.6% in 2027. It's the annual cost-of-living adjustment, and it "
                  "starts with the payments you get in January 2027. But the raise you see in your bank account "
                  "may be smaller than you expect. Let's look at what 3.6% really means in dollars, and the one "
                  "deduction that eats part of it.")},
          {"type": "big_number", "chapter": "The average check", "label": "AVERAGE RETIRED WORKER", "value": 2170, "prefix": "$",
           "color": "accent", "caption": "per month after the raise",
           "cards": [C("BEFORE", "$2,095", "muted", "before"), C("INCREASE", "+$75 a month", "accent2", "75")],
           "vo": ("Start with the average. According to Social Security's 2027 fact sheet, the average retired worker "
                  "goes from $2,095 a month to $2,170. That's about $75 more every month.")},
          {"type": "cards", "chapter": "Couples, widows and disability", "label": "OTHER AVERAGE CHECKS · 2027",
           "cards": [C("AGED COUPLE", "$3,238 → $3,355", "accent", "couple"), C("WIDOW(ER) ALONE", "$1,936 → $2,005", "accent2", "widow"),
                     C("DISABLED WORKER", "$1,642 → $1,701", "accent", "disabled")],
           "vo": ("For an aged couple where both get benefits, the average goes from $3,238 to $3,355. A widow or "
                  "widower living alone goes from $1,936 to $2,005. And the average disabled worker goes from "
                  "$1,642 to $1,701 a month.")},
          {"type": "before_after", "chapter": "SSI in 2027", "label": "SSI · MAXIMUM FEDERAL PAYMENT",
           "before": "$994", "after": "$1,029", "after_color": "accent2", "badge": "COUPLE · $1,491 → $1,544",
           "note": "Many states add their own supplement on top.", "before_cue": "SSI", "after_cue": "1,029",
           "badge_cue": "couples", "note_cue": "states",
           "vo": ("If you get Supplemental Security Income, SSI, the maximum federal payment for one person rises "
                  "from $994 to $1,029 a month. For a couple, from $1,491 to $1,544. Many states add their own "
                  "supplement on top. And here's a timing detail: because January 1 is a holiday, the January SSI "
                  "payment arrived early, on December 31, 2026. That's not a bonus. It's January's money.")},
          {"type": "headline", "chapter": "The Medicare deduction", "pill": "MEDICARE PART B",
           "lines": [L("Part B goes to"), L("$209.40 a month", "alert", "209.40")],
           "sub": {"text": "Up $6.50 from $202.90 in 2026.", "color": "accent2", "cue": "6.50"},
           "tile": {"header": "PART B", "value": "+$6.50", "color": "alert"},
           "vo": ("Now the deduction. If you're on Medicare and your Part B premium comes out of your Social Security "
                  "check, that premium goes from $202.90 in 2026 to $209.40 in 2027, an increase of $6.50 a month. "
                  "That comes straight out of your raise.")},
          {"type": "cards", "chapter": "Your net raise", "label": "THE NET RAISE",
           "cards": [C("AVERAGE RAISE", "+$75.00", "accent", "75"), C("PART B INCREASE", "−$6.50", "alert", "6.50"),
                     C("WHAT YOU KEEP", "≈ +$68.50", "accent2", "keep")],
           "vo": ("So for the average retiree on Medicare, a $75 raise minus the $6.50 premium increase leaves about "
                  "$68.50 more a month. Your number will be different, because the raise is a percentage of your "
                  "own benefit. If your check is $1,500, 3.6% is $54, and after the $6.50 premium increase you keep "
                  "about $47.50.")},
          {"type": "checklist", "chapter": "See your exact new amount", "title": "FIND YOUR EXACT NUMBER",
           "items": [I("Sign in to my Social Security", "sign in"), I("Open the Message Center", "message center"),
                     I("Read your 2027 COLA notice", "notice"), I("Check the Medicare deduction line", "deduction")],
           "vo": ("To see your exact new amount, sign in to your my Social Security account, open the Message Center, "
                  "and read your 2027 COLA notice. It shows your new gross benefit, your Medicare deduction, and "
                  "what will actually be deposited. If you don't have an account, it takes about ten minutes to "
                  "create one, and we have a step-by-step video on that.")},
          {"type": "checklist", "chapter": "What to do now", "title": "3 THINGS TO DO NOW",
           "items": [I("Update your monthly budget", "budget"), I("Check your tax withholding", "withholding"),
                     I("Watch your payment date", "payment date")],
           "vo": ("Three things to do now. Update your budget with your real deposit, not the headline number. Check "
                  "your tax withholding, because a bigger check can mean a bit more of it is taxable. And know your "
                  "payment date, which depends on your birthday. That's exactly what the next video covers.")},
          {"type": "outro", "kicker": "OFFICIAL 2027 FACT SHEET", "domain": "ssa.gov",
           "cta": "Next: your 2027 payment dates",
           "vo": ("All the numbers in this video are from Social Security's 2027 fact sheet and the official Medicare "
                  "notice, linked below. Next up: your exact payment dates for January through March 2027.")},
      ])

# ---------------------------------------------------------------- 03
video(3, "payment-schedule-2027-q1",
      title="Social Security Payment Schedule 2027: January, February and March Dates",
      hook=("Your exact Social Security and SSI payment dates for January, February and March 2027, based on your "
            "birthday, plus why some January payments already arrived on December 31."),
      bullets=["How your birthday sets your payment Wednesday", "Every January, February and March 2027 date",
               "Why two groups were paid on December 31, 2026", "What to do if a payment doesn't arrive"],
      tags=["social security payment schedule 2027", "social security january 2027", "ssi payment january 2027",
            "social security payment dates", "when will i get my social security check", "february 2027 social security",
            "march 2027 social security payments", "ssi payment schedule 2027"],
      hashtags=["#SocialSecurity", "#SSI", "#BenefitMath"],
      series="Payments",
      thumb={"theme": "B", "chip": "2027 PAYMENT DATES", "hook": "WHEN YOU GET PAID", "mood": "thinking",
             "big": "13·20·27", "line": "your January Wednesdays", "strip": 0, "note": "Official SSA 2027 schedule"},
      ticker=["JAN 13 · birthdays 1st–10th", "JAN 20 · birthdays 11th–20th", "JAN 27 · birthdays 21st–31st",
              "FEB 10 · 17 · 24", "MAR 10 · 17 · 24"],
      sources=["pay27"],
      nxt="Medicare at 65: Your 7-Month Window (Don't Miss It)",
      facts=[F("2027", "pay27", "literal"), F("2026", "pay27", "literal"), F("1997", "pay27", "literal"),
             F("13", "pay27"), F("20", "pay27"), F("27", "pay27"), F("31", "pay27"), F("11", "pay27"), F("21", "pay27"),
             F("17", "pay27"), F("24", "pay27"), F("1st", "pay27")],
      scenes=[
          {"type": "headline", "chapter": "Your 2027 paydays", "pill": "PAYMENT DATES",
           "lines": [L("Your 2027"), L("Social Security", "accent"), L("paydays")],
           "sub": {"text": "January, February and March.", "color": "accent2", "cue": "January, February"},
           "vo": ("Here are your Social Security and SSI payment dates for January, February and March 2027, straight "
                  "from the official schedule. Your date depends on your birthday, and two groups already got "
                  "their January money on December 31. Let's walk through it so you know exactly when to expect "
                  "your deposit.")},
          {"type": "cards", "chapter": "How your birthday sets the date", "label": "YOUR BIRTHDAY SETS YOUR WEDNESDAY",
           "cards": [C("BORN 1st–10th", "2nd Wednesday", "accent", "1st"), C("BORN 11th–20th", "3rd Wednesday", "accent2", "11th"),
                     C("BORN 21st–31st", "4th Wednesday", "accent", "21st")],
           "vo": ("Most people are paid on a Wednesday, and your birthday picks which one. Born between the 1st and the "
                  "10th of the month, you're paid on the second Wednesday. Born between the 11th and the 20th, the "
                  "third Wednesday. Born between the 21st and the 31st, the fourth Wednesday.")},
          {"type": "date_list", "chapter": "January 2027", "title": "JANUARY 2027",
           "rows": [{"date": "JAN 13", "weekday": "WEDNESDAY", "text": "Birthday 1st – 10th", "color": "accent", "cue": "January 13"},
                    {"date": "JAN 20", "weekday": "WEDNESDAY", "text": "Birthday 11th – 20th", "color": "accent", "cue": "January 20"},
                    {"date": "JAN 27", "weekday": "WEDNESDAY", "text": "Birthday 21st – 31st", "color": "accent", "cue": "January 27"},
                    {"date": "DEC 31", "weekday": "PAID EARLY", "text": "SSI · and benefits started before May 1997", "color": "accent2", "cue": "December 31"}],
           "vo": ("January 2027. Birthday between the 1st and 10th: January 13. The 11th to the 20th: January 20. The "
                  "21st to the 31st: January 27. And two groups were paid early, on December 31, 2026: everyone on "
                  "SSI, and people who started benefits before May 1997. Their usual dates fell on a holiday and a "
                  "weekend, so the money went out the business day before.")},
          {"type": "date_list", "chapter": "February 2027", "title": "FEBRUARY 2027",
           "rows": [{"date": "FEB 1", "weekday": "MONDAY", "text": "SSI", "color": "accent2", "cue": "SSI"},
                    {"date": "FEB 3", "weekday": "WEDNESDAY", "text": "Benefits started before May 1997", "color": "accent2", "cue": "3rd"},
                    {"date": "FEB 10", "weekday": "WEDNESDAY", "text": "Birthday 1st – 10th", "color": "accent", "cue": "February 10"},
                    {"date": "FEB 17", "weekday": "WEDNESDAY", "text": "Birthday 11th – 20th", "color": "accent", "cue": "February 17"},
                    {"date": "FEB 24", "weekday": "WEDNESDAY", "text": "Birthday 21st – 31st", "color": "accent", "cue": "February 24"}],
           "vo": ("February 2027 is simple, no holidays in the way. SSI on Monday, February 1. Benefits that started "
                  "before May 1997 on February 3. Then February 10, February 17, and February 24 by birthday.")},
          {"type": "date_list", "chapter": "March 2027", "title": "MARCH 2027",
           "rows": [{"date": "MAR 1", "weekday": "MONDAY", "text": "SSI", "color": "accent2", "cue": "SSI"},
                    {"date": "MAR 3", "weekday": "WEDNESDAY", "text": "Benefits started before May 1997", "color": "accent2", "cue": "3rd"},
                    {"date": "MAR 10", "weekday": "WEDNESDAY", "text": "Birthday 1st – 10th", "color": "accent", "cue": "March 10"},
                    {"date": "MAR 17", "weekday": "WEDNESDAY", "text": "Birthday 11th – 20th", "color": "accent", "cue": "March 17"},
                    {"date": "MAR 24", "weekday": "WEDNESDAY", "text": "Birthday 21st – 31st", "color": "accent", "cue": "March 24"}],
           "vo": ("March 2027 follows the same pattern. SSI on Monday, March 1. The pre-1997 group on March 3. Then "
                  "March 10, March 17, and March 24 depending on your birthday.")},
          {"type": "before_after", "chapter": "Both SSI and Social Security?", "label": "GET BOTH SSI AND SOCIAL SECURITY?",
           "before": "SSI · 1st", "after": "SS · 3rd", "after_color": "accent2", "badge": "TWO DEPOSITS EACH MONTH",
           "note": "If you get both, Social Security usually comes on the 3rd.", "before_cue": "SSI on the 1st",
           "after_cue": "Social Security on the 3rd", "badge_cue": "two", "note_cue": "if you",
           "vo": ("If you get both SSI and Social Security, you normally get two deposits: SSI around the 1st, and "
                  "Social Security around the 3rd, whatever your birthday. Same rule: if the date lands on a "
                  "weekend or holiday, it moves to the business day before.")},
          {"type": "checklist", "chapter": "If your payment is late", "title": "PAYMENT DIDN'T ARRIVE?",
           "items": [I("Check your payment date above", "check"), I("Paper check? Allow 3 more mailing days", "mailing"),
                     I("Then contact Social Security", "contact"), I("Never pay anyone to 'release' a payment", "never")],
           "vo": ("If your payment doesn't arrive, first double-check your date. If you get a paper check, allow three "
                  "extra mailing days. Then contact Social Security. And remember: Social Security will never ask "
                  "you to pay a fee or buy gift cards to release a payment. Anyone who does is a scammer.")},
          {"type": "outro", "kicker": "OFFICIAL 2027 SCHEDULE", "domain": "ssa.gov",
           "cta": "Next: Medicare's 7-month window",
           "vo": ("The full 2027 schedule is linked below. Next, if you're turning 65, the seven-month Medicare window "
                  "you can't afford to miss.")},
      ])

# ---------------------------------------------------------------- 04
video(4, "medicare-7-month-window",
      title="Medicare at 65: Your 7-Month Sign-Up Window (Don't Miss It)",
      hook=("Turning 65? You get one 7-month window to sign up for Medicare without penalties. Here's exactly when it "
            "opens and closes, when coverage starts, and who is enrolled automatically."),
      bullets=["Your Initial Enrollment Period, month by month", "When your coverage actually starts",
               "Who gets Medicare automatically at 65", "What happens if you miss the window"],
      tags=["medicare initial enrollment period", "when to sign up for medicare", "medicare at 65",
            "medicare enrollment", "medicare part b sign up", "medicare late enrollment penalty", "turning 65 medicare"],
      hashtags=["#Medicare", "#Turning65", "#BenefitMath"],
      series="Medicare",
      thumb={"theme": "B", "chip": "MEDICARE AT 65", "hook": "DON'T MISS THIS", "mood": "worried",
             "big": "7 MONTHS", "line": "one window · no penalty", "strip": 7, "strip_mark": 4,
             "note": "3 months before · birthday month · 3 after"},
      ticker=["Window opens · 3 months before your 65th birthday month", "Closes · 3 months after",
              "Part B late penalty · 10% per 12 months", "Already on Social Security? Enrolled automatically"],
      sources=["mc_signup", "mc_pen"],
      nxt="Medicare Part B Late Penalty: The 10% That Never Goes Away",
      facts=[F("65", "mc_signup", "literal"), F("10%", "mc_pen", note="Part B penalty per full 12-month period"),
             F("12", "mc_pen")],
      scenes=[
          {"type": "headline", "chapter": "One window at 65", "pill": "MEDICARE",
           "lines": [L("Turning 65?"), L("You get one window", "accent", "one window")],
           "sub": {"text": "7 months. Miss it and penalties can last for life.", "color": "alert", "cue": "penalties"},
           "vo": ("If you're turning 65, you get one window to sign up for Medicare without any penalty. It's seven "
                  "months long, and if you miss it without other qualifying coverage, the penalty can last as long "
                  "as you have Medicare. Here's exactly when it opens, when it closes, and when your coverage "
                  "starts.")},
          {"type": "cards", "chapter": "The 7 months", "label": "YOUR INITIAL ENROLLMENT PERIOD",
           "cards": [C("BEFORE", "3 months before your birthday month", "accent", "3 months before"),
                     C("DURING", "The month you turn 65", "accent2", "month you turn"),
                     C("AFTER", "3 months after", "accent", "3 months after")],
           "vo": ("Your Initial Enrollment Period is built around your 65th birthday month. It opens three months "
                  "before that month, includes the month you turn 65, and closes three months after. Three, plus "
                  "one, plus three: seven months.")},
          {"type": "before_after", "chapter": "Example: a June birthday", "label": "EXAMPLE · 65TH BIRTHDAY IN JUNE",
           "before": "OPENS · MARCH", "after": "CLOSES · SEPTEMBER", "after_color": "accent2",
           "badge": "BIRTHDAY ON THE 1st? IT SHIFTS A MONTH EARLIER", "note": "Your window is March through September.",
           "before_cue": "opens", "after_cue": "closes", "badge_cue": "1st", "note_cue": "march through",
           "vo": ("Example. You turn 65 in June. Your window opens March 1 and closes at the end of September. One "
                  "quirk: if your birthday is on the 1st of the month, Medicare treats you as turning 65 the month "
                  "before, so everything shifts one month earlier.")},
          {"type": "checklist", "chapter": "When coverage starts", "title": "WHEN COVERAGE STARTS",
           "items": [I("Sign up before your birthday month: starts that month", "before"),
                     I("Sign up in your birthday month: starts next month", "in your birthday month"),
                     I("Sign up after: starts the month after you sign up", "after")],
           "vo": ("When does coverage start? Sign up in the three months before your birthday month, and coverage "
                  "starts the first day of your birthday month. Sign up during your birthday month or in the three "
                  "months after, and coverage starts the first day of the month after you sign up. So signing up "
                  "early avoids any gap.")},
          {"type": "headline", "chapter": "Who is enrolled automatically", "pill": "AUTOMATIC",
           "lines": [L("Already getting"), L("Social Security?", "accent", "already")],
           "sub": {"text": "You're usually enrolled in Parts A and B automatically.", "color": "accent2", "cue": "automatically"},
           "vo": ("If you already get Social Security retirement benefits before you turn 65, you're usually enrolled "
                  "in Medicare Parts A and B automatically, and your card arrives in the mail a few months before "
                  "your birthday. If you're not getting Social Security yet, for example because you're delaying "
                  "to 67 or 70, nothing happens automatically. You have to sign up yourself.")},
          {"type": "big_number", "chapter": "If you miss it", "label": "PART B LATE PENALTY", "value": 10, "prefix": "+",
           "suffix": "%", "color": "alert", "caption": "for each full 12 months you could have had it",
           "cards": [C("HOW LONG", "Usually as long as you have Part B", "alert", "as long"), C("EXCEPTION", "Job-based coverage", "accent2", "exception")],
           "vo": ("Miss the window without other qualifying coverage, and Part B adds a 10% penalty for each full "
                  "12-month period you could have had it but didn't. You usually pay it as long as you have Part "
                  "B. The big exception is coverage from your own or your spouse's current job, which gives you a "
                  "special enrollment period later.")},
          {"type": "checklist", "chapter": "Your checklist", "title": "YOUR 65 CHECKLIST",
           "items": [I("Mark the 3 months before your birthday month", "mark"), I("Delaying Social Security? Sign up yourself", "sign up yourself"),
                     I("Working with job coverage? Ask HR how it pairs with Medicare", "ask"), I("Keep proof of other coverage", "proof")],
           "vo": ("Your checklist. Mark the three months before your birthday month on your calendar. If you're "
                  "delaying Social Security, sign up for Medicare yourself. If you're still working with health "
                  "coverage from that job, ask your benefits office how it works with Medicare. And keep proof of "
                  "that coverage, because you'll need it to avoid the penalty later.")},
          {"type": "outro", "kicker": "SIGN UP AT", "domain": "ssa.gov/medicare", "cta": "Next: the 10% penalty explained",
           "vo": ("You can sign up online through Social Security. Next, the Part B penalty in detail, and how to make "
                  "sure it never applies to you.")},
      ])

# ---------------------------------------------------------------- 05
video(5, "is-social-security-taxable",
      title="Is Social Security Taxable? How Much You Could Owe (With Examples)",
      hook=("Up to 85% of your Social Security can be taxable, depending on your income. Here's the simple formula "
            "the IRS uses, the thresholds that decide it, and a worked example you can copy."),
      bullets=["The 'combined income' formula the IRS uses", "The $25,000 and $32,000 thresholds",
               "A worked example with real numbers", "How to have tax withheld from your check"],
      tags=["is social security taxable", "social security taxes", "how much of my social security is taxable",
            "combined income social security", "social security tax thresholds", "taxes in retirement", "form w-4v"],
      hashtags=["#SocialSecurity", "#Taxes", "#BenefitMath"],
      series="Taxes",
      thumb={"theme": "C", "chip": "TAXES ON SOCIAL SECURITY", "hook": "UP TO 85% TAXED?", "hl": "85%", "mood": "worried",
             "bar": 85, "bar_label": "TAXABLE", "line": "of your benefit · depends on your income", "cta": "CHECK YOUR NUMBER"},
      ticker=["Combined income = AGI + tax-free interest + half of benefits", "Single · $25,000 / $34,000",
              "Married filing jointly · $32,000 / $44,000", "Up to 50% or 85% can be taxable"],
      sources=["tax", "p915", "w4v"],
      nxt="7 Social Security Mistakes That Shrink Your Check for Life",
      facts=[F("85%", "tax"), F("50%", "tax"), F("$25,000", "tax"), F("$34,000", "tax"), F("$32,000", "tax"),
             F("$44,000", "tax"), F("$20,000", "p915", note="example"), F("$24,000", "p915", note="example"),
             F("$12,000", "p915", note="half of 24,000"), F("$7,000", "p915", note="32,000 - 25,000"),
             F("$3,500", "p915", note="50% of 7,000"), F("12%", "w4v"), F("22%", "w4v"), F("1984", "tax")],
      scenes=[
          {"type": "headline", "chapter": "The question", "pill": "TAXES",
           "lines": [L("Is your"), L("Social Security", "accent"), L("taxable?")],
           "sub": {"text": "Up to 85% can be. Here's the formula.", "color": "alert", "cue": "85"},
           "vo": ("Is your Social Security taxable? For a lot of retirees, part of it is. Up to 85% of your benefits "
                  "can count as taxable income, depending on your other income. The good news: the formula is "
                  "simple, and once you see it, you'll know exactly where you stand. Let's walk through it with a "
                  "real example.")},
          {"type": "checklist", "chapter": "Combined income", "title": "COMBINED INCOME =",
           "items": [I("Your adjusted gross income", "adjusted gross"), I("+ tax-exempt interest", "tax-exempt"),
                     I("+ half of your Social Security", "half")],
           "vo": ("It starts with what the IRS calls combined income. Take your adjusted gross income, which includes "
                  "things like pensions, IRA withdrawals and wages. Add any tax-exempt interest, like municipal bond "
                  "interest. Then add half of your Social Security benefits. That total is your combined income.")},
          {"type": "cards", "chapter": "The thresholds", "label": "THE THRESHOLDS",
           "cards": [C("SINGLE", "$25,000 → up to 50% · $34,000 → up to 85%", "accent", "single"),
                     C("MARRIED, JOINT", "$32,000 → up to 50% · $44,000 → up to 85%", "accent2", "married")],
           "vo": ("Now compare it with two thresholds. If you file single and your combined income is between $25,000 "
                  "and $34,000, up to 50% of your benefits can be taxable. Above $34,000, up to 85%. If you're "
                  "married filing jointly, the numbers are $32,000 and $44,000. And here's something most people "
                  "don't know: these thresholds have never been adjusted for inflation. They date back to 1984 and "
                  "1993, which is why more retirees pay this tax every year.")},
          {"type": "cards", "chapter": "Worked example", "label": "EXAMPLE · SINGLE",
           "cards": [C("IRA + PENSION", "$20,000", "accent", "20,000"), C("SOCIAL SECURITY", "$24,000 → half = $12,000", "accent2", "half"),
                     C("COMBINED INCOME", "$32,000", "alert", "32,000")],
           "vo": ("Example. You're single. You take $20,000 a year from an IRA and a small pension, and you get $24,000 "
                  "a year in Social Security. Half of that is $12,000. Add it to the $20,000, and your combined income "
                  "is $32,000. That's above $25,000, so some of your benefits are taxable.")},
          {"type": "before_after", "chapter": "How much is taxable", "label": "HOW MUCH IS TAXABLE?",
           "before": "$32,000 − $25,000", "after": "$3,500 TAXABLE", "after_color": "alert",
           "badge": "NOT $3,500 OF TAX · $3,500 OF INCOME", "note": "Taxed at your normal rate, often 10% or 12%.",
           "before_cue": "over the threshold", "after_cue": "3,500", "badge_cue": "not", "note_cue": "normal rate",
           "vo": ("You're $7,000 over the first threshold. In this range, half of the amount over the line becomes "
                  "taxable, so $3,500 of your Social Security counts as taxable income. Important: that's not $3,500 "
                  "of tax. It's $3,500 added to your taxable income, taxed at your normal rate, which for many "
                  "retirees is 10% or 12%. Above the second threshold the formula gets steeper, up to that 85% "
                  "cap. IRS Publication 915 has a worksheet that does it for you.")},
          {"type": "checklist", "chapter": "Avoid a surprise bill", "title": "AVOID A TAX-TIME SURPRISE",
           "items": [I("File Form W-4V with Social Security", "w-4v"), I("Choose 7%, 10%, 12% or 22%", "choose"),
                     I("Or make quarterly estimated payments", "quarterly")],
           "vo": ("To avoid a surprise bill in April, you can have federal tax withheld right from your check. File "
                  "Form W-4V with Social Security and choose 7, 10, 12 or 22% withholding. Or make quarterly "
                  "estimated payments. Either way, you won't get hit with one big bill.")},
          {"type": "headline", "chapter": "What about your state", "pill": "STATE TAXES",
           "lines": [L("Most states"), L("don't tax it", "accent2", "don't")],
           "sub": {"text": "A few do. Check your state's revenue department.", "color": "accent", "cue": "few"},
           "vo": ("And state taxes? Most states don't tax Social Security at all. A few do, usually with their own "
                  "income limits or exemptions. Check your state's department of revenue, or ask your tax preparer, "
                  "because the rules change from year to year.")},
          {"type": "outro", "kicker": "OFFICIAL RULES", "domain": "irs.gov/pub915", "cta": "Next: 7 costly mistakes",
           "vo": ("The official worksheet is in IRS Publication 915, linked below. In the next video: seven Social "
                  "Security mistakes that shrink your check for life.")},
      ])

# ---------------------------------------------------------------- 06
video(6, "7-social-security-mistakes",
      title="7 Social Security Mistakes That Shrink Your Check for Life",
      hook=("Some Social Security mistakes cost you a few dollars. These seven can cost you every month for the rest "
            "of your life. Here's what they are and how to avoid each one."),
      bullets=["Claiming early without running the numbers", "Ignoring what happens to your spouse",
               "Never checking your earnings record", "Working while claiming early",
               "Forgetting Medicare at 65", "Getting surprised by taxes", "Not using your free account"],
      tags=["social security mistakes", "biggest social security mistakes", "social security tips", "how to maximize social security",
            "social security earnings record", "social security spousal benefits", "retirement mistakes"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"],
      series="When to claim",
      thumb={"theme": "B", "chip": "SOCIAL SECURITY", "hook": "AVOID THESE", "mood": "worried",
             "big": "7 MISTAKES", "line": "that shrink your check for life", "strip": 0, "note": "Number 4 catches people who keep working"},
      ticker=["Check your earnings record every year", "Earnings limit 2027 · $25,560 under full retirement age",
              "Medicare starts at 65 even if you delay Social Security", "Survivors keep the larger benefit"],
      sources=["early", "work", "acct", "surv", "cola27"],
      nxt="Can You Work and Collect Social Security? The 2027 Earnings Limit",
      facts=[F("35", "calc", note="highest 35 years of indexed earnings"), F("$25,560", "cola27", "literal"),
             F("65", "mc_signup", "literal"), F("62", "early", "literal"), F("70", "delay")],
      scenes=[
          {"type": "headline", "chapter": "7 costly mistakes", "pill": "AVOID THESE",
           "lines": [L("7 mistakes that"), L("shrink your check", "alert", "shrink"), L("for life")],
           "sub": {"text": "Number 4 catches people who keep working.", "color": "accent2", "cue": "number 4"},
           "vo": ("Some money mistakes cost you once. These Social Security mistakes cost you every month for the rest "
                  "of your life. Here are seven of the most common, and exactly how to avoid each one. Number four "
                  "catches a lot of people who keep working, so stay with me.")},
          {"type": "cards", "chapter": "1 · Claiming without the math", "label": "MISTAKE 1",
           "cards": [C("THE MISTAKE", "Claiming at 62 'because everyone does'", "alert", "everyone"),
                     C("THE FIX", "Compare your estimate at every age", "accent2", "compare")],
           "vo": ("Mistake one: claiming at 62 just because friends did, or because it's the first date you can. "
                  "Claiming early permanently reduces your check. The fix: look at your estimate at every age from "
                  "62 to 70 in your my Social Security account and decide with real numbers.")},
          {"type": "cards", "chapter": "2 · Forgetting your spouse", "label": "MISTAKE 2",
           "cards": [C("THE MISTAKE", "Higher earner claims early", "alert", "higher earner"),
                     C("THE FIX", "Plan around the survivor's check", "accent2", "survivor")],
           "vo": ("Mistake two: the higher earner in a marriage claims early without thinking about the survivor. "
                  "When one spouse dies, the survivor keeps the larger of the two checks. If the higher earner "
                  "claimed early, that smaller check is what the widow or widower lives on. The fix: plan around "
                  "the survivor, not just yourself.")},
          {"type": "cards", "chapter": "3 · Never checking your record", "label": "MISTAKE 3",
           "cards": [C("THE MISTAKE", "Never checking your earnings record", "alert", "earnings record"),
                     C("THE FIX", "Review it every year · fix errors early", "accent2", "every year")],
           "vo": ("Mistake three: never checking your earnings record. Your benefit is based on your highest 35 years "
                  "of earnings. If a year is missing or wrong, your check is too low, forever. The fix: review your "
                  "earnings history in your account every year, and report errors while you still have your W-2s.")},
          {"type": "cards", "chapter": "4 · Working while claiming early", "label": "MISTAKE 4",
           "cards": [C("THE MISTAKE", "Claim early, keep a full-time job", "alert", "full-time"),
                     C("THE FIX", "Know the 2027 limit: $25,560", "accent2", "limit")],
           "vo": ("Mistake four, the one I promised. Claiming early while still working a solid job. If you're under "
                  "full retirement age, Social Security withholds $1 of benefits for every $2 you earn over the 2027 "
                  "limit of $25,560. People are shocked when checks stop. The withheld money isn't lost forever, "
                  "but it can wreck your budget. The fix: know the limit before you claim.")},
          {"type": "cards", "chapter": "5 · Forgetting Medicare", "label": "MISTAKE 5",
           "cards": [C("THE MISTAKE", "Delaying Social Security AND Medicare", "alert", "delaying"),
                     C("THE FIX", "Medicare still starts at 65", "accent2", "65")],
           "vo": ("Mistake five: delaying Social Security and accidentally delaying Medicare too. If you're not "
                  "getting Social Security at 65, you're not enrolled in Medicare automatically. Miss your window "
                  "and penalties can follow you for life. The fix: sign up for Medicare at 65 even if you wait on "
                  "Social Security.")},
          {"type": "cards", "chapter": "6 · Tax surprises", "label": "MISTAKE 6",
           "cards": [C("THE MISTAKE", "Assuming benefits are tax-free", "alert", "tax-free"),
                     C("THE FIX", "Check combined income · withhold if needed", "accent2", "withhold")],
           "vo": ("Mistake six: assuming Social Security is tax-free. Up to 85% can be taxable if you have other income "
                  "like IRA withdrawals. The fix: estimate your combined income, and if needed, have tax withheld "
                  "from your check with Form W-4V.")},
          {"type": "cards", "chapter": "7 · Not using your free account", "label": "MISTAKE 7",
           "cards": [C("THE MISTAKE", "Guessing instead of checking", "alert", "guessing"),
                     C("THE FIX", "Open my Social Security today", "accent2", "open")],
           "vo": ("And mistake seven: guessing. Your estimates, your earnings record, your COLA notice and your "
                  "payment history are all in one free account. It takes a few minutes to set up and it's the "
                  "single best defense against every mistake on this list.")},
          {"type": "checklist", "chapter": "Quick recap", "title": "QUICK RECAP",
           "items": [I("Run your numbers at every age", "run"), I("Protect the survivor", "protect"), I("Check your record yearly", "record"),
                     I("Know the earnings limit", "limit"), I("Sign up for Medicare at 65", "medicare")],
           "vo": ("Quick recap: run your numbers at every age, protect the survivor, check your earnings record every "
                  "year, know the earnings limit before claiming early, and sign up for Medicare at 65. Do those, "
                  "and you've avoided the mistakes that cost retirees the most.")},
          {"type": "outro", "kicker": "YOUR FREE ACCOUNT", "domain": "ssa.gov/myaccount", "cta": "Next: the 2027 earnings limit",
           "vo": ("Your free account is at ssa.gov slash myaccount. Next video: working while collecting Social "
                  "Security, and exactly how the 2027 earnings limit works.")},
      ])

# ---------------------------------------------------------------- 07
video(7, "medicare-costs-2027",
      title="Medicare Costs 2027: Part B Premium $209.40 and the New Deductible",
      hook=("Medicare Part B costs $209.40 a month in 2027 and the deductible is $292. Here's what you'll pay, who pays "
            "more because of income, and how people with limited income can get help."),
      bullets=["The 2027 Part B premium and deductible", "The 20% you pay after the deductible",
               "Who pays more: the 2027 income brackets (IRMAA)", "Programs that can pay your premium"],
      tags=["medicare part b premium 2027", "medicare costs 2027", "part b deductible 2027", "irmaa 2027",
            "medicare premiums 2027", "medicare savings program", "how much does medicare cost"],
      hashtags=["#Medicare", "#Medicare2027", "#BenefitMath"],
      series="Medicare",
      thumb={"theme": "A", "chip": "MEDICARE 2027", "hook": "WHAT YOU'LL PAY", "mood": "thinking",
             "left": {"label": "MONTHLY PREMIUM", "value": "$209.40", "sub": "Part B · 2027"},
             "right": {"label": "DEDUCTIBLE", "value": "$292", "sub": "per year"},
             "band": "+$6.50 A MONTH VS 2026", "note": "Standard amounts · higher incomes pay more"},
      ticker=["Part B premium 2027 · $209.40 a month", "Part B deductible 2027 · $292", "IRMAA starts above $112,000 single",
              "Joint filers · above $224,000"],
      sources=["partb27", "mc_parts"],
      nxt="Medicare Advantage vs Medigap: Which One Fits You?",
      facts=[F("$209.40", "partb27", "literal"), F("$292", "partb27", "literal"), F("$202.90", "partb27", "literal"),
             F("$6.50", "partb27", note="209.40 - 202.90"), F("$283", "partb27", note="2026 deductible"),
             F("$112,000", "partb27", "literal"), F("$224,000", "partb27", "literal"), F("$293.10", "partb27", "literal"),
             F("$711.80", "partb27", "literal"), F("$500,000", "partb27", "literal"), F("$750,000", "partb27", "literal"),
             F("20%", "mc_parts"), F("2027", "partb27", "literal"), F("2025", "partb27", note="2-year income lookback"),
             F("$1,000", "mc_parts", note="example bill"), F("$708", "mc_parts", note="1,000 - 292"),
             F("$141.60", "mc_parts", note="20% of 708"), F("$433.60", "mc_parts", note="292 + 141.60")],
      scenes=[
          {"type": "headline", "chapter": "Medicare in 2027", "pill": "MEDICARE 2027",
           "lines": [L("What Medicare"), L("costs in 2027", "accent", "costs")],
           "sub": {"text": "Premium, deductible, and who pays more.", "color": "accent2", "cue": "premium"},
           "vo": ("What does Medicare actually cost in 2027? The official numbers are out. Let's go through the Part B "
                  "premium, the deductible, the 20% you pay after that, who pays more because of income, and how "
                  "people with limited income can get the premium paid for them.")},
          {"type": "big_number", "chapter": "The Part B premium", "label": "STANDARD PART B PREMIUM · 2027", "value": 209.40,
           "prefix": "$", "decimals": 2, "color": "accent", "caption": "per month",
           "cards": [C("2026", "$202.90", "muted", "2026"), C("CHANGE", "+$6.50 a month", "alert", "6.50")],
           "vo": ("The standard Part B premium for 2027 is $209.40 a month, up $6.50 from $202.90 in 2026. If you get "
                  "Social Security, it's usually taken right out of your check.")},
          {"type": "before_after", "chapter": "The deductible", "label": "PART B DEDUCTIBLE",
           "before": "$283", "after": "$292", "after_color": "accent2", "badge": "PER YEAR · 2027",
           "note": "You pay this first before Part B starts sharing costs.", "before_cue": "283", "after_cue": "292",
           "badge_cue": "per year", "note_cue": "you pay",
           "vo": ("The Part B deductible goes from $283 to $292 for 2027. That's the amount you pay each year for "
                  "covered doctor and outpatient services before Part B starts sharing the cost.")},
          {"type": "cards", "chapter": "The 20% after that", "label": "EXAMPLE · $1,000 OF COVERED CARE",
           "cards": [C("YOU PAY FIRST", "$292 deductible", "accent", "292"), C("THEN 20% OF $708", "$141.60", "alert", "20%"),
                     C("YOUR TOTAL", "$433.60", "accent2", "total")],
           "vo": ("After the deductible, you generally pay 20% of the Medicare-approved amount, with no yearly cap in "
                  "Original Medicare. Example: $1,000 of covered care early in the year. You pay the first $292. Of "
                  "the remaining $708, you pay 20%, which is $141.60. Your total: $433.60. That 20% with no cap is "
                  "exactly why people buy Medigap or choose Medicare Advantage.")},
          {"type": "cards", "chapter": "Who pays more (IRMAA)", "label": "INCOME-RELATED PREMIUM · 2027",
           "cards": [C("SINGLE", "Above $112,000 → from $293.10", "alert", "112,000"),
                     C("MARRIED, JOINT", "Above $224,000 → from $293.10", "alert", "224,000"),
                     C("TOP BRACKET", "Up to $711.80 a month", "accent2", "711")],
           "vo": ("Higher incomes pay more. It's called IRMAA. For 2027, if your income was above $112,000 single, or "
                  "$224,000 married filing jointly, your Part B premium starts at $293.10 a month instead of $209.40, "
                  "and it climbs with income up to $711.80 at the top, for incomes of $500,000 single or $750,000 "
                  "joint. It's based on your tax return from two years earlier, so 2027 premiums use 2025 income.")},
          {"type": "headline", "chapter": "Income dropped? Appeal it", "pill": "LIFE CHANGE?",
           "lines": [L("Retired, widowed"), L("or divorced?", "accent", "retired")],
           "sub": {"text": "You can ask to use your newer, lower income.", "color": "accent2", "cue": "newer"},
           "vo": ("If your income dropped because you retired, were widowed, or divorced, you don't have to accept a "
                  "premium based on your old salary. You can ask Social Security to use your newer, lower income by "
                  "reporting a life-changing event. Many people who just retired qualify and never ask.")},
          {"type": "checklist", "chapter": "Help paying the premium", "title": "LIMITED INCOME? GET HELP",
           "items": [I("Medicare Savings Programs can pay Part B", "savings programs"), I("Apply through your state Medicaid office", "state"),
                     I("Extra Help lowers drug costs", "extra help")],
           "vo": ("On a limited income? Medicare Savings Programs, run by each state, can pay your Part B premium and "
                  "sometimes your deductibles and coinsurance too. You apply through your state's Medicaid office. "
                  "And Extra Help can lower your prescription drug costs. Many people who qualify never apply.")},
          {"type": "outro", "kicker": "OFFICIAL 2027 AMOUNTS", "domain": "medicare.gov", "cta": "Next: Advantage vs Medigap",
           "vo": ("The official 2027 amounts are linked below. Next: Medicare Advantage versus Medigap, and how to tell "
                  "which one fits you.")},
      ])

# ---------------------------------------------------------------- 08
video(8, "earnings-limit-2027",
      title="Can You Work and Collect Social Security? The 2027 Earnings Limit Explained",
      hook=("Working while collecting Social Security before full retirement age? In 2027 the limit is $25,560, or "
            "$67,920 in the year you reach full retirement age. Here's exactly how the withholding works."),
      bullets=["The 2027 earnings limits", "How much gets withheld, with an example",
               "What counts as earnings (and what doesn't)", "Why withheld money isn't lost forever"],
      tags=["social security earnings limit 2027", "working while collecting social security", "social security earnings test",
            "retirement earnings test 2027", "can i work and collect social security", "social security work limit"],
      hashtags=["#SocialSecurity", "#Retirement", "#BenefitMath"],
      series="When to claim",
      thumb={"theme": "A", "chip": "WORKING + SOCIAL SECURITY", "hook": "THE 2027 LIMIT", "mood": "thinking",
             "left": {"label": "UNDER FULL AGE", "value": "$25,560", "sub": "$1 withheld per $2 over"},
             "right": {"label": "YEAR YOU REACH IT", "value": "$67,920", "sub": "$1 withheld per $3 over"},
             "band": "NO LIMIT AFTER FULL AGE", "note": "SSA 2027 fact sheet"},
      ticker=["Under full retirement age · $25,560 a year", "Year you reach it · $67,920", "Monthly test · $2,130",
              "No limit from your full retirement age"],
      sources=["cola27", "work"],
      nxt="Medicare Advantage vs Medigap: Which One Fits You?",
      facts=[F("$25,560", "cola27", "literal"), F("$67,920", "cola27", "literal"), F("$2,130", "cola27", "literal"),
             F("$5,660", "cola27", "literal"), F("2027", "cola27", "literal"), F("63", "work", note="example age"),
             F("$35,560", "work", note="example"), F("$10,000", "work", note="35,560 - 25,560"),
             F("$5,000", "work", note="half of 10,000"), F("$1,400", "work", note="example monthly benefit"),
             F("$600", "work", note="5,000 - 4 x 1,400"), F("67", "fra")],
      scenes=[
          {"type": "headline", "chapter": "Work and collect?", "pill": "EARNINGS TEST",
           "lines": [L("Working and"), L("collecting early?", "accent", "collecting")],
           "sub": {"text": "Know the 2027 limit before you claim.", "color": "alert", "cue": "limit"},
           "vo": ("Can you work and collect Social Security at the same time? Yes. But if you're younger than your "
                  "full retirement age, there's an earnings limit, and going over it means some of your checks get "
                  "held back. Here are the 2027 numbers, how the withholding works with a real example, and why the "
                  "money isn't gone forever.")},
          {"type": "big_number", "chapter": "Under full retirement age", "label": "2027 LIMIT · UNDER FULL RETIREMENT AGE",
           "value": 25560, "prefix": "$", "color": "accent", "caption": "a year · $2,130 a month",
           "cards": [C("OVER THE LIMIT", "$1 withheld for every $2", "alert", "every $2")],
           "vo": ("If you're under full retirement age for all of 2027, you can earn up to $25,560 with no effect on "
                  "your benefits. Above that, Social Security withholds $1 of benefits for every $2 you earn over "
                  "the limit.")},
          {"type": "big_number", "chapter": "The year you reach it", "label": "2027 LIMIT · YEAR YOU REACH FULL AGE",
           "value": 67920, "prefix": "$", "color": "accent2", "caption": "a year · $5,660 a month",
           "cards": [C("OVER THE LIMIT", "$1 withheld for every $3", "alert", "every $3"),
                     C("COUNTS ONLY", "Earnings before that month", "accent", "before")],
           "vo": ("In the calendar year you reach full retirement age, the limit is much higher: $67,920. Over that, it's "
                  "$1 withheld for every $3, and only the money you earn before the month you reach full retirement "
                  "age counts. From that month on, there's no limit at all. Earn as much as you like.")},
          {"type": "cards", "chapter": "Example", "label": "EXAMPLE · AGE 63 · $1,400 A MONTH",
           "cards": [C("YOU EARN", "$35,560", "accent", "35,560"), C("OVER THE LIMIT", "$10,000", "alert", "10,000"),
                     C("WITHHELD", "$5,000", "alert", "5,000")],
           "vo": ("Example. You're 63, you claimed a $1,400 monthly benefit, and you earn $35,560 at your job in 2027. "
                  "That's $10,000 over the limit. Half of that, $5,000, is withheld. Social Security usually does "
                  "this by holding back whole checks at the start of the year. Four checks of $1,400 cover it, with "
                  "$600 coming back to you. So you might see no deposit from January to April, then normal checks "
                  "after that.")},
          {"type": "checklist", "chapter": "What counts", "title": "WHAT COUNTS AS EARNINGS",
           "items": [I("Wages from a job", "wages"), I("Net earnings from self-employment", "self-employment"),
                     I("Not: pensions, IRA withdrawals, interest, dividends", "not")],
           "vo": ("What counts? Wages from a job and net earnings from self-employment. What doesn't count? Pensions, "
                  "IRA or 401k withdrawals, interest, dividends, capital gains, and other government benefits. So "
                  "a retiree living on savings and a pension isn't affected by this limit at all.")},
          {"type": "headline", "chapter": "The money isn't lost", "pill": "GOOD NEWS",
           "lines": [L("Withheld money"), L("isn't lost forever", "accent2", "isn't lost")],
           "sub": {"text": "Your benefit is recalculated at full retirement age.", "color": "accent", "cue": "recalculated"},
           "vo": ("Here's the part most people miss. Withheld benefits aren't lost. When you reach full retirement "
                  "age, Social Security recalculates your benefit to give you credit for the months that were "
                  "withheld, so your monthly check goes up from then on. It's more like a forced delay than a fine.")},
          {"type": "checklist", "chapter": "What to do", "title": "BEFORE YOU CLAIM EARLY",
           "items": [I("Estimate your 2027 earnings", "estimate"), I("Report expected earnings to Social Security", "report"),
                     I("If you'll be way over, consider waiting", "waiting")],
           "vo": ("Before you claim early while working: estimate your earnings for the year, report them to Social "
                  "Security so they can adjust in advance instead of asking for money back, and if you'll be far "
                  "over the limit, consider simply waiting. Your check will be bigger anyway.")},
          {"type": "outro", "kicker": "OFFICIAL LIMITS", "domain": "ssa.gov", "cta": "Next: Advantage vs Medigap",
           "vo": ("The 2027 limits are in Social Security's fact sheet, linked below. Next: Medicare Advantage versus "
                  "Medigap.")},
      ])

# ---------------------------------------------------------------- 09
video(9, "advantage-vs-medigap",
      title="Medicare Advantage vs Medigap: Which One Fits You? (Plain English)",
      hook=("Medicare Advantage or Original Medicare with a Medigap plan? The choice affects which doctors you see, "
            "what you pay, and whether you can switch later. Here's a clear side-by-side."),
      bullets=["How each option works", "Networks, costs and coverage side by side",
               "The one-time Medigap window most people miss", "What you can still change between January and March"],
      tags=["medicare advantage vs medigap", "medigap vs medicare advantage", "medicare supplement vs advantage",
            "medicare open enrollment period", "medigap open enrollment", "medicare plan g", "medicare advantage pros and cons"],
      hashtags=["#Medicare", "#Medigap", "#BenefitMath"],
      series="Medicare",
      thumb={"theme": "A", "chip": "MEDICARE CHOICE", "hook": "WHICH ONE?", "mood": "thinking",
             "left": {"label": "ADVANTAGE", "value": "Network", "sub": "lower premium · copays"},
             "right": {"label": "MEDIGAP", "value": "Any doctor", "sub": "higher premium · fewer bills"},
             "band": "THE 6-MONTH WINDOW", "note": "Medigap open enrollment starts with Part B at 65+"},
      ticker=["Medigap open enrollment · 6 months from Part B at 65+", "Advantage plans have a yearly out-of-pocket limit",
              "Switch Advantage plans · Jan 1 – Mar 31", "Plan F is closed to people new to Medicare since 2020"],
      sources=["mc_ma", "mc_gap", "mc_parts"],
      nxt="SSDI Explained: Who Qualifies and How Much It Pays",
      facts=[F("65", "mc_gap", "literal"), F("2020", "mc_gap"), F("31", "mc_ma")],
      scenes=[
          {"type": "headline", "chapter": "Two paths", "pill": "MEDICARE",
           "lines": [L("Advantage"), L("or Medigap?", "accent", "medigap")],
           "sub": {"text": "Doctors, costs, and switching later.", "color": "accent2", "cue": "doctors"},
           "vo": ("When you join Medicare, you choose between two paths. Medicare Advantage, or Original Medicare with "
                  "a Medigap supplement. It decides which doctors you can see, how your bills look, and, in a way "
                  "most people learn too late, whether you can switch later. Let's put them side by side.")},
          {"type": "cards", "chapter": "Medicare Advantage", "label": "MEDICARE ADVANTAGE (PART C)",
           "cards": [C("HOW", "A private plan replaces Parts A and B", "accent", "private plan"),
                     C("DOCTORS", "Usually a network", "alert", "network"),
                     C("COSTS", "Lower premiums · copays · yearly cap", "accent2", "premium")],
           "vo": ("Medicare Advantage is a private plan approved by Medicare that bundles your hospital and medical "
                  "coverage, and usually drug coverage too. Premiums are often low, sometimes zero beyond your Part B "
                  "premium. You pay copays as you use care, and every plan has a yearly out-of-pocket limit. The "
                  "trade-off: you usually have to use the plan's network, and some services need prior approval.")},
          {"type": "cards", "chapter": "Medigap", "label": "ORIGINAL MEDICARE + MEDIGAP",
           "cards": [C("HOW", "Medigap fills Medicare's gaps", "accent", "fills"),
                     C("DOCTORS", "Any doctor that takes Medicare", "accent2", "any doctor"),
                     C("COSTS", "Higher premium · few surprise bills", "alert", "higher premium")],
           "vo": ("Original Medicare with Medigap works differently. Medicare pays first, and your Medigap policy pays "
                  "much of what's left, like that 20% coinsurance. You can see any doctor or hospital in the country "
                  "that accepts Medicare, no network. You pay a higher monthly premium, plus a separate Part D drug "
                  "plan, but your bills are predictable.")},
          {"type": "headline", "chapter": "The window most people miss", "pill": "MEDIGAP WINDOW",
           "lines": [L("6 months"), L("with a guaranteed yes", "accent2", "guaranteed")],
           "sub": {"text": "Starts the month you're 65+ and have Part B.", "color": "accent", "cue": "starts"},
           "vo": ("Now the part that matters most. Your Medigap open enrollment period is six months long. It starts the "
                  "month you're 65 or older and enrolled in Part B. During those six months, an insurer must sell you "
                  "any Medigap policy it offers, at the best price, regardless of your health. After it ends, in most "
                  "states insurers can ask health questions and turn you down.")},
          {"type": "before_after", "chapter": "Why switching later is hard", "label": "STARTING WITH ADVANTAGE?",
           "before": "ADVANTAGE AT 65", "after": "MEDIGAP AT 72?", "after_color": "alert",
           "badge": "MAY REQUIRE HEALTH QUESTIONS", "note": "Moving back later isn't always possible.",
           "before_cue": "start with", "after_cue": "later", "badge_cue": "health", "note_cue": "moving back",
           "vo": ("So imagine you start with Medicare Advantage at 65 and, years later, develop a health condition and "
                  "want a Medigap plan for the freedom to see any specialist. In most states you may have to answer "
                  "health questions, and you can be denied. That's why this first choice deserves real thought.")},
          {"type": "checklist", "chapter": "Which fits you", "title": "ADVANTAGE MAY FIT IF…",
           "items": [I("Your doctors are in the plan's network", "network"), I("You want low monthly premiums", "low"),
                     I("You like extras like dental or vision", "extras")],
           "vo": ("Advantage may fit if your doctors are in the plan's network, you want low monthly premiums, and "
                  "you value extras some plans include, like dental, vision or hearing benefits.")},
          {"type": "checklist", "title": "MEDIGAP MAY FIT IF…",
           "items": [I("You want any doctor, anywhere in the U.S.", "anywhere"), I("You travel or live in two states", "travel"),
                     I("You'd rather pay more monthly for fewer bills", "fewer bills")],
           "vo": ("Medigap may fit if you want to see any doctor anywhere in the country, if you travel or split the "
                  "year between two states, or if you'd rather pay a higher premium in exchange for fewer bills and "
                  "no networks. Plans G and N are common choices. Plan F isn't available to people new to Medicare "
                  "since 2020.")},
          {"type": "headline", "chapter": "January to March", "pill": "RIGHT NOW",
           "lines": [L("Already on Advantage?"), L("Jan 1 – Mar 31", "accent", "January")],
           "sub": {"text": "One switch: another Advantage plan, or Original Medicare.", "color": "accent2", "cue": "one switch"},
           "vo": ("And if you're already in a Medicare Advantage plan and unhappy with it, there's a window right now. "
                  "From January 1 through March 31, you can make one change: switch to a different Advantage plan, or "
                  "go back to Original Medicare and add a drug plan.")},
          {"type": "outro", "kicker": "COMPARE PLANS AT", "domain": "medicare.gov/plan-compare", "cta": "Next: SSDI explained",
           "vo": ("You can compare every plan in your ZIP code at medicare.gov. Next: Social Security disability, SSDI, "
                  "explained.")},
      ])

# ---------------------------------------------------------------- 10
video(10, "spousal-benefits-guide",
      title="Social Security Spousal Benefits: The Complete Guide (Up to 50%)",
      hook=("A spouse can get up to 50% of the other spouse's full benefit, even with little or no work history. "
            "Here's who qualifies, how much it pays at each age, and the rules that trip couples up."),
      bullets=["Who qualifies for spousal benefits", "How much: up to 50%, and what early claiming does",
               "Why waiting past full retirement age doesn't raise it", "The 'deemed filing' rule"],
      tags=["social security spousal benefits", "spousal benefits explained", "how much is spousal social security",
            "spousal benefit at 62", "deemed filing", "social security for married couples", "wife social security benefits"],
      hashtags=["#SocialSecurity", "#Marriage", "#BenefitMath"],
      series="Spouses and survivors",
      thumb={"theme": "C", "chip": "SPOUSAL BENEFITS", "hook": "UP TO 50% FOR YOU?", "hl": "50%", "mood": "happy",
             "bar": 50, "bar_label": "SPOUSAL", "line": "of your spouse's full benefit", "cta": "SEE WHO QUALIFIES"},
      ticker=["Up to 50% of your spouse's full benefit", "At 62 · about 32.5% (full age 67)", "No extra for waiting past full age",
              "Your spouse must have filed"],
      sources=["spouse", "early"],
      nxt="Survivor Benefits: What Widows and Widowers Must Know",
      facts=[F("50%", "spouse"), F("32.5%", "spouse", note="35% reduction at 62 with full age 67"), F("35%", "spouse"),
             F("62", "spouse"), F("67", "fra"), F("$2,400", "spouse", note="example"), F("$1,200", "spouse", note="50% of 2,400"),
             F("$780", "spouse", note="32.5% of 2,400"), F("$500", "spouse", note="example own benefit"),
             F("$700", "spouse", note="1,200 - 500"), F("1954", "spouse")],
      scenes=[
          {"type": "headline", "chapter": "Up to half", "pill": "SPOUSAL BENEFITS",
           "lines": [L("Your spouse could get"), L("up to 50%", "accent", "50"), L("of your benefit")],
           "sub": {"text": "Even with little or no work history.", "color": "accent2", "cue": "even with"},
           "vo": ("If you're married, your spouse may be able to get up to 50% of your full Social Security benefit, "
                  "even if they barely worked outside the home. And it doesn't reduce your own check at all. Here's "
                  "who qualifies, exactly how much it pays at each age, and the rules that trip couples up.")},
          {"type": "checklist", "chapter": "Who qualifies", "title": "WHO QUALIFIES",
           "items": [I("Married at least 1 year (usually)", "married"), I("You're at least 62", "62"),
                     I("Your spouse has filed for their own benefit", "filed")],
           "vo": ("To qualify, you generally need to have been married for at least a year, you need to be at least 62, "
                  "or caring for a qualifying child, and here's the catch: your spouse must have already filed for "
                  "their own retirement benefit. You can't collect a spousal benefit on someone who hasn't claimed.")},
          {"type": "cards", "chapter": "How much", "label": "EXAMPLE · SPOUSE'S FULL BENEFIT $2,400",
           "cards": [C("AT YOUR FULL AGE", "$1,200 · 50%", "accent2", "1,200"), C("AT 62", "$780 · 32.5%", "alert", "780")],
           "vo": ("How much? At your own full retirement age, the spousal benefit is up to half of your spouse's full "
                  "benefit. If your spouse's full benefit is $2,400, yours could be $1,200. Claim at 62 instead, "
                  "with a full retirement age of 67, and it's reduced by 35%, down to about 32.5% of their benefit, "
                  "or $780.")},
          {"type": "headline", "chapter": "Waiting past full age doesn't help", "pill": "IMPORTANT",
           "lines": [L("No delayed credits"), L("on spousal benefits", "alert", "spousal")],
           "sub": {"text": "Waiting past your full retirement age adds nothing.", "color": "accent2", "cue": "adds nothing"},
           "vo": ("Here's a rule that surprises people. Delayed retirement credits don't apply to spousal benefits. "
                  "Your own benefit grows if you wait past full retirement age. A spousal benefit doesn't. So waiting "
                  "past your full retirement age to claim a spousal-only benefit just means giving up checks.")},
          {"type": "cards", "chapter": "If you have your own benefit", "label": "YOU HAVE YOUR OWN BENEFIT TOO",
           "cards": [C("YOUR OWN", "$500", "accent", "own"), C("SPOUSAL TOP-UP", "+$700", "accent2", "top"),
                     C("YOU GET", "$1,200 total", "accent", "total")],
           "vo": ("If you have your own work record too, you don't get both in full. Social Security pays your own "
                  "benefit first, then tops it up with a spousal amount if half of your spouse's is bigger. Example: "
                  "your own benefit is $500 and half of your spouse's is $1,200. You'd get your $500 plus a $700 "
                  "spousal top-up, $1,200 total, at your full retirement age.")},
          {"type": "headline", "chapter": "Deemed filing", "pill": "DEEMED FILING",
           "lines": [L("Apply for one,"), L("you apply for both", "accent", "both")],
           "sub": {"text": "Born after January 1, 1954.", "color": "accent2", "cue": "born"},
           "vo": ("And one more rule: deemed filing. If you were born after January 1, 1954, when you apply for either "
                  "your own benefit or a spousal benefit, you're automatically applying for both. You can't take one "
                  "now and switch to the other later to get a bigger amount. That old strategy is gone.")},
          {"type": "checklist", "chapter": "Smart moves for couples", "title": "SMART MOVES FOR COUPLES",
           "items": [I("Higher earner: consider delaying", "higher earner"), I("Lower earner: claim spousal by full age", "lower earner"),
                     I("Check both records at ssa.gov", "both records")],
           "vo": ("Smart moves. The higher earner often benefits from delaying, because that check is also what the "
                  "survivor keeps. The lower earner usually shouldn't wait past full retirement age for a spousal "
                  "benefit. And check both of your earnings records, because an error on one affects you both.")},
          {"type": "outro", "kicker": "OFFICIAL RULES", "domain": "ssa.gov", "cta": "Next: survivor benefits",
           "vo": ("The official rules are linked below. Next: survivor benefits, what widows and widowers must know.")},
      ])
