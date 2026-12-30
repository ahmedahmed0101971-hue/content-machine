from gen import F, K, Q, X, extend, photo

# 09 · Advantage vs Medigap  (+~650)
extend(9, [
    K("Two people, two choices", "EXAMPLES",
      [("TOM · 66", "Healthy, local doctors in network"), ("CHOICE", "Advantage plan"), ("ANN · 66", "Heart condition, travels a lot"),
       ("CHOICE", "Medigap + Part D")],
      ("Two examples, not real people. Tom is 66, healthy, rarely sees a doctor, and all his doctors are in a local "
       "Advantage plan's network. For Tom, a low-premium Advantage plan with a reasonable out-of-pocket limit can make "
       "sense, and he likes the dental benefit. Ann is also 66, but she has a heart condition, sees specialists at a major "
       "hospital, and spends winters in another state. For Ann, Original Medicare with a Medigap plan and a separate drug "
       "plan gives her freedom to see any specialist who accepts Medicare, anywhere, with predictable bills. Same age, "
       "different needs, different right answers.")),
    X("Questions to ask before you choose", "ASK BEFORE YOU CHOOSE",
      ["Are my doctors and hospital in the network?", "Are my prescriptions covered, at what cost?", "What's the yearly out-of-pocket limit?",
       "Do I need prior approval for common care?", "What happens when I travel?"],
      ("Before you choose, ask these five questions. Are my doctors and my preferred hospital in the plan's network? Are my "
       "prescriptions on the plan's drug list, and what will they cost? What is the plan's yearly out-of-pocket limit? Do "
       "common services need prior approval? And what happens when I travel? With Medigap, most of these questions don't "
       "apply, but you'll compare premiums instead. Write the answers down for each option and the choice becomes much "
       "clearer.")),
    K("Comparing Medigap plans", "POPULAR MEDIGAP PLANS",
      [("PLAN G", "Covers almost everything but the Part B deductible"), ("PLAN N", "Lower premium · small copays"),
       ("SAME LETTER", "Same benefits at every company")],
      ("If you go the Medigap route, here's something that makes shopping easier. Medigap plans are standardized by letter. "
       "A Plan G from one company has the same benefits as a Plan G from any other company. The only differences are price "
       "and customer service. Plan G covers nearly all gaps except the Part B deductible. Plan N usually has a lower "
       "premium but small copays for some visits. So compare prices for the same letter, not the brochures.")),
    Q("Do Advantage plans really cost $0?", "Some have no extra premium, but you still pay Part B.",
      ("Are $0 premium Advantage plans really free? Some plans charge no premium beyond Part B, but you still pay your Part "
       "B premium, and you pay copays and coinsurance when you use care, up to the plan's yearly limit. Zero premium is not "
       "zero cost. Look at the out-of-pocket maximum to see your worst-case year."), "$0 plans"),
    K("Watch out for marketing", "TV ADS AND CALLS",
      [("ADS", "Promise 'extra benefits'"), ("REALITY", "Benefits vary by ZIP code"), ("SAFE SOURCES", "Medicare Plan Finder · SHIP")],
      ("A word about marketing. You'll see a lot of TV ads and get calls promising extra benefits or money back. Benefits "
       "vary by plan and ZIP code, and some ads are misleading. Use Medicare's official Plan Finder and your state's free "
       "SHIP counselors to check what's really available where you live. And never give your Medicare number to someone "
       "who calls you out of the blue.")),
    X("Your decision checklist", "YOUR DECISION",
      ["List your doctors and prescriptions", "Compare 2–3 Advantage plans", "Price Medigap Plan G and N", "Decide before Part B starts"],
      ("Your decision checklist. List your doctors and prescriptions. Compare two or three Advantage plans in your area. Get "
       "prices for Medigap Plan G and Plan N plus a drug plan. Then decide, ideally before your Part B starts, so you can "
       "use your six-month Medigap window if you want it.")),
], [F("66", "mc_ma", note="example age")])

