from gen import C, F, I, L, Q, extend

extend(11, [
    Q("Does full retirement age change for survivors?", "Slightly. Survivors use their own chart.",
      ("Is the full retirement age the same for survivor benefits? Not exactly. Survivors have their own schedule, "
       "which runs about two years behind the retirement one. For many widows and widowers today, survivor full "
       "retirement age is a few months short of 67. Social Security can tell you your exact date."), "Survivor age"),
    {"type": "cards", "chapter": "Three birth-year examples", "label": "EXAMPLES",
     "cards": [C("BORN 1958", "Full age 66 and 8 months", "accent", "1958"), C("BORN 1959", "Full age 66 and 10 months", "accent", "1959"),
               C("BORN 1965", "Full age 67", "accent2", "1965")],
     "vo": ("Three quick examples. Born in 1958: full retirement age is 66 and 8 months. Born in 1959: 66 and 10 "
            "months, so someone born in May 1959 reaches it in March 2026. Born in 1965: simply 67, in 2032.")},
], [F("2026", "fra"), F("2032", "fra")])

extend(12, [
    {"type": "cards", "chapter": "Real example", "label": "EXAMPLE · DAVID",
     "cards": [C("AT 65", "Retired, kept COBRA only", "alert", "COBRA"), C("AT 67", "Signed up for Part B", "accent", "67"),
               C("RESULT", "+20% premium, for life", "alert", "20%")],
     "vo": ("Here's how it happens in real life. This is an example. David retired at 65 and kept his old job's plan "
            "through COBRA, thinking that counted as job coverage. It doesn't. When he signed up for Part B at 67, he "
            "had gone two full years without qualifying coverage, so he pays a 20% penalty on every Part B premium "
            "for as long as he has it.")},
])

extend(16, [
    {"type": "cards", "chapter": "Side by side", "label": "SSDI vs SSI · AT A GLANCE",
     "cards": [C("WORK HISTORY", "SSDI: required · SSI: not needed", "accent", "work"), C("ASSETS", "SSDI: no limit · SSI: $2,000", "accent2", "assets"),
               C("HEALTH", "SSDI: Medicare · SSI: Medicaid", "accent", "health"), C("PAID", "SSDI: by birthday · SSI: the 1st", "accent2", "paid")],
     "vo": ("Here it is side by side. Work history: required for SSDI, not needed for SSI. Assets: no limit for SSDI, "
            "$2,000 for an individual on SSI. Health coverage: Medicare after 24 months for SSDI, usually Medicaid for "
            "SSI. And payment dates: SSDI is paid on your birthday Wednesday, SSI on the 1st of the month.")},
    Q("Do SSDI and SSI get the 2027 raise?", "Yes. Both rise 3.6%.",
      ("Do both get the 2027 cost-of-living raise? Yes. Both SSDI and SSI rise 3.6% in 2027. That's how the SSI "
       "maximum went from $994 to $1,029."), "The 2027 raise"),
], [F("3.6%", "cola27", "literal"), F("$994", "cola27", "literal")])

extend(17, [
    {"type": "cards", "chapter": "Examples", "label": "CREDITS · REAL-LIFE EXAMPLES",
     "cards": [C("PART-TIME $9,000", "4 credits in 2027", "accent2", "9,000"), C("SEASONAL $4,000", "2 credits", "accent", "4,000"),
               C("CASH, UNREPORTED", "0 credits", "alert", "unreported")],
     "vo": ("A few examples for 2027. A part-time job paying $9,000 for the year earns the full four credits. A seasonal "
            "job paying $4,000 earns two credits, because $4,000 covers two times $1,970. And cash work that's never "
            "reported earns nothing at all, which is why reporting self-employment income matters so much.")},
    Q("Does my spouse's work give me Medicare Part A?", "Yes. Premium-free Part A can come from a spouse.",
      ("Can you get premium-free Part A through your spouse's work record? Yes. If your spouse has 40 credits, you "
       "can usually get Part A without a premium, even if you didn't work much yourself."), "Part A from a spouse"),
], [F("$9,000", "calc", note="example"), F("$4,000", "calc", note="example")])

