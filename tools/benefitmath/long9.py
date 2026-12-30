from gen import F, K, Q, X, extend

extend(13, [Q("Can I get survivor benefits and keep working?", "Yes, with the earnings test before full age.",
              ("Can you keep working while getting survivor benefits? Yes. Before your full retirement age the earnings test "
               "can hold back some benefits, but the money isn't lost, because your benefit is adjusted later. Many survivors "
               "in their late fifties and early sixties keep working and claim later, when the benefit is bigger."), "Working survivors")])
extend(14, [Q("Does SSDI pay less than retirement?", "Usually about the same as your full benefit.",
              ("Does SSDI pay less than retirement? Usually it's about the same as your full retirement benefit, without the "
               "reduction for claiming early. That's one reason applying for SSDI can be better than claiming retirement early "
               "at 62 if you truly can't work."), "SSDI vs early retirement")], [F("62", "early")])
extend(16, [Q("Which one pays more?", "Usually SSDI, but it depends on work history.",
              ("Which pays more? For most people with a solid work history, SSDI pays more than SSI, and it has no asset limit. "
               "For people with little or no work history, SSI may be the only option. People with low SSDI can get both."),
              "Which pays more?")])
extend(19, [K("Ten years: count carefully", "COUNT THE 10 YEARS",
              [("STARTS", "Wedding date"), ("ENDS", "Divorce becomes final"), ("SEPARATION", "Still counts as married")],
              ("Count the ten years carefully. It runs from the wedding date to the date the divorce became final, not the date "
               "you separated. Years of separation while still legally married count. If you're close to ten years and still "
               "negotiating a divorce, it may be worth knowing exactly where that date falls."))])
extend(20, [K("Income brackets for both", "THE LINE FOR YOUR STATUS",
              [("SINGLE", "$112,000"), ("JOINT", "$224,000"), ("NEXT LINE · SINGLE", "$141,000"), ("NEXT LINE · JOINT", "$282,000")],
              ("Keep these lines handy. For single filers, the first line is $112,000 and the next is $141,000. For joint filers, "
               "the first line is $224,000 and the next is $282,000. Knowing your distance from the nearest line tells you how "
               "much room you have for a withdrawal, a conversion or a sale this year.")),
            Q("Does a home sale count?", "Only the taxable gain.",
              ("Does selling your home trigger IRMAA? Only the taxable part of the gain counts. Many homeowners can exclude a "
               "large part of the gain from tax, so check with a tax professional before you assume the worst."), "Home sale")],
       [F("$112,000", "partb27", "literal"), F("$224,000", "partb27", "literal"), F("$141,000", "partb27", "literal"),
        F("$282,000", "partb27", "literal")])
extend(21, [Q("Do high-earning years early in my career help?", "Yes, after indexing.",
              ("Do good years early in your career still help? Yes. Indexing brings old earnings up to today's wage levels, so a "
               "strong year in your thirties can still be one of your best 35."), "Early years")], [F("35", "calc")])
extend(22, [Q("What if I'm self-employed at 65?", "Your own plan usually doesn't count.",
              ("If you're self-employed with your own individual health plan, that usually isn't group coverage from current "
               "employment, so it doesn't let you delay Part B. Sign up at 65 to be safe."), "Self-employed")], [F("65", "mc_work")])
extend(23, [K("SSI in the family budget", "EXAMPLE BUDGET",
              [("SSI", "$1,029"), ("SNAP", "Food help"), ("MEDICAID", "Health costs"), ("HOUSING HELP", "If available")],
              ("Think of SSI as one part of a bigger budget. The SSI check covers basic needs up to $1,029. SNAP helps with food. "
               "Medicaid covers health costs. And local housing programs can help with rent. Applying for all of them together, "
               "with a local benefits counselor, often makes the biggest difference.")),
            Q("Will SSI go up in 2028?", "It rises with the COLA.",
              ("Will SSI go up next year? SSI rises with the same cost-of-living adjustment as Social Security, announced every "
               "October."), "Next year")], [F("$1,029", "cola27", "literal"), F("2028", "cola27")])
extend(24, [Q("Can I apply from outside the U.S.?", "Yes, with some limits.",
              ("Can you apply if you live outside the United States? Often yes, online or through the U.S. embassy, though "
               "rules vary by country. Payments can also be restricted to some countries."), "Living abroad")])
