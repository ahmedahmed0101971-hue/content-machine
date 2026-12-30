from gen import F, K, Q, X, extend, photo

# 24 · Apply online
extend(24, [
    K("Before you apply: decide your month", "PICK YOUR START MONTH",
      [("AT 62", "Smallest check, earliest"), ("FULL AGE", "100% · no earnings limit"), ("70", "Biggest check")],
      ("Before you even open the application, decide one thing: the month you want benefits to start. This is the biggest "
       "choice on the whole form, and it's permanent once payments begin, except for the narrow 12-month withdrawal option. "
       "At 62 you get the smallest check. At your full retirement age you get 100%, and the earnings limit no longer applies. "
       "At 70 you get the biggest check. Look at your estimates for each age in your account before you start, so you're "
       "choosing with real numbers and not guessing in the middle of the form.")),
    K("The month rule", "WHY THE MONTH MATTERS",
      [("PAID", "The month after it's due"), ("JANUARY BENEFIT", "Arrives in February"), ("AGE 62", "Must be 62 all month")],
      ("Here's a detail that confuses people. Social Security pays benefits the month after they're due. So a benefit for "
       "January arrives in February. And to get a benefit for a month at 62, you must be 62 for the entire month, except if "
       "your birthday is on the 1st or 2nd. So if you turn 62 on May 15th, your first possible benefit month is June, paid "
       "in July. Plan your cash flow for that gap between your last paycheck and your first deposit.")),
    K("Questions on the application", "THE APPLICATION ASKS ABOUT…",
      [("WORK", "This year and last year"), ("MARRIAGES", "Including past ones"), ("CHILDREN", "Under 18 or disabled"),
       ("MILITARY", "Service dates")],
      ("What does the application ask? Your work and earnings this year and last year, so they can apply the earnings test. "
       "All marriages, including past ones that lasted ten years or more, because they might entitle you to more. Any "
       "children under 18 or disabled, who might qualify for benefits too. And military service, which can add credits. "
       "Answer carefully. Your answers can unlock benefits you didn't know about.")),
    Q("Can I apply for my spouse?", "Each spouse applies, but you can sit together.",
      ("Can you apply for your spouse? Each person files their own application, but you can sit together and do both in "
       "one afternoon. If a spouse can't manage their own affairs, a representative payee or someone with legal authority "
       "can help, and Social Security has a process for that."), "For a spouse"),
    K("Avoid fake help sites", "ONLY USE SSA.GOV",
      [("FREE", "Applying is always free"), ("FAKE SITES", "Charge 'filing fees'"), ("TYPE IT YOURSELF", "ssa.gov")],
      ("A safety warning. Applying for Social Security is always free. Some websites look official and charge filing fees, "
       "or collect your personal information. Always type ssa.gov into your browser yourself. Never apply through a link in "
       "an email, text or ad. If a site asks for a fee to apply, close it.")),
    X("After approval", "AFTER YOU'RE APPROVED",
      ["Read your award letter carefully", "Check the amount and start date", "Note your payment day", "Keep the letter safe"],
      ("After approval, read your award letter carefully. Check the monthly amount, the start month, any Medicare deductions, "
       "and your payment day. If something looks wrong, you have 60 days to ask for a reconsideration. Keep the letter in a "
       "safe place, because banks and landlords sometimes ask for proof of income.")),
    Q("What if I'm denied or something is missing?", "They'll write and tell you what's needed.",
      ("What if something is missing? Social Security will contact you by phone or letter and tell you what they need, "
       "like a birth certificate or proof of military service. Send it quickly. Delays usually come from missing documents, "
       "not from the online form itself."), "Missing documents"),
    K("Time to finish", "HOW LONG IT TAKES",
      [("THE FORM", "15–30 minutes"), ("DECISION", "Often a few weeks"), ("APPLY", "3–4 months before start")],
      ("So how long does all this take? The form itself, about 15 to 30 minutes. A decision often takes a few weeks, "
       "sometimes longer if documents are needed. That's why applying three or four months before your chosen start month "
       "is the sweet spot.")),
], [F("62", "apply"), F("70", "delay"), F("12", "early"), F("15", "apply"), F("18", "apply"), F("60", "apply"), F("10", "spouse"),
    F("15th", "apply"), F("30", "apply")])