extend(18, [
    {"type": "date_list", "chapter": "Key dates each year", "title": "MEDICARE CALENDAR",
     "rows": [{"date": "OCT 15", "weekday": "OPENS", "text": "Open enrollment · change plans", "color": "accent", "cue": "October 15"},
              {"date": "DEC 7", "weekday": "CLOSES", "text": "Open enrollment ends", "color": "accent", "cue": "December 7"},
              {"date": "JAN 1", "weekday": "STARTS", "text": "New plan year · Advantage switch window opens", "color": "accent2", "cue": "January 1"},
              {"date": "MAR 31", "weekday": "CLOSES", "text": "Advantage switch window ends", "color": "accent2", "cue": "March 31"}],
     "vo": ("Four dates to know every year. October 15 to December 7 is open enrollment, when anyone on Medicare can "
            "change Advantage or drug plans. January 1 the new plan year starts. And from January 1 to March 31, people "
            "already in an Advantage plan get one more chance to switch.")},
], [F("15", "mc_ma"), F("31", "mc_ma")])

extend(19, [
    {"type": "cards", "chapter": "Real example", "label": "EXAMPLE · MARIA",
     "cards": [C("MARRIED", "12 years · divorced 15 years ago", "accent", "12 years"), C("HER OWN", "$850 at full age", "accent", "850"),
               C("ON EX'S RECORD", "Up to $1,250", "accent2", "1,250")],
     "vo": ("An example. Maria was married for 12 years and divorced 15 years ago. She never remarried. Her own benefit "
            "at full retirement age is $850. Her ex's full benefit is $2,500, so half of it is $1,250. At her full "
            "retirement age she can get $1,250 instead of $850, without her ex ever being told.")},
], [F("12", "spouse"), F("15", "spouse"), F("$850", "spouse", note="example"), F("$1,250", "spouse", note="50% of 2,500"),
    F("$2,500", "spouse", note="example")])

extend(20, [
    {"type": "cards", "chapter": "All 2027 brackets", "label": "PART B · MARRIED FILING JOINTLY · 2027",
     "cards": [C("UP TO $224,000", "$209.40", "accent", "standard"), C("$224,000 – $282,000", "$293.10", "accent2", "282"),
               C("$282,000 – $354,000", "$418.80", "alert", "354"), C("$354,000 – $424,000", "$544.40", "alert", "424")],
     "vo": ("For married couples filing jointly in 2027: up to $224,000, the standard $209.40 each. $224,000 to $282,000, "
            "$293.10. $282,000 to $354,000, $418.80. $354,000 to $424,000, $544.40. Then $670 below $750,000, and $711.80 "
            "above it. Each spouse on Medicare pays it.")},
], [F("$282,000", "partb27", "literal"), F("$354,000", "partb27", "literal"), F("$424,000", "partb27", "literal"),
    F("$418.80", "partb27", "literal"), F("$544.40", "partb27", "literal"), F("$670", "partb27", "literal"),
    F("$750,000", "partb27", "literal")])

extend(21, [
    {"type": "cards", "chapter": "Zeros in action", "label": "EXAMPLE · 30 YEARS OF WORK",
     "cards": [C("30 YEARS AT $50,000", "+ 5 zero years", "alert", "zero"), C("AVERAGE", "About $42,857, not $50,000", "alert", "42,857"),
               C("WORK 5 MORE YEARS", "Zeros replaced", "accent2", "replaced")],
     "vo": ("See the zeros in action. Someone with 30 years of indexed earnings averaging $50,000 has five zero years "
            "added. The 35-year average drops to about $42,857 instead of $50,000. Working five more years, even at a "
            "lower salary, replaces those zeros and raises the benefit for life.")},
    Q("Does the formula use my last salary?", "No. It uses 35 years, not your final pay.",
      ("Does Social Security use your final salary, like a pension? No. It uses your highest 35 years, so a few low "
       "years near the end usually don't hurt, as long as you have 35 good years."), "Last salary?"),
], [F("$42,857", "calc", note="50,000 x 30 / 35")])