# 10 · Spousal  (+~700)
extend(10, [
    K("A complete couple example", "EXAMPLE · BOB AND LINDA",
      [("BOB'S FULL BENEFIT", "$2,600"), ("LINDA'S OWN", "$700"), ("HALF OF BOB'S", "$1,300"), ("LINDA AT FULL AGE", "$1,300 total")],
      ("Let's walk through a complete example. These are example numbers. Bob's full benefit is $2,600. Linda worked part-time "
       "for years and her own full benefit is $700. Half of Bob's is $1,300, which is bigger, so at her full retirement age "
       "Linda would get her own $700 plus a $600 spousal top-up, for $1,300 total. If Linda claims at 62, both parts are "
       "reduced, and she'd get noticeably less for life. If Bob waits until 70, his check grows, but Linda's spousal amount "
       "stays based on his full benefit of $2,600.")),
    K("How the early reduction works", "SPOUSAL AT 62 · FULL AGE 67",
      [("FULL SPOUSAL", "50% of worker's full benefit"), ("AT 62", "About 32.5%"), ("REDUCTION", "25/36 of 1% a month, then 5/12")],
      ("How is the spousal benefit reduced when you claim early? It drops by 25/36 of 1% for each of the first 36 months "
       "before full retirement age, and 5/12 of 1% for each month beyond that. With a full retirement age of 67, claiming at "
       "62 leaves you about 32.5% of the worker's full benefit instead of 50%. That's a 35% cut to the spousal benefit, and "
       "it's permanent.")),
    Q("Can I get a spousal benefit if my spouse is still working?", "Yes, if they've filed.",
      ("Can you get spousal benefits while your spouse keeps working? Yes, as long as your spouse has filed for benefits. "
       "But if your spouse is under full retirement age and earns over the limit, the earnings test can withhold benefits on "
       "their record, including yours."), "Spouse still working"),
    K("Same-sex couples", "ALL MARRIED COUPLES",
      [("RULES", "Same for every married couple"), ("MARRIED ABROAD?", "Valid marriages count"), ("CIVIL UNIONS", "Sometimes count")],
      ("Do these rules apply to every married couple? Yes. Since 2015, all legal marriages are recognized the same way for "
       "Social Security. Marriages performed in other countries generally count if they were valid where they took place, "
       "and some civil unions and domestic partnerships can count too, depending on state law. If you're unsure, ask Social "
       "Security to check your situation.")),
    X("Common spousal mistakes", "AVOID THESE",
      ["Waiting past full age for a spousal-only benefit", "Assuming you get both checks in full", "Forgetting deemed filing",
       "Not checking a 10-year past marriage"],
      ("Four common spousal mistakes. Waiting past full retirement age for a spousal-only benefit, which doesn't grow. "
       "Assuming you'll get your own benefit plus a full 50% on top. Forgetting that deemed filing means you're considered "
       "for both at once. And not checking an earlier marriage that lasted ten years or more, which might pay more than "
       "your current spouse's record.")),
    K("What to do next", "NEXT STEPS",
      [("BOTH OF YOU", "Get your estimates"), ("COMPARE", "Own vs half of spouse's"), ("ASK", "Social Security to confirm")],
      ("Next steps: both of you get your estimates from my Social Security. Compare your own full benefit with half of your "
       "spouse's full benefit. If half of your spouse's is bigger, you'll likely get a top-up. And before you file, ask "
       "Social Security to confirm the amounts at your planned ages, so there are no surprises.")),
], [F("$2,600", "spouse", note="example"), F("$700", "spouse", note="example"), F("$1,300", "spouse", note="50% of 2,600"),
    F("$600", "spouse", note="1,300 - 700"), F("36", "spouse"), F("2015", "spouse"), F("70", "delay")])

