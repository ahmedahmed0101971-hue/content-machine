from gen import C, F, I, L, Q, video

# ---------------------------------------------------------------- 26
video(26, "what-medicare-doesnt-cover",
      title="What Medicare Doesn't Cover: 7 Gaps That Surprise Retirees",
      hook=("Medicare covers a lot, but not everything. Here are seven big gaps in Original Medicare, from dental and "
            "hearing aids to long-term care, and the common ways people fill each one."),
      bullets=["Dental, vision and hearing", "Long-term custodial care", "Care outside the U.S.",
               "The 20% with no cap, and how people fill the gaps"],
      tags=["what medicare doesn't cover", "medicare gaps", "does medicare cover dental", "does medicare cover long term care",
            "medicare hearing aids", "medicare travel abroad", "medicare coverage gaps"],
      hashtags=["#Medicare", "#Retirement", "#BenefitMath"], series="Medicare",
      thumb={"theme": "B", "chip": "MEDICARE GAPS", "hook": "NOT COVERED", "mood": "worried",
             "big": "7 GAPS", "line": "that surprise new retirees", "strip": 0, "note": "And how people fill them"},
      ticker=["Routine dental · not covered", "Most hearing aids · not covered", "Long-term custodial care · not covered",
              "Original Medicare · no out-of-pocket cap"],
      sources=["mc_cover", "mc_parts", "mc_gap"], nxt="Married? 4 Social Security Claiming Strategies for Couples",
      facts=[F("20%", "mc_parts"), F("100", "mc_cover", note="skilled nursing up to 100 days"), F("65", "mc_signup", "literal"),
             F("$292", "partb27", "literal")],
      scenes=[
          {"type": "headline", "chapter": "Medicare isn't everything", "pill": "MEDICARE GAPS",
           "lines": [L("What Medicare"), L("doesn't cover", "alert", "doesn't")],
           "sub": {"text": "7 gaps that surprise new retirees.", "color": "accent2", "cue": "7"},
           "vo": ("Medicare is great coverage, but many people assume it covers everything, and find out the hard way that "
                  "it doesn't. Here are seven big gaps in Original Medicare, and the common ways people fill them, so you "
                  "can plan before you need care.")},
          {"type": "cards", "chapter": "1 · Dental", "label": "GAP 1 · DENTAL",
           "cards": [C("NOT COVERED", "Cleanings · fillings · dentures", "alert", "cleanings"), C("FILL IT", "Dental plan or Advantage extras", "accent2", "fill")],
           "vo": ("Gap one: routine dental care. Cleanings, fillings, extractions and dentures generally aren't covered by "
                  "Original Medicare. People fill this with a standalone dental plan, a discount plan, or a Medicare "
                  "Advantage plan that includes dental.")},
          {"type": "cards", "chapter": "2 · Vision", "label": "GAP 2 · ROUTINE VISION",
           "cards": [C("NOT COVERED", "Eye exams for glasses · frames", "alert", "glasses"), C("COVERED", "Cataract surgery · some eye disease care", "accent2", "cataract")],
           "vo": ("Gap two: routine vision. Exams for glasses and contacts, and the glasses themselves, generally aren't "
                  "covered. Medical eye care is different: cataract surgery and treatment for eye diseases like glaucoma "
                  "are covered.")},
          {"type": "cards", "chapter": "3 · Hearing aids", "label": "GAP 3 · HEARING AIDS",
           "cards": [C("NOT COVERED", "Hearing aids and fittings", "alert", "hearing"), C("TIP", "Over-the-counter options now exist", "accent2", "over-the-counter")],
           "vo": ("Gap three: hearing aids and fittings for them. Original Medicare doesn't cover them. Many Advantage plans "
                  "offer some help, and lower-cost over-the-counter hearing aids are now sold without a prescription.")},
          {"type": "cards", "chapter": "4 · Long-term care", "label": "GAP 4 · LONG-TERM CARE",
           "cards": [C("NOT COVERED", "Help with bathing, dressing, eating", "alert", "bathing"), C("COVERED", "Short skilled care after a hospital stay", "accent2", "skilled"),
                     C("FILL IT", "Savings · LTC insurance · Medicaid", "accent", "Medicaid")],
           "vo": ("Gap four, the biggest one: long-term custodial care. If you need help with daily activities like bathing, "
                  "dressing or eating, in a nursing home or at home, Medicare generally doesn't pay. It covers short-term "
                  "skilled nursing after a qualifying hospital stay, up to 100 days with costs, but not ongoing custodial "
                  "care. People rely on savings, long-term care insurance, or Medicaid once their assets are low.")},
          {"type": "cards", "chapter": "5 · Travel abroad", "label": "GAP 5 · CARE OUTSIDE THE U.S.",
           "cards": [C("USUALLY NOT COVERED", "Care in other countries", "alert", "other countries"), C("FILL IT", "Some Medigap plans · travel insurance", "accent2", "travel")],
           "vo": ("Gap five: travel. Original Medicare generally doesn't cover care outside the United States. Some Medigap "
                  "plans include foreign travel emergency coverage, and travel medical insurance can fill the gap for "
                  "trips.")},
          {"type": "cards", "chapter": "6 · No out-of-pocket cap", "label": "GAP 6 · NO CAP",
           "cards": [C("ORIGINAL MEDICARE", "20% with no yearly limit", "alert", "20%"), C("FILL IT", "Medigap · or Advantage's yearly cap", "accent2", "medigap")],
           "vo": ("Gap six: there's no yearly cap on your costs in Original Medicare. After the $292 Part B deductible, "
                  "you generally pay 20%, without limit. That's the main reason people buy Medigap, or choose an "
                  "Advantage plan with an out-of-pocket maximum.")},
          {"type": "cards", "chapter": "7 · Drugs without Part D", "label": "GAP 7 · MOST PRESCRIPTIONS",
           "cards": [C("ORIGINAL A + B", "Most pharmacy drugs not covered", "alert", "pharmacy"), C("FILL IT", "Part D or Advantage with drugs", "accent2", "part D")],
           "vo": ("Gap seven: prescription drugs you pick up at the pharmacy. Parts A and B alone don't cover most of them. "
                  "You need a Part D plan, or a Medicare Advantage plan that includes drug coverage.")},
          {"type": "checklist", "chapter": "Your gap plan", "title": "YOUR GAP PLAN",
           "items": [I("Decide Medigap or Advantage", "decide"), I("Add Part D if needed", "part D"),
                     I("Budget for dental, vision, hearing", "budget"), I("Have a long-term care plan", "long-term")],
           "vo": ("Your gap plan: decide between Medigap and Advantage, add Part D if needed, budget for dental, vision and "
                  "hearing, and have a long-term care plan, even if that plan is simply knowing how Medicaid works in "
                  "your state.")},
          {"type": "outro", "kicker": "CHECK COVERAGE", "domain": "medicare.gov", "cta": "Next: strategies for couples",
           "vo": ("You can check whether any service is covered at medicare.gov. Next: four Social Security claiming "
                  "strategies for married couples.")},
      ])