# 25 · Retire before 65
extend(25, [
    K("Example: retiring at 62", "EXAMPLE · RETIRE AT 62",
      [("GAP", "3 years to Medicare"), ("COBRA", "Covers up to 18 months"), ("THEN", "Marketplace until 65")],
      ("Let's map an example. You retire at 62. Medicare starts at 65, so you have a three-year gap. One common plan is COBRA "
       "for the first months, to keep the same doctors while you settle into retirement, then a Marketplace plan until "
       "Medicare. Another is going straight to a Marketplace plan if it's cheaper. The key is to plan all three years before "
       "your last day at work, not after.")),
    K("Income and tax credits", "MARKETPLACE HELP DEPENDS ON INCOME",
      [("COUNTS", "Modified adjusted gross income"), ("CONTROL IT", "Choose where you withdraw from"), ("REPORT", "Changes during the year")],
      ("Marketplace tax credits depend on your estimated income for the year, mostly your modified adjusted gross income. "
       "In early retirement, you often control that number by choosing where your money comes from: savings and Roth money "
       "usually add little or nothing, while traditional IRA withdrawals and Social Security count. Planning withdrawals "
       "carefully can lower your premiums. And report income changes during the year so your credit stays accurate.")),
    Q("Does Social Security count as income for the Marketplace?", "Yes, including the untaxed part.",
      ("Does Social Security count for Marketplace income? Yes. For Marketplace purposes, all of your Social Security "
       "benefits are generally included, even the part that isn't taxed. So claiming early can reduce your tax credits."),
      "Social Security and ACA"),
    K("Medicaid in some states", "VERY LOW INCOME?",
      [("SOME STATES", "Expanded Medicaid"), ("ASSETS", "Often not counted for adults under 65"), ("CHECK", "Your state's rules")],
      ("If your income is very low in early retirement, you might even qualify for Medicaid in states that expanded it. For "
       "most adults under 65, expansion Medicaid looks at income, not savings. Check your state's rules before assuming you "
       "won't qualify.")),
    X("Budget the gap", "BUDGET YOUR GAP YEARS",
      ["Monthly premium", "Deductible and out-of-pocket max", "Prescriptions", "Dental and vision"],
      ("Budget your gap years like a project. Monthly premiums. The deductible and the out-of-pocket maximum, which is your "
       "worst-case year. Prescription costs. And dental and vision, which most plans don't cover well. Multiply by the years "
       "until 65, and you'll know how much of your savings to set aside.")),
    K("Don't forget 65", "AT 65 · SWITCH TO MEDICARE",
      [("SIGN UP", "In your 7-month window"), ("END", "Marketplace or COBRA"), ("WARNING", "COBRA doesn't delay Part B")],
      ("And when 65 arrives, switch to Medicare during your seven-month window. End your Marketplace plan when Medicare "
       "starts. And remember: COBRA doesn't let you delay Part B without a penalty, so sign up on time even if COBRA is still "
       "running.")),
    Q("Is retiring before 65 a mistake?", "Not if you plan for health costs.",
      ("Is retiring before 65 a mistake? Not at all, if you plan. Many people do it successfully. The ones who struggle "
       "are usually those who didn't budget for health insurance. Run the numbers, choose your bridge, and you'll be fine."),
      "Is it a mistake?"),
], [F("62", "early"), F("18", "mc_work"), F("65", "mc_signup", "literal")])