# 11 · Full retirement age  (+~650)
extend(11, [
    K("Every age from 62 to 70", "FULL AGE 67 · % OF FULL BENEFIT",
      [("62", "70%"), ("64", "80%"), ("66", "93.3%"), ("67 / 70", "100% / 124%")],
      ("Here's the whole range for someone with a full retirement age of 67. At 62 you get about 70% of your full benefit. "
       "At 63, 75%. At 64, 80%. At 65, about 86.7%. At 66, about 93.3%. At 67, 100%. Then delayed credits add 8% a year: "
       "about 108% at 68, 116% at 69, and 124% at 70. Seeing the full ladder makes the trade-off much clearer than "
       "thinking only about 62 or 70.")),
    K("Why it was raised", "WHY FULL AGE WENT UP",
      [("1983", "Congress changed the law"), ("REASON", "People living longer"), ("PHASE-IN", "Over two decades")],
      ("Why did the full retirement age go up? In 1983, Congress changed the law because people were living longer and the "
       "program needed to stay balanced. Instead of cutting benefits for people already near retirement, they raised the "
       "age slowly over about two decades, two months at a time. That's why your exact age depends on your birth year.")),
    Q("Could the full retirement age go up again?", "Only if Congress changes the law.",
      ("Could the full retirement age rise again? It can only change if Congress passes a new law. Proposals come up from "
       "time to time, but as of now the schedule ends at 67 for anyone born in 1960 or later. Changes like this have "
       "historically been phased in slowly, years in advance."), "Will it change?"),
    K("Full age for disability and survivors", "OTHER BENEFITS AT FULL AGE",
      [("SSDI", "Becomes retirement at full age"), ("SURVIVORS", "Own full-age chart"), ("SPOUSES", "Same full age as retirement")],
      ("Full retirement age also matters for other benefits. If you get SSDI, it automatically converts to a retirement "
       "benefit at your full retirement age, usually with no change in amount. Survivors have their own full-age chart, "
       "slightly different from the retirement one. And spousal benefits use the same full retirement age as your own "
       "retirement benefit.")),
    X("Plan around your full age", "PLAN AROUND IT",
      ["62: earliest retirement benefit", "65: Medicare starts", "Full age: no earnings limit", "70: maximum benefit"],
      ("Put these four ages on one page. 62: the earliest you can claim retirement. 65: Medicare. Your full retirement age: "
       "no more earnings limit and no reduction. 70: the maximum benefit. Most good retirement plans are built around these "
       "four dates.")),
], [F("63", "early"), F("64", "early"), F("75%", "early"), F("80%", "early"), F("93.3%", "early"), F("108%", "delay"),
    F("116%", "delay"), F("68", "delay"), F("69", "delay"), F("124%", "delay"), F("8%", "delay")])

# 12 · Part B penalty  (+~650)
extend(12, [
    K("Penalty table", "PENALTY · EXTRA PER MONTH AT 2027 PRICES",
      [("1 YEAR LATE", "+10% · $20.94"), ("2 YEARS", "+20% · $41.88"), ("3 YEARS", "+30% · $62.82"), ("5 YEARS", "+50% · $104.70")],
      ("Here's a quick penalty table at 2027 prices. One full year late: 10%, about $20.94 more a month. Two years: 20%, "
       "$41.88. Three years: 30%, $62.82. Five years: 50%, $104.70 more every month. And because the standard premium usually "
       "rises over time, the dollar amount of the penalty grows with it.")),
    K("How the counting works", "WHAT COUNTS AS 'LATE'",
      [("CLOCK STARTS", "End of your 7-month window"), ("CLOCK STOPS", "When Part B begins"), ("ONLY FULL", "12-month periods count")],
      ("How do they count? The clock starts at the end of your initial seven-month window, and it stops when your Part B "
       "coverage begins. Only full 12-month periods count. So 23 months late is one full period, a 10% penalty, while 24 "
       "months is two. Months when you had coverage from current work don't count against you.")),
    Q("Does the penalty apply to Medicare Advantage?", "Yes. You still need Part B.",
      ("If you join Medicare Advantage, do you escape the penalty? No. You must have Part B to join an Advantage plan, so the "
       "Part B penalty applies no matter which path you choose."), "Advantage too?"),
    Q("What if I live abroad at 65?", "No special period when you return.",
      ("What if you live outside the U.S. when you turn 65? Medicare generally doesn't cover care abroad, so some people skip "
       "Part B. But when they move back, there's no special enrollment period for returning, so the penalty and the wait "
       "for General Enrollment can apply. Plan this before you move."), "Living abroad"),
    X("Avoid the penalty: checklist", "AVOID IT · CHECKLIST",
      ["Mark the end of your 7-month window", "Only delay with current-job coverage", "Get CMS-L564 when the job ends",
       "Sign up within 8 months"],
      ("Your checklist to avoid the penalty forever. Mark the end of your seven-month window on your calendar. Only delay "
       "Part B if you have coverage from current work at an employer with 20 or more employees. Get form CMS-L564 when the "
       "job or coverage ends. And sign up within eight months. Four steps, and the penalty never touches you.")),
], [F("$20.94", "mc_pen", note="10% of 209.40"), F("50%", "mc_pen"), F("$104.70", "mc_pen", note="50% of 209.40"),
    F("23", "mc_pen"), F("564", "mc_work")])