# ---------------------------------------------------------------- 27
video(27, "couples-claiming-strategies",
      title="Married? 4 Social Security Claiming Strategies for Couples",
      hook=("Married couples have more Social Security choices than singles, and the right one can add tens of thousands "
            "of dollars over a lifetime. Here are four common strategies and who each one fits."),
      bullets=["Higher earner waits, lower earner claims", "Both claim at full retirement age",
               "Both delay to 70", "Both claim early, and when that makes sense"],
      tags=["social security strategies for married couples", "when should married couples claim social security",
            "spousal benefit strategy", "social security couples", "maximize social security married"],
      hashtags=["#SocialSecurity", "#Marriage", "#BenefitMath"], series="Spouses and survivors",
      thumb={"theme": "A", "chip": "MARRIED COUPLES", "hook": "WHO CLAIMS FIRST?", "mood": "thinking",
             "left": {"label": "LOWER EARNER", "value": "Claim", "sub": "earlier"},
             "right": {"label": "HIGHER EARNER", "value": "Wait", "sub": "to 70"},
             "band": "THE BIGGER CHECK SURVIVES", "note": "4 strategies · who each one fits"},
      ticker=["The survivor keeps the larger check", "Spousal benefit · up to 50% at full age", "Delayed credits · +8% a year to 70",
              "No delayed credits on spousal benefits"],
      sources=["spouse", "surv", "delay"], nxt="4 Legal Ways to Lower the Tax on Your Social Security",
      facts=[F("70", "delay"), F("50%", "spouse"), F("8%", "delay"), F("62", "early"), F("67", "fra"),
             F("$2,800", "spouse", note="example"), F("$3,472", "delay", note="124% of 2,800"), F("$1,000", "spouse", note="example"),
             F("124%", "delay"), F("$2,000", "spouse", note="example")],
      scenes=[
          {"type": "headline", "chapter": "Two checks, one plan", "pill": "MARRIED",
           "lines": [L("Two checks."), L("One plan.", "accent", "one plan")],
           "sub": {"text": "The right order can be worth a lot.", "color": "accent2", "cue": "worth"},
           "vo": ("When you're married, Social Security isn't two separate decisions. It's one plan with two checks, "
                  "spousal benefits, and a survivor benefit at the end. The right order can be worth tens of thousands "
                  "of dollars over a lifetime. Here are four common strategies and who each one fits.")},
          {"type": "headline", "chapter": "The rule behind it all", "pill": "KEY RULE",
           "lines": [L("When one spouse dies,"), L("the larger check survives", "accent2", "larger")],
           "sub": {"text": "The smaller one stops.", "color": "alert", "cue": "stops"},
           "vo": ("First, the rule that drives everything. When one spouse dies, the survivor keeps the larger of the two "
                  "checks, and the smaller one stops. So the higher earner's check is really a joint, lifetime check. "
                  "Keep that in mind for all four strategies.")},
          {"type": "cards", "chapter": "1 · Split strategy", "label": "STRATEGY 1 · SPLIT",
           "cards": [C("LOWER EARNER", "Claims at 62 to full age", "accent", "lower"), C("HIGHER EARNER", "Waits to 70", "accent2", "higher"),
                     C("FITS", "Healthy couple, some savings", "accent", "fits")],
           "vo": ("Strategy one, the split. The lower earner claims earlier, bringing in some income, while the higher "
                  "earner waits to 70 to build the biggest possible check, which also becomes the survivor benefit. "
                  "Example: if the higher earner's full benefit is $2,800, waiting to 70 makes it about $3,472. This often "
                  "fits a healthy couple with some savings.")},
          {"type": "cards", "chapter": "2 · Both at full age", "label": "STRATEGY 2 · BOTH AT FULL AGE",
           "cards": [C("BOTH", "Claim at full retirement age", "accent", "both"), C("SPOUSAL", "Full 50% available", "accent2", "50"),
                     C("FITS", "Middle-of-the-road plan", "accent", "fits")],
           "vo": ("Strategy two: both claim at full retirement age, 67 for most people now. No early reduction, and the "
                  "lower earner gets the full spousal amount, up to 50%, if it's bigger than their own. A balanced, "
                  "simple plan.")},
          {"type": "cards", "chapter": "3 · Both delay", "label": "STRATEGY 3 · BOTH TO 70",
           "cards": [C("BOTH", "Wait to 70", "accent2", "70"), C("RESULT", "Two maximum checks", "accent", "two"),
                     C("FITS", "Similar earners, long lives, savings", "accent", "similar")],
           "vo": ("Strategy three: both wait to 70. It works best when both have similar earnings, good health, and enough "
                  "savings to bridge the gap. Note: if one spouse would mainly receive a spousal benefit, waiting past full "
                  "retirement age doesn't increase it.")},
          {"type": "cards", "chapter": "4 · Both early", "label": "STRATEGY 4 · BOTH EARLY",
           "cards": [C("BOTH", "Claim at 62", "alert", "62"), C("TRADE-OFF", "Lower checks for life", "alert", "lower"),
                     C("FITS", "Health issues or real need", "accent", "need")],
           "vo": ("Strategy four: both claim early. It means smaller checks for life and a smaller survivor benefit, but it "
                  "can be right when health is poor, when money is needed now, or when there's no other way to cover "
                  "basic bills.")},
          Q("What if one of us never worked?", "Up to 50% as a spousal benefit.",
            ("What if one spouse never worked? They can still get up to 50% of the other's full benefit at their own full "
             "retirement age, once the worker has filed. Example: if the worker's full benefit is $2,000, the spouse could "
             "get up to $1,000."), "One never worked"),
          {"type": "checklist", "chapter": "Decide together", "title": "DECIDE TOGETHER",
           "items": [I("Both get your estimates at ssa.gov", "estimates"), I("Compare ages and health honestly", "health"),
                     I("Plan for the survivor's income", "survivor")],
           "vo": ("Decide together: both of you get your estimates, talk honestly about health and family history, and plan "
                  "for the survivor's income, not just the first few years.")},
          {"type": "outro", "kicker": "GET BOTH ESTIMATES", "domain": "ssa.gov/myaccount", "cta": "Next: lower the tax on benefits",
           "vo": ("Next: four legal ways to lower the tax on your Social Security.")},
      ])