extend(22, [
    {"type": "cards", "chapter": "Real example", "label": "EXAMPLE · KAREN",
     "cards": [C("AT 65", "Works · company has 200 employees", "accent", "200"), C("DOES", "Takes Part A · delays Part B", "accent2", "delays"),
               C("RETIRES AT 68", "Signs up within 8 months · no penalty", "accent2", "68")],
     "vo": ("An example. Karen is 65 and works for a company with 200 employees that covers her. She takes premium-free "
            "Part A, delays Part B, and stops her HSA contributions. When she retires at 68, she files the two forms and "
            "signs up for Part B within the eight-month window. No penalty, and no gap in coverage.")},
    Q("Does my spouse's job count?", "Yes, if it's current employment.",
      ("Does coverage from your spouse's job count? Yes, as long as your spouse is still working there and the plan is "
       "based on that current job. The same 20-employee rule applies."), "Spouse's job"),
], [F("200", "mc_work", note="example"), F("68", "mc_work", note="example")])

extend(23, [
    {"type": "cards", "chapter": "Work example", "label": "EXAMPLE · $1,085 OF WAGES",
     "cards": [C("IGNORED", "$20 + $65", "accent2", "85"), C("HALF OF $1,000", "$500 counted", "alert", "500"),
               C("SSI + WAGES", "$529 + $1,085 = $1,614", "accent", "1,614")],
     "vo": ("A work example. You earn $1,085 in wages in a month and have no other income. $20 and then $65 are ignored, "
            "leaving $1,000, and half of that, $500, counts. SSI pays $1,029 minus $500, which is $529. Add your wages, "
            "and your total is $1,614, far more than SSI alone.")},
    Q("Does SSI pay the same in every state?", "The federal part does. Many states add more.",
      ("Is SSI the same in every state? The federal payment is. But many states add a supplement on top, and the amount "
       "and rules vary. Check with your state or Social Security."), "State supplements"),
], [F("$1,085", "ssi", note="example"), F("$85", "ssi", note="20 + 65"), F("$500", "ssi", note="half of 1,000"),
    F("$529", "ssi", note="1,029 - 500"), F("$1,614", "ssi", note="529 + 1,085"), F("$1,000", "ssi", note="1,085 - 85")])

extend(24, [
    Q("Should I apply even if I want to wait?", "You can apply up to 4 months before your start month.",
      ("Should you apply early if you plan to wait? There's no reason to apply years ahead. Apply about three or four "
       "months before the month you want benefits to start, so everything is ready in time."), "Timing"),
    Q("Can someone help me apply?", "Yes. Family can help, but you must answer.",
      ("Can a family member help? Yes, they can help you navigate, but you should answer the questions and sign "
       "yourself. Social Security can also take applications by phone if online is hard for you."), "Getting help"),
    {"type": "checklist", "chapter": "Mistakes to avoid", "title": "AVOID THESE",
     "items": [I("Picking the wrong start month", "start month"), I("Missing a past marriage", "marriage"),
               I("Using a link from a text or email", "link")],
     "vo": ("Three mistakes to avoid: picking the wrong start month, especially if you're waiting for full retirement age; "
            "leaving out a past marriage of 10 years or more, which could qualify you for more; and opening the "
            "application through a link in a text or email instead of typing ssa.gov yourself.")},
], [F("10", "spouse")])

extend(25, [
    {"type": "cards", "chapter": "Compare the options", "label": "QUICK COMPARISON",
     "cards": [C("COBRA", "Same plan · often costly", "accent", "COBRA"), C("MARKETPLACE", "Income-based help", "accent2", "marketplace"),
               C("SPOUSE / RETIREE", "Often best if available", "accent", "spouse")],
     "vo": ("Quick comparison. COBRA keeps everything the same but often costs the most. Marketplace plans can be much "
            "cheaper with income-based help. A spouse's plan or retiree coverage is often the best deal, if you have "
            "access to one.")},
    Q("What happens at 65?", "Sign up for Medicare and drop the bridge plan.",
      ("And when you reach 65? Sign up for Medicare during your seven-month window, then end your Marketplace or COBRA "
       "plan once Medicare starts, so you don't pay for both."), "At 65"),
], [F("7", "mc_signup")])