# 13 · Survivors  (+~700)
extend(13, [
    K("When the survivor has a bigger benefit", "EXAMPLE · YOUR OWN IS BIGGER",
      [("YOUR OWN", "$2,200"), ("SURVIVOR", "$1,800"), ("RESULT", "Keep your $2,200")],
      ("What if your own benefit is bigger than the survivor benefit? Then you simply keep your own. Example: your own "
       "benefit is $2,200 and the survivor benefit would be $1,800. You keep the $2,200. But here's the strategy: you might "
       "take the reduced survivor benefit early, at 60, while your own benefit grows, then switch to your own at 70 if it "
       "has become bigger. Ask Social Security to show both numbers at each age.")),
    K("If your spouse died before claiming", "SPOUSE DIED BEFORE CLAIMING",
      [("BEFORE FULL AGE", "Based on their full benefit"), ("AFTER FULL AGE", "Includes delayed credits earned"),
       ("IF THEY CLAIMED EARLY", "Floor of 82.5%")],
      ("What if your spouse died before claiming? If they died before full retirement age, the survivor benefit is based on "
       "their full benefit. If they died after full retirement age but before claiming, it includes the delayed credits they "
       "had earned up to that point. And if they claimed early, the survivor benefit is based on the reduced amount, but "
       "with a floor of 82.5% of their full benefit.")),
    Q("Was the marriage long enough?", "Usually 9 months, with exceptions.",
      ("How long must you have been married? Usually at least nine months. There are exceptions, for example if the death "
       "was accidental, or if you're the parent of the deceased's child. Divorced spouses need a marriage of at least ten "
       "years."), "Length of marriage"),
    K("Children of the worker", "CHILD SURVIVOR BENEFITS",
      [("UNDER 18", "Or 19 in high school"), ("DISABLED", "Disabled before 22"), ("AMOUNT", "Up to 75% each")],
      ("Children can be a big part of survivor benefits. Unmarried children under 18, or up to 19 if still in high school, "
       "can get up to 75% of the parent's basic benefit. Adult children disabled before 22 can also qualify. Stepchildren, "
       "adopted children and sometimes grandchildren can qualify too. There's a family maximum, usually between 150% and "
       "180% of the worker's benefit.")),
    X("Documents to gather", "GATHER THESE",
      ["Death certificate", "Marriage certificate or divorce papers", "Your and the deceased's Social Security numbers",
       "Children's birth certificates", "Bank information"],
      ("Documents to gather: the death certificate, your marriage certificate or divorce papers, your Social Security "
       "number and the deceased's, birth certificates for any children, and bank information for direct deposit. Social "
       "Security may ask for originals or certified copies, which they return.")),
    K("Plan ahead while both are alive", "PLAN AHEAD TOGETHER",
      [("HIGHER EARNER", "Consider waiting"), ("KNOW", "Both your numbers"), ("WRITE DOWN", "Where documents are")],
      ("The best time to think about survivor benefits is while both of you are alive. The higher earner can consider "
       "waiting, because that bigger check protects the survivor. Know both of your numbers, and write down where the "
       "important documents are. It's a small, loving thing that makes a terrible time a little easier.")),
], [F("$2,200", "surv", note="example"), F("$1,800", "surv", note="example"), F("22", "surv"), F("150%", "surv"), F("180%", "surv")])

# 14 · SSDI  (+~770)
extend(14, [
    K("The five-step test", "HOW SOCIAL SECURITY DECIDES",
      [("1 · WORKING?", "Above $1,770 → no"), ("2 · SEVERE?", "Limits basic work"), ("3 · LISTED?", "Matches a listing"),
       ("4–5 · WORK?", "Past work or any other work")],
      ("How does Social Security decide? It uses five steps. One: are you working above the substantial gainful activity "
       "level, $1,770 a month in 2027? If yes, you generally don't qualify. Two: is your condition severe enough to limit "
       "basic work activities? Three: does it meet or equal a condition in Social Security's medical listings? If so, "
       "you're approved. If not, four: can you still do the work you did before? And five: can you do any other kind of "
       "work, considering your age, education and experience?")),
    K("Age matters", "WHY AGE MATTERS",
      [("UNDER 50", "Must be unable to do any work"), ("50 AND OLDER", "Rules become more flexible"), ("55+", "Even more")],
      ("Age matters a lot in step five. If you're younger than 50, you generally must show you can't do any kind of work. "
       "From 50, and even more from 55, the rules consider that it's harder to switch to a new kind of job, so people with "
       "the same condition are more likely to be approved at older ages.")),
    Q("How long does a decision take?", "Several months, longer on appeal.",
      ("How long does it take? An initial decision often takes several months, and appeals can take much longer. That's why "
       "applying early and sending complete medical records matters so much. Respond quickly to every letter or request for "
       "information."), "How long?"),
    K("The appeal levels", "IF YOU'RE DENIED",
      [("1", "Reconsideration"), ("2", "Hearing with a judge"), ("3", "Appeals Council"), ("4", "Federal court")],
      ("If you're denied, there are four levels of appeal. Reconsideration, where someone new reviews your file. A hearing "
       "before an administrative law judge, where many people are approved. Then the Appeals Council, and finally federal "
       "court. Each step has a 60-day deadline, so don't wait.")),
    Q("Do I need a lawyer?", "Not required, but many people use one.",
      ("Do you need a lawyer? It's not required, but many people use a disability representative, especially at the hearing "
       "level. Their fee is limited by law, usually a percentage of back pay with a cap, and they're paid only if you win."),
      "Lawyer?"),
    X("Keep your benefits", "WHILE YOU'RE ON SSDI",
      ["Report work and income changes", "Keep seeing your doctors", "Answer review letters fast", "Use the Ticket to Work program"],
      ("Once you're approved, keep your benefits safe. Report any work or income changes. Keep seeing your doctors, since "
       "Social Security reviews cases from time to time. Answer review letters quickly. And if you want to try working, look "
       "into the free Ticket to Work program, which offers job help without risking your benefits right away.")),
], [F("50", "dib"), F("55", "dib"), F("$1,770", "cola27", "literal")])