extend(25, [K("Retiree coverage questions", "ASK HR BEFORE YOU LEAVE",
              [("ELIGIBLE?", "Age and years of service"), ("COST", "What you pay"), ("AT 65", "Does it change with Medicare?")],
              ("If your employer offers retiree coverage, ask HR three questions before you leave. Am I eligible, based on my age "
               "and years of service? What will I pay each month? And what happens at 65, does the plan change or end when I'm "
               "eligible for Medicare? Get the answers in writing.")),
            Q("Can I keep my HSA?", "Yes, and spend it on premiums.",
              ("Can you use your HSA in early retirement? Yes. You can spend HSA money tax-free on qualified medical costs, and "
               "even on COBRA premiums or premiums while receiving unemployment benefits."), "HSA")], [F("65", "mc_signup", "literal")])
extend(26, [K("Hearing aid options", "HEARING AIDS · OPTIONS",
              [("OVER-THE-COUNTER", "For mild to moderate loss"), ("ADVANTAGE PLANS", "Some help"), ("VETERANS", "VA may cover")],
              ("For hearing aids, there are more options than before. Over-the-counter hearing aids are sold without a "
               "prescription for mild to moderate hearing loss, often at much lower prices. Some Advantage plans include a hearing "
               "benefit. And veterans may get hearing aids through the VA.")),
            Q("Is a yearly hearing test covered?", "Diagnostic tests can be.",
              ("Is a hearing test covered? Medicare Part B can cover diagnostic hearing exams when ordered to check a medical "
               "problem, but not routine exams just for fitting hearing aids."), "Hearing tests")])
extend(27, [Q("Is there a perfect answer?", "No. There's a best fit.",
              ("Is there one perfect strategy? No. There's a best fit for your health, savings and family. The goal isn't to "
               "squeeze out every dollar on paper. It's to make sure both of you, and especially the survivor, are secure."),
              "Perfect answer?")])
extend(28, [K("Withholding still matters", "STILL OWE SOME TAX?",
              [("FORM W-4V", "7%, 10%, 12% or 22%"), ("OR", "Quarterly estimates"), ("GOAL", "No April surprise")],
              ("Even with these strategies, you may still owe some tax. Use Form W-4V to withhold 7, 10, 12 or 22 percent of your "
               "benefit, or make quarterly estimated payments. The goal is simple: no surprise bill in April.")),
            Q("Do these strategies work for couples?", "Yes, with joint thresholds.",
              ("Do these work for married couples? Yes. Use the joint thresholds, $32,000 and $44,000, and plan withdrawals for "
               "the household."), "Couples")],
       [F("12", "w4v"), F("22", "w4v"), F("$32,000", "tax"), F("$44,000", "tax")])
extend(29, [K("What the statement shows", "YOUR STATEMENT ALSO SHOWS",
              [("DISABILITY", "Your SSDI estimate"), ("SURVIVORS", "What your family could get"), ("MEDICARE", "Whether you qualify")],
              ("Your account also shows things people overlook. An estimate of your disability benefit if you couldn't work. "
               "What your spouse and children could get as survivors. And whether you've earned enough credits for Medicare. "
               "It's a quick insurance check-up for your whole family.")),
            Q("How often should I sign in?", "At least once a year.",
              ("How often should you sign in? At least once a year, after your earnings for the previous year are posted, and "
               "anytime you get a letter or plan a big decision."), "How often?")])
extend(30, [K("Scams that target Medicare", "MEDICARE SCAMS TOO",
              [("FREE EQUIPMENT", "'Free' braces or tests"), ("NEW CARD", "'Your card is expiring'"), ("PROTECT", "Your Medicare number")],
              ("Scammers target Medicare too. Calls offering free braces, genetic tests or equipment, or claiming your Medicare "
               "card is expiring and needs your number to renew. Medicare cards don't expire that way. Protect your Medicare "
               "number like a credit card, and check your Medicare statements for services you never received.")),
            Q("Who can I call to check?", "1-800-MEDICARE or your local SMP.",
              ("Who can you call to check a suspicious Medicare call? Use 1-800-MEDICARE, or your state's Senior Medicare Patrol, "
               "which helps people spot and report Medicare fraud for free."), "Check a call")], [F("1-800", "mc_parts")])