# ---------------------------------------------------------------- 28
video(28, "lower-tax-on-social-security",
      title="4 Legal Ways to Lower the Tax on Your Social Security",
      hook=("Up to 85% of Social Security can be taxable, but how much depends on your other income. Here are four legal "
            "ways retirees reduce that tax, with the rules behind each one."),
      bullets=["Control your combined income", "Use Roth money", "Qualified charitable distributions after 70½",
               "Time withdrawals and conversions"],
      tags=["how to reduce taxes on social security", "avoid tax on social security", "social security tax strategies",
            "roth ira social security", "qualified charitable distribution", "combined income"],
      hashtags=["#Taxes", "#SocialSecurity", "#BenefitMath"], series="Taxes",
      thumb={"theme": "C", "chip": "TAXES ON SOCIAL SECURITY", "hook": "PAY LESS TAX", "hl": "LESS", "mood": "happy",
             "bar": 60, "bar_label": "KEEP MORE", "line": "4 legal ways retirees use", "cta": "SEE ALL 4"},
      ticker=["Combined income decides the tax", "Qualified Roth withdrawals don't count", "QCDs from age 70½",
              "Thresholds · $25,000 single · $32,000 joint"],
      sources=["tax", "p915"], nxt="my Social Security Account: Set It Up in 10 Minutes",
      facts=[F("85%", "tax"), F("70", "p915"), F("$25,000", "tax"), F("$32,000", "tax"), F("$34,000", "tax"), F("$44,000", "tax"),
             F("50%", "tax"), F("401(k)", "p915"), F("63", "partb27", note="IRMAA 2-year lookback from 65")],
      scenes=[
          {"type": "headline", "chapter": "It's about combined income", "pill": "TAXES",
           "lines": [L("Pay less tax on"), L("Social Security", "accent", "Social Security")],
           "sub": {"text": "4 legal ways retirees use.", "color": "accent2", "cue": "4"},
           "vo": ("Up to 85% of your Social Security can be taxable, but only if your other income pushes you over the "
                  "thresholds. That means you have more control than you think. Here are four legal ways retirees lower "
                  "the tax on their benefits.")},
          {"type": "cards", "chapter": "The thresholds again", "label": "COMBINED INCOME THRESHOLDS",
           "cards": [C("SINGLE", "$25,000 · $34,000", "accent", "single"), C("JOINT", "$32,000 · $44,000", "accent2", "joint")],
           "vo": ("Quick reminder: combined income is your adjusted gross income, plus tax-exempt interest, plus half your "
                  "benefits. Single filers start paying tax on benefits above $25,000, and up to 85% above $34,000. "
                  "Joint filers: $32,000 and $44,000. Every strategy here is about keeping combined income lower.")},
          {"type": "cards", "chapter": "1 · Use Roth money", "label": "WAY 1 · ROTH WITHDRAWALS",
           "cards": [C("WHY", "Qualified Roth withdrawals aren't counted", "accent2", "aren't counted"), C("USE FOR", "Big expenses", "accent", "big")],
           "vo": ("Way one: use Roth money. Qualified withdrawals from a Roth IRA or Roth 401k aren't part of combined "
                  "income. Paying for a new roof or car from Roth savings, instead of a traditional IRA, can keep more of "
                  "your Social Security tax-free.")},
          {"type": "cards", "chapter": "2 · Give from your IRA", "label": "WAY 2 · QUALIFIED CHARITABLE DISTRIBUTIONS",
           "cards": [C("AGE", "70½ or older", "accent", "70"), C("HOW", "IRA pays the charity directly", "accent2", "directly"),
                     C("RESULT", "Not counted in your income", "accent", "not counted")],
           "vo": ("Way two: if you give to charity and you're 70 and a half or older, a qualified charitable distribution "
                  "sends money straight from your IRA to the charity. It isn't included in your income, and it can count "
                  "toward required withdrawals.")},
          {"type": "cards", "chapter": "3 · Smooth your withdrawals", "label": "WAY 3 · SMOOTH WITHDRAWALS",
           "cards": [C("AVOID", "One huge withdrawal year", "alert", "huge"), C("DO", "Spread it over several years", "accent2", "spread")],
           "vo": ("Way three: smooth your withdrawals. A single large IRA withdrawal can push you over a threshold for that "
                  "year. Spreading withdrawals across years can keep combined income steadier and lower.")},
          {"type": "cards", "chapter": "4 · Convert before claiming", "label": "WAY 4 · ROTH CONVERSIONS EARLY",
           "cards": [C("WHEN", "Before Social Security starts", "accent", "before"), C("WHY", "Lower taxable IRA later", "accent2", "later")],
           "vo": ("Way four: Roth conversions in the years after you retire but before you claim Social Security. You pay "
                  "tax on the conversion then, often at a low rate, and later your IRA withdrawals, and your taxable "
                  "Social Security, can be smaller. Watch Medicare premium brackets if you're 63 or older.")},
          {"type": "headline", "chapter": "Get help", "pill": "TIP",
           "lines": [L("Run it with"), L("a tax professional", "accent", "tax")],
           "sub": {"text": "Small timing changes can make a big difference.", "color": "accent2", "cue": "timing"},
           "vo": ("These moves interact with tax brackets and Medicare premiums, so run them past a tax professional or "
                  "free IRS-sponsored help, like the VITA and TCE programs for older adults.")},
          {"type": "outro", "kicker": "OFFICIAL WORKSHEET", "domain": "irs.gov/pub915", "cta": "Next: set up your account",
           "vo": ("Next: how to set up your my Social Security account in about 10 minutes.")},
      ])