# 26 · What Medicare doesn't cover
extend(26, [
    K("Long-term care costs", "WHAT LONG-TERM CARE CAN COST",
      [("HOME AIDE", "Billed by the hour"), ("ASSISTED LIVING", "Monthly fee"), ("NURSING HOME", "The highest cost")],
      ("Let's talk about the biggest gap a bit more. Long-term care can be very expensive. A home health aide is billed by "
       "the hour, assisted living usually costs a monthly fee, and a nursing home is the highest cost of all. Prices vary a "
       "lot by state. Many families pay out of savings at first, and some later turn to Medicaid when savings run low.")),
    K("Ways people prepare", "PREPARING FOR LONG-TERM CARE",
      [("LTC INSURANCE", "Best bought younger"), ("HYBRID POLICIES", "Life insurance + care"), ("SAVINGS", "A dedicated fund"),
       ("MEDICAID", "Know your state's rules")],
      ("How do people prepare? Traditional long-term care insurance, usually cheapest when bought in your 50s or early 60s. "
       "Hybrid policies that combine life insurance with care benefits. A dedicated savings fund. And knowing how Medicaid "
       "works in your state, including the look-back on gifts. Even a simple family conversation about wishes is a big step.")),
    Q("Does Medicare cover home health care?", "Some skilled care, not daily help.",
      ("Does Medicare cover care at home? It covers some part-time skilled care at home, like nursing or therapy, when you're "
       "homebound and a doctor orders it. It doesn't cover round-the-clock care or help only with daily activities like "
       "bathing."), "Home care"),
    K("Dental options", "DENTAL · YOUR OPTIONS",
      [("STANDALONE PLAN", "Monthly premium"), ("DISCOUNT PLAN", "Lower prices, not insurance"), ("ADVANTAGE EXTRA", "Check the limits")],
      ("For dental, compare three options. A standalone dental insurance plan with a monthly premium, often with waiting "
       "periods for major work. A dental discount plan, which isn't insurance but lowers prices. Or the dental benefit in an "
       "Advantage plan, where you should check the yearly dollar limit, because it can be low.")),
    K("Foot, chiropractic and more", "OTHER SURPRISE GAPS",
      [("ROUTINE FOOT CARE", "Usually not covered"), ("COSMETIC SURGERY", "Not covered"), ("CHIROPRACTIC", "Only limited care")],
      ("A few smaller surprises. Routine foot care, like nail trimming, usually isn't covered unless you have a condition "
       "like diabetes that makes it medically necessary. Cosmetic surgery isn't covered. And chiropractic care is limited to "
       "certain spinal treatments. When in doubt, ask before the visit.")),
    X("Check before you get care", "CHECK BEFORE CARE",
      ["Ask: is this covered by Medicare?", "Ask for the cost in writing", "Watch for an ABN notice", "Use Medicare's coverage tool"],
      ("Before any non-routine care, ask whether it's covered and what you'll pay. If a provider thinks Medicare won't pay, "
       "they may ask you to sign a form called an Advance Beneficiary Notice. Read it, because it means you could owe the "
       "bill. Medicare's website also has a tool to check coverage for specific services.")),
    Q("Which gap matters most?", "Long-term care, by far.",
      ("Which gap matters most? For most families, long-term care, by far, because it can last years. The others matter, "
       "but they're more predictable. If you plan for one thing after this video, plan for that."), "The biggest gap"),
], [F("50s", "mc_cover"), F("60s", "mc_cover")])

# 27 · Couples strategies
extend(27, [
    K("The numbers for strategy 1", "EXAMPLE · SPLIT STRATEGY",
      [("HER FULL BENEFIT", "$1,200 → $840 at 62"), ("HIS FULL BENEFIT", "$2,800 → $3,472 at 70"),
       ("SURVIVOR GETS", "$3,472 for life")],
      ("Let's put numbers on the split strategy. She has a full benefit of $1,200 and claims at 62, getting about $840. He has a "
       "full benefit of $2,800 and waits until 70, getting about $3,472. If he dies first, she steps up to his $3,472 for the "
       "rest of her life. If she dies first, he keeps his own $3,472. Either way, the bigger check survives, and it's as big "
       "as it can be.")),
    K("Couples with similar earnings", "SIMILAR EARNERS",
      [("BOTH", "About $2,000"), ("SURVIVOR", "Keeps one check"), ("WAITING", "Helps the survivor less")],
      ("What if you both earn about the same, say $2,000 each? Then the survivor keeps one $2,000-ish check either way, and "
       "the survivor protection from delaying is smaller. In that case the decision depends more on each person's own health, "
       "savings and plans.")),
    Q("What if we have a big age difference?", "The older higher earner waiting helps most.",
      ("With a big age difference, timing matters even more. If the older spouse is the higher earner, waiting protects a "
       "younger spouse who might be a survivor for decades. If the younger spouse is the higher earner, there's often more "
       "flexibility."), "Age gap"),
    K("Health changes the plan", "HEALTH CHANGES EVERYTHING",
      [("HIGHER EARNER UNWELL", "Waiting still helps the survivor"), ("BOTH UNWELL", "Earlier often wins"), ("REVIEW", "Every year")],
      ("Health changes the plan. If the higher earner has health problems, waiting can still make sense, because it raises "
       "the survivor's check. If both spouses have serious health issues, claiming earlier often comes out ahead. Review the "
       "plan every year as things change.")),
    X("Mistakes couples make", "COUPLE MISTAKES",
      ["Each deciding separately", "Higher earner claiming at 62 by default", "Forgetting the survivor", "Ignoring taxes and Medicare"],
      ("Common couple mistakes. Deciding separately without looking at the joint picture. The higher earner claiming at 62 "
       "just by default. Forgetting about the survivor benefit. And ignoring how the timing affects taxes and Medicare "
       "premiums. A one-hour conversation with real numbers solves most of these.")),
    Q("Can we change our minds?", "Within 12 months, with repayment.",
      ("Can you change your mind? Within 12 months of claiming, you can withdraw and repay. After full retirement age, you "
       "can suspend to earn credits. Otherwise, the decision is mostly permanent, so take your time."), "Changing course"),
], [F("$1,200", "spouse", note="example"), F("$840", "early", note="70% of 1,200"), F("$2,800", "spouse", note="example"),
    F("$3,472", "delay", note="124% of 2,800"), F("12", "early")])