extend(26, [
    Q("Does Medicare cover a nursing home?", "Only short-term skilled care, not long stays.",
      ("Does Medicare pay for a nursing home? Only for short-term skilled nursing or rehab after a qualifying hospital "
       "stay. Long-term stays for daily help are usually paid by the person, long-term care insurance, or Medicaid."),
      "Nursing homes"),
    Q("Are preventive services free?", "Many are, with no cost at all.",
      ("On the bright side: many preventive services, like flu shots, many cancer screenings and a yearly wellness "
       "visit, cost nothing when your doctor accepts Medicare."), "What's free"),
])

extend(27, [
    {"type": "cards", "chapter": "Age gap couples", "label": "BIG AGE GAP?",
     "cards": [C("OLDER, HIGHER EARNER", "Waiting protects a younger spouse", "accent2", "older"),
               C("WHY", "The survivor may live many more years", "accent", "survivor")],
     "vo": ("If there's a big age gap, and the older spouse is the higher earner, waiting can matter even more. The "
            "younger spouse may live many years as a survivor, on the older spouse's bigger check.")},
])

extend(28, [
    {"type": "cards", "chapter": "Example", "label": "EXAMPLE · SINGLE · $24,000 BENEFIT",
     "cards": [C("IRA WITHDRAWAL", "$20,000 → combined $32,000", "alert", "IRA"), C("ROTH INSTEAD", "$20,000 → combined $12,000", "accent2", "Roth"),
               C("RESULT", "No tax on benefits", "accent2", "no tax")],
     "vo": ("An example. A single retiree gets $24,000 a year in Social Security and needs $20,000 more. Taking it from a "
            "traditional IRA makes combined income $32,000, above the $25,000 line. Taking it from a Roth instead keeps "
            "combined income at $12,000, half the benefits, so none of the Social Security is taxed.")},
    Q("Can I stop withholding later?", "Yes. File a new Form W-4V anytime.",
      ("If you've set up withholding with Form W-4V, can you change it? Yes. You can change or stop it at any time "
       "by filing a new form."), "Changing withholding"),
], [F("$24,000", "p915", note="example"), F("$20,000", "p915", note="example"), F("$12,000", "p915", note="half of 24,000")])

extend(29, [
    {"type": "checklist", "chapter": "Other things you can do", "title": "ALSO IN YOUR ACCOUNT",
     "items": [I("Request a replacement card", "card"), I("Change your address", "address"),
               I("Get a benefit verification letter", "letter"), I("Start an application", "application")],
     "vo": ("You can also do a lot without calling: request a replacement Social Security card in many states, change "
            "your address, get a benefit verification letter for a landlord or a loan, and start an application.")},
    Q("Can scammers open an account in my name?", "Yes. Opening yours first helps block that.",
      ("Can someone else open an account in your name? Yes, that's a real fraud risk. Creating your own account "
       "first, with strong security, makes it much harder for anyone else to do it."), "Fraud protection"),
])

extend(30, [
    {"type": "cards", "chapter": "What the real Social Security does", "label": "THE REAL SOCIAL SECURITY…",
     "cards": [C("MAY", "Call if you have business with them", "accent", "may"), C("WILL NEVER", "Threaten or demand fast payment", "alert", "never"),
               C("WILL NEVER", "Ask for gift cards or crypto", "alert", "gift")],
     "vo": ("To be fair, the real Social Security may call you, usually if you already have business with them, like an "
            "application. But they will never threaten you, never demand immediate payment, and never ask for gift "
            "cards, crypto, or a sign-in code.")},
])