# ---------------------------------------------------------------- 29
video(29, "my-social-security-account",
      title="my Social Security Account: Set It Up in 10 Minutes (And What to Check)",
      hook=("Your my Social Security account shows your benefit estimates, your full earnings record, your COLA notice "
            "and more. Here's how to create it safely and the five things to check once you're in."),
      bullets=["Why everyone should have an account", "How to sign up with Login.gov or ID.me",
               "Five things to check inside", "How to keep it safe"],
      tags=["my social security account", "create my social security account", "ssa.gov my account", "login.gov social security",
            "social security statement", "social security benefit estimate"],
      hashtags=["#SocialSecurity", "#HowTo", "#BenefitMath"], series="How to",
      thumb={"theme": "B", "chip": "HOW TO", "hook": "SET IT UP TODAY", "mood": "happy",
             "big": "10 MIN", "line": "to see your real numbers", "strip": 0, "note": "Free at ssa.gov/myaccount"},
      ticker=["Sign in with Login.gov or ID.me", "Check your earnings record", "See estimates from 62 to 70",
              "Turn on extra security"],
      sources=["acct"], nxt="Social Security Scams: 5 Red Flags to Spot Right Away",
      facts=[F("10", "acct"), F("62", "early"), F("70", "delay"), F("18", "acct"), F("1099", "acct")],
      scenes=[
          {"type": "headline", "chapter": "Your numbers in one place", "pill": "MY SOCIAL SECURITY",
           "lines": [L("Stop guessing."), L("See your real numbers", "accent", "real")],
           "sub": {"text": "Free. About 10 minutes.", "color": "accent2", "cue": "free"},
           "vo": ("Every number we talk about on this channel is a general example. Your real numbers are in one free place: "
                  "your my Social Security account. It takes about 10 minutes to set up. Here's how to create it safely, "
                  "and five things to check once you're in.")},
          {"type": "checklist", "chapter": "How to sign up", "title": "SIGN UP",
           "items": [I("Go to ssa.gov/myaccount", "go"), I("Choose Login.gov or ID.me", "Login.gov"),
                     I("Verify your identity", "verify"), I("Link it to your Social Security record", "link")],
           "vo": ("To sign up, type ssa.gov slash myaccount yourself into your browser, never through a link in a text or "
                  "email. Choose Login.gov or ID.me to create your sign-in, verify your identity with a photo ID, and link "
                  "it to your Social Security record. You must be at least 18 and have a U.S. mailing address.")},
          {"type": "cards", "chapter": "Check 1 · Your estimates", "label": "CHECK 1 · ESTIMATES",
           "cards": [C("SEE", "Your benefit at every age 62 to 70", "accent", "every age"), C("USE", "To choose when to claim", "accent2", "choose")],
           "vo": ("Check one: your benefit estimates at every age from 62 to 70. This is the single most useful page for "
                  "deciding when to claim.")},
          {"type": "cards", "chapter": "Check 2 · Earnings record", "label": "CHECK 2 · EARNINGS RECORD",
           "cards": [C("LOOK FOR", "Missing or wrong years", "alert", "missing"), C("FIX", "With W-2s or tax returns", "accent2", "fix")],
           "vo": ("Check two: your earnings record, year by year. Look for missing years or numbers that look wrong. Your "
                  "benefit is based on these, so an error costs you every month for life.")},
          {"type": "cards", "chapter": "Checks 3 to 5", "label": "CHECKS 3 · 4 · 5",
           "cards": [C("COLA NOTICE", "Your new yearly amount", "accent", "COLA"), C("1099 FORM", "For your tax return", "accent2", "1099"),
                     C("DIRECT DEPOSIT", "Correct bank details", "accent", "deposit")],
           "vo": ("Checks three to five, if you already get benefits: your COLA notice with your new amount each year, your "
                  "SSA-1099 tax form for filing your return, and your direct deposit details, to make sure they're "
                  "correct.")},
          {"type": "checklist", "chapter": "Keep it safe", "title": "KEEP IT SAFE",
           "items": [I("Use a strong, unique password", "password"), I("Turn on two-step verification", "two-step"),
                     I("Never share sign-in codes", "codes"), I("Watch for change alerts", "alerts")],
           "vo": ("Keep it safe: use a strong, unique password, keep two-step verification on, never share a sign-in code with "
                  "anyone, even someone who claims to be from Social Security, and pay attention to any alert about changes "
                  "you didn't make.")},
          Q("Does creating an account mean I'm applying?", "No. It just lets you see your information.",
            ("Does creating an account start your benefits or count as applying? No. It just gives you access to your "
             "information. You decide separately when to apply."), "Am I applying?"),
          {"type": "outro", "kicker": "CREATE YOURS", "domain": "ssa.gov/myaccount", "cta": "Next: 5 scam red flags",
           "vo": ("Create yours at ssa.gov slash myaccount. Next: Social Security scams, and five red flags to spot right away.")},
      ])