# 28 · Lower the tax
extend(28, [
    K("Strategy 4 in numbers", "EXAMPLE · ROTH CONVERSIONS AT 64–66",
      [("CONVERT", "Part of IRA each year"), ("TAX NOW", "At a lower bracket"), ("LATER", "Smaller IRA withdrawals")],
      ("Here's how strategy four can look. A couple retires at 64 and plans to claim Social Security at 67. In the years "
       "between, their income is low, so they convert part of their traditional IRA to a Roth each year, paying tax at a "
       "lower bracket. Later, their required withdrawals are smaller, and their Roth withdrawals don't count toward combined "
       "income, so less of their Social Security is taxed.")),
    K("Required withdrawals", "REQUIRED MINIMUM DISTRIBUTIONS",
      [("STARTS", "Age 73 for many"), ("RAISES", "Combined income"), ("PLAN", "Withdraw some earlier")],
      ("Required minimum distributions can push combined income up later. For many people they start at 73, and they can be "
       "large if your IRA has grown. Taking some IRA money earlier, before Social Security starts, can smooth your income "
       "over the years and reduce the tax on your benefits later.")),
    Q("Does moving to another state help?", "Only for state tax.",
      ("Does moving help? It can lower state taxes, since most states don't tax Social Security. But the federal rules are "
       "the same everywhere."), "Moving states"),
    K("Investments that help", "INVESTMENT CHOICES",
      [("MUNICIPAL BONDS", "Still count for this test"), ("TAX-MANAGED FUNDS", "Fewer taxable gains"), ("HSA MONEY", "Tax-free for medical")],
      ("A surprise for many: tax-exempt municipal bond interest still counts in combined income for this test. Tax-managed "
       "funds that produce fewer taxable gains can help. And money in a health savings account can be used tax-free for "
       "medical costs without raising combined income.")),
    X("Don't make these mistakes", "AVOID",
      ["Converting too much in one year", "Ignoring Medicare IRMAA lines", "Withdrawing big sums for gifts", "Doing it without a plan"],
      ("Avoid these mistakes: converting too much in one year and jumping brackets, ignoring Medicare's IRMAA lines, taking a "
       "big withdrawal to give gifts, and doing any of this without a written plan. A tax professional can model several "
       "years at once.")),
    K("Summary", "THE 4 WAYS",
      [("1", "Use Roth money"), ("2", "Give with QCDs after 70½"), ("3", "Smooth withdrawals"), ("4", "Convert before claiming")],
      ("To sum up the four ways: use Roth money for big expenses, give to charity with qualified charitable distributions "
       "after 70 and a half, smooth your withdrawals across years, and consider Roth conversions before you claim Social "
       "Security. Legal, simple, and powerful when combined.")),
], [F("64", "p915"), F("66", "p915"), F("67", "fra"), F("73", "p915"), F("70", "p915")])