# 15 · Wait until 70  (+~820)
extend(15, [
    K("Life expectancy reality", "HOW LONG DO RETIREES LIVE?",
      [("AT 65", "Many live into their late 80s"), ("COUPLES", "Good chance one reaches 90"), ("RISK", "Outliving savings")],
      ("Here's the reality about life expectancy. Many people who reach 65 live well into their late 80s, and for a married "
       "couple there's a good chance at least one of them reaches 90. The biggest financial risk in retirement isn't dying "
       "early. It's living a long time and running out of money. Waiting to 70 is one of the few ways to buy more guaranteed "
       "income that lasts as long as you do.")),
    K("Break-even in plain words", "67 vs 70 · BREAK-EVEN",
      [("BEFORE ≈ 82", "Claiming at 67 is ahead"), ("AFTER ≈ 83", "Waiting to 70 is ahead"), ("BY 90", "Waiting is far ahead")],
      ("Break-even in plain words. Comparing 67 with 70, the person who claimed at 67 is ahead until around 82 or 83. After "
       "that, the person who waited is ahead, and by 90 they're far ahead, and every extra year widens the gap. So the real "
       "question is: do you expect to live past your early 80s? For many healthy people, the honest answer is yes.")),
    Q("What if I die before 70?", "The money isn't lost if you're married.",
      ("What if you wait and die before 70? If you're single, you never collect. That's the real risk. But if you're "
       "married, your spouse's survivor benefit includes the delayed credits you earned, so the waiting still pays off for "
       "the family."), "Die before 70?"),
    K("Partial waiting", "YOU DON'T HAVE TO PICK 70",
      [("AT 68", "About 108%"), ("AT 69", "About 116%"), ("ANY MONTH", "Credits add up monthly")],
      ("You also don't have to pick 70 exactly. Delayed credits add up month by month, about two-thirds of 1% per month. "
       "Claiming at 68 gives about 108%, at 69 about 116%. You can pick the month that matches when your savings bridge "
       "runs out.")),
    X("A safe waiting plan", "A SAFE WAITING PLAN",
      ["Keep an emergency fund", "Bridge with IRA or work income", "Sign up for Medicare at 65", "Reassess every year"],
      ("If you decide to wait, do it safely. Keep an emergency fund. Bridge the gap with IRA withdrawals, part-time work, or "
       "other savings. Sign up for Medicare at 65 anyway. And reassess every year. If your health changes or the money gets "
       "tight, you can claim any month you want.")),
    Q("What about claiming at 70 for taxes?", "Bigger check, but plan withdrawals.",
      ("Does waiting help with taxes? It can. Spending IRA money in your 60s while you wait can lower required withdrawals "
       "later, which may reduce how much of your bigger Social Security check is taxed. A tax professional can model it for "
       "you."), "Taxes"),
], [F("65", "mc_signup", "literal"), F("90", "delay"), F("80s", "delay"), F("82", "delay"), F("83", "delay"),
    F("108%", "delay"), F("116%", "delay"), F("68", "delay"), F("69", "delay"), F("60s", "delay")])

for n, name in [(9, "doctor"), (10, "couple"), (12, "doctor"), (13, "widow"), (14, "disability")]:
    photo(n, name)