# ---------------------------------------------------------------- 30
video(30, "social-security-scams-red-flags",
      title="Social Security Scams: 5 Red Flags to Spot Right Away",
      hook=("Scammers pretend to be Social Security to steal money and personal information. Here are five red flags "
            "that give them away, what the real Social Security will never do, and where to report a scam."),
      bullets=["Threats of arrest or a suspended number", "Demands for gift cards, crypto or wire transfers",
               "Requests for sign-in codes", "Fake letters, badges and caller ID", "Where to report"],
      tags=["social security scam", "social security scam calls", "ssa scam", "how to spot a scam", "senior scams",
            "report social security scam", "social security impersonation"],
      hashtags=["#ScamAlert", "#SocialSecurity", "#BenefitMath"], series="Protect yourself",
      thumb={"theme": "B", "chip": "SCAM ALERT", "hook": "HANG UP IF…", "mood": "worried",
             "big": "5 RED FLAGS", "line": "that give a scammer away", "strip": 0, "note": "Real Social Security never asks for gift cards"},
      ticker=["Social Security won't threaten arrest", "Never pays with gift cards or crypto", "Never asks for sign-in codes",
              "Report at oig.ssa.gov"],
      sources=["scam"], nxt="Social Security at 62 vs 67 vs 70: The Real Math",
      facts=[F("5", "scam"), F("62", "early"), F("67", "fra"), F("70", "delay")],
      scenes=[
          {"type": "headline", "chapter": "Scammers pose as Social Security", "pill": "SCAM ALERT",
           "lines": [L("That call isn't"), L("Social Security", "alert", "isn't")],
           "sub": {"text": "5 red flags that give it away.", "color": "accent2", "cue": "5"},
           "vo": ("Scammers pretend to be Social Security every single day, by phone, text, email and even letters. They "
                  "sound official, and they're good at creating panic. Here are five red flags that give them away, so "
                  "you can hang up with confidence, and share this with someone you love.")},
          {"type": "cards", "chapter": "1 · Threats", "label": "RED FLAG 1 · THREATS",
           "cards": [C("THEY SAY", "Your number is suspended · you'll be arrested", "alert", "suspended"), C("TRUTH", "Social Security doesn't threaten", "accent2", "truth")],
           "vo": ("Red flag one: threats. They say your Social Security number has been suspended, or that police will "
                  "arrest you unless you act now. Real Social Security doesn't suspend numbers this way and doesn't "
                  "threaten arrest.")},
          {"type": "cards", "chapter": "2 · Strange payments", "label": "RED FLAG 2 · STRANGE PAYMENT",
           "cards": [C("THEY WANT", "Gift cards · crypto · wire · cash by mail", "alert", "gift cards"), C("TRUTH", "Never how real agencies collect", "accent2", "never")],
           "vo": ("Red flag two: they want payment by gift card, cryptocurrency, wire transfer, a payment app, or cash in the "
                  "mail. No real government agency collects money that way. This alone means it's a scam.")},
          {"type": "cards", "chapter": "3 · Codes and personal info", "label": "RED FLAG 3 · CODES AND INFO",
           "cards": [C("THEY ASK", "For your sign-in code or full number", "alert", "code"), C("TRUTH", "Never share a code with anyone", "accent2", "never share")],
           "vo": ("Red flag three: they ask for a sign-in code sent to your phone, your full Social Security number, or bank "
                  "details. A sign-in code is the key to your account. Never read it to anyone.")},
          {"type": "cards", "chapter": "4 · Fake proof", "label": "RED FLAG 4 · FAKE PROOF",
           "cards": [C("THEY SEND", "Badge photos · official-looking letters", "alert", "badge"), C("CALLER ID", "Can be faked", "alert", "faked")],
           "vo": ("Red flag four: fake proof. They text a photo of a badge, send an official-looking letter, or call from a "
                  "number that shows Social Security on caller ID. All of these can be faked easily.")},
          {"type": "cards", "chapter": "5 · Pressure and secrecy", "label": "RED FLAG 5 · PRESSURE",
           "cards": [C("THEY SAY", "Act now · don't tell anyone", "alert", "act now"), C("TRUTH", "Real problems can wait for you to check", "accent2", "wait")],
           "vo": ("Red flag five: pressure and secrecy. They demand you act immediately, stay on the line, and tell no one, "
                  "not even family or your bank. Real problems can wait while you hang up and check.")},
          {"type": "checklist", "chapter": "What to do", "title": "IF YOU GET ONE",
           "items": [I("Hang up or don't reply", "hang up"), I("Call Social Security at the number on ssa.gov", "number"),
                     I("Report it at oig.ssa.gov", "report"), I("Paid already? Call your bank now", "bank")],
           "vo": ("If you get one: hang up, or don't reply. If you're worried, look up the official number on ssa.gov yourself "
                  "and call. Report the scam at oig.ssa.gov. And if you already paid or shared information, call your bank "
                  "or card company right away and consider a credit freeze.")},
          {"type": "headline", "chapter": "Share this", "pill": "PROTECT FAMILY",
           "lines": [L("Share this with"), L("someone you love", "accent2", "love")],
           "sub": {"text": "Scammers target older adults most.", "color": "accent", "cue": "target"},
           "vo": ("Scammers target older adults most of all. Sharing this video with a parent or grandparent might be the "
                  "most valuable thing you do today.")},
          {"type": "outro", "kicker": "REPORT SCAMS", "domain": "oig.ssa.gov", "cta": "Start from video 1",
           "vo": ("That completes our first series. If you're new here, start with video one: 62 versus 67 versus 70, the "
                  "real math. Subscribe to Benefit Math for clear, accurate answers every week.")},
      ])