# 29 · my Social Security account
extend(29, [
    K("Reading your earnings record", "HOW TO READ YOUR RECORD",
      [("TAXED SS EARNINGS", "Counts for benefits"), ("MEDICARE EARNINGS", "Can be higher"), ("ZERO YEARS", "Check them")],
      ("When you open your earnings record, you'll see two columns for each year: earnings taxed for Social Security and "
       "earnings taxed for Medicare. The Medicare number can be higher, because there's no cap on Medicare tax. Focus on the "
       "Social Security column. Look for zeros or very low numbers in years you know you worked, and compare with your old "
       "W-2s or tax returns.")),
    K("Your estimate page", "YOUR ESTIMATE PAGE",
      [("AGES 62 TO 70", "One number per age"), ("ASSUMES", "You keep earning"), ("UPDATE", "After big changes")],
      ("Your estimate page shows a benefit for each age from 62 to 70. It assumes you keep earning about what you earn now "
       "until you claim. If you plan to stop working soon, your actual benefit may be a bit lower than the estimate. Look at it "
       "again after any big change in your work.")),
    Q("Can I see my spouse's numbers?", "Only in their own account.",
      ("Can you see your spouse's estimate in your account? No. Each person has their own account. Sit together and have "
       "each of you sign in to compare."), "Spouse's numbers"),
    K("Security settings", "STRONG SECURITY",
      [("PASSWORD", "Long and unique"), ("TWO-STEP", "Keep it on"), ("ALERTS", "Read them")],
      ("Use a long, unique password that you don't use anywhere else, ideally saved in a password manager. Keep two-step "
       "verification on. And read any email or text alert about changes to your account. If you didn't make the change, act "
       "right away by calling Social Security.")),
    X("If your identity is stolen", "IDENTITY STOLEN?",
      ["Call Social Security", "Report at IdentityTheft.gov", "Freeze your credit", "Block electronic access if needed"],
      ("If your identity is stolen: call Social Security, report it at IdentityTheft.gov, freeze your credit with the three "
       "credit bureaus, and you can ask Social Security to block electronic access to your record so no one can make changes "
       "online.")),
    K("Five-minute yearly routine", "EVERY JANUARY",
      [("CHECK", "Last year's earnings posted"), ("SAVE", "Your SSA-1099"), ("READ", "Your COLA notice")],
      ("Set a five-minute routine every January. Check that last year's earnings were posted correctly. Download your "
       "SSA-1099 for taxes if you get benefits. And read your COLA notice. Five minutes a year keeps your record accurate for "
       "life.")),
], [F("62", "early"), F("70", "delay"), F("1099", "acct")])

# 30 · Scams
extend(30, [
    K("A scam call, step by step", "HOW A SCAM CALL GOES",
      [("1", "'Your number is suspended'"), ("2", "'Press 1 to speak to an officer'"), ("3", "'Buy gift cards to fix it'")],
      ("Here's how a typical scam call goes. A recorded voice says your Social Security number has been suspended because of "
       "suspicious activity. It tells you to press 1. A friendly but urgent officer explains you'll be arrested unless you "
       "fix it today. Then they ask you to buy gift cards or send money to protect your account. Every step is designed to "
       "scare you into acting before you think.")),
    K("Text and email scams", "TEXTS AND EMAILS",
      [("LINKS", "To fake login pages"), ("ATTACHMENTS", "Fake 'statements'"), ("CHECK", "Go to ssa.gov yourself")],
      ("Scams also come by text and email. A message says your benefits will stop unless you click a link, which goes to a "
       "fake sign-in page that steals your password. Or there's an attachment claiming to be your statement. Don't click. "
       "Type ssa.gov into your browser yourself and sign in there.")),
    Q("What about letters that look official?", "Check before you call any number on them.",
      ("Some scammers mail letters that look official. Don't call the number in a suspicious letter. Look up Social "
       "Security's official number at ssa.gov and call that instead, and ask whether the letter is real."), "Fake letters"),
    K("Romance and 'benefits bonus' scams", "OTHER COMMON SCAMS",
      [("'EXTRA BENEFIT'", "Pay a fee to get more"), ("ROMANCE", "Asks for your account info"), ("FAKE HELPERS", "Charge for free services")],
      ("Watch for other versions too. Offers of an extra benefit or bonus if you pay a fee. Online romances where the new "
       "friend asks for your account or bank details. And so-called helpers who charge for things Social Security does for "
       "free. No real benefit ever requires an upfront payment.")),
    X("Protect a parent", "PROTECT A PARENT",
      ["Talk about these red flags", "Agree on a family 'check with me' rule", "Turn on bank alerts", "Put up a note by the phone"],
      ("To protect a parent or grandparent: talk through these red flags together, agree on a simple family rule that any "
       "money request gets checked with you first, turn on bank alerts, and even put a note by the phone that says: Social "
       "Security never asks for gift cards.")),
    K("If money was lost", "IF MONEY WAS LOST",
      [("BANK", "Call immediately"), ("GIFT CARD", "Call the card company"), ("REPORT", "oig.ssa.gov and the FTC")],
      ("If money was already lost, act fast. Call your bank immediately. If you paid with gift cards, call the card company "
       "right away, as some funds can be frozen. Then report the scam at oig.ssa.gov and to the Federal Trade Commission. "
       "Quick action improves the chance of stopping the money.")),
], [])

for n, name in [(24, "laptop"), (25, "doctor"), (26, "doctor"), (27, "couple"), (29, "laptop"), (30, "scam")]:
    photo(n, name)
