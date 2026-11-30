"""Blog posts: local news and community questions about crashes, injuries and insurance, answered by the attorney who
handles those cases. Tara writes; Jack reviews (his investigation background is the natural second set of eyes).
Outbound links go to official sources (statutes, SCDMV, SCDPS, DPH, SC Courts) and to the community threads where the
question is asked (Nextdoor, Reddit, nofollow). Community links come from local_data.json via local.link(). The official
URLs below were verified in research R1 to R5 (2026-09-28) and are set here because some local_data.json entries
(scdmv_reports, schp, scdoi) point at stale or generic pages.

Corrected 2026-09-29 against repo reviews RR-2 and RR-4: FR-10 return duty, I-26 county geography, dog bite reporting
to DPH, the 47-3-110 text and exceptions, minors' settlements and deadlines, helmet and eye protection rules, UIM
settlement rules under 38-77-160, stacking, the 2024 rewrite of 38-77-170, and cover captions matched to the images."""
import re

from .base import page, BY_SLUG, A, ext, img, p, ul, checks, steps, callout, answer, band, esc, table
from . import firm
from .local import cite, link, LINKS

TEL = f'<a href="tel:{firm.PHONE_E164}">{firm.PHONE}</a>'
DATE = "2026-09-16"
MODIFIED = "2026-09-29"

# Live slugs (plan.json). Planned pages that are not built yet resolve to their nearest live parent until they are.
CARP = "car-accident-attorneys-in-summerville"
MOTO = "motorcycle-accident-attorneys-in-summerville"
DOG = "dog-bite-attorneys-in-summerville"
BERK = "personal-injury-attorneys-in-berkeley-county"

# Verified official URLs (R1, R2, R3, R4, R5).
DMV_REPORTS = "https://dmv.sc.gov/vehicle-owners/collision-reports"
SCHP_TROOPS = "https://scdps.sc.gov/schp/contact/troops"
FACTBOOKS = "https://scdps.sc.gov/ohsjp/stat_services/factbooks"
SCDOT_EXIT199 = "https://info2.scdot.org/GISMapping/GISMapdl/I26_TCP_Diagrams_Public/Exit199.pdf"
CODE_15_3 = "https://www.scstatehouse.gov/code/t15c003.php"
CODE_38_77 = "https://www.scstatehouse.gov/code/t38c077.php"
CODE_47_3 = "https://www.scstatehouse.gov/code/t47c003.php"
CODE_47_5 = "https://www.scstatehouse.gov/code/t47c005.php"
CODE_56_5 = "https://www.scstatehouse.gov/code/t56c005.php"
CODE_56_9 = "https://www.scstatehouse.gov/code/t56c009.php"
CODE_62_5 = "https://www.scstatehouse.gov/code/t62c005.php"
DPH_RABIES = "https://dph.sc.gov/diseases-conditions/infectious-diseases/animal-borne-diseases/rabies"
DOI_AUTO = "https://doi.sc.gov/588/Automobile-Insurance"
CLEA = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/27029.htm"
CONCRETE = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/24773.htm"
SCCOURTS_BERKELEY = "https://www.sccourts.org/courts/courthouse-search/berkeley/"
EXIT_DIAGRAMS = ext(SCDOT_EXIT199, "SCDOT's interchange diagrams")


def src(*keys):
    out = []
    for k in keys:
        l = LINKS.get(k)
        if l:
            out.append((l["label"], l["url"], l.get("nofollow", False)))
    return out


def slugify(text):
    """A post's URL slug is its H1, lowercased, apostrophes dropped and every other run of punctuation and spaces made one
    hyphen, with every word kept (Settled 2026-10-08). Posts sit at the root, never under /blog/, which is the blog index."""
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"['’]", "", text.lower())).strip("-")


def post(**kw):
    slug = slugify(kw["h1"])
    if slug in BY_SLUG:
        raise ValueError(f"post slug {slug} is already a page")
    kw.setdefault("kind", "post")
    kw.setdefault("hub", "blog")
    kw.setdefault("date", DATE)
    kw.setdefault("modified", MODIFIED)
    kw.setdefault("cta", False)
    kw.setdefault("changefreq", "yearly")
    kw.setdefault("priority", 0.5)
    kw.setdefault("author", "tara")
    kw.setdefault("reviewer", "jack")
    return page(slug, **kw)


# ----------------------------------------------------------------------------- 1. I-26 crash report
post(hero_image="crash-on-i-26-near-summerville-who-writes-the-report-and-how-to-get-it-wrecked-sedan-on-highway-shoulder.jpg",
     hero_caption="A wrecked blue sedan with a crushed front end sits in the grass beside a highway lined with tall pines.",
     category="Car accidents",
     title="Crash on I-26 Near Summerville: Who Writes the Report, and How to Get It",
     description="After a crash on I-26 near Summerville, a Highway Patrol trooper often writes the report. What the FR-10 is, why it goes back to SCDMV within 15 days, and how to get the TR-310.",
     h1="Crash on I-26 near Summerville: who writes the report, and how to get it",
     summary="Who usually works an interstate crash, the form you must send back within 15 days, and how to get the full report from SCDMV.",
     lead="After a crash on I-26 near Summerville, the first question is often where the report is. The answer depends on which agency worked the crash.",
     body=(
         '<h2>Who works a crash on the interstate</h2>'
         f'<p>The Summerville Police Department investigates many crashes in town, and it sends people to CrashDocs for the reports it writes. On I-26 the officer is often a trooper with the {ext(SCHP_TROOPS, "South Carolina Highway Patrol")}. The Highway Patrol investigated 80,380 of South Carolina\'s 143,801 collisions in 2024, and 3,468 of Berkeley County\'s 6,536, according to the {ext(FACTBOOKS, "SCDPS Fact Book")}. If a trooper worked your crash, the Highway Patrol directs you to {ext(DMV_REPORTS, "SCDMV")} for the collision report, not to the town.</p>'
         '<h2>What you are handed at the scene</h2>'
         f'<p>At the scene of an investigated crash, the officer gives each driver or owner an insurance verification form. The Highway Patrol calls it the FR-10, its “mandatory insurance verification form.” It is not the full report. It is a form you have to send back. Under {ext(CODE_56_9, "Section 56-9-350")}, the driver or owner must return the completed and verified form to SCDMV within 15 days of the date the officer delivered it. A form that never comes back is prima facie evidence that the vehicle was uninsured.</p>'
         '<p>Keep a copy, because the SCDMV request form for the full report asks for the FR-10 number. If you lose the form, the Highway Patrol says to contact the troop office where the crash happened.</p>'
         f'<p>If no officer investigated a crash that caused injury, death or property damage of $1,000 or more, {cite("report_dmv", "Section 56-5-1270")} requires the driver or owner to send SCDMV a written report, on Form FR-309, within 15 days of the crash.</p>'
         '<h2>The full report</h2>'
         f'<p>The collision report itself is Form TR-310. SCDMV says it is more detailed than the paperwork you received the day of the collision. When an officer investigates a crash with injury, death or $1,000 or more in apparent damage, Section 56-5-1270 has the officer forward the report to SCDMV within 24 hours after finishing the investigation. SCDMV does not publish a processing time. An official copy is available only after SCDMV has received and processed the report.</p>'
         f'<p>You can request it online, at any SCDMV branch, or by mail with Form FR-50. The fee is $10 per report. {A(CARP + "/how-to-get-a-south-carolina-accident-report", "How to get a South Carolina accident report")} walks through each option. Frost Law Group can also request the 911 audio and any dash-camera or body-camera video, along with the findings of the Highway Patrol\'s Multi-disciplinary Accident Investigation Team (Troop Nine) if that team investigated the crash.</p>'
         '<h2>Which county the crash happened in</h2>'
         f'<p>It is easy to assume a crash near Summerville happened in Dorchester County. On I-26 it usually did not. {EXIT_DIAGRAMS} place Exit 194 (Jedburg Road), Exit 197 (Nexton Parkway), Exit 199 (North Main Street, US 17A) and Exit 203 (College Park Road) in Berkeley County, and Exit 205 (US 78) in Charleston County. SCDOT\'s 2024 Dorchester County traffic counts show I-26 in Dorchester only from I-95 to SC 27.</p>'
         f'<p>The county matters because each one has its own courthouse. The Berkeley County Courthouse is in Moncks Corner and the Charleston County Courthouse is on Broad Street in Charleston, and both counties sit in the Ninth Judicial Circuit. The Dorchester County Courthouse is in St. George, in the First Circuit. Which court hears a lawsuit is a venue question a lawyer checks early. The Berkeley County numbers show why this stretch draws attention. I-26 at College Park Road (113 collisions) and I-26 at Jedburg Road (103) were the county\'s two most crash-prone intersections in 2024, as recorded in the SCDPS Fact Book. {A(CARP + "/where-car-accidents-happen-in-summerville", "Where car accidents happen in Summerville")} covers the other corridors.</p>'
         '<h2>What people ask on Nextdoor and Reddit</h2>'
         f'<p>After a bad wreck, two questions tend to come up on {link("nextdoor_summerville", "Nextdoor for Summerville")} and in {link("reddit_charleston", "r/Charleston")}. “How do I get my accident report?” And “The trooper put me at fault, what now?”</p>'
         '<p>For the first, request the TR-310 from SCDMV, or ask Frost Law Group to request it. For the second, the officer\'s contributing-factor findings are an opinion formed at the roadside, not a verdict. Section 56-5-1290 says the reports required by Sections 56-5-1260 through 56-5-1280 may not be evidence of either party\'s negligence or due care at the trial of a damages case. Fault is decided on all the evidence, and video, vehicle data and witness statements can all bear on it.</p>'
         + callout("<b>Frost first:</b> call us before you talk with the other driver's insurer. No provision in South Carolina's auto insurance or claims-practices statutes requires you to give that company a recorded statement. And the FR-10 still goes back to SCDMV within 15 days.")
     ),
     sources=[("South Carolina Highway Patrol, troop coverage and report questions", SCHP_TROOPS, False),
              ("SCDMV, collision reports", DMV_REPORTS, False),
              ("SCDPS, Traffic Collision Fact Books", FACTBOOKS, False),
              ("SCDOT, I-26 Exit 199 interchange diagram", SCDOT_EXIT199, False),
              ("S.C. Code §§ 56-5-1260, 56-5-1270 and 56-5-1290 (crash reports)", CODE_56_5, False),
              ("S.C. Code § 56-9-350 (insurance verification form)", CODE_56_9, False)]
             + src("nextdoor_summerville", "reddit_charleston"),
     related=[CARP + "/how-to-get-a-south-carolina-accident-report", CARP + "/where-car-accidents-happen-in-summerville",
              BERK + "/car-accident-lawyers-in-berkeley-county"],
     faqs=[("How long does it take to get a Highway Patrol accident report in South Carolina?", "SCDMV does not publish a processing time. For a crash with injury, death or $1,000 or more in apparent damage, the officer must forward the report to SCDMV within 24 hours after finishing the investigation, and an official copy is available once SCDMV has received and processed it. The fee is $10 per report."),
           ("What do I do with the FR-10 the trooper gave me?", "Send it back. Section 56-9-350 requires the driver or owner to return the completed and verified form to SCDMV within 15 days of the date the officer delivered it. Keep a copy for your records."),
           ("What if the report says the crash was my fault?", "The officer's contributing-factor findings are an opinion, not a ruling. Fault in an injury claim is decided on all the evidence, and Section 56-5-1290 bars using the reports required by Sections 56-5-1260 through 56-5-1280 as evidence of negligence at a damages trial.")])

# ----------------------------------------------------------------------------- 2. Dog bites in the neighborhood
post(hero_image="a-dog-bite-in-a-summerville-neighborhood-what-parents-should-know-dog-barking-behind-iron-gate.jpg",
     hero_caption="A barking dog stands behind an iron gate beside a paved walkway with shrubs and fallen leaves.", category="Dog bites",
     title="A Dog Bite in a Summerville Neighborhood: What Parents Should Know",
     description="A loose dog, a child, and a neighbor who says the dog never bit before. What South Carolina's dog bite statute says, who must report the bite, who usually pays, and what to do first.",
     h1="A dog bite in a Summerville neighborhood: what parents should know",
     summary="The loose dog, the child on a bike, the neighbor who says it never bit before. What the law says, who reports the bite, and why insurance usually pays.",
     lead="Warm weather in Summerville brings more kids out on bikes and more dogs into yards. When a bite happens, the questions parents post online have answers in South Carolina law.",
     body=(
         '<h2>A familiar post</h2>'
         f'<p>Picture a post that could run on {link("nextdoor_summerville", "Nextdoor for Summerville")} or {link("nextdoor_goose_creek", "Goose Creek")}. A dog slips through a gate in a subdivision and bites a child riding past on a bicycle. The comments split between “the owner should be held responsible” and “it was an accident, the dog has never bitten anyone.” Under South Carolina\'s dog bite statute, whether the dog ever bit before is not the question.</p>'
         '<h2>South Carolina has no “first bite” rule</h2>'
         f'<p>Some people assume a dog gets one free bite. {cite("dog_bite", "Section 47-3-110")} has no such rule. When a person is bitten or attacked while in a public place or lawfully in a private place, the owner or the person keeping the dog “is liable for the damages suffered by the person bitten or otherwise attacked.” The S.C. Supreme Court has described the statute as imposing strict liability on the owner or keeper ({ext(CLEA, "Clea v. Odom")}), and nothing in it requires an earlier bite.</p>'
         f'<p>The statute has limits. It protects people in a public place or lawfully on private property, so it does not cover a trespasser. It does not apply when the person bitten “provoked or harassed the dog and that provocation was the proximate cause of the attack.” It also exempts a qualifying police dog acting on a lawful command under a written agency policy, though that exemption does not cover a bite on a bystander. A child riding a bicycle on a public street is in a public place, and whether anything the child did counts as provocation is a question of fact. {A(DOG + "/dog-bite-strict-liability-lawyers-in-summerville", "How the dog bite statute works")}.</p>'
         '<h2>Why the neighbor\'s insurance usually pays</h2>'
         f'<p>Some parents hesitate to make a claim because they like their neighbors. In the ordinary case, the owner\'s homeowner\'s or renter\'s liability insurance pays the claim, subject to that policy\'s limits and exclusions, and the neighbor usually pays nothing personally. Not making a claim can leave your family paying for your child\'s later treatment, such as scar revision years from now. {A(DOG + "/dog-bite-insurance-claim-lawyers-in-summerville", "How insurance handles a dog bite claim")}.</p>'
         '<h2>The first day</h2>'
         + steps([
             ("Get medical care.", f" For a facial wound, ask whether a plastic surgeon should close it. The treating doctor must report the bite to the county health department, now part of the {ext(DPH_RABIES, 'S.C. Department of Public Health')}, by the end of the next working day ({ext(CODE_47_5, 'Section 47-5-90')})."),
             ("Make sure the bite is reported.", " If no doctor treats the bite, the law puts the report on the parent or guardian, due to the county health department by the end of the next working day. The health department then orders the owner to quarantine the dog for at least ten days under Section 47-5-100, at the owner's home, an animal shelter or another place the notice names."),
             ("Photograph the injury on day one and every few days after.", " Photos taken over time show how the wound heals and scars."),
             ("Get the owner's name and address, and stay civil.", " You do not need to discuss fault, and you should not discuss insurance."),
             ("Do not sign a release for a quick check.", f" For a child's claim of $2,500 or less, South Carolina lets a parent settle without court approval ({ext(CODE_62_5, 'Section 62-5-433')}). A small check and a signature can end the claim before anyone knows what later treatment will cost."),
         ])
         + '<h2>What a child\'s claim can include</h2>'
         + f'<p>A child\'s claim can include emergency care, later treatment such as plastic surgery and scar revision, counseling, and the scarring itself. The statute makes the owner liable for “the damages suffered,” and what those are depends on the child\'s injuries and treatment. {A(DOG + "/child-dog-bite-injury-lawyers-in-summerville", "If your child was bitten by a dog")}.</p>'
         + '<p>The law also protects a child\'s settlement. Under Section 62-5-433, a claim worth more than $25,000 net to the child needs circuit court approval on a verified petition stating that the settlement is in the child\'s best interests. The money is then paid through a conservator or under a probate court protective order. For $25,000 or less, the circuit or probate court may approve the settlement, or a conservator may settle it without court approval. Without a conservator, the guardian or guardian ad litem must petition the court. Only a claim of $2,500 or less may be settled by a parent with no court approval and no conservator.</p>'
         + f'<p>Time limits apply too. Most injury suits must be filed within three years ({cite("sol_injury", "Section 15-3-530")}). For a child, {cite("sol_minor", "Section 15-3-40")} may extend that time, but never past one year after the child turns 18. Whether a child gains any extra time depends on the dates, so the deadline is worth checking early.</p>'
         + f'<p>For prevention, the {link("avma_dogbites", "American Veterinary Medical Association")} publishes guidance for families and dog owners.</p>'
         + callout("<b>Frost first:</b> if the owner's insurer calls and asks whether your child “did anything” to the dog, that question is aimed at the provocation exception. Decline the conversation and call us.")
     ),
     sources=[("S.C. Code § 47-3-110 (liability for dog attacks)", CODE_47_3, False),
              ("Clea v. Odom, S.C. Sup. Ct. Op. No. 27029 (2011)", CLEA, False),
              ("S.C. Code §§ 47-5-90 and 47-5-100 (bite reports and quarantine)", CODE_47_5, False),
              ("S.C. Department of Public Health, rabies and animal bites", DPH_RABIES, False),
              ("S.C. Code § 62-5-433 (settlements for minors)", CODE_62_5, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (filing deadlines)", CODE_15_3, False)]
             + src("nextdoor_summerville", "nextdoor_goose_creek", "avma_dogbites", "cdc_dogbites"),
     related=[DOG, DOG + "/child-dog-bite-injury-lawyers-in-summerville", DOG + "/dog-bite-insurance-claim-lawyers-in-summerville"],
     faqs=[("Does the dog have to have bitten someone before for the owner to be liable in South Carolina?", "No. Section 47-3-110 does not require a prior bite. The owner or keeper is liable for the damages suffered when the person bitten was in a public place or lawfully on private property, unless the person provoked or harassed the dog and that provocation was the proximate cause of the attack."),
           ("Who do I report a dog bite to in South Carolina?", "The county health department, which is now part of the S.C. Department of Public Health. A doctor who treats the bite must report it by the end of the next working day. If no doctor treats it, the bitten adult, or the parent or guardian of a bitten child, must report it by the end of the next working day (Section 47-5-90)."),
           ("Will my neighbor have to pay out of pocket?", "Usually not, if the neighbor has homeowner's or renter's liability coverage that applies. That policy responds to the claim, subject to its limits and exclusions.")])

# ----------------------------------------------------------------------------- 3. Motorcycle season and the helmet question
post(hero_image="motorcycle-season-in-the-lowcountry-the-helmet-question-and-your-claim-rider-in-helmet-on-wooded-road.jpg",
     hero_caption="A rider in a full face helmet and leather jacket rides a motorcycle down a two lane road past tall trees.", category="Motorcycle accidents",
     title="Motorcycle Season in the Lowcountry: The Helmet Question and Your Claim",
     description="After a motorcycle crash, riders ask whether not wearing a helmet hurts the claim. What South Carolina's helmet and eye protection laws say, and what they leave to the facts.",
     h1="Motorcycle season in the Lowcountry: the helmet question and your claim",
     summary="Riders 21 and over may ride without a helmet in South Carolina. What that can mean when a driver turns left in front of you.",
     lead="Motorcycle collisions in South Carolina peaked on Saturdays in 2024, according to the SCDPS Fact Book. After a crash, the helmet question tends to come up early.",
     body=(
         '<h2>The call</h2>'
         '<p>Picture this call. “A car turned left in front of me at a light. I went over the hood. I wasn\'t wearing a helmet. The adjuster says that\'s a problem.” The adjuster may well raise the helmet. South Carolina\'s statutes say less about it than many riders expect, and it helps to know what they do say before that conversation goes further.</p>'
         '<h2>What the law says</h2>'
         f'<p>Under {cite("helmet", "Section 56-5-3660")}, riders under 21, whether operating the motorcycle or riding as passengers, must wear a helmet approved by the Department of Public Safety, with a neck or chin strap and reflective material on both sides. Operators under 21 must also wear goggles or a face shield unless the motorcycle has a windscreen that meets the department\'s specifications (Sections 56-5-3670 and 56-5-3680). The eye protection rule does not apply to passengers. Riders 21 and older are not required by statute to wear a helmet. {A(MOTO + "/motorcycle-helmet-law-injury-lawyers-in-summerville", "The helmet law explained")}.</p>'
         '<h2>What insurers do with it</h2>'
         '<p>Insurers sometimes raise helmet use. They may suggest the rider shares the blame, or argue that a helmet would have made a head injury less severe. South Carolina\'s statutes set the helmet rule for riders under 21 but do not say how helmet use affects an injury claim. Whether it matters in a given case is a question of fact. It can turn on what caused the crash, which injuries the rider has, and what the medical evidence shows.</p>'
         f'<p>Fault is a separate question. South Carolina compares fault, and an injured person can recover if their own negligence is not greater than the other side\'s. A rider found more than 50 percent at fault recovers nothing, and a smaller share reduces the award by that share. {A(CARP + "/how-comparative-negligence-works-in-south-carolina", "How comparative negligence works")}.</p>'
         '<h2>The crash the numbers point to</h2>'
         f'<p>Statewide in 2024, officers recorded the other vehicle\'s driver as contributing in 56.4 percent of multi-vehicle motorcycle collisions, and the motorcycle driver in 40.4 percent, according to the {ext(FACTBOOKS, "SCDPS Fact Book")}. In Dorchester County, failure to yield the right of way was the contributing factor listed most often on crash reports that year (986), and the county counted 66 motorcyclists among its crash victims, 7 of whom died.</p>'
         f'<p>A left turn across a rider\'s path raises the yield rule. Section 56-5-2320 requires a driver turning left to yield to oncoming traffic that is in the intersection or close enough to be an immediate hazard. Section 56-5-3640 entitles a motorcycle to the full use of its lane. A violation does not automatically put all the fault on the turning driver, because South Carolina still compares fault. {A(MOTO + "/left-turn-motorcycle-accident-lawyers-in-summerville", "Left-turn motorcycle crashes")}.</p>'
         '<h2>The safety point, plainly</h2>'
         f'<p>Frost Law Group represents riders, and we still ask every rider to wear a helmet. SCDPS counted 132 motorcyclists killed on South Carolina roads in 2024, about one every 2.8 days. For more on helmets, see {link("nhtsa", "NHTSA")} and the {link("iihs_motorcycle", "Insurance Institute for Highway Safety")}. If you were not wearing one and a careless driver hurt you, talk with a lawyer before you accept an adjuster\'s view of what that means for your claim.</p>'
         + callout("<b>Frost first:</b> if an adjuster says the helmet lowers what your claim is worth, do not argue the point on the phone. Call us, and let a lawyer look at the crash and the medical records first.")
     ),
     sources=[("S.C. Code §§ 56-5-2320, 56-5-3640 and 56-5-3660 to 56-5-3700 (left turns, lane use, helmets and eye protection)", CODE_56_5, False),
              ("SCDPS, Traffic Collision Fact Books", FACTBOOKS, False)]
             + src("nhtsa", "iihs_motorcycle", "reddit_charleston"),
     related=[MOTO, MOTO + "/motorcycle-helmet-law-injury-lawyers-in-summerville", MOTO + "/left-turn-motorcycle-accident-lawyers-in-summerville"],
     faqs=[("Can the insurance company reduce my claim because I was not wearing a helmet?", "South Carolina's statutes do not answer that. They require helmets only for riders under 21 and say nothing about how helmet use affects an injury claim. Whether it matters in a given case is a question of fact, so have a lawyer review the crash and the medical records before you accept an adjuster's position."),
           ("Do motorcycle passengers in South Carolina need eye protection?", "Not under the statute. Riders and passengers under 21 must wear a helmet, but the goggles or face shield rule in Section 56-5-3670 applies only to operators under 21, and not when the motorcycle has a windscreen that meets state specifications."),
           ("Is lane-splitting legal in South Carolina?", "No. Section 56-5-3640 bars riding between lanes of traffic or between rows of vehicles. Motorcycles may ride no more than two abreast in one lane.")])

# ----------------------------------------------------------------------------- 4. Goose Creek UM
post(hero_image="hit-by-an-uninsured-driver-in-goose-creek-your-own-policy-may-be-the-answer-two-cars-after-collision.jpg",
     hero_caption="A small blue car with a crumpled hood sits jammed against a dark car as steam rises after a collision.", category="Car accidents",
     title="Hit by an Uninsured Driver in Goose Creek? Your Own Policy May Be the Answer",
     description="When the driver who hit you in Goose Creek had no insurance or too little, the UM coverage on every South Carolina policy, and any UIM coverage you carry, may pay. How it works and what to avoid.",
     h1="Hit by an uninsured driver in Goose Creek? Your own policy may be the answer",
     summary="How the uninsured motorist coverage on every South Carolina policy, and any underinsured coverage you carry, can pay when the other driver's insurance cannot.",
     lead="The other driver's insurance card was expired, or the policy was cancelled, or the driver drove off. The money for your claim may come from your own policy.",
     body=(
         '<h2>When the other driver has little or no insurance</h2>'
         f'<p>South Carolina requires every auto policy to carry liability coverage of at least $25,000 per person and $50,000 per accident for bodily injury, and $25,000 for property damage ({cite("min_liability", "Section 38-77-140")}). Some drivers carry only that minimum, and some carry nothing. When one of them hits you, the coverage that answers may be on your own policy.</p>'
         f'<p>Goose Creek is Berkeley County\'s largest municipality. SCDOT names US 52 through the city North and South Goose Creek Boulevard and US 176 St. James Avenue, and it counted about 66,900 vehicles a day in 2024 on US 52 between the Charleston County line and St. James Avenue. Across all of Berkeley County, US-52 had 653 collisions in 2024, 10 of them fatal, and US-176 had 569, according to the {ext(FACTBOOKS, "SCDPS Fact Book")}.</p>'
         '<h2>The coverage you already have</h2>'
         + steps([
             ("Uninsured motorist (UM).", f" Required on every South Carolina policy, at limits of at least 25/50/25 ({cite('um', 'Section 38-77-150')}). It pays what you are legally entitled to recover from an uninsured driver, up to your UM limits. It also covers a hit-and-run by an unknown driver when the conditions in Section 38-77-170 are met."),
             ("Underinsured motorist (UIM).", f" Optional. Insurers must offer it up to your liability limits ({cite('uim', 'Section 38-77-160')}), and you are not required to buy it. It pays when your damages exceed the at-fault driver's liability limits. Under Section 38-77-350(E), if you did not return the signed offer form within 30 days, the insurer must add UM and UIM at the same limits as your liability coverage, so the offer form is worth checking."),
             ("Stacking.", f" Stacking means combining UM or UIM coverage from more than one vehicle. Under the S.C. Supreme Court's decision in {ext(CONCRETE, 'Concrete Services v. USF&amp;G')}, only the named insured, a spouse or a relative living in the household may stack. Guests and permissive drivers may not. Section 38-77-160 also limits how much coverage can be combined. Whether stacking applies depends on the policies and the facts, so have a lawyer check before you assume it does or does not."),
         ])
         + f'<p>The full explanation, including the unknown-driver rules and how UIM claims are settled, is on {A(CARP + "/uninsured-motorist-coverage-in-south-carolina", "uninsured motorist coverage in South Carolina")}.</p>'
         '<h2>Mistakes that can hurt a UM or UIM claim</h2>'
         + ul([
             "Settling with the at-fault driver's insurer before talking to a lawyer about your UIM claim. Section 38-77-160 bars any policy clause that requires your UIM carrier's consent to that settlement, but the statute sets its own rules. Your UIM carrier must be served with the suit papers and has 30 days to appear, and when the at-fault driver's insurer pays its liability limits, the UIM carrier may take over the defense. A lawyer can walk you through those rules before you sign anything.",
             "Waiting too long to report a hit-and-run. To use UM coverage against an unknown driver, Section 38-77-170 requires a report to the police within a reasonable time under the circumstances. The claim also needs physical contact with the other vehicle, a witness other than the owner or driver of your vehicle who signs an affidavit, or, since May 2024, a recording that shows the unknown vehicle caused the crash. Save any video of the crash.",
             "Understating the injury to your own insurer. Your policy likely requires you to report the crash and cooperate. Keep in mind that in a UM or UIM suit, your own carrier is served with the papers and may defend the case in the at-fault driver's name.",
         ])
         + '<h2>Goose Creek specifics</h2>'
         + '<p>Inside the city, the Goose Creek Police Department works crashes. It investigated 1,284 collisions in 2024, according to the SCDPS Fact Book. The department keeps reports from the preceding 14 days at its office on North Goose Creek Boulevard. A report is free in person for parties the report lists as not at fault, and $5 for others. Across Berkeley County that year, the Highway Patrol investigated 3,468 of the county\'s 6,536 collisions.</p>'
         + f'<p>The at-fault driver\'s traffic ticket may be heard in Goose Creek Municipal Court, but municipal courts have no civil jurisdiction, so an injury claim is not filed there. Berkeley County\'s Court of Common Pleas sits at the {ext(SCCOURTS_BERKELEY, "Berkeley County Courthouse")}, 300-B California Avenue in Moncks Corner, in the Ninth Judicial Circuit. For more on the city, see {A(BERK + "/goose-creek-car-accident-lawyers", "car accident claims in Goose Creek")}.</p>'
         + callout("<b>Frost first:</b> before you accept a policy-limits offer from the other driver's insurer, call us. If you may have a UIM claim, the statute sets notice rules for your own carrier, and a lawyer should go over them with you first.")
     ),
     sources=[("S.C. Code §§ 38-77-140, 38-77-150, 38-77-160, 38-77-170 and 38-77-350 (minimum, UM and UIM coverage, unknown drivers, offer forms)", CODE_38_77, False),
              ("S.C. Department of Insurance, automobile insurance", DOI_AUTO, False),
              ("Concrete Services, Inc. v. United States Fidelity & Guaranty Co., S.C. Sup. Ct. Op. No. 24773 (1998)", CONCRETE, False),
              ("SCDPS, Traffic Collision Fact Books", FACTBOOKS, False),
              ("S.C. Judicial Branch, Berkeley County courts", SCCOURTS_BERKELEY, False)]
             + src("nextdoor_goose_creek"),
     related=[CARP + "/uninsured-motorist-coverage-in-south-carolina", CARP + "/hit-and-run-accident-lawyers-in-summerville",
              BERK + "/goose-creek-car-accident-lawyers"],
     faqs=[("What if the driver who hit me drove off?", "Your UM coverage can apply to an unknown driver if the crash was reported to the police within a reasonable time, you were not careless in failing to identify the other driver, and there was physical contact, a witness other than the owner or driver of your vehicle who signs an affidavit, or a recording showing the unknown vehicle caused the crash (Section 38-77-170). The recording option was added in 2024."),
           ("Do I have UIM coverage?", "Check the declarations page of your policy for underinsured motorist limits. If none appear, ask whether you returned a signed offer form. Under Section 38-77-350(E), if the signed form was not returned within 30 days, the insurer must add UM and UIM at the same limits as your liability coverage.")])


# ============================================================================= October 2026 posts
# Four posts drafted by Legal Leads Group (Daylin Rockwood) and loaded 2026-10-06. Changes from the drafts: the phone is the
# DNI number, fee lines came out of the copy (the template carries them), internal links point at live slugs, Rule 7.4
# words were reworded, and the Goose Creek post now says the under-50% rule dates to 2005 and minor tolling extends the
# deadline. Each post keeps its FAQ section in the copy, and faq_ld() gives it FAQPage markup. The H1 and the slug are
# the same string. Titles and descriptions are in meta.py. Legal and local facts were checked against the sources
# listed with each post and the page kit research. Featured images are licensed Canva stock photos (see BUILD-NOTES.md),
# each file named for the post's final CTA heading, with a caption that describes what the photo shows.
TRUCKP = "truck-accident-attorneys-in-summerville"
SLIPP = "slip-and-fall-attorneys-in-summerville"
DORCH = "personal-injury-attorneys-in-dorchester-county"
CHS = "personal-injury-attorneys-in-charleston-county"

CODE_15_7 = "https://www.scstatehouse.gov/code/t15c007.php"
CODE_15_32 = "https://www.scstatehouse.gov/code/t15c032.php"
CODE_15_38 = "https://www.scstatehouse.gov/code/t15c038.php"
CODE_15_78 = "https://www.scstatehouse.gov/code/t15c078.php"
CODE_22_3 = "https://www.scstatehouse.gov/code/t22c003.php"
CODE_27_40 = "https://www.scstatehouse.gov/code/t27c040.php"
USC_2401 = "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title28-section2401&num=0&edition=prelim"
ECFR_387_3 = "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-387/subpart-A/section-387.3"
ECFR_387_9 = "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-387/subpart-A/section-387.9"
ECFR_382_303 = "https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-382/subpart-C/section-382.303"
SCDPS_FATAL = "https://scdps.sc.gov/fatalities"
DPH_TRAUMA = "https://dph.sc.gov/professionals/healthcare-quality/ems-and-trauma/sc-trauma-system"
MUSC_TRAUMA = "https://muschealth.org/medical-services/emergency-urgent-care/trauma-"
SIMS = "https://www.sccourts.org/media/opinions/HTMLFiles/COA/3291.htm"
WINTERSTEEN = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/25254.htm"
ABC4_MONCKS = "https://abcnews4.com/news/local/moncks-corner-receives-12m-grant-for-new-sidewalks-pedestrian-safety-project-infastructure-south-carolina"
LIVE5_LEATHERMAN = "https://www.live5news.com/2026/06/25/sc-ports-pause-leatherman-terminal-operations-aug-1-consolidate-container-work/"


def faq_ld(p, heading):
    """FAQPage markup from the post's own FAQ section: the H3 questions under ``heading`` and the paragraphs after each."""
    sec = re.search(r"<h2>" + re.escape(heading) + r"</h2>(.*?)(?=<h2>|$)", p["body"], re.S)
    out = []
    for m in re.finditer(r"<h3>(.*?)</h3>(.*?)(?=<h[2-5]>|$)", sec.group(1), re.S):
        a = " ".join(re.findall(r"<p>(.*?)</p>", m.group(2), re.S))
        out.append((m.group(1), re.sub(r"<[^>]+>", "", a)))
    p["_faq_schema"] = out


# ----------------------------------------------------------------------------- 5. Summerville car accident medical bills
p5 = post(hero_image='talk-with-a-summerville-car-accident-lawyer-at-frost-law-group-today.jpg',
     hero_caption="A man wearing a cervical collar holds the back of his neck during a visit to a doctor's office.",
     category='Car accidents', date='2026-09-16', modified='2026-09-16',
     title='Summerville Car Accident Lawyer for Medical Bills | Call Now',
     description='South Carolina has no required PIP. Learn how a Summerville car accident lawyer lines up Med Pay, health insurance, and UM coverage. Get a free review.',
     h1='How Does a Summerville Car Accident Lawyer Get Your Medical Bills Paid?',
     summary="How Med Pay, health insurance, the at-fault driver's policy and your own UM and UIM coverage line up to pay medical bills after a Summerville crash.",
     body=(
         "<p>A Summerville car accident lawyer gets your medical bills paid by lining up every source in the right order. That means your own Med Pay and health insurance now, the at-fault driver's liability coverage at settlement, and your uninsured or underinsured motorist coverage when that driver's policy falls short. South Carolina has no required PIP, so the order matters.</p>"
         "<p>Frost Law Group is a husband-and-wife personal injury firm based on Linwood Lane in Summerville. Tara Frost is a former Dorchester County Magistrate Judge. Jack Frost spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office. You work directly with an attorney, not a call center.</p>"
         '<p>If the bills from your Summerville crash are already piling up, call Frost Law Group at ' + TEL + ' for a free consultation.</p>'
         '<h2>Who Pays Medical Bills After a Car Accident in Summerville?</h2>'
         '<p>Here is the short version. The driver who caused the crash owes you for your medical care, but their insurer pays nothing until the claim settles. That gap is where people get hurt twice. Frost Law Group\'s <a href="[[car-accident-attorneys-in-summerville]]">car accident representation</a> starts by finding every policy that can cover you while the fault claim moves forward.</p>'
         "<p>So who pays today, and who pays at the end? Your own coverage handles the first wave of bills. The at-fault driver's insurer repays the full loss when the case resolves. Your uninsured or underinsured motorist coverage fills the hole if that driver carried too little. Getting that sequence right keeps your credit intact and your claim at full value.</p>"
         "<h2>Why South Carolina's At-Fault Rules Change Who Pays First</h2>"
         '<p>Many drivers assume their own insurer pays their injury bills no matter who caused the wreck. That is true in no-fault states. It is not true here, and the difference shapes every decision you make in the first weeks after a crash on I-26 or Main Street.</p>'
         "<p>South Carolina puts the cost of a crash on the driver who caused it. Your job is to prove fault and damages. Your insurer's job is limited to the coverages you bought, and some of those are optional. Knowing which ones you carry tells you who pays first.</p>"
         '<h3>What Section 38-77-144 Says About PIP and Med Pay</h3>'
         '<p><a href="https://www.scstatehouse.gov/code/t38c077.php" rel="noopener" target="_blank">South Carolina Code Section 38-77-144</a> states that the state mandates no personal injury protection coverage. That surprises a lot of people who moved to Summerville from Florida or Pennsylvania. The same section also protects you. If you bought medical payments coverage, the insurer cannot take it back through subrogation or subtract it from what you recover later. That makes Med Pay one of the best dollars on your policy.</p>'
         '<h3>The 25/50/25 Liability Minimum Runs Out Fast</h3>'
         "<p>Section 38-77-140 sets the minimum liability limits at $25,000 for one person's injuries and $50,000 for everyone hurt in one crash. Another $25,000 covers property damage. Plenty of drivers on Berlin G. Myers Parkway carry exactly that minimum. A serious injury can use it up before you finish treatment. Once the policy is exhausted, the insurer stops paying and the rest has to come from somewhere else.</p>"
         '<h4>How One Hospital Stay in Summerville Can Reach the $25,000 Limit</h4>'
         '<p>Many Summerville crash victims start at HCA Healthcare Summerville Hospital at 295 Midland Parkway, which runs a 24-hour emergency room. An ambulance ride, imaging, and an admission all land on the same claim. Add surgery and months of therapy, and the minimum policy can be gone. Ask the hospital for an itemized bill early.</p>'
         '<h5>Transfers to the Level I Trauma Center in Charleston</h5>'
         '<p>Severe injuries often mean a transfer to the Medical University of South Carolina in downtown Charleston. Its health system says it runs the only Level I trauma program serving the Lowcountry. A transfer adds a second hospital, a second set of physicians, and a much larger bill. Each provider bills you separately.</p>'
         '<h5>Follow-Up Care After You Leave the ER</h5>'
         '<p>The emergency room is usually the smallest part of the total. Orthopedic visits, physical therapy, and pain management can run for months. Each of those bills belongs in your claim, so keep every statement and receipt. Future care counts too when a doctor documents it.</p>'
         '<h4>When Several People Share One $50,000 Limit</h4>'
         '<p>The $50,000 per-crash limit is a shared pot. If three people are hurt in the same wreck, all three claims draw from it. Your share can end up far below $25,000, even with a perfectly clear fault case. That is exactly when your own coverage has to carry more of the load.</p>'
         '<h2>Which Coverages Pay Your Bills Before the Case Settles?</h2>'
         '<p>You should not have to wait a year to get a doctor paid. Several sources can pay now while the liability claim builds. Some of them want their money back later, and some do not.</p>'
         '<p>These are the sources a Summerville car accident lawyer checks first.</p>'
         "<ul><li>Medical payments coverage on your own auto policy pays regardless of fault.</li><li>Your health insurance pays under its normal terms, subject to any repayment clause.</li><li>Medicare or Medicaid pays if you are enrolled, with federal repayment rights attached.</li><li>A provider may agree to wait for payment under a letter of protection.</li><li>Your uninsured or underinsured motorist coverage pays when the other driver's policy falls short.</li></ul>"
         '<p>Each source comes with its own rules. The order you use them in can change how much of the settlement you keep.</p>'
         '<h3>Med Pay on Your Own Auto Policy</h3>'
         '<p>Med Pay is optional in South Carolina, so check your declarations page. If you have it, use it early. It pays covered medical expenses up to your limit without a fault fight. Under Section 38-77-144, that money is not subject to subrogation or setoff. Common Med Pay limits are small, but even a few thousand dollars can cover an ER copay and the first rounds of therapy. Submit those bills to your own adjuster as soon as they arrive.</p>'
         '<h3>Health Insurance and the Repayment Question</h3>'
         '<p>Your health plan should pay your crash bills under its normal terms. You still owe your copays and deductible. Many plans also expect repayment from your injury settlement. Know which kind of plan you have before you sign anything. Give every provider your health insurance card, even when the office asks for auto insurance first. Billing through your plan usually means lower negotiated rates on the same care.</p>'
         '<h4>Employer Plans and Reimbursement Clauses</h4>'
         '<p>Many employer health plans include a reimbursement clause in the plan documents. The plan may claim part of your settlement to cover what it paid. Some of these claims can be negotiated down. Ask for the plan document in writing, not a phone summary. The exact wording decides what the plan can take.</p>'
         '<h4>Medicare and Medicaid Repayment After a Summerville Crash</h4>'
         '<p>Medicare pays conditionally when a liability insurer has not paid yet. The federal Medicare Secondary Payer Act requires repayment once your case settles. Federal Medicaid law also requires states to pursue liable third parties. Your settlement has to account for both before any money goes out. Skipping that step can create a debt later.</p>'
         '<h2>What If the Other Driver Has Little or No Insurance in South Carolina?</h2>'
         '<p>Here is where many claims stall. The driver who hit you on I-26 has no policy, or has only the state minimum. Does that mean your bills go unpaid? Not if your own policy is set up right.</p>'
         '<p>South Carolina builds two protections into auto policies. One is mandatory and one is optional. Pull your declarations page and look for both. Many Summerville families carry the mandatory piece and never realize the optional piece was offered. If you are not sure what you bought, your agent can send a copy of the page the same day.</p>'
         '<h3>Uninsured Motorist Coverage Is Mandatory</h3>'
         '<p>Section 38-77-150 requires every South Carolina auto policy to include uninsured motorist coverage. It must match the 25/50/25 minimums for injuries. It also includes at least $25,000 for property damage, with up to a $200 exclusion. If an uninsured driver hurts you, your own insurer pays what that driver would have owed. Your insurer can still dispute fault and damages. Treat the UM claim with the same care as any other injury claim.</p>'
         '<h3>Underinsured Motorist Coverage Is Optional but Adds Real Money</h3>'
         "<p>Section 38-77-160 requires carriers to offer underinsured motorist coverage up to your own liability limits. You decide whether to buy it. UIM pays when your damages exceed the at-fault driver's limits. For a serious injury, it is often the largest check in the case. The premium is usually modest compared with the protection. Check whether you signed a form turning it down. That form can affect what you can claim.</p>"
         '<h4>Excess UM or UIM Follows the Car in the Crash</h4>'
         "<p>If you carry more than the basic limits, Section 38-77-160 ties that extra coverage to the vehicle involved in the crash. Were you driving your own car? Then that car's coverage controls. This rule stops you from adding the extra limits from every vehicle in your household. Plan your limits with that in mind.</p>"
         '<h4>When None of Your Cars Was in the Wreck</h4>'
         '<p>Were you a passenger or pedestrian when it happened? The same section says coverage is then available only up to the limit on any one of your vehicles. That still gives you real protection. It also means your highest limit matters more than the number of cars you insure.</p>'
         "<h2>How Fault and Deadlines Affect Your Summerville Car Accident Lawyer's Claim</h2>"
         '<p>Every dollar of medical expense runs through two filters. The first is fault. The second is the calendar. Miss either one and the bills can land back on you.</p>'
         '<p>Keep these South Carolina deadlines in front of you.</p>'
         "<ul><li>You have three years to file most injury lawsuits under Section 15-3-530.</li><li>You have two years under the Tort Claims Act when a government vehicle caused the crash.</li><li>That government deadline extends to three years if you file a verified claim first.</li><li>A minor's deadline is tolled, but Section 15-3-40 limits how long that tolling lasts.</li></ul>"
         '<p>Deadlines are only half the picture. Fault decides how much of your medical expense the other side pays.</p>'
         '<h3>Comparative Fault Under Nelson v. Concrete Supply</h3>'
         "<p>The South Carolina Supreme Court set the rule in Nelson v. Concrete Supply Co. in 1991. You can recover if your fault is not greater than the defendants' fault. Your award drops by your percentage. So a driver found 20% at fault recovers 80% of the medical bills and other damages. Insurers push hard to raise your share. Photos, witness names, and the police report are how you push back.</p>"
         '<h3>Three Years to File Under Section 15-3-530</h3>'
         '<p>Section 15-3-530 gives you three years from the crash to file an injury lawsuit. Three years sounds generous, but treatment often runs a year or more. Insurers know when the clock is close. Waiting weakens your position on every bill. Filing before the deadline keeps the pressure on. It also lets your lawyer use subpoenas to get records the insurer will not share. Start the conversation well before the third anniversary of the crash.</p>'
         '<h4>Filing at the Dorchester County Courthouse in St. George</h4>'
         '<p>Most of Summerville sits in Dorchester County. A lawsuit from a crash there usually goes to the Dorchester County Courthouse at 5200 East Jim Bilton Boulevard in St. George. That court is part of the First Judicial Circuit. A crash on the Berkeley or Charleston County side of town can send the case to a different courthouse.</p>'
         '<h4>Two Years When a Government Vehicle Hit You</h4>'
         '<p>A town truck, a county vehicle, or a school bus changes the rules. The South Carolina Tort Claims Act, Section 15-78-110, sets a two-year filing deadline. Section 15-78-120 caps recovery at $300,000 per person and $600,000 per occurrence. Those caps make your own UIM coverage even more important.</p>'
         '<h2>What Summerville Crash Victims Should Do to Protect Their Medical Claim</h2>'
         '<p>The first two weeks after a wreck decide how clean your medical claim will be. Dorchester County is seeing real losses on its roads. The <a href="https://scdps.sc.gov/fatalities" rel="noopener" target="_blank">South Carolina Department of Public Safety</a> reports 18 traffic deaths in Dorchester County from January 1 through September 13, 2026, compared with 15 in the same stretch of 2025. Those figures are preliminary.</p>'
         '<p>Want your bills paid without a fight over paperwork? Take these steps.</p>'
         "<ul><li>Get medical care right away and follow every treatment plan.</li><li>Request your collision report as soon as it is available.</li><li>Tell your own insurer about the crash and ask whether you have Med Pay.</li><li>Keep every bill, explanation of benefits, and receipt in one folder.</li><li>Do not sign a release or give a recorded statement to the other driver's insurer.</li></ul>"
         '<p>Those records become the backbone of the demand your lawyer sends. Missing pieces cost money.</p>'
         '<h3>Getting Your Report From the Summerville Police Department</h3>'
         "<p>Crashes inside town limits are handled by the Summerville Police Department on North Cedar Street. The department releases collision reports through CrashDocs. That report names the drivers, the insurers, and the officer's notes on fault. Jack Frost began his law enforcement career with that department, and those years shape how the firm reads a collision report. Read yours closely and flag any mistakes quickly. A wrong insurer name can delay every payment.</p>"
         '<h3>Crashes Outside Town Limits on I-26 and Rural Roads</h3>'
         '<p>Section 56-5-1260 tells drivers where to report an injury crash. Inside a town, you notify the local police. Outside town limits, it is the county sheriff or the nearest South Carolina Highway Patrol office. You can request those reports from the SCDMV online or with Form FR-50. Commercial vehicles on I-26 add more parties, so read about <a href="[[truck-accident-attorneys-in-summerville]]">truck accident claims</a> if a semi was involved.</p>'
         '<h2>Frequently Asked Questions About Medical Bills After a Summerville Car Accident</h2>'
         '<p>These are the questions Summerville drivers ask most after the first bills arrive. Each answer reflects South Carolina law as of September 2026. Your policy language and the facts of your crash can change the result, so treat these as a starting point. Life-changing injuries raise different issues, and our <a href="[[catastrophic-injury-attorneys-in-summerville]]">catastrophic injury</a> page covers those.</p>'
         "<p>Don't see your question here? Write it down and bring it to your free consultation. Bring your declarations page and your first few bills too. Those three items answer most coverage questions in a single meeting.</p>"
         '<h3>Does South Carolina Require PIP Coverage?</h3>'
         '<p>No. Section 38-77-144 says South Carolina mandates no personal injury protection coverage. Med Pay is optional and pays regardless of fault if you bought it.</p>'
         '<h3>Should I Use My Health Insurance After a Car Accident in Summerville?</h3>'
         '<p>Yes, in most cases. Your health plan pays at negotiated rates and keeps accounts out of collections. Expect the plan to ask for repayment from your settlement.</p>'
         '<h3>Can a Hospital Bill Me Before My Case Settles?</h3>'
         '<p>Yes. The provider is owed payment whether your claim has resolved. Using Med Pay, health insurance, or a letter of protection can hold off collections.</p>'
         "<h3>What If My Medical Bills Are Higher Than the Other Driver's Policy?</h3>"
         '<p>Look to your underinsured motorist coverage under Section 38-77-160. If you did not buy UIM, the other driver may still be personally responsible for the rest.</p>'
         '<h3>Does Being Partly at Fault Mean I Pay My Own Bills?</h3>'
         "<p>Not entirely. Under Nelson v. Concrete Supply, you recover if your fault is not greater than the defendants' fault. Your award is reduced by your percentage.</p>"
         '<h2>Talk With a Summerville Car Accident Lawyer at Frost Law Group Today</h2>'
         '<p>Medical bills do not wait for an insurance adjuster to finish reviewing your file. The sooner the right coverages are lined up, the less stress lands on you and your family.</p>'
         '<p>A Summerville car accident lawyer at Frost Law Group can review your policy, identify every source of payment, and deal with the insurers so you can focus on getting better. Tara and Jack Frost both grew up in Summerville and practice here today. You can learn more about them on the <a href="[[about]]">about page</a>.</p>'
         '<p>Call Frost Law Group at ' + TEL + ' any time, 24 hours a day. Your consultation is free. Prefer to write? Use the <a href="[[contact]]">contact page</a> and the firm will reach out to you.</p>'
         '<p>Hurt in a crash? Call Frost First. See all the firm\'s <a href="[[practice-areas]]">practice areas</a> to find the help that fits your case.</p>'
     ),
     sources=[("S.C. Code §§ 38-77-140, 38-77-144, 38-77-150 and 38-77-160 (liability minimums, PIP and Med Pay, UM and UIM coverage)", CODE_38_77, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code §§ 15-78-110 and 15-78-120 (Tort Claims Act deadline and caps)", CODE_15_78, False),
              ("S.C. Code § 56-5-1260 (reporting an injury crash)", CODE_56_5, False),
              ("MUSC Health, trauma care", MUSC_TRAUMA, False),
              ("SCDPS, traffic fatalities by county", SCDPS_FATAL, False),
              ("SCDMV, collision reports", DMV_REPORTS, False)],
     related=[CARP, CARP + "/uninsured-motorist-coverage-in-south-carolina", CARP + "/how-much-is-my-car-accident-case-worth", DORCH])
faq_ld(p5, 'Frequently Asked Questions About Medical Bills After a Summerville Car Accident')

# ----------------------------------------------------------------------------- 6. Goose Creek motorcycle shared fault
p6 = post(hero_image='call-a-goose-creek-motorcycle-accident-lawyer-before-you-accept-a-reduced-offer.jpg',
     hero_caption='A dark green sport motorcycle stands parked on a concrete plaza beside palm trees and a park bench.',
     category='Motorcycle accidents', date='2026-09-21', modified='2026-09-21',
     title='Goose Creek Motorcycle Accident Lawyer | Call Today',
     description='South Carolina requires a helmet only under 21. A Goose Creek motorcycle accident lawyer answers the helmet argument insurers use. Call for a free review.',
     h1='What Can a Goose Creek Motorcycle Accident Lawyer Do If You Were Partly at Fault?',
     summary='A rider who shares the blame can still recover in South Carolina. How insurers split fault after a Goose Creek crash, what the helmet law says, and what changed in 2026.',
     body=(
         '<p>South Carolina still pays you when you share the blame. A Goose Creek motorcycle accident lawyer can win your claim as long as your fault is not greater than the fault of the driver you sue. At 50 percent you recover half your damages. At 51 percent you recover nothing at all.</p>'
         '<p>Frost Law Group works from one office on Linwood Lane in Summerville and handles injury claims across Berkeley, Dorchester, and Charleston counties. It is a husband-and-wife firm. Tara L. Frost and Jack C. Frost both graduated from the Charleston School of Law. You work directly with an attorney rather than a call center.</p>'
         '<p>If a driver turned across your lane in Goose Creek, call Frost Law Group at ' + TEL + ' for a free case review.</p>'
         '<h2>How Does South Carolina Decide Fault in a Goose Creek Motorcycle Crash?</h2>'
         '<p>Fault is not a yes or no question in this state. It is a percentage, and somebody assigns one to every driver involved. The motorcycle injury team at <a href="[[motorcycle-accident-attorneys-in-summerville]]">Frost Law Group</a> sees the same move in almost every rider file. The adjuster does not deny the claim outright. The adjuster offers a number and quietly shaves a piece off it for something you supposedly did wrong.</p>'
         '<p>That quiet shave is the whole fight. Move your share from 40 percent down to 10 percent and the same crash is worth a different amount on identical medical bills. South Carolina calls the rule modified comparative negligence. The rule has a hard ceiling, and riders run into it more often than drivers do.</p>'
         '<h3>The 51 Percent Bar and Why 50 Percent Still Recovers</h3>'
         '<p>South Carolina adopted modified comparative negligence in Nelson v. Concrete Supply Co., decided in 1991. You recover as long as your negligence is not greater than the negligence of the party you sue. Your award then drops by your own percentage. A rider found half at fault still collects, and a rider found 51 percent at fault collects nothing. Run the arithmetic on a $100,000 claim and the stakes get clear.</p>'
         '<ul><li>A rider found 10 percent at fault collects $90,000 of that figure.</li><li>A rider found 40 percent at fault collects $60,000 of the same figure.</li><li>A rider found 50 percent at fault collects $50,000 and stays inside the bar.</li><li>A rider found 51 percent at fault collects nothing, however severe the injuries were.</li></ul>'
         '<p>Those numbers are arithmetic, not a forecast about any real case. The percentage is the single most valuable number in your file.</p>'
         '<h3>What Changed for Shared Fault Cases on January 1, 2026</h3>'
         '<p>Shared fault law in South Carolina moved this year. Section 15-38-15 was rewritten by <a href="https://www.scstatehouse.gov/code/t15c038.php" rel="noopener" target="_blank">2025 Act No. 42</a>, and the new version applies to claims arising after January 1, 2026. The change lands hardest in crashes with more than one careless driver. That describes a lot of afternoon wrecks on Highway 52. Two changes matter to riders, and both of them move money.</p>'
         '<h4>Fault Now Lands on Drivers Who Never Get Sued</h4>'
         '<p>Under the amended statute, a jury can put a share of fault on someone who is not a defendant. The nonparty has to be disclosed within 180 days, and the defense usually names one. A driver who left the scene, a tortfeasor who already settled, or a trucking company that never got served can each take a slice. Every slice assigned elsewhere is a slice not assigned to you.</p>'
         '<h4>Nonparty Fault Now Counts Toward the 50 Percent Line</h4>'
         '<p>Since 2005, a defendant whose fault falls under 50 percent of the total has owed only its own share of your damages, and the amended statute keeps that rule. What changed is the total. Fault assigned to nonparties now counts, so a defendant can drop under the line more easily and avoid paying the rest. If the driver with the small policy carries most of the blame, and the business with real coverage carries 30 percent, your recovery can stall after a win. Sorting out who can actually pay belongs at the start of a case.</p>'
         '<h2>Which Blame Arguments Insurers Aim at Goose Creek Riders</h2>'
         '<p>Every rider claim in Berkeley County arrives with a script. The adjuster reads the collision report, picks a line, and builds a percentage around it. Berkeley County recorded 26 traffic deaths through September 13, 2026, after 28 through the same date in 2025 and 27 in 2024, according to <a href="https://scdps.sc.gov/fatalities" rel="noopener" target="_blank">South Carolina Department of Public Safety counts</a>. Carriers know those numbers too, and they price rider claims accordingly.</p>'
         '<p>These arguments repeat because they work on people who have never heard them before. Each one has an answer in the South Carolina code. Most fold quickly once a rider pushes back with the statute in hand.</p>'
         "<ul><li>You were speeding, based on nothing but the other driver's estimate.</li><li>You were splitting lanes, which is a real violation and needs a real answer.</li><li>You wore no helmet, even when the law required none at your age.</li><li>You were hard to see, as though visibility were your responsibility alone.</li><li>You waited two days to see a doctor, so the injury must be minor.</li></ul>"
         "<h3>Lane Position and a Motorcycle's Right to the Full Lane</h3>"
         '<p>Section 56-5-3640 gives every motorcycle the full use of a lane. No driver may operate in a way that deprives a rider of that lane. The same section sets limits on how riders use it, and those limits are where the defense goes hunting. Read the subsections in order, because the rule that protects you and the rule used against you sit two lines apart.</p>'
         '<h4>Passing in the Same Lane and Riding Between Traffic</h4>'
         '<p>Subsection (b) bars a rider from overtaking and passing inside the lane the other vehicle occupies. Subsection (c) bars operating between lanes of traffic or between adjacent rows of vehicles. Lane splitting is illegal here, so a rider who split a backed-up stretch of Highway 52 starts with a share of fault. That share is rarely 100 percent, and a driver who changed lanes without signaling still owns part of the crash.</p>'
         '<h4>Riding Two Abreast Is Legal and Not Proof of Recklessness</h4>'
         '<p>Two riders may share a single lane under the same section. More than two abreast is not allowed. Group rides on St. James Avenue can draw this accusation, and the statute answers it in one line. Point at the subsection, and the argument drops out of the file.</p>'
         "<h3>Speed Estimates That Rest on One Driver's Guess</h3>"
         "<p>A driver who never saw the motorcycle until impact makes a poor witness to its speed. Collision reports record the estimate anyway, and adjusters later quote it as fact. Skid measurements, damage patterns, and signal timing on Red Bank Road carry far more weight than a guess. Request the full report and the officer's diagram, not the summary page. A crash reconstructionist can convert that diagram into a speed range grounded in the physical evidence.</p>"
         '<h2>What a Goose Creek Motorcycle Accident Lawyer Does About the Helmet Argument</h2>'
         '<p>Helmet use comes up in nearly every rider file, including files where the rider wore one. Insurers raise it because it sounds like common sense to a jury. The question is not whether a helmet is a good idea. The question is whether your choice can legally cut your recovery.</p>'
         '<p>South Carolina law is narrower than the argument. The statute sets an age line and stops there. What the code leaves out about helmets matters as much as what it puts in, and that gap is where a careful answer lives.</p>'
         '<h3>South Carolina Requires a Helmet Only Under Age 21</h3>'
         '<p>Section 56-5-3660 makes it unlawful for a person under 21 to ride without an approved helmet. Section 56-5-3670 adds goggles or a face shield for operators under that same age. A rider who is 21 or older breaks no law by riding bare-headed through Goose Creek. That ends the negligence per se version of the argument before it starts. Nobody can call a legal choice a traffic violation.</p>'
         '<h3>Why Riders Get Less Protection Than Drivers Wearing Seat Belts</h3>'
         '<p>South Carolina wrote a protection into its seat belt statute. Section 56-5-6540(C) says a seat belt violation is not negligence per se, is not contributory negligence, and is not admissible in a civil action. The helmet sections carry no parallel sentence. So the defense may still argue that a bare head worsened a specific head injury. That argument gets answered with medicine and treating-physician testimony rather than with a statute.</p>'
         '<h2>Who Writes the Goose Creek Crash Report and Where Your Case Gets Filed</h2>'
         "<p>Two local facts shape a rider's claim before any lawyer sees it. One is the agency that writes the collision report. The other is the courthouse that would hear the case if the insurer refuses to pay a fair number.</p>"
         '<p>Goose Creek sits in Berkeley County, beside the Naval Weapons Station at Joint Base Lindsey Graham, the base called Joint Base Charleston until August 2026. That geography puts city officers, county deputies, state troopers, and sometimes federal drivers on the same roads. Each one changes the paperwork, and some of them change the deadline. Get both answers in the first week.</p>'
         '<h3>The Agency That Writes the Report Depends on the City Line</h3>'
         "<p>Section 56-5-1260 tells a driver in an injury crash to notify the local police department inside a municipality. Outside city limits, that notice goes to the county sheriff or the nearest Highway Patrol office. A wreck on St. James Avenue inside the city goes to the Goose Creek Police Department. A wreck farther up Highway 52 past the line can land with the Berkeley County Sheriff's Office or a state trooper. Collision reports themselves come from the SCDMV, online or with Form FR-50.</p>"
         '<h3>Berkeley County Courthouse in Moncks Corner and the Ninth Judicial Circuit</h3>'
         '<p>A Goose Creek crash suit is filed at the Berkeley County Courthouse at 300-B California Avenue in Moncks Corner. Berkeley County sits in the Ninth Judicial Circuit alongside Charleston County. Venue shapes scheduling and the jury pool your case would draw. Most claims settle, and the venue still shapes every offer an insurer puts on the table. Berkeley County jurors drive these same roads, which cuts both ways for a rider.</p>'
         '<h4>When a Government Vehicle Is in the Crash</h4>'
         '<p>A school bus, a county truck, or a state vehicle moves the claim into the South Carolina Tort Claims Act. Section 15-78-110 sets a two-year deadline, stretched to three years only when a verified claim goes in first. Section 15-78-120 caps damages at $300,000 per person and $600,000 per occurrence and bars punitive damages. A federal driver out of the Naval Weapons Station moves it again, because 28 U.S.C. Section 2401(b) requires a written claim to the agency within two years.</p>'
         '<h4>When the Other Driver Was Working at the Time</h4>'
         '<p>A delivery van, a contractor\'s pickup, or a tractor-trailer brings an employer into the case. Employer policies usually dwarf a personal auto policy, which is why <a href="[[truck-accident-attorneys-in-summerville]]">commercial vehicle claims</a> follow a different track. Employment status is a fact you prove with the report, the vehicle markings, and the driver\'s own words. Ask early, because companies preserve logs and dashcam video only when somebody demands it.</p>'
         '<h2>How Shared Fault Changes What a Goose Creek Motorcycle Claim Pays</h2>'
         '<p>Riders often assume the fault percentage comes off the settlement at the end, the way a fee does. It does not work that way. The percentage applies to the entire damage figure, and that figure includes items people forget to count.</p>'
         '<p>That is why a fight over 15 percentage points is worth more than a fight over one hospital bill. Build the damages number first, then defend the percentage. Prior results do not guarantee a similar outcome, and no honest answer here arrives with a promised figure. Here is what the percentage touches.</p>'
         '<ul><li>Emergency transport and trauma care are reduced by your percentage.</li><li>Future surgery, therapy, and medication count as damages and take the same cut.</li><li>Lost wages and lost earning capacity drop by the same share, overtime included.</li><li>Pain, suffering, and permanent scarring lose that percentage as well.</li><li>Repair or replacement of the motorcycle is trimmed the same way.</li></ul>'
         '<h3>The Math an Adjuster Runs Before the First Offer</h3>'
         "<p>An adjuster builds a damage number, picks a fault percentage, and multiplies. The first offer usually assumes a percentage nobody has proved yet. You may reject that assumption and ask what it rests on. Most of the time the answer is a single sentence in a collision report. That sentence can be challenged with photographs, witness names, and the officer's diagram.</p>"
         '<h4>Medical Bills and Wage Loss Get Cut by Your Percentage</h4>'
         '<p>Bills are the easiest number to prove and the easiest to undercount. Ambulance charges, imaging, orthopedic follow-up, and hardware for a shattered leg all belong in the file. Gaps in treatment hand the defense a second argument about causation. Keep every receipt and every work restriction note your doctor writes.</p>'
         '<h5>Trauma Care After a Highway 52 Crash</h5>'
         '<p>Riders thrown at highway speed usually leave Goose Creek by ambulance for trauma care in the Charleston area. That transfer produces two sets of bills and two sets of records. Request both, because the emergency record often holds the earliest description of how the crash happened. Severe cases become <a href="[[catastrophic-injury-attorneys-in-summerville]]">catastrophic injury claims</a> with a different damages model.</p>'
         '<h5>Wage Loss for Shift Workers and Contractors</h5>'
         '<p>Many Berkeley County riders work shift schedules with overtime built in. A flat hourly rate undercounts that loss badly. Pull a year of pay records instead of two recent stubs. Self-employed riders prove the loss with invoices, tax returns, and the jobs they had to cancel.</p>'
         '<h4>Pain and Suffering Takes the Same Reduction</h4>'
         '<p>Noneconomic damages get no immunity from the percentage. A jury assigns a figure for pain, scarring, and lost activity, and the court applies the same reduction it applies to bills. Road rash and deep tissue wounds leave permanent marks that photographs document better than words do. Take pictures at each stage of healing.</p>'
         '<h3>Where Uninsured and Underinsured Coverage Fills the Gap</h3>'
         "<p>South Carolina sets minimum liability limits of 25/50/25 under Section 38-77-140 and requires uninsured motorist coverage at those same minimums under Section 38-77-150. Carriers must offer underinsured motorist coverage up to your liability limits, though buying it stays optional. A rider with a broken pelvis can exhaust a minimum policy in one hospital stay. Check your own declarations page before you accept anybody's first number.</p>"
         '<h2>What to Do in the First Week After a Goose Creek Motorcycle Crash</h2>'
         '<p>The first week decides how much of your case still exists in month six. Evidence on a road does not wait. Skid marks fade, vehicles get repaired, and witnesses forget which light was green.</p>'
         '<p>None of this requires a lawyer to begin. It requires somebody to move while the record is still there to collect. Here is where to spend those first few days.</p>'
         '<ul><li>Report the crash to the Goose Creek Police Department or the agency with jurisdiction, as Section 56-5-1260 requires.</li><li>Get treated the same day, even when adrenaline has you feeling fine.</li><li>Photograph the bike, the roadway, the debris field, and your damaged gear before anything moves.</li><li>Ask the responding officer for the report number, then request the report through the SCDMV.</li><li>Notify your own insurer about the crash and say nothing about fault to the other carrier.</li></ul>'
         '<p>Decline the recorded statement until you understand your own percentage. That interview exists to build the number an adjuster plans to subtract.</p>'
         '<h2>How Long Do You Have to File a Goose Creek Motorcycle Claim?</h2>'
         '<p>Three years is the general rule in South Carolina, and it sounds like plenty of time. It disappears fast when a claim involves a government vehicle, an injured minor, or an insurer that negotiates for two years and then stops returning calls. Deadlines in a rider case are not one number. They are a set of numbers, and the shortest one controls.</p>'
         '<p>Missing the shortest deadline ends the claim, whatever its merits. Calendar every date in the first month, then work backward from the earliest one. Evidence goes stale long before any statute expires.</p>'
         '<h3>The Three Year Clock Under Section 15-3-530</h3>'
         '<p>Section 15-3-530(5) gives you three years for an injury to the person. The clock runs from the date of the crash in a typical motorcycle case. A <a href="[[wrongful-death-attorneys-in-summerville]]">wrongful death claim</a> runs three years from the date of death under Section 15-3-530(6). Filing is not the same as settling, and a filed case can still resolve the following month. Waiting until year three narrows what a lawyer can do for you.</p>'
         '<h3>Deadlines That Run Out Sooner Than Three Years</h3>'
         "<p>Claims against a South Carolina government entity run two years under Section 15-78-110 unless a verified claim goes in first. A claim against the United States needs a written administrative claim within two years under 28 U.S.C. Section 2401(b). Neither one extends the three-year rule. Each replaces it with something shorter. A minor's claim works the other way, because Section 15-3-40 pauses the clock until age 18, though the extra time never runs past one year after that birthday.</p>"
         '<h2>Questions Goose Creek Riders Ask About Shared Fault</h2>'
         '<p>These five come up in the first phone call more than any others. The short answers below name the statute so you can check the work yourself. Each one turns on facts a rider can still gather in the weeks after a crash, so none of them are settled the day the wreck happens.</p>'
         '<h3>Can I Still Recover if the Crash Report Blames Me?</h3>'
         "<p>Yes. A collision report records an officer's opinion, and it does not bind a jury or an adjuster. Photographs, witness statements, and vehicle damage regularly move the percentage. Ask for the complete report and the diagram rather than the summary page.</p>"
         '<h3>Does Refusing a Recorded Statement Hurt My Claim?</h3>'
         "<p>You owe cooperation to your own insurer under your policy. You owe nothing to the other driver's carrier. Decline that interview politely and route the questions through your attorney.</p>"
         '<h3>What if the Other Driver Was Uninsured in Berkeley County?</h3>'
         '<p>Section 38-77-150 requires uninsured motorist coverage on every South Carolina policy. Your own coverage steps in at those same minimum limits. Tell your carrier quickly, because those policies carry their own notice requirements.</p>'
         '<h3>Does It Matter That I Was Not Wearing a Helmet?</h3>'
         '<p>Not as a legal violation once you turn 21, because Section 56-5-3660 reaches only riders under that age. The defense may still argue the choice worsened a specific head injury. That is a medical argument, and medical proof answers it.</p>'
         '<h3>How Long Does a Goose Creek Motorcycle Case Take?</h3>'
         '<p>Many claims resolve in months, while cases with disputed fault or surgery take considerably longer. Filing inside the three-year window keeps your bargaining position intact. No lawyer can promise a timeline, because the insurer controls half the calendar.</p>'
         '<h2>Call a Goose Creek Motorcycle Accident Lawyer Before You Accept a Reduced Offer</h2>'
         '<p>The percentage an insurer assigns you is a negotiating position, not a finding of fact. Evidence moves it, and it moves most easily in the first few weeks. A Goose Creek motorcycle accident lawyer at Frost Law Group can read the collision report, secure the physical evidence, and answer the blame argument before it hardens into a written offer.</p>'
         '<p>Frost Law Group is a husband-and-wife firm serving Berkeley, Dorchester, and Charleston counties from Summerville. <a href="[[about]]">Tara L. Frost</a> is a former Dorchester County Magistrate Judge, and Jack C. Frost retired from the Charleston County Sheriff\'s Office after 14 years in law enforcement. That background shapes how this firm reads a crash report.</p>'
         '<p>Call ' + TEL + ' for a free case review. The firm answers 24/7. You can also send your crash details through the <a href="[[contact]]">contact page</a> and ask for a call back.</p>'
         '<p>Bring whatever you have. A report number, scene photographs, and your own declarations page are enough to start the conversation. If the offer on your table already assumes you were half to blame, have somebody look at it before you sign.</p>'
     ),
     sources=[("S.C. Code § 15-38-15, as rewritten by 2025 Act No. 42 (fault shared among several parties)", CODE_15_38, False),
              ("S.C. Code §§ 56-5-1260, 56-5-3640, 56-5-3660, 56-5-3670 and 56-5-6540 (crash reports, lane use, helmets, eye protection, seat belts)", CODE_56_5, False),
              ("S.C. Code §§ 38-77-140, 38-77-150 and 38-77-160 (minimum, UM and UIM coverage)", CODE_38_77, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code §§ 15-78-110 and 15-78-120 (Tort Claims Act deadline and caps)", CODE_15_78, False),
              ("28 U.S.C. § 2401(b) (claims against the United States)", USC_2401, False),
              ("SCDPS, traffic fatalities by county", SCDPS_FATAL, False),
              ("S.C. Judicial Branch, Berkeley County courts", SCCOURTS_BERKELEY, False)],
     related=[MOTO, BERK + "/motorcycle-accident-lawyers-in-berkeley-county", MOTO + "/motorcycle-helmet-law-injury-lawyers-in-summerville", BERK + "/goose-creek-car-accident-lawyers"])
faq_ld(p6, 'Questions Goose Creek Riders Ask About Shared Fault')

# ----------------------------------------------------------------------------- 7. Moncks Corner slip and fall liability
p7 = post(hero_image='talk-to-a-moncks-corner-slip-and-fall-lawyer-before-the-video-is-gone.jpg',
     hero_caption="A shopper's feet rest beside an overturned coffee cup and a puddle of spilled coffee on a store floor.",
     category='Slip and fall', date='2026-09-28', modified='2026-09-28',
     title='Ask a Moncks Corner Slip and Fall Lawyer Who Is Liable',
     description='A Moncks Corner slip and fall lawyer explains who is liable for your fall, whether a store, a landlord, or a town. Call Frost Law Group for a free review.',
     h1='Who Can a Moncks Corner Slip and Fall Lawyer Hold Liable for Your Fall?',
     summary='Stores, landlords, contractors and public owners each answer for a fall under different rules. Who can be held liable for a fall in Moncks Corner, and what proof it takes.',
     body=(
         '<p>A Moncks Corner slip and fall lawyer can hold liable whoever controlled the floor, stairs, or walkway where you fell and knew, or should have known, about the hazard. That is usually a store, a landlord, or a cleaning contractor. When the town, Berkeley County, or the state owns the property, the South Carolina Tort Claims Act changes the rules.</p>'
         '<p>Frost Law Group handles injury claims across Berkeley, Dorchester, and Charleston counties from one office at 128 Linwood Lane in Summerville. The firm is a husband-and-wife team, and both Tara L. Frost and Jack C. Frost graduated from the Charleston School of Law. You work directly with an attorney, not a call center.</p>'
         '<p>If you fell in a store, an apartment complex, or a public building in Moncks Corner, call Frost Law Group at ' + TEL + ' for a free case review. You decide what happens next.</p>'
         '<h2>How Does South Carolina Decide Who Is Liable for a Fall in Moncks Corner?</h2>'
         '<p>Liability in a fall case starts with one question. Who controlled the spot where you went down? The <a href="[[slip-and-fall-attorneys-in-summerville]]">slip and fall and premises liability team at Frost Law Group</a> asks it first. The answer decides which insurer pays and which rules apply. A grocery aisle on Highway 52, an apartment stairwell, and a sidewalk on Main Street can each belong to a different owner.</p>'
         "<p>South Carolina has no single slip and fall statute. Courts decide these cases under common law negligence, and the owner's duty depends on why you were on the property. Control matters just as much. A tenant store, the shopping center that leases to it, and the company hired to mop its floors can each carry part of the blame.</p>"
         '<h3>Your Reason for Being on the Property Sets the Duty</h3>'
         '<p>South Carolina recognizes four classes of people who come onto land. The Court of Appeals listed them in Sims v. Giles as adult trespassers, invitees, licensees, and children. Each class is owed a different level of care. A customer and a dinner guest can fall on the same wet step and end up with very different claims. Your status is the first fact a lawyer pins down.</p>'
         '<h4>Customers and Public Visitors Are Invitees</h4>'
         "<p>An invitee enters at the owner's express or implied invitation. That covers a business visitor shopping in a store and a public invitee visiting a place held open to the public, such as a county office. The owner owes an invitee reasonable care for their safety. That duty reaches hazards the owner knows about and hazards a reasonable inspection would have found.</p>"
         '<h4>Social Guests Are Licensees With Narrower Protection</h4>'
         "<p>The most common licensee is a social guest, according to the same Sims decision. A host owes a licensee no duty to make the property safe. The host must use reasonable care in activities on the land and warn the guest about concealed dangers the host already knows about. A fall at a friend's house near Rembert C. Dennis Boulevard turns on what the homeowner knew before you arrived.</p>"
         '<h3>Open and Obvious Hazards Do Not Always End the Claim</h3>'
         '<p>Insurers reach for the open and obvious defense early. Sims v. Giles quoted Restatement (Second) of Torts section 343A, which says an owner is not liable for a danger that was known or obvious to the visitor. The same rule keeps the owner responsible when it should anticipate the harm anyway. Comment f to that section names distraction as a reason to expect a visitor to miss what is obvious. A shopper looking up at a sale display the store built to draw attention can fit that exception.</p>'
         '<h2>When Is a Moncks Corner Store Liable for a Spill on Its Floor?</h2>'
         "<p>Picture the places people shop, eat, and fill up in Moncks Corner. Grocery aisles, gas station restrooms, and restaurant entryways along Highway 52 and North Live Oak Drive all see spilled drinks and tracked-in rain. South Carolina requires a merchant to keep aisles and passageways in reasonably safe condition, but a merchant is not an insurer of its customers' safety.</p>"
         '<p>The South Carolina Supreme Court confirmed the test in <a href="https://www.sccourts.org/media/opinions/HTMLFiles/SC/25254.htm" rel="noopener" target="_blank">Wintersteen v. Food Lion, Inc.</a>, decided in 2001. A shopper slipped on a puddle of clear liquid near a self-service soda fountain with an ice dispenser. She argued the store should answer for a hazard its own setup made likely. The court declined. It held that a storekeeper is liable only if it put the substance on the floor or had actual or constructive notice of it.</p>'
         '<p>Here is the part most online slip and fall articles skip. Some courts elsewhere let a self-service setup stand in for notice, and Wintersteen acknowledged that approach before rejecting it. Your claim needs proof of one of the two routes below. The records a lawyer pulls decide how strong that proof is, so nobody can grade a store claim from the injury alone.</p>'
         '<h3>Proof the Store Created the Hazard</h3>'
         '<p>The first route skips notice entirely. If an employee created the danger, the store already knew about it. Wintersteen repeats the rule that a plaintiff can win by showing a specific act of the store created the dangerous condition. These situations often fit that route.</p>'
         '<ul><li>An employee mopped an aisle and set out no wet floor sign.</li><li>A stocker left a pallet, a box, or shrink wrap in a walkway.</li><li>A produce case misted water onto the tile below it.</li><li>A crew waxed or buffed a floor and left it slick where customers walk.</li></ul>'
         "<p>Each one points to something the store's own staff did.</p>"
         '<h3>Proof the Store Knew or Should Have Known</h3>'
         "<p>The second route is notice. Actual notice means the store knew about the hazard. Constructive notice means the hazard sat there long enough that a reasonable inspection would have found it. Many store cases turn on this route, since a customer usually spilled the liquid, not an employee. Both kinds of notice are proved with the store's own people and records.</p>"
         '<h4>Actual Notice From Employees and Earlier Complaints</h4>'
         '<p>Actual notice is the cleanest proof. A cashier who saw the spill and kept ringing up groceries gives it to you. So does a customer who told a manager about the puddle ten minutes before you fell. Get the names of witnesses at the scene, because the store controls its own employee list and has no reason to volunteer the helpful ones.</p>'
         '<h4>Constructive Notice and How Long the Hazard Sat There</h4>'
         '<p>Constructive notice is a question of time. The longer a hazard stayed on the floor, the stronger the argument that a reasonable inspection would have caught it. No statute sets a number of minutes. Two kinds of records usually answer the question, and both can disappear fast.</p>'
         '<h5>Surveillance Video Shows the Clock</h5>'
         '<p>Store cameras often record the aisle before, during, and after a fall. That footage can show when the spill happened and how many employees walked past it. Many systems overwrite footage on a rolling schedule, so a written preservation request should go out within days. A lawyer can send that request the same week you call.</p>'
         '<h5>Sweep Logs and Inspection Records Fill the Gaps</h5>'
         '<p>Many grocery and big-box stores keep sweep logs, floor walk sheets, or inspection checklists. Those records show when an employee last checked the aisle where you fell. A long gap in a busy store can support constructive notice. A missing log raises its own question about whether anyone was checking at all.</p>'
         '<h2>Who Is Responsible for a Fall at a Moncks Corner Apartment or Shopping Center?</h2>'
         '<p>Not every fall happens inside a store. Apartment stairs, parking lots, and sidewalks in front of strip centers produce their own claims, and ownership there is often split. The tenant, the landlord, and a management company can each control a different piece of the same walkway.</p>'
         '<p>For rentals, the South Carolina Residential Landlord and Tenant Act answers part of the question. Section 27-40-440(a)(3) requires a landlord to keep all common areas of the premises in reasonably safe condition. A loose stair tread in a shared stairwell at a complex off Highway 52 is the kind of hazard that statute speaks to.</p>'
         '<p>Commercial property works through the lease. A shopping center lease usually says whether the owner or the tenant maintains the parking lot, the sidewalk, and the storefront entry. That document decides who gets named, and sometimes both do.</p>'
         '<h2>What Changes When the Town, Berkeley County, or the State Owns the Property?</h2>'
         '<p>Moncks Corner is the Berkeley County seat, so public buildings, town sidewalks, and county property sit close together. ABC News 4 reported in June 2026 that the town won a $1.2 million grant for new sidewalks on Rembert C. Dennis Boulevard and Stony Landing Road. A fall on any of that public ground follows different rules than a fall in a store.</p>'
         '<p>A fall on government property runs through the <a href="https://www.scstatehouse.gov/code/t15c078.php" rel="noopener" target="_blank">South Carolina Tort Claims Act</a>. Section 15-78-40 makes a public body liable like a private person, subject to the Act\'s limits. Section 15-78-60 then carves out dozens of exceptions, and several of them target the places people fall.</p>'
         '<h3>Exceptions That Can Block a Claim Against a Public Owner</h3>'
         '<p>Section 15-78-60 lists more than 30 situations where a governmental entity is not liable. Three of them come up often in fall claims. Each one sets a different notice rule. The same crack in the concrete can support a strong claim in one place and no claim at all in another. Check which item fits your fall before a claim goes out.</p>'
         '<h4>Rain, Ice, and Weather on Public Walkways</h4>'
         "<p>Item 8 bars claims for snow or ice and for temporary or natural conditions on a public way caused by weather. The exception drops away when an employee's negligent act caused the snow or ice. A rain puddle on a town sidewalk usually falls inside the exception. A walkway that a county crew hosed down on a freezing morning may not.</p>"
         '<h4>Sidewalk and Street Defects Someone Else Caused</h4>'
         "<p>Item 15 covers highways, streets, bridges, and other public ways. The public body that maintains the way is not liable for a defect a third party caused. Liability returns when it failed to fix the defect within a reasonable time after actual or constructive notice. A utility trench left uneven or a contractor's debris on a walkway fits that pattern. Complaints to the town or county before your fall become the evidence of notice.</p>"
         '<h4>Parks and Playgrounds Require Actual Notice</h4>'
         '<p>Item 16 is the strictest of the three. It covers public property used as a park, playground, or open recreation area. The entity is liable there only when it failed to fix a defect within a reasonable time after actual notice. Constructive notice is not enough. A loose boardwalk plank at a county or town park needs proof that someone reported it before you fell.</p>'
         '<h3>Deadlines and Caps on Claims Against Public Owners</h3>'
         '<p>Public property claims run on a shorter, stricter clock than claims against a store. The Tort Claims Act sets its own filing rules and its own limit on recovery. Put these numbers on a calendar right away.</p>'
         '<ul><li>Section 15-78-110 requires suit within two years after the loss was or should have been discovered.</li><li>A verified claim filed first under Section 15-78-80 stretches that deadline to three years, and it must be received within one year.</li><li>The public body then has 180 days to allow or deny the claim, and silence counts as a denial.</li><li>Section 15-78-120 caps recovery at $300,000 per person and $600,000 per occurrence, with no punitive damages.</li></ul>'
         '<p>Sometimes nobody knows whether the town, the county, or the state maintains a stretch of sidewalk. Section 15-78-80 lets a verified claim go to the Attorney General when the proper defendant is in doubt. Whether an exception or the cap applies turns on facts a lawyer has to check, starting with who maintains the exact spot.</p>'
         '<h2>How a Moncks Corner Slip and Fall Lawyer Handles Shared Fault and Outside Contractors</h2>'
         '<p>Almost every fall claim draws a shared fault argument. Were you looking at your phone? Were your shoes wrong for the rain? Did you walk right past the sign? Those arguments go straight to your percentage, and your percentage goes straight to the check.</p>'
         '<p>Two rules decide how much that percentage costs you. One dates to 1991. The other took effect on January 1, 2026, and many summaries still describe the old version. Neither rule tells you what your own case is worth, because that depends on evidence a lawyer has to weigh.</p>'
         '<h3>The 50% Line From Nelson v. Concrete Supply</h3>'
         '<p>South Carolina adopted modified comparative negligence in Nelson v. Concrete Supply Co. in 1991. You recover as long as your negligence is not greater than the combined negligence of the defendants. Your award then drops by your share. At 50%, you still recover half, and at 51% you recover nothing. Some summaries say a plaintiff at exactly 50% is barred, and Nelson says otherwise.</p>'
         '<h3>Cleaning Contractors and the 2026 Empty Chair Rule</h3>'
         "<p>Section 15-38-15, rewritten by 2025 Act No. 42, lets a jury assign fault to a tortfeasor who is not a defendant. That party must be disclosed within 180 days of the lawsuit's start unless a court finds good cause, and you may add it as a defendant. A defendant found less than 50% at fault then pays only its own share, unless its conduct was willful, wanton, reckless, or intentional. In a fall case, the parties who can end up on that verdict form include these.</p>"
         '<ul><li>The store or business that operated the space where you fell.</li><li>The property owner that leased the building or parking lot to that business.</li><li>A management company hired to run an apartment complex or shopping center.</li><li>A cleaning, landscaping, or maintenance contractor that worked the area.</li></ul>'
         '<p>Say a jury finds a store 40% at fault and a cleaning contractor 60% at fault. The store pays 40% of the damages, and the rest depends on whether the contractor has coverage. Finding every company that touched the floor, and its insurer, belongs in the first weeks of a case.</p>'
         '<h2>Where a Moncks Corner Fall Case Is Treated and Filed</h2>'
         '<p>Local geography shapes a fall claim from the first hour. Emergency care, the court that would hear a lawsuit, and the magistrate court for small claims all sit inside Moncks Corner.</p>'
         '<p>HCA Healthcare Moncks Corner ER, a part of Trident Hospital, is at 401 North Live Oak Drive and is open 24 hours. The emergency record written there is often the earliest account of how you fell, so check your copy for mistakes. Hip fractures, head injuries, and spinal injuries can become <a href="[[catastrophic-injury-attorneys-in-summerville]]">catastrophic injury claims</a>, and a fatal fall becomes a <a href="[[wrongful-death-attorneys-in-summerville]]">wrongful death claim</a> for the family.</p>'
         '<h3>Circuit Court at the Berkeley County Courthouse</h3>'
         '<p>A slip and fall lawsuit in Berkeley County is filed in the Court of Common Pleas at the Berkeley County Courthouse, 300-B California Avenue. Berkeley County sits in the Ninth Judicial Circuit with Charleston County. Section 15-3-530(5) gives you three years to sue a private owner for an injury to the person, generally counted from the fall. Filing does not mean trial, and how long a case runs depends on the injuries and the evidence in it.</p>'
         '<h3>Magistrate Court for Claims of $7,500 or Less</h3>'
         "<p>Smaller falls sometimes belong in magistrate court. Section 22-3-10 gives magistrates civil jurisdiction over injury claims when the damages claimed do not exceed $7,500. Berkeley County's Small Claims North magistrate court sits at 223 North Live Oak Drive in Moncks Corner. A larger claim belongs in circuit court, and which court fits yours depends on bills and lost wages a lawyer can total with you.</p>"
         '<h2>What to Do in the First Days After a Moncks Corner Fall</h2>'
         '<p>The evidence in a fall case is fragile. Spills get mopped, video gets overwritten, and a cracked sidewalk slab gets patched. The first few days decide what proof still exists when an adjuster starts asking questions.</p>'
         '<p>Each step below ties to a rule covered above. Do what you can, and never let the list delay medical care.</p>'
         '<ul><li>Get checked the same day at HCA Healthcare Moncks Corner ER or by your own doctor, since a treatment gap invites a causation fight.</li><li>Ask the manager to write an incident report, and photograph it if nobody will hand you a copy.</li><li>Photograph the floor, the lighting, your shoes, and the spot where a wet floor sign should have been.</li><li>Write down the names of employees and customers who saw the hazard, because they can prove actual notice under Wintersteen.</li><li>Send the store a written request to keep its video and sweep logs from the day you fell.</li><li>Note the exact spot of a public sidewalk fall, so a verified claim reaches the right town, county, or state office.</li></ul>'
         "<p>Hold off on a recorded statement to the owner's liability insurer until you know who controlled the floor. That interview tends to focus on your attention and your footwear, which is where a fault percentage comes from.</p>"
         '<h2>Questions Moncks Corner Fall Victims Ask About Liability</h2>'
         '<p>Here are four questions people ask about liability after a fall in Berkeley County. Each short answer names the rule behind it, so you can check the source yourself. The right answer for your own fall still depends on who owned the property and what the records show.</p>'
         '<h3>Can I Sue a Store if There Was No Wet Floor Sign?</h3>'
         "<p>A missing sign helps, but it is not the whole case. Under Wintersteen, you still need proof the store created the hazard or had notice of it. A missing sign next to an employee's mop bucket can prove both at once.</p>"
         '<h3>Is a Parking Lot Fall a Premises Liability Claim in South Carolina?</h3>'
         '<p>Yes. Parking lots, sidewalks, and entryways are part of the premises. The lease usually decides whether the store, the property owner, or a management company answers for them.</p>'
         "<h3>What Is the Deadline if My Child Fell on Someone Else's Property?</h3>"
         '<p>Section 15-3-40 pauses the clock while a child is under 18. The extension never runs past one year after the child turns 18, so acting sooner is safer. Section 15-78-110 applies the same tolling rule to Tort Claims Act cases.</p>'
         '<h3>Does It Matter That I Was Looking at My Phone When I Fell?</h3>'
         "<p>It can. The defense will argue distraction raised your share of the fault under Nelson. You still recover if your share is not greater than the defendants' combined share. Your award then drops by your percentage.</p>"
         '<h2>Talk to a Moncks Corner Slip and Fall Lawyer Before the Video Is Gone</h2>'
         "<p>The proof in a fall case lives in records that do not last. A Moncks Corner slip and fall lawyer at Frost Law Group can identify who controlled the floor and send preservation letters for video and sweep logs. The firm can also check whether a public owner's deadlines apply to you.</p>"
         '<p>Frost Law Group serves Berkeley, Dorchester, and Charleston counties from its office at 128 Linwood Lane in Summerville. Tara L. Frost is a former Dorchester County Magistrate Judge, and Jack C. Frost spent 14 years in law enforcement. Read more about <a href="[[about]]">the attorneys at Frost Law Group</a>.</p>'
         '<p>Call Frost First at ' + TEL + ' for a free case review. The firm answers 24/7. You can also send the details of your fall through the <a href="[[contact]]">contact page</a> and ask for a call back.</p>'
         '<p>Bring what you have. An incident report number, a few photographs, and the names of anyone who saw the hazard are enough to start. No lawyer can promise a result, and prior results do not guarantee a similar outcome.</p>'
     ),
     sources=[("Sims v. Giles, S.C. Ct. App. Op. No. 3291 (2001)", SIMS, False),
              ("Wintersteen v. Food Lion, Inc., S.C. Sup. Ct. Op. No. 25254 (2001)", WINTERSTEEN, False),
              ("S.C. Code § 27-40-440 (landlord duties)", CODE_27_40, False),
              ("S.C. Code §§ 15-78-40 to 15-78-120 (Tort Claims Act)", CODE_15_78, False),
              ("S.C. Code § 15-38-15, as rewritten by 2025 Act No. 42 (fault shared among several parties)", CODE_15_38, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code § 22-3-10 (magistrate civil jurisdiction)", CODE_22_3, False),
              ("S.C. Judicial Branch, Berkeley County courts", SCCOURTS_BERKELEY, False),
              ("ABC News 4, Moncks Corner sidewalk grant (June 2026)", ABC4_MONCKS, False)],
     related=[SLIPP, SLIPP + "/retail-slip-and-fall-lawyers-in-summerville", SLIPP + "/apartment-injury-lawyers-in-summerville", BERK + "/moncks-corner-car-accident-lawyers"])
faq_ld(p7, 'Questions Moncks Corner Fall Victims Ask About Liability')

# ----------------------------------------------------------------------------- 8. North Charleston truck claim value
p8 = post(hero_image='talk-to-a-north-charleston-truck-accident-lawyer-about-your-claims-value.jpg',
     hero_caption='An overturned tractor-trailer lies on its side across a curving highway ramp.',
     category='Truck accidents', date='2026-10-06', modified='2026-10-06',
     title='Hire a North Charleston Truck Accident Lawyer for Your Claim',
     description="A North Charleston truck accident lawyer values your claim by adding up your losses and checking each company's insurance and fault. Get a free review.",
     h1='How Does a North Charleston Truck Accident Lawyer Figure Out What Your Claim Is Worth?',
     summary='Damages, federal insurance minimums, shared fault rules and the punitive damages caps all shape what a North Charleston truck crash claim is worth.',
     body=(
         '<p>A North Charleston truck accident lawyer adds up your medical bills, lost income, and pain and suffering. Then the lawyer checks how much insurance each company carries and how a jury could split the fault. Federal rules set a $750,000 floor for most for-hire interstate freight carriers. South Carolina law decides who pays which share.</p>'
         "<p>Frost Law Group represents people hurt in tractor-trailer, dump truck, and delivery truck crashes across Charleston, Dorchester, and Berkeley counties. You work directly with an attorney, not a call center. Jack C. Frost spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office before he practiced law.</p>"
         '<p>If a semi, dump truck, or delivery truck hit you in North Charleston, call Frost Law Group at ' + TEL + ' for a free case review. The review costs nothing, and you decide what happens next.</p>'
         '<h2>What Goes Into the Value of a North Charleston Truck Accident Claim?</h2>'
         '<p>Every truck claim answers two questions. What did the crash cost you, and who can be made to pay it? The <a href="[[truck-accident-attorneys-in-summerville]]">truck accident lawyers at Frost Law Group</a> answer the first question from your records. They test the second against insurance policies and the fault rules in South Carolina law. A wreck with a loaded tractor-trailer at the I-26 and I-526 interchange can produce large losses and a short list of payers.</p>'
         '<p>No chart or formula turns an injury into a number. Insurers run software, juries use judgment, and both look at the same evidence. What your own claim is worth depends on your records, your recovery, and facts a lawyer has to review.</p>'
         '<h3>Economic Losses Come From Your Records</h3>'
         '<p>Economic damages are the losses with receipts. They include ambulance and hospital bills, surgery, therapy, prescriptions, and the care you will need later. If EMS takes you to HCA Healthcare Trident Hospital at 9330 Medical Plaza Drive, you arrive at a Level II trauma center. The trauma record written there is often the first account of your injuries, so ask for a copy and check it for mistakes.</p>'
         '<p>Lost wages cover the paychecks you missed while you healed. Lost earning capacity covers the gap between what you could have earned over your working life and what you can earn now. Pay stubs and tax returns prove the first. The second often needs testimony from a vocational rehabilitation counselor or an economist. Brain, spine, and amputation injuries can turn a truck case into one of the <a href="[[catastrophic-injury-attorneys-in-summerville]]">catastrophic injury claims</a> that need a life care plan.</p>'
         '<h3>Pain and Suffering Has No General Cap in a South Carolina Truck Case</h3>'
         '<p>Noneconomic damages cover pain, lost enjoyment of life, scarring, and mental distress. South Carolina does cap noneconomic damages in Section 15-32-220. That section is written for medical malpractice claims against health care providers, not for a crash with a commercial truck. A jury sets the number from the evidence. That evidence is your treatment history, your own testimony, and the people who see you struggle every day.</p>'
         '<h2>How Much Insurance Does a Truck Carry Under Federal Rules?</h2>'
         "<p>Insurance often sets the practical limit on a truck claim. A company can owe more than its policy covers, but collecting the excess from business assets is slow and uncertain. That is why a lawyer asks for the carrier's policy limits early.</p>"
         '<p>Federal law sets minimum liability coverage in <a href="https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-387/subpart-A/section-387.9" rel="noopener" target="_blank">the federal insurance schedule at 49 C.F.R. 387.9</a>. The minimum depends on what the truck hauls and whether it crosses state lines. A minimum is only a floor. Many carriers buy more, and only the policy itself shows the real limit on your claim.</p>'
         '<h3>The Federal Minimums by Cargo</h3>'
         '<p>The tiers below apply to trucks with a gross vehicle weight rating of 10,001 pounds or more. Here is how the minimums break down for the trucks you see on I-26, I-526, and Rivers Avenue.</p>'
         '<ul><li>For-hire carriers hauling nonhazardous property in interstate or foreign commerce must carry at least $750,000.</li><li>Carriers hauling oil, hazardous waste, or other hazardous materials generally must carry at least $1,000,000.</li><li>Certain bulk hazardous loads, such as some explosives, poison gases, and highway route controlled radioactive cargo, require at least $5,000,000.</li></ul>'
         '<p>The tier turns on the cargo, so the bill of lading and the placards on the trailer matter.</p>'
         '<h3>Trucks the $750,000 Floor Does Not Reach</h3>'
         '<p>Section 387.3 limits who has to meet the schedule. The $750,000 rule covers for-hire carriers moving property in interstate or foreign commerce. Two common kinds of trucks on local roads can fall outside it, and so can any vehicle rated under 10,001 pounds. Each gap changes where a lawyer looks for coverage, because the federal floor no longer guarantees any number.</p>'
         '<h4>Private Fleets Hauling Their Own Goods</h4>'
         "<p>A company that hauls its own nonhazardous products is a private carrier, not a for-hire carrier. Section 387.3(a) applies the federal subpart to for-hire property carriers, and subsection (b) adds hazardous materials haulers. A distributor's box truck or a manufacturer's own tractor-trailer is not bound by the $750,000 floor. Its coverage depends on its commercial auto policy and any umbrella policy above it.</p>"
         '<h4>Loads That Stay Inside South Carolina</h4>'
         '<p>A for-hire truck hauling nonhazardous freight only within South Carolina is not moving in interstate commerce. The federal $750,000 schedule does not reach that trip by its own terms. Whether a short local haul counts as interstate can turn on where the freight started. Port containers are the common local example, since a container that arrived by ship may still be moving in foreign commerce on its last short leg. SC Ports paused the Leatherman Terminal on August 1, 2026, and consolidated container work at its other two container terminals, including the North Charleston Terminal.</p>'
         '<h2>Who Pays When More Than One Company Shares the Blame?</h2>'
         '<p>Many truck crashes involve more than one company. The driver may work for a motor carrier, pull a trailer owned by a leasing company, and carry freight loaded by a shipper. A repair shop may have serviced the brakes a week earlier. Each one can carry part of the fault, and each one usually has its own insurer.</p>'
         '<p>South Carolina answers the question of who pays in <a href="https://www.scstatehouse.gov/code/t15c038.php" rel="noopener" target="_blank">Section 15-38-15 of the South Carolina Code</a>. It decides whether one company can be made to pay the whole award or only its own share. How it plays out in your case depends on evidence a lawyer still has to develop.</p>'
         '<h3>The Less Than 50% Rule for Each Defendant</h3>'
         '<p>Under Section 15-38-15(A), a defendant found less than 50% at fault pays only its own percentage of the damages. Joint and several liability does not apply to that defendant. A defendant at 50% or more stays jointly and severally liable, which means it can be made to pay the full award. This rule took effect in 2005, and the 2026 rewrite kept it.</p>'
         '<p>Here is how that can play out. Say a jury finds the motor carrier 40% at fault, the company that loaded the trailer 35%, and a car driver who cut off the truck 25%. Each one pays only its share. If that car driver carries only the state minimum of $25,000 per person under Section 38-77-140, most of that share may go uncollected. Your own underinsured coverage may fill part of the gap.</p>'
         '<h3>What the 2026 Rewrite Changed for Newer Crashes</h3>'
         '<p>The General Assembly rewrote Section 15-38-15 in 2025 Act No. 42, effective January 1, 2026. Section 11 of the act applies it only to causes of action arising or accruing after that date. A crash on Ashley Phosphate Road in December 2025 falls under the old version. A crash on the same road in March 2026 falls under the new one, and two of its changes matter most in truck cases.</p>'
         '<h4>Fault Assigned to Companies Outside the Lawsuit</h4>'
         "<p>The new version lets a jury assign fault to a tortfeasor who is not a defendant, often called the empty chair. A defendant has to disclose that company within 180 days after the suit begins, unless a court finds good cause for a later disclosure. You can then add the company as a defendant, and the amended complaint relates back to the filing date. If you do not add it, the defendant carries the burden of proving that company's fault.</p>"
         '<h5>Who the Trucking Company Cannot Blame</h5>'
         "<p>Section 15-38-15(H) keeps some parties off the verdict form. A carrier whose liability rests on its own driver's conduct cannot put that driver on the form as an empty chair. Parties who are immune from suit stay off the form. So does anyone whose conduct was willful, wanton, reckless, or intentional, and strict liability claims are excluded too.</p>"
         '<h5>Settlements With Other Companies Still Count</h5>'
         "<p>A company that settles with you before trial still goes on the verdict form under Section 15-38-15(G)(4), unless subsection (H) excludes it. The jury then assigns that company a share like any other party. Money from a settling company left off the form is credited in proportion to each defendant's share under subsection (E).</p>"
         '<h4>Alcohol Removed From the Full Liability Exception</h4>'
         '<p>The old subsection (F) made a defendant fully liable, whatever its percentage, when its conduct was grossly negligent or involved alcohol. The 2026 version removed gross negligence and alcohol from that list. It keeps full liability for willful, wanton, reckless, or intentional conduct and for the illegal use, sale, or possession of drugs. Drunk driving can still meet the reckless standard. The jury now has to make that finding, because alcohol alone no longer triggers the exception.</p>'
         '<h2>Can a North Charleston Truck Accident Lawyer Seek Punitive Damages?</h2>'
         '<p>Punitive damages punish conduct instead of paying for losses. Under Section 15-32-520(D), you have to prove by clear and convincing evidence that your harm came from willful, wanton, or reckless conduct. In a truck case, that proof often comes from driver logs, dispatch messages, and maintenance records.</p>'
         '<p>A defendant can ask for a split trial under Section 15-32-520(A). The jury first decides fault and compensatory damages, then hears punitive evidence in a second stage. Whether punitive damages fit your crash depends on what those records show. No lawyer can predict that before the evidence is in.</p>'
         '<h3>The Standard Cap and Its Yearly Adjustment</h3>'
         '<p>Section 15-32-530(A) limits most punitive awards to the greater of three times the compensatory damages or $500,000. Some online summaries leave out the three-times multiplier, which changes the math on a serious injury. Subsection (D) directs the state Revenue and Fiscal Affairs Office to adjust the $500,000 figure each year for inflation. The judge applies the cap after the verdict.</p>'
         '<h3>When the Cap Rises or Disappears</h3>'
         "<p>Section 15-32-530 sets two kinds of exceptions to the standard punitive damages cap. The first raises it, and the second removes it. Both depend on findings the trial judge makes after the verdict, based on evidence your lawyer puts in the record. In truck cases, the evidence for either one usually sits in the carrier's files and the driver's test results.</p>"
         '<h4>Profit-Driven Decisions Approved by Management</h4>'
         '<p>The cap rises to the greater of four times compensatory damages or $2 million in two situations under subsection (B). One is conduct driven mainly by unreasonable financial gain, where a managing agent or officer knew about or approved the danger. The other is conduct that could expose the defendant to a felony conviction. A dispatch policy that pushed drivers past their rest breaks is the kind of evidence the first situation looks for.</p>'
         '<h4>An Impaired Driver or a Felony Conviction Removes the Cap</h4>'
         '<p>Subsection (C) removes the cap entirely when the judge finds any one of these three facts.</p>'
         '<ul><li>The defendant intended to harm you, and the conduct did harm you.</li><li>The defendant pleaded guilty to or was convicted of a felony arising from the same conduct.</li><li>The defendant acted under the influence of alcohol or drugs, other than properly taken prescriptions, to the point that judgment was substantially impaired.</li></ul>'
         "<p>Post-crash testing records help prove the third item. Under 49 C.F.R. 382.303, a carrier must test its driver for alcohol after a fatal crash. Testing also applies after some injury or tow-away crashes where the driver gets a citation. If the alcohol test does not happen within two hours, the carrier has to record why, and it stops trying after eight hours. Drug testing attempts stop after 32 hours. Each finding looks at the defendant's own conduct, so whether a driver's impairment lifts the cap for the company is a question for your lawyer.</p>"
         '<h2>What Changes When a Government Truck Causes the Crash?</h2>'
         '<p>Not every heavy truck belongs to a private company. Garbage trucks, dump trucks, and road maintenance vehicles can belong to a city, a county, or the state. A crash with one of them runs through the South Carolina Tort Claims Act, which sets its own deadline and its own limit.</p>'
         '<p>Section 15-78-110 requires suit within two years after the loss was or should have been discovered. That stretches to three years if you file a verified claim first. The two-year limit is a full year shorter than the three-year rule in Section 15-3-530(5) for private defendants. Which rule applies depends on who owned and operated the truck, a fact a lawyer confirms from the registration and the crash report.</p>'
         '<h3>The $300,000 Tort Claims Act Limit</h3>'
         '<p>Section 15-78-120 caps recovery against a governmental entity at $300,000 per person and $600,000 per occurrence. Those caps apply no matter how many agencies are involved. A crash with a city garbage truck or a county dump truck falls under the same limit. The same section bars punitive damages and interest before judgment. A serious truck injury can exceed those numbers, and the cap does not rise with the size of your losses.</p>'
         '<h3>Your Own Underinsured Coverage Above a Statutory Cap</h3>'
         '<p>Section 38-77-160 says underinsured motorist coverage applies to damages above the at-fault driver\'s limits or above any damages cap imposed by statute. That wording can reach the gap a Tort Claims Act cap leaves behind. Underinsured coverage is optional in South Carolina, so check whether you bought it and in what amount. The same coverage can pay when a private trucking policy runs out, just as it does in <a href="[[car-accident-attorneys-in-summerville]]">car accident claims</a>. Whether it pays depends on the policy terms and your facts.</p>'
         '<h2>How Shared Fault Lowers a Truck Crash Award in South Carolina</h2>'
         "<p>Trucking insurers often argue that the car driver caused or worsened the crash. Did you change lanes into the truck's blind spot? Did you slam on the brakes in front of a loaded trailer? Those questions go straight to your percentage. South Carolina adopted modified comparative negligence in Nelson v. Concrete Supply Co. in 1991. You recover if your negligence is not greater than the combined negligence of the defendants, and your award drops by your share.</p>"
         '<p>At 30% fault, your award drops by 30%. At 50%, you still recover half, and at 51% you recover nothing. Section 56-5-6540(C) adds one protection. A seat belt violation is not admissible as evidence in a civil action, so the insurer cannot use it to raise your share. Your own percentage depends on the scene evidence, and a lawyer has to weigh it before anyone can estimate it.</p>'
         '<h2>Where a North Charleston Truck Case Is Reported and Filed</h2>'
         '<p>North Charleston crosses three county lines. Most of the city sits in Charleston County, with parts in Dorchester and Berkeley counties. That split decides which agency writes the report and which courthouse hears a lawsuit. The exact crash location can matter as much as the injury.</p>'
         '<p>Section 56-5-1260 requires a driver in an injury crash to notify the local police department when the crash happens inside a municipality. Inside city limits, that means the North Charleston Police Department. Outside them, notice goes to the county sheriff or the nearest South Carolina Highway Patrol office. You can request most crash reports from the South Carolina Department of Motor Vehicles online or with Form FR-50.</p>'
         '<p>Under Section 15-7-30, a truck crash suit can be filed in the county where the most substantial part of the conduct happened, among other options. For a North Charleston crash, that usually points to one of three circuit courthouses.</p>'
         '<ul><li>Charleston County cases go to the Charleston County Courthouse at 100 Broad Street in Charleston, in the Ninth Judicial Circuit.</li><li>Dorchester County cases go to the Dorchester County Courthouse at 5200 East Jim Bilton Boulevard in St. George, in the First Judicial Circuit.</li><li>Berkeley County cases go to the Berkeley County Courthouse at 300-B California Avenue in Moncks Corner, also in the Ninth Judicial Circuit.</li></ul>'
         '<p>Venue rules also allow other counties in some cases, such as where a defendant has its principal place of business. The right choice depends on the defendants and the facts.</p>'
         '<h2>Questions About Truck Accident Claim Value in North Charleston</h2>'
         '<p>People ask these questions after a truck crash in North Charleston, often right after the first call from an adjuster. Each answer names the rule behind it, so you can check the source yourself. Your own answer still depends on the policies, the fault evidence, and your injuries.</p>'
         '<h3>Is the $750,000 Federal Minimum the Most I Can Recover?</h3>'
         '<p>No. The $750,000 figure in 49 C.F.R. 387.9 is a minimum the carrier must buy, not a cap on your damages. Carriers can buy more coverage, and other companies can share the fault and the payment.</p>'
         '<h3>Does a Jury Know South Carolina Caps Punitive Damages?</h3>'
         '<p>No. Section 15-32-530(B) bars telling the jury about the cap. The judge reduces an award that goes over it after the verdict.</p>'
         '<h3>Does a Criminal Charge Against the Truck Driver Change My Claim?</h3>'
         '<p>It can. If the driver pleads guilty to or is convicted of a felony from the same conduct, Section 15-32-530(C)(2) removes the punitive damages cap. The criminal case and your civil claim still run separately, with different standards of proof.</p>'
         '<h3>How Long Does a Family Have to File After a Fatal Truck Crash?</h3>'
         '<p>Section 15-3-530(6) gives a family three years from the date of death to bring a <a href="[[wrongful-death-attorneys-in-summerville]]">wrongful death claim</a>. If a government truck caused the crash, the Tort Claims Act deadline in Section 15-78-110 applies instead. Evidence can disappear long before either deadline runs.</p>'
         "<h2>Talk to a North Charleston Truck Accident Lawyer About Your Claim's Value</h2>"
         "<p>The value of a truck claim sits in policies, verdict forms, and records the trucking company controls. A North Charleston truck accident lawyer at Frost Law Group can request the carrier's policy limits and identify every company that shared the fault. The firm can also check whether a public owner's shorter deadline applies to your crash.</p>"
         '<p>Frost Law Group serves Charleston, Dorchester, and Berkeley counties from 128 Linwood Lane in Summerville. Tara L. Frost is a former Dorchester County Magistrate Judge, and both attorneys graduated from the Charleston School of Law. Meet the <a href="[[about]]">attorneys at Frost Law Group</a> before you call.</p>'
         '<p>Call Frost First at ' + TEL + ' for a free case review. The firm answers 24/7. You can also send the details of your crash through the <a href="[[contact]]">contact page</a> and ask for a call back.</p>'
         "<p>Bring the crash report number, a photo of the USDOT number on the truck's cab door, and your own auto policy if you have them. No lawyer can promise a result, and prior results do not guarantee a similar outcome.</p>"
     ),
     sources=[("49 C.F.R. § 387.9 (federal minimum insurance)", ECFR_387_9, False),
              ("49 C.F.R. § 387.3 (which carriers the insurance rules cover)", ECFR_387_3, False),
              ("49 C.F.R. § 382.303 (post-crash alcohol and drug testing)", ECFR_382_303, False),
              ("S.C. Code § 15-38-15, as rewritten by 2025 Act No. 42 (fault shared among several parties)", CODE_15_38, False),
              ("S.C. Code §§ 15-32-220, 15-32-520 and 15-32-530 (damages caps and punitive damages)", CODE_15_32, False),
              ("S.C. Code §§ 15-78-110 and 15-78-120 (Tort Claims Act deadline and caps)", CODE_15_78, False),
              ("S.C. Code §§ 38-77-140 and 38-77-160 (minimum and UIM coverage)", CODE_38_77, False),
              ("S.C. Code § 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code § 15-7-30 (venue)", CODE_15_7, False),
              ("S.C. Code §§ 56-5-1260 and 56-5-6540 (crash reports and seat belts)", CODE_56_5, False),
              ("S.C. Department of Public Health, trauma system", DPH_TRAUMA, False),
              ("Live 5 News, SC Ports pauses Leatherman Terminal (June 2026)", LIVE5_LEATHERMAN, False)],
     related=[TRUCKP, CHS + "/truck-accident-lawyers-in-charleston-county", TRUCKP + "/who-is-liable-in-a-truck-accident", CHS + "/north-charleston-personal-injury-lawyers"])
faq_ld(p8, 'Questions About Truck Accident Claim Value in North Charleston')

# ----------------------------------------------------------------------------- 9. Charleston catastrophic injury, the insurance company's doctor
# October 12, 2026 draft from Legal Leads Group. Same conversion as the October batch: the DNI number replaced the draft's
# tracking number, the contingency fee clause came out of the CTA (the template and footer carry the fee wording), and two
# Rule 7.4 words that described the rules' own text ("certified" examiner, the drafters' "experts") were reworded. The
# Rule 35, Rule 37, 38-77-160, 15-78-110, Schlagenhauf and federal court facts were checked against the sources below on
# October 12. The photos under H2s 2 and 4 are listed in images.json under this post's slug.
CATP = "catastrophic-injury-attorneys-in-summerville"
SCRCP_35 = "https://www.sccourts.org/resources/judicial-community/court-rules/civil/rule-35/"
SCRCP_37 = "https://www.sccourts.org/resources/judicial-community/court-rules/civil/rule-37/"
FRCP_35 = "https://www.law.cornell.edu/rules/frcp/rule_35"
SCHLAGENHAUF = "https://www.law.cornell.edu/supremecourt/text/379/104"
USC_1332 = "https://www.law.cornell.edu/uscode/text/28/1332"
USC_1441 = "https://www.law.cornell.edu/uscode/text/28/1441"
SCD_LOCATIONS = "https://www.scd.uscourts.gov/Court/location.asp"
SCCOURTS_CHARLESTON = "https://www.sccourts.org/courts/courthouse-search/charleston/"

p9 = post(hero_image='talk-to-a-charleston-catastrophic-injury-lawyer-before-any-insurance-medical-exam.jpg',
     hero_caption='A doctor in a white coat holds a chart while examining an older man who presses a hand to his hip.',
     category='Catastrophic injuries', date='2026-10-12', modified='2026-10-12',
     title='IME Order? See a Charleston Catastrophic Injury Lawyer',
     description="Before a lawsuit, the other driver's insurer cannot order an IME. A Charleston catastrophic injury lawyer explains when a judge can. Call for a free review.",
     h1="Can a Charleston Catastrophic Injury Lawyer Keep You Away From the Insurance Company's Doctor?",
     summary="Who can make you see an insurance doctor after a Charleston crash, when a judge can order the exam, and the Rule 35 protections that come with it.",
     body=(
         "<p>Before a lawsuit, the other driver's insurer cannot make you see its doctor. Once you sue, a Charleston catastrophic injury lawyer cannot always block an exam. South Carolina Rule 35 requires a court order, good cause, and a claim over $100,000 in actual damages. Your own doctor may attend, and the exam usually stays in your county or your doctor's.</p>"
         "<p>Frost Law Group represents people with life-changing injuries across Charleston, Dorchester, and Berkeley counties. Brain injuries, spinal cord damage, amputations, and severe burns are claims where the extent of the harm drives the fight. You work directly with an attorney, not a call center. Jack C. Frost spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office before he practiced law.</p>"
         '<p>If an insurer wants you to see its doctor after a Charleston crash, call Frost Law Group at ' + TEL + ' for a free case review. The call is free, and you stay in charge of what happens next.</p>'
         '<h2>Who Can Ask You to See an Insurance Doctor After a Charleston Catastrophic Injury?</h2>'
         '<p>The letter can land weeks after the Charleston Police Department writes the crash report. It asks you to attend an independent medical exam, often called an IME. The <a href="[[catastrophic-injury-attorneys-in-summerville]]">catastrophic injury attorneys at Frost Law Group</a> start with one question. Who is asking? A brain injury from a wreck on I-26 or a spinal cord injury on the Arthur Ravenel Jr. Bridge can draw requests from three different directions.</p>'
         '<p>Each one gets its power from a different source.</p>'
         "<ul><li>The at-fault driver's liability insurer has no contract with you and no court order before a lawsuit.</li><li>Your own auto insurer may point to a policy clause that lists a medical exam among your duties after a crash.</li><li>The defense lawyers in a filed lawsuit can ask a judge for an order under Rule 35 of the South Carolina Rules of Civil Procedure.</li></ul>"
         '<p>Your answer depends on which of the three is asking. So do the consequences of saying no.</p>'
         "<h3>The Other Driver's Insurer Cannot Order an Exam</h3>"
         '<p>An adjuster for the driver who hit you may ask for an IME while the claim is still in negotiation. Before a lawsuit, that request has no legal force behind it. Rule 35 works only through the court where an action is pending, so no order can exist until a case is filed. You can decline, and a lawyer can answer the request in writing. Refusing can slow settlement talks, and whether that tradeoff is worth it turns on what your medical records already show.</p>'
         '<h3>Your Own Policy May Require One</h3>'
         '<p>Your own insurer stands in a different spot, because you signed a contract with it. Many auto policies list a medical exam by a doctor the company chooses among your duties after an accident. That duty usually attaches to medical payments or uninsured motorist claims. Read the duties section of your policy before you refuse. A refusal there can put those benefits at risk under the policy\'s own terms.</p>'
         '<h3>Your Underinsured Motorist Carrier Can Defend the Lawsuit</h3>'
         "<p>Catastrophic claims often outgrow the at-fault driver's policy, which brings your underinsured motorist coverage into play. Section 38-77-160 of the South Carolina Code requires the lawsuit papers to be served on that carrier. It then has 30 days to appear and defend in the name of the at-fault driver. If the at-fault insurer pays its limits, the underinsured carrier may take control of the defense. A motion for an exam can then come from your own insurance company. Frost Law Group explains how <a href=\"[[car-accident-attorneys-in-summerville/uninsured-motorist-coverage-in-south-carolina]]\">uninsured and underinsured motorist coverage in South Carolina</a> works.</p>"
         '<h2>When Can a Charleston County Judge Order a Defense Medical Exam?</h2>'
         f'<p>Once you file suit, the rules change. A lawsuit over a Charleston crash is often filed in the Court of Common Pleas. That court sits at the Charleston County Courthouse, 100 Broad Street, in the Ninth Judicial Circuit. The defense can then file a motion asking a circuit judge to order an exam. The judge decides under <a href="{SCRCP_35}" rel="noopener" target="_blank">Rule 35 of the South Carolina Rules of Civil Procedure</a>, not the insurer.</p>'
         '<p>Rule 35 sets several conditions before any exam can be ordered. They protect you, but none of them guarantees a judge will say no. Whether an order issues in your case hinges on the injuries you claim and the facts each side puts in front of the court.</p>'
         '<h3>The $100,000 Actual Damages Threshold</h3>'
         '<p>South Carolina added a condition the federal rule never had. Rule 35(a) applies only when “the amount in controversy exceeds $100,000 actual damages.” The drafters\' note says the first paragraph tracks the federal rule except for that limitation. In a catastrophic injury case, the claimed damages usually clear that bar with room to spare. The threshold matters more in a smaller claim, where it can take a court-ordered exam off the table.</p>'
         '<h3>Good Cause and a Condition in Controversy</h3>'
         '<p>The defense also has to show that your physical or mental condition is in controversy and that good cause exists. The order can issue only on a motion, with notice to you and to every party. A judge does not sign one because an adjuster wants it. The motion has to give reasons tied to the claims you actually make.</p>'
         '<h4>Brain Injury Claims Put Your Mental Condition at Issue</h4>'
         "<p>The drafters' note says the South Carolina rule borrows its first paragraph from the federal rule. That makes the U.S. Supreme Court's reading of the federal text worth knowing. In Schlagenhauf v. Holder, 379 U.S. 104 (1964), the Court said conclusory allegations in the pleadings do not meet these requirements. It also said a negligence plaintiff who asserts a mental or physical injury places that injury in controversy. A claim for memory loss or personality change after a brain injury can open the door to a mental exam.</p>"
         '<h4>What the Order Has to Spell Out</h4>'
         '<p>An order under Rule 35(a) must specify the time, place, manner, conditions, and scope of the exam. It must also name the person or persons who will perform it. The order then goes to the examiner, so the doctor knows the limits too. Those terms are where a lawyer pushes for protections, such as how long testing runs or which injuries the doctor may examine.</p>'
         '<h2>Protections the South Carolina Rule Gives You That Federal Courts Do Not</h2>'
         '<p>Why does a South Carolina exam look different from one ordered in federal court? The second paragraph of Rule 35(a) is homegrown. The drafters\' note says it “is new and is not in the Federal Rule,” and it limits how the exam device is used. Those limits give you three protections that the federal rule does not write into its text.</p>'
         "<p>Each protection still has an exception a judge can apply. A 1986 amendment gave courts discretion over location and timing when the facts justify it. How the rule plays out for you rests on the order the judge signs. Frost Law Group's <a href=\"[[personal-injury-attorneys-in-charleston-county/charleston-personal-injury-lawyers]]\">Charleston personal injury lawyers</a> read that order line by line before you go.</p>"
         '<h3>Your Own Doctor Can Be in the Room</h3>'
         f'<p>Rule 35 says plainly that the physician of the party to be examined may be present at the examination. That can be your neurologist, your spine surgeon, or your rehabilitation doctor. In the Lowcountry region, the state <a href="{DPH_TRAUMA}" rel="noopener" target="_blank">Department of Public Health lists MUSC as an Adult Level I trauma center</a>. A treating doctor at MUSC may know your injury better than anyone in the exam room. Whether that doctor has time to attend is a practical question to raise early.</p>'
         "<h3>The Exam Stays in Your County or Your Doctor's</h3>"
         "<p>Unless the parties agree or the court finds good cause, the exam takes place in the county where you or your physician resides. For a Charleston resident, that usually means an office in Charleston County. The rule does not send a West Ashley resident with a spinal cord injury on a long drive by default. The test also looks at where your physician resides. A patient who moved to Summerville after the crash may have two counties in play. The court gives special consideration to your convenience and your doctor's, and reasonable consideration to the examining doctor's.</p>"
         '<h3>Objecting to the Doctor the Defense Picks</h3>'
         "<p>You can object to the physician the defense names. If the parties cannot agree on who should do the exam, the court may designate a physician. The jury never learns the court chose that doctor, because the rule makes the designation inadmissible at trial. An objection might rest on the doctor's specialty or on the doctor's past work for insurers, and the judge decides whether it is reasonable.</p>"
         "<h2>What You Can Get From the Examiner's Report Under Rule 35(b)</h2>"
         '<p>The exam ends, and a report follows. Do you get to see it? Under Rule 35(b)(1), you or your lawyer can ask for it, and the party that caused the exam must deliver a copy. The report has to be written and detailed.</p>'
         '<p>The rule spells out what that report must contain.</p>'
         "<ul><li>The report sets out the examining physician's findings.</li><li>It includes the results of all tests made.</li><li>It states the physician's diagnoses and conclusions.</li><li>It comes with like reports of all earlier examinations of the same condition.</li></ul>"
         '<p>That last item reaches earlier reports on the same condition, not only the newest one. Asking for the report also starts a trade, and that trade has a cost a lawyer weighs first.</p>'
         '<h3>The Report Trade After You Ask for a Copy</h3>'
         "<p>Once the defense delivers its report, it gets something back. Rule 35(b)(1) entitles it to a like report of any examination of the same condition, made before or after the defense exam. The drafters wrote that the goal is to encourage settlement when the two sides' medical opinions show no significant difference. When your treating doctors' findings are strong, that exchange can work in your favor.</p>"
         "<h4>Your Treating Doctors' Reports Go to the Defense</h4>"
         "<p>A neuropsychologist's retest or a surgeon's follow-up visit can fall inside that return duty. The rule carves out one exception for a report about a person who is not a party. If the party shows it cannot obtain that report, it does not have to hand it over. A parent suing over an injured child may face that situation with a provider who will not release records.</p>"
         '<h4>An Examiner Who Will Not Write a Report</h4>'
         "<p>Rule 35(b)(1) lets the court order a report delivered on terms that are just. If a physician fails or refuses to make a report, the court may exclude that physician's testimony at trial. A defense doctor who examines you and then produces nothing risks losing the chance to testify. Your lawyer can raise that remedy if the written report never arrives.</p>"
         '<h3>The Privilege Waiver That Comes With the Report</h3>'
         "<p>Asking for the report has a price. Rule 35(b)(2) says that obtaining the report waives any privilege you may have over other examiners' testimony about the same condition. That is why a lawyer decides whether to ask for it, instead of asking by reflex. How far the waiver reaches in your case varies with the claims you bring and the doctors involved.</p>"
         '<h4>Asking for the Report or Deposing the Examiner</h4>'
         '<p>Two acts trigger the waiver. The first is requesting and obtaining the report of the ordered exam. The second is taking the deposition of the examiner. Either step opens the door, so a lawyer plans the two moves together and decides on both before taking either one.</p>'
         '<h5>Every Person Who Examines the Same Condition</h5>'
         '<p>The waiver covers the testimony of every other person who has examined you, or later examines you, for the same condition. Past examiners and future ones both fall inside it. An unrelated condition stays outside, because the rule ties the waiver to the same mental or physical condition.</p>'
         '<h5>This Lawsuit and Any Other Over the Same Controversy</h5>'
         '<p>The waiver applies in the action where the exam happened. Rule 35(b)(2) also extends it to any other action involving the same controversy. A separate suit over the same crash against another driver or an insurer can fall within that phrase, depending on the claims in each case.</p>'
         '<h4>Agreed Exams Follow the Same Rules</h4>'
         '<p>Not every exam needs a motion. The lawyers can set an exam by agreement instead. Rule 35(b)(3) applies the report and waiver rules to an agreed exam unless the agreement expressly says otherwise. That makes the written agreement the place to settle terms on reports, waiver, and scope.</p>'
         '<h2>What Changes if Your Case Moves to Federal Court in Charleston?</h2>'
         '<p>Sometimes the case leaves 100 Broad Street. A suit against an out-of-state trucking company or other business can be removed to federal court under 28 U.S.C. 1332(a) and 1441. That generally requires parties who are citizens of different states and more than $75,000 at stake. In Charleston, the U.S. District Court sits at the J. Waties Waring Judicial Center, 83 Meeting Street, and the courthouse at 85 Broad Street.</p>'
         '<p>Federal Rule of Civil Procedure 35 then governs the exam. It differs from the state version in four ways.</p>'
         '<ul><li>The federal rule has no $100,000 threshold.</li><li>It allows an exam by any suitably licensed or credentialed examiner, while the South Carolina text names a physician.</li><li>It has no clause that lets your own physician attend.</li><li>It has no county rule, so the place is whatever the order specifies.</li></ul>'
         "<p>The 1991 committee note says the word suitably lets a federal judge assess the examiner's credentials. That matters in a brain injury case, where a neuropsychologist may run the testing. Whether removal is proper rests on the identity and citizenship of each defendant. Interstate carriers often fit that pattern, so Frost Law Group's <a href=\"[[personal-injury-attorneys-in-charleston-county/truck-accident-lawyers-in-charleston-county]]\">truck accident lawyers in Charleston County</a> check the forum early.</p>"
         '<h2>What Happens if You Skip a Court-Ordered Exam in Charleston County?</h2>'
         "<p>Missing a court-ordered exam can damage a strong claim. Under Rule 37(b)(2) of the South Carolina Rules of Civil Procedure, a judge can respond when a party fails to obey a Rule 35 order. The court can treat facts as established in the defense's favor or bar you from offering certain evidence. It can also strike pleadings, stay the case, or dismiss the claim.</p>"
         '<p>One sanction is off the table. Rule 37(b)(2)(D) allows contempt for disobeying most orders, but not an order to submit to a physical or mental examination. The court must still make the party who disobeyed, the advising lawyer, or both pay reasonable expenses, including attorney\'s fees. That changes only if the failure was substantially justified or other circumstances make the award unjust. Which sanction a judge chooses depends on the reason and the history of the case. If a medical problem gets in the way, call your lawyer before the appointment.</p>'
         '<h2>How a Charleston Catastrophic Injury Lawyer Prepares You for a Defense Medical Exam</h2>'
         '<p>The defense doctor is not there to treat you. The visit produces evidence, and every answer can end up in a report. Preparation keeps your account consistent with the records your treating doctors already wrote.</p>'
         '<p>These steps come from the rule itself and from the records a catastrophic case builds.</p>'
         '<ul><li>Read the order or written agreement first, since Rule 35 requires it to set the time, place, manner, conditions, and scope.</li><li>Ask your treating physician whether he or she can attend, since the South Carolina rule allows that doctor to be present.</li><li>Bring a list of your medications and treatment dates, including any admission at MUSC, so your history matches the chart.</li><li>Answer questions honestly without guessing, and tell your lawyer about any question outside the scope the order allows.</li><li>Write down when the exam started and ended, which tests were run, and anything that caused pain, as soon as you leave.</li></ul>'
         '<p>Your notes become a check on the report when it arrives. If the report describes a test that never happened, your lawyer can use that record. How much any of this matters turns on the injuries and the examiner, which a lawyer reviews case by case.</p>'
         '<h2>Questions Charleston Families Ask About Insurance Medical Exams</h2>'
         '<p>These questions tend to come up during the week an exam letter or court motion arrives. Each answer names the rule behind it, so you can check the source yourself. Your own situation still turns on the order, the insurer, and the injuries in your file.</p>'
         '<h3>Is an Independent Medical Exam Really Independent?</h3>'
         "<p>The name suggests neutrality, but the defense usually proposes the doctor and pays the bill. South Carolina's Rule 35 never uses the word independent. It calls the visit a physical or mental examination by the physician the order names.</p>"
         '<h3>Can I Record the Exam or Bring Someone With Me?</h3>'
         '<p>Rule 35 does not mention recording, and it names only your own physician as someone who may be present. The order sets the manner and conditions of the exam. Raise recording or another observer before the exam date, not at the door. Ask your lawyer to put any agreement in writing.</p>'
         '<h3>Can the Defense Ask to Examine My Child?</h3>'
         '<p>Yes, in the right case. Rule 35(a) reaches a person in the custody or under the legal control of a party. A parent who sues for an injured child can be ordered to produce the child. Rule 37(b)(2)(E) lets a parent who truly cannot produce the child show that inability to avoid sanctions.</p>'
         '<h3>How Long Do I Have to File a Catastrophic Injury Lawsuit in South Carolina?</h3>'
         '<p>Section 15-3-530(5) gives most personal injury claims three years. Claims against a government agency fall under the South Carolina Tort Claims Act. Section 15-78-110 generally allows two years, or three if a verified claim under Section 15-78-80 is filed first. That claim must be received within one year after the loss was or should have been discovered. Frost Law Group\'s page on the <a href="[[car-accident-attorneys-in-summerville/south-carolina-car-accident-statute-of-limitations]]">South Carolina car accident statute of limitations</a> covers the exceptions.</p>'
         '<h2>Talk to a Charleston Catastrophic Injury Lawyer Before Any Insurance Medical Exam</h2>'
         '<p>An exam request after a brain or spinal cord injury is a turning point in the claim. A Charleston catastrophic injury lawyer at Frost Law Group can tell you who is asking, what power they have, and which Rule 35 protections apply. The firm can also negotiate the terms of an order or agreement before you walk into the examiner\'s office.</p>'
         '<p>Frost Law Group serves Charleston, Dorchester, and Berkeley counties from 128 Linwood Lane, Summerville, SC 29483. <a href="[[attorneys/tara-frost]]">Tara L. Frost</a> is a former Dorchester County Magistrate Judge, and both attorneys graduated from the Charleston School of Law.</p>'
         '<p>Call Frost First at ' + TEL + ' for a free case review. The firm answers 24/7. You can also send a short note about the exam request through the <a href="[[contact]]">contact page</a>.</p>'
         '<p>Bring the exam letter or motion, the declarations page from your auto policy, and a list of your treating doctors. No lawyer can promise a result, and prior results do not guarantee a similar outcome.</p>'
     ),
     sources=[("S.C. Rule of Civil Procedure 35 and drafters' notes (physical and mental examinations)", SCRCP_35, False),
              ("S.C. Rule of Civil Procedure 37 (sanctions for failing to obey an order)", SCRCP_37, False),
              ("Schlagenhauf v. Holder, 379 U.S. 104 (1964)", SCHLAGENHAUF, False),
              ("Federal Rule of Civil Procedure 35 and the 1991 committee note", FRCP_35, False),
              ("28 U.S.C. § 1332 (diversity jurisdiction)", USC_1332, False),
              ("28 U.S.C. § 1441 (removal)", USC_1441, False),
              ("S.C. Code § 38-77-160 (underinsured motorist coverage)", CODE_38_77, False),
              ("S.C. Code § 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code §§ 15-78-80 and 15-78-110 (Tort Claims Act claims and deadline)", CODE_15_78, False),
              ("S.C. Judicial Branch, Charleston County courthouse", SCCOURTS_CHARLESTON, False),
              ("U.S. District Court for the District of South Carolina, court locations", SCD_LOCATIONS, False),
              ("S.C. Department of Public Health, trauma system", DPH_TRAUMA, False)],
     related=[CATP, CHS + "/charleston-personal-injury-lawyers", CARP + "/uninsured-motorist-coverage-in-south-carolina", CHS + "/truck-accident-lawyers-in-charleston-county"])
faq_ld(p9, 'Questions Charleston Families Ask About Insurance Medical Exams')

# ----------------------------------------------------------------------------- 10. Ladson slip and fall, churches and charities
# October 19, 2026 draft from Legal Leads Group, published October 20. Same conversion as the October batch: the DNI
# number replaced the draft's tracking number, the contingency fee clause came out of the CTA (the template and footer
# carry the fee wording), and the draft's metadata block stays out of the page copy. The title and description are the
# draft's own. The photos under H2s 1 and 5 are listed in images.json under this post's slug. The statutes, cases, S.922
# history, IRS Publication 1828, fair details, courthouses and Ladson's county lines were checked against the sources below
# and the Census geocoder on October 20; three sentences were tightened to match 15-78-30(g), 27-3-30 and 27-3-40, and 15-3-40.
CODE_33_56 = "https://www.scstatehouse.gov/code/t33c056.php"
CODE_27_3 = "https://www.scstatehouse.gov/code/t27c003.php"
IRS_P1828 = "https://www.irs.gov/pub/irs-pdf/p1828.pdf"
SCCOURTS_DORCHESTER = "https://www.sccourts.org/courts/courthouse-search/dorchester/"
DOE_BISHOP = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/28252.pdf"
SC_S922 = "https://www.scstatehouse.gov/sess126_2025-2026/bills/922.htm"
CCFAIR = "https://www.coastalcarolinafair.org/fair-hours-directions/"

p10 = post(hero_image='talk-with-a-ladson-slip-and-fall-lawyer-before-the-charitys-insurer-calls.jpg',
     hero_caption='Tables with white cloths, red carnations and candles fill a church fellowship hall beneath a wooden cross.',
     category='Slip and fall', date='2026-10-20', modified='2026-10-20',
     title='Hurt at a Church Event? Call a Ladson Slip and Fall Lawyer',
     description='Churches and charities can be sued for a fall in South Carolina, but a cap may apply. A Ladson slip and fall lawyer explains it. Call for a free review.',
     h1='Can a Ladson Slip and Fall Lawyer Bring a Claim Against a Church or Charity?',
     summary='South Carolina ended charitable immunity in 1981, but Section 33-56-180 caps what a qualifying charity pays. Who counts as a charity, who else can be named, and which Ladson courthouse hears the case.',
     body=(
         '<p>Yes. South Carolina abolished charitable immunity in 1981, so a Ladson slip and fall lawyer can bring a negligence claim against a church, charity, or nonprofit event host. Section 33-56-180 then limits what that claim can recover. A 501(c)(3) or 501(d) organization owes only actual damages, capped at $300,000 per person and $600,000 per occurrence.</p>'
         "<p>Frost Law Group is a husband-and-wife firm with one office at 128 Linwood Lane in Summerville. It handles injury claims across Berkeley, Charleston, and Dorchester counties. Tara L. Frost and Jack C. Frost both graduated from the Charleston School of Law. Jack spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office.</p>"
         '<p>If you fell at a church, a nonprofit thrift shop, or a charity event in Ladson, call Frost Law Group at ' + TEL + ' for a free case review. The call costs nothing, and you decide what happens next.</p>'
         '<h2>Can You Sue a Church in South Carolina After a Slip and Fall?</h2>'
         '<p>Picture a freshly mopped fellowship hall off Ladson Road. You step onto the wet tile and break your wrist. Can you hold the church responsible? The <a href="[[slip-and-fall-attorneys-in-summerville]]">slip and fall attorneys at Frost Law Group</a> start with history, because South Carolina changed its rule.</p>'
         "<p>South Carolina adopted charitable immunity in 1914, in Lindler v. Columbia Hospital of Richland County. The Supreme Court of South Carolina abolished the doctrine prospectively in 1981, in Fitzer v. Greater Greenville S.C. Young Men's Christian Association. Since then, a church that leaves a hazard on its floor answers for negligence like any other owner.</p>"
         '<p>In Doe v. Bishop of Charleston, decided January 15, 2025, the court added that the doctrine never covered intentional torts. A fall is a negligence claim, though, and a later statute governs it.</p>'
         "<h2>How South Carolina's Charitable Immunity Statute Caps a Fall Claim</h2>"
         f'<p>Ending immunity did not leave charities fully exposed. The General Assembly passed <a href="{CODE_33_56}" rel="noopener" target="_blank">Section 33-56-180 of the South Carolina Code</a>, which people often call the charitable immunity statute. It does not bar your claim. It limits what you can collect from a qualifying charity.</p>'
         '<p>The limits matter only if the organization qualifies, and the definition is narrower than the word nonprofit suggests. When the statute does apply, it works in four ways.</p>'
         '<ul><li>It lets you recover only actual damages, such as medical bills, lost wages, and pain and suffering.</li><li>It caps that recovery at the limits written into the South Carolina Tort Claims Act.</li><li>It bars a separate recovery against the employee whose act caused the fall, unless you allege and prove reckless, willful, or grossly negligent conduct.</li><li>It lets you name the employee first when the organization is unclear, then add the right entity once it is identified.</li></ul>'
         "<p>Whether the cap reaches your fall depends on the organization's tax status and on facts a lawyer has to review.</p>"
         '<h3>The Dollar Limits Borrowed From the Tort Claims Act</h3>'
         '<p>Section 33-56-180 does not set its own numbers. It points to the Tort Claims Act, the law that caps claims against government bodies. Section 15-78-120 limits one person to $300,000 for loss from a single occurrence. It also limits the total for one occurrence to $600,000, however many people bring claims. So the same ceilings that protect a county also protect a qualifying church.</p>'
         '<h4>Actual Damages Only, With No Punitive Award</h4>'
         '<p>The statute allows only the actual damages you sustain. That covers hospital bills, physical therapy, missed paychecks, and the pain a broken hip causes. Punitive damages, which punish rather than repay, fall outside that language. Where your losses land against the ceiling depends on records a lawyer gathers with you.</p>'
         '<h4>The Per-Occurrence Ceiling When Several People Fall</h4>'
         '<p>Some falls hurt more than one person, such as when a stair rail gives way during a crowded festival. Section 15-78-120 caps all claims from one occurrence at $600,000 combined. Section 15-78-30(g) defines an occurrence as an unfolding sequence of events that proximately flows, or directly results, from a single act of negligence. How a court applies that definition in a charity case depends on the facts.</p>'
         '<h3>A 2026 Bill That Would Have Doubled the Cap</h3>'
         "<p>On May 6, 2026, the House Judiciary Committee reported an amendment to Senate Bill 922. It would have raised the Tort Claims Act limits to $600,000 per person and $1.2 million per occurrence. Because Section 33-56-180 borrows those limits, the charity cap would have doubled too. On June 25, 2026, the House refused to concur in the Senate's amendments, and the legislature's record shows no later action. As of October 2026, the cap still stands at $300,000 per person.</p>"
         '<h2>Which Organizations Count as Charitable Under Section 33-56-170?</h2>'
         '<p>The cap protects a charitable organization, and the statute defines that term tightly. Section 33-56-170 covers an organization exempt from federal tax under Section 501(c)(3) or 501(d) of the Internal Revenue Code. That is the whole test.</p>'
         "<p>Why does that matter after a Ladson fall? Plenty of groups are nonprofits without holding either exemption. A fall inside a qualifying charity's building runs into the cap. The same fall inside a hall that belongs to a group with a different exemption may not, and neither may a fall at a for-profit store down the road.</p>"
         '<h3>Churches and Religious Groups</h3>'
         f'<p>Most churches fit Section 501(c)(3). <a href="{IRS_P1828}" rel="noopener" target="_blank">IRS Publication 1828</a> says churches that meet the 501(c)(3) requirements are automatically considered tax exempt. They do not have to apply for recognition. So a young congregation that never sought an IRS letter can still fall within the statute. Whether a particular congregation meets those requirements is still a fact the parties can dispute in court.</p>'
         '<h4>When Title Belongs to a Larger Church Body</h4>'
         '<p>The congregation you know may not own the building. Some denominations hold property through a regional body. In Doe v. Bishop of Charleston, the defendants included the Bishop of Charleston, a Corporation Sole, a type of entity that can hold property for a church. The county register of deeds shows who holds title to the lot where you fell. Naming the right owner early avoids a fight over the wrong defendant later.</p>'
         '<h4>Church Schools, Daycares, and Thrift Shops</h4>'
         "<p>Many churches run a school, a daycare, or a resale shop. Some run those programs under the church's own exemption, and others through a separate corporation. A company formed for profit is not a charitable organization under Section 33-56-170, even when a church owns it. The entity that ran the program on the day you fell decides which rules apply.</p>"
         '<h3>Other Nonprofits, Clubs, and Event Hosts</h3>'
         '<p>Section 33-56-170 names only two exemptions. The Internal Revenue Code lists many more categories of tax-exempt groups, and the statute leaves them out. These are common examples.</p>'
         '<ul><li>Civic leagues and social welfare groups are exempt under Section 501(c)(4).</li><li>Social and recreation clubs are exempt under Section 501(c)(7).</li><li>Domestic fraternal lodges are exempt under Section 501(c)(10).</li><li>Posts of past or present members of the Armed Forces are exempt under Section 501(c)(19).</li></ul>'
         "<p>A fall at a group in one of those categories sits outside the cap's text. A group's exemption is a public record that a lawyer checks before valuing the claim.</p>"
         '<h4>A Revoked or Lapsed Exemption</h4>'
         '<p>An exemption can also end. IRS Publication 1828 notes that the IRS lists organizations whose exemption was automatically revoked for missing their annual filing requirement three years in a row. The same publication says churches are not required to file those Form 990 returns, so the issue arises with other charities. A lawyer compares any revocation date with the date of your fall.</p>'
         '<h4>Fair Season at Exchange Park on Highway 78</h4>'
         '<p>The 2026 Coastal Carolina Fair runs October 29 through November 8 at Exchange Park, 9850 Highway 78 in Ladson. Its website says the fair gave more than $504,000 to over 90 local nonprofit organizations and students in 2024. That giving does not decide the cap. What matters is the exemption held by the entity that controlled the spot where someone fell, and a crowded event can involve several entities.</p>'
         '<h5>The Venue and the Group That Rents It</h5>'
         '<p>Exchange Park also rents its halls for weddings, trade shows, and conventions. When an outside group hosts the event, the venue owner and the host can be different entities. A rental agreement typically says who sets up, who cleans, and who carries insurance for the space. That document often shows which entity controlled the floor.</p>'
         '<h5>Food Vendors and Contractors on the Grounds</h5>'
         '<p>Large events bring in food vendors, cleaning crews, and equipment companies. Many of them are businesses formed for profit. A for-profit vendor that let grease coat a walkway is not a charitable organization, so the cap does not limit a claim against it.</p>'
         '<h2>Who Else Can a Ladson Slip and Fall Lawyer Name Besides the Church?</h2>'
         '<p>A church or charity rarely works alone. Volunteers set up chairs and contractors mop floors. A congregation may also lease storefront space in a strip center along College Park Road or US 78. Each of those people and companies sits in a different spot under South Carolina law.</p>'
         '<p>The charity statute treats some of them as part of the organization. Others stand outside it completely, and their liability is not capped. Sorting them out early shapes how much coverage is available, though the final picture depends on evidence a lawyer has to confirm.</p>'
         '<h3>Employees and Volunteers Acting for the Organization</h3>'
         '<p>Section 33-56-170 defines an employee as an agent, servant, employee, or officer of a charitable organization. A volunteer usher or kitchen helper may count as an agent, depending on what the church asked that person to do. Under Section 33-56-180, a suit against the charity bars a recovery against that employee for the same fall. To get past that bar, you must allege and prove reckless, willful, or grossly negligent conduct, and the employee must be joined as a defendant.</p>'
         '<h3>Landlords, Contractors, and Vendors Outside the Cap</h3>'
         '<p>The cap protects the charitable organization and its employees, not outside businesses. A shopping center owner, a janitorial company, or a parking lot contractor answers under ordinary negligence rules. Frost Law Group has explained <a href="[[who-can-a-moncks-corner-slip-and-fall-lawyer-hold-liable-for-your-fall]]">who can be held liable for a fall in a store, apartment, or public building</a>, and those rules reach these companies too. Parties who can share responsibility for a church or charity fall include these.</p>'
         '<ul><li>The congregation or charity that ran the event may have controlled the room.</li><li>A regional church body or holding entity may own the property.</li><li>A landlord may lease the storefront or hall to the organization.</li><li>A cleaning, maintenance, or event company may have worked the space that day.</li></ul>'
         '<p>A jury can weigh the fault of each one, and the cap limits only what the charity pays. How that plays out in your case turns on the contracts and the evidence.</p>'
         '<h2>Does the Recreational Use Statute Protect a Free Church Ball Field?</h2>'
         f'<p>Many churches open a ball field, a walking trail, or a picnic shelter to the neighborhood for free. South Carolina has a separate law for that. <a href="{CODE_27_3}" rel="noopener" target="_blank">Sections 27-3-10 through 27-3-70</a> limit the liability of owners who let the public use land for recreation without charge.</p>'
         '<p>Under Section 27-3-30, an owner owes people who use the land for recreation no duty to keep the premises safe or to warn them. Under Section 27-3-40, an owner who lets people in without charge does not make any visitor an invitee or a licensee. Land includes buildings and structures, and recreation includes picnicking, hiking, and sports.</p>'
         '<p>The protection disappears when the owner charges. Section 27-3-60(b) keeps liability in place where the owner charges people who enter for recreational use, and Section 27-3-20(e) defines a charge as an admission price or fee. A ticket to a church festival or fairground event proves that charge, so keep it.</p>'
         '<p>Free use does not excuse everything, either. Section 27-3-60(a) preserves liability for a grossly negligent, willful, or malicious failure to guard or warn against a dangerous condition. A rotted bleacher board that church leaders knew about for months could fit that exception, depending on proof of what they knew and when.</p>'
         "<h2>Ladson's ZIP Code Spans Three Counties, and the Fall Location Picks the Courthouse</h2>"
         '<p>Ladson has no town government. It is an unincorporated community, and its 29456 ZIP code reaches into Berkeley, Charleston, and Dorchester counties. So the first fact a Ladson fall claim needs is the exact address where you went down.</p>'
         "<p>The Census Bureau's address lookup places College Park Road addresses inside Ladson in Berkeley County. It puts Exchange Park, at 9850 Highway 78, in Charleston County. I-26 Exit 203 serves the community, and US 78 runs parallel to the interstate. Venue rules in Section 15-7-30 generally let a suit proceed where the most substantial part of the act or omission occurred, with details that vary by type of defendant.</p>"
         '<h3>Falls on the Berkeley County Side</h3>'
         '<p>A lawsuit over a fall on the Berkeley County side goes to the Court of Common Pleas at the Berkeley County Courthouse, 300-B California Avenue, in Moncks Corner. Berkeley County sits in the Ninth Judicial Circuit. Frost Law Group handles cases there through its <a href="[[personal-injury-attorneys-in-berkeley-county]]">Berkeley County personal injury practice</a>. Check the address on any incident form, because a Ladson mailing address does not settle the county.</p>'
         '<h3>Falls on the Charleston County Side</h3>'
         "<p>Charleston County cases are heard at the Charleston County Courthouse, 100 Broad Street, also in the Ninth Judicial Circuit. Exchange Park sits on this side, so a fall at the fairgrounds is usually a Charleston County matter. The area is unincorporated, so Charleston County Sheriff's Office deputies, not town police, answer emergency calls there. Frost Law Group's <a href=\"[[personal-injury-attorneys-in-charleston-county]]\">Charleston County injury attorneys</a> handle claims filed at Broad Street.</p>"
         '<h3>Falls on the Dorchester County Side</h3>'
         "<p>Part of the 29456 ZIP code lies in Dorchester County, which belongs to the First Judicial Circuit. A suit there goes to the Dorchester County Courthouse, 5200 East Jim Bilton Boulevard, in St. George. A Ladson address on that side changes both the circuit and the courthouse. Frost Law Group's <a href=\"[[personal-injury-attorneys-in-dorchester-county]]\">Dorchester County personal injury lawyers</a> take claims from that side of the line too.</p>"
         '<h2>What to Gather After a Fall at a Ladson Church or Charity Event</h2>'
         '<p>Church and charity falls leave a different paper trail than store falls. There may be no surveillance camera and no manager on duty. The records sit with volunteers, bulletins, and rental files, and they scatter quickly once an event ends.</p>'
         '<p>Start with what you can collect yourself. Each item below ties to a rule covered above.</p>'
         "<ul><li>Write down the exact name on the sign, bulletin, program, or receipt, since the legal entity decides whether the cap applies.</li><li>Keep your ticket or wristband from any paid event, because a charge defeats the recreational use defense under Section 27-3-60(b).</li><li>Note who was assigned to set up, clean, or greet that day, because a volunteer schedule can show who acted as the organization's agent.</li><li>Photograph the spot, the lighting, and any wet floor sign, and note the nearest cross street to confirm the county.</li><li>Get medical care the same day and keep every bill, since only actual damages count against the cap.</li></ul>"
         "<p>Hold off on a recorded statement to the organization's insurer until you know which entity ran the event. Its adjuster may already know whether the cap applies.</p>"
         '<h2>Questions About Church and Charity Falls in South Carolina</h2>'
         "<p>These questions come up after falls at churches, charity events, and nonprofit shops around Ladson. Each short answer names the rule behind it, so you can check the source yourself. Your own claim still turns on the organization's exempt status, the property records, and the facts of your fall.</p>"
         "<h3>Does a Church's Insurance Policy Change the $300,000 Cap?</h3>"
         '<p>Section 33-56-180 contains no exception for a larger insurance policy. A church may carry coverage above the cap, but the statute still limits what you can recover in an action against a qualifying charity.</p>'
         '<h3>How Long Do I Have to Sue a Church for a Fall in South Carolina?</h3>'
         "<p>Section 15-3-530(5) generally allows three years for an injury to the person. Section 33-56-180 borrows the Tort Claims Act's dollar limits and says nothing about its two-year deadline in Section 15-78-110, which governs claims against public bodies. Section 15-3-40 can extend a child's deadline, but the extension never runs past one year after the child turns 18.</p>"
         '<h3>Does It Matter That I Was Not a Member of the Church?</h3>'
         "<p>Membership does not decide the cap, because the cap turns on the organization's tax exemption. Your reason for being on the property still affects the duty the owner owed you. Frost Law Group's page on <a href=\"[[slip-and-fall-attorneys-in-summerville/premises-liability-lawyers-in-summerville]]\">premises liability in South Carolina</a> explains how visitor status works.</p>"
         '<h3>Can I Still Recover if I Was Partly at Fault for My Fall?</h3>'
         '<p>Yes, if your share is not greater than the combined fault of the defendants. Nelson v. Concrete Supply Co., decided in 1991, set that rule, and your award drops by your percentage. Any charity cap still limits what the charity itself pays. Read <a href="[[car-accident-attorneys-in-summerville/how-comparative-negligence-works-in-south-carolina]]">how comparative negligence works in South Carolina</a> for more.</p>'
         "<h2>Talk With a Ladson Slip and Fall Lawyer Before the Charity's Insurer Calls</h2>"
         "<p>A fall at a church or charity raises questions a store fall never does. A Ladson slip and fall lawyer at Frost Law Group can check the organization's exemption, find out who controlled the space, and look for outside companies whose liability is not capped.</p>"
         '<p>Frost Law Group serves Berkeley, Charleston, and Dorchester counties from 128 Linwood Lane, Summerville, SC 29483. <a href="[[attorneys/tara-frost]]">Tara L. Frost</a> is a former Dorchester County Magistrate Judge.</p>'
         '<p>Call Frost First at ' + TEL + ' for a free case review. The firm answers 24/7. You can also describe your fall through the <a href="[[contact]]">contact page</a> and ask for a call back.</p>'
         '<p>Bring the event program, your receipts, and the names of anyone who saw the hazard. No lawyer can promise a result, and prior results do not guarantee a similar outcome.</p>'
     ),
     sources=[("S.C. Code §§ 33-56-170 and 33-56-180 (charitable organizations)", CODE_33_56, False),
              ("Doe v. Bishop of Charleston, S.C. Sup. Ct. Op. No. 28252 (2025)", DOE_BISHOP, False),
              ("S.C. General Assembly, S.922 (2025-2026 session) bill history", SC_S922, False),
              ("S.C. Code §§ 15-78-30, 15-78-110 and 15-78-120 (Tort Claims Act)", CODE_15_78, False),
              ("S.C. Code §§ 27-3-10 to 27-3-70 (recreational use of land)", CODE_27_3, False),
              ("S.C. Code § 15-7-30 (venue)", CODE_15_7, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("IRS Publication 1828, Tax Guide for Churches and Religious Organizations", IRS_P1828, False),
              ("Coastal Carolina Fair, hours and directions", CCFAIR, False),
              ("S.C. Judicial Branch, Berkeley County courts", SCCOURTS_BERKELEY, False),
              ("S.C. Judicial Branch, Charleston County courthouse", SCCOURTS_CHARLESTON, False),
              ("S.C. Judicial Branch, Dorchester County courts", SCCOURTS_DORCHESTER, False)],
     related=[SLIPP, SLIPP + "/premises-liability-lawyers-in-summerville", BERK + "/ladson-car-accident-lawyers", "who-can-a-moncks-corner-slip-and-fall-lawyer-hold-liable-for-your-fall"])
faq_ld(p10, 'Questions About Church and Charity Falls in South Carolina')

# ----------------------------------------------------------------------------- 11. Charleston dog bites, what happens to the dog
# October 26, 2026 draft from Legal Leads Group, published October 26. Same conversion as the October batch: the office
# number replaced the draft's tracking number in both places, and the draft's metadata block stays out of the page copy.
# The title and description are the draft's own. The photos under H2s 2 and 3 are listed in images.json under this post's
# slug. The statutes, the 2026 acts, the DPH releases, the Charleston County Code and the animal control and shelter details
# were checked against the sources below on October 26. Seven sentences were tightened to match them: Act 146 updated state
# laws to match the 2023 DHEC restructuring (Act 60) rather than being the restructuring act, 47-5-100 says who removes the
# head rather than ordering removal, the Act's vaccination duty outlasts the quarantine, DPH announced the two raccoons on
# September 3 and 11 (the lab confirmed them September 1 and 10), 47-3-110 covers a person in a public place or lawfully on
# private property rather than anyone, and the 47-3-640 answer no longer implies no record existed before May 15, 2026. The
# CPD Animal Control sentence rests on the City of Charleston's July 24, 2025 release (CPD_JULY_2025), which is about an
# officer shooting a charging dog, so it stays out of the reader-facing sources list.
DPH_BITES = "https://dph.sc.gov/diseases-conditions/infectious-diseases/animal-borne-diseases/rabies/reporting-and"
DPH_RABIES_DAY_2026 = "https://dph.sc.gov/news/dph-supports-world-rabies-day-2026-stronger-together"
DPH_RACCOON_SEP3 = "https://dph.sc.gov/news/rabid-raccoon-confirmed-charleston-county-one-pet-exposed-2"
DPH_RACCOON_SEP11 = "https://dph.sc.gov/news/rabid-raccoon-confirmed-charleston-county-two-pets-exposed"
SC_ACT_146 = "https://www.scstatehouse.gov/sess126_2025-2026/bills/4189.htm"
SC_ACT_130 = "https://www.scstatehouse.gov/sess126_2025-2026/bills/3034.htm"
CHS_ORD_2358 = "https://www.charlestoncounty.gov/ordinances/archived/2300-2399/2358.pdf"
CCSO_COMMUNITY = "https://sheriff.charlestoncounty.gov/community-info.php"
CAS_STRAYS = "https://charlestonanimalsociety.org/where-to-take-found-stray-animals/"
CPD_JULY_2025 = "https://www.charleston-sc.gov/CivicAlerts.aspx?AID=1495"

p11 = post(hero_image='call-a-charleston-dog-bite-lawyer-about-the-bite-not-the-dog.jpg',
     hero_caption='A German shepherd stands behind the metal bars of a kennel with its tongue out.',
     category='Dog bites', date='2026-10-26', modified='2026-10-26',
     title='Get a Charleston Dog Bite Lawyer Before the Insurer Calls',
     description='Most bite claims have three years to file in South Carolina. Talk to a Charleston dog bite lawyer about quarantine records, deadlines and your injuries.',
     h1='Does Hiring a Charleston Dog Bite Lawyer Mean the Dog Gets Put Down?',
     summary="A bite claim asks for money, never for the dog. Who orders the ten-day quarantine, when a Charleston dog counts as dangerous, and when a court can order it destroyed.",
     body=(
         "<p>No. Hiring a Charleston dog bite lawyer starts a claim for money under S.C. Code Section 47-3-110. The claim runs against the dog's owner or keeper, and it never asks for the dog. The dog's fate runs on a separate track. A quarantine of at least ten days comes first, and a destruction order needs a court's finding of continuing danger.</p>"
         "<p>Frost Law Group is a husband-and-wife injury firm at 128 Linwood Lane, Summerville, SC 29483. Attorneys Tara L. Frost and Jack C. Frost represent people hurt by dogs in Charleston and across Charleston County. Tara is a former Dorchester County Magistrate Judge. Jack spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office. Here is who decides what happens to a dog after a Charleston bite, and why none of it depends on your claim.</p>"
         '<p>If a dog bit you or your child in Charleston, call Frost Law Group at ' + TEL + ' for a free consultation. You talk with an attorney, not a call center, and the call commits you to nothing.</p>'
         '<h2>Why a Charleston Dog Bite Claim Never Asks for the Dog</h2>'
         '<p>A bite claim is about money. Under Section 47-3-110, the owner or keeper “is liable for the damages suffered” by the person bitten. The <a href="[[dog-bite-attorneys-in-summerville]]">dog bite attorneys at Frost Law Group</a> build that claim around medical bills, lost pay, pain and scarring. Nothing in the statute gives you, or a civil judge, any say over the dog.</p>'
         "<p>The dangerous animal law makes the same point from the other side. Section 47-3-760(F) says nothing in that chapter is designed to abrogate civil remedies. Your claim and the dog's case move side by side, and neither one waits on the other. Three public bodies, none of them part of your claim, make the decisions about the dog.</p>"
         "<ul><li>The South Carolina Department of Public Health serves the quarantine notice and watches for rabies.</li><li>Charleston Police Animal Control or the Charleston County Sheriff's Office enforces the animal laws, depending on the address.</li><li>A criminal court decides any charge under the dangerous animal law and any order to destroy the dog.</li></ul>"
         "<p>The money often comes from a homeowner or renter policy, not from the owner's savings. Frost Law Group's page on <a href=\"[[dog-bite-attorneys-in-summerville/dog-bite-insurance-claim-lawyers-in-summerville]]\">dog bite insurance claims</a> explains how those policies respond.</p>"
         "<h3>Your Doctor's Report Starts the Process, Not Your Lawyer</h3>"
         '<p>Section 47-5-90 requires a physician who treats a bite to report it to the county health department by the end of the next working day. If no doctor treats it, the bitten adult must report it, or the parent of a bitten child. DPH uses the report to contact the patient and open a rabies investigation. The statute now names DPH. Act No. 146 of 2026, which updated state laws to match the 2023 DHEC restructuring, took effect May 15, 2026. It rewrote the Rabies Control Act\'s definition of “department.” Some South Carolina injury pages still point readers to DHEC and a 24-hour deadline. Neither matches the statute today.</p>'
         '<h3>Why Waiting to Call a Lawyer Does Not Protect the Dog</h3>'
         "<p>Some people hold off on a claim because they like the dog or its owner. That delay does nothing for the dog, because the health department's clock started with the report. It only uses up your own time. Section 15-3-530(5) gives most injury claims three years, measured under Section 15-3-535 from when you knew or should have known of the claim. Records such as the quarantine notice are easiest to collect in the first weeks. The exact deadline depends on facts a lawyer checks, such as the bitten person's age.</p>"
         '<h2>What Happens to the Dog During the Ten-Day Quarantine?</h2>'
         '<p>The dog is confined and watched for signs of rabies for at least ten days. Section 47-5-100 has the county health department serve the owner with a quarantine notice, and the owner pays for it. The notice can keep the dog on the owner\'s premises, at an animal shelter or at another place it names. When the dog shows no sign of rabies, nothing in Section 47-5-100 calls for a test or for putting the dog down.</p>'
         '<p>A licensed veterinarian or the rabies control officer may examine the dog at any time during those ten days, even daily. The owner must allow it, and no one may interfere. DPH sets the location, conditions and length under Section 47-5-20, so two Charleston bites can produce two different notices.</p>'
         '<h3>When Does the Health Department Order a Rabies Test?</h3>'
         "<p>Testing follows a suspicion of rabies, not the bite itself. When DPH tests an animal suspected of having rabies, Section 47-5-100 requires a licensed veterinarian to remove the head. A dog that stays healthy through its quarantine never reaches that step. Rabies in dogs is rare here. DPH's 2026 World Rabies Day release counts 760 rabies-positive animals in South Carolina from 2019 through 2025, and only 7 were dogs.</p>"
         '<h3>What if the Owner Ignores the Quarantine Notice?</h3>'
         "<p>The owner risks a criminal charge. Section 47-5-200 makes refusing to comply with the Rabies Control Act a misdemeanor, punished up to the maximum penalties of magistrate's court. Deputies, police officers and animal control officials help DPH enforce the Act under Section 47-5-180. For you, a missed quarantine has a medical cost. Without ten days of observation, your doctor loses the best evidence that the dog was healthy, and that can push the decision toward rabies shots.</p>"
         '<h3>How the Quarantine Shapes Your Medical Care</h3>'
         f'<p>In its <a href="{DPH_BITES}" rel="noopener" target="_blank">guidance on reporting bites and treating rabies exposure</a>, DPH says most animal exposures will not require post-exposure prophylaxis, often called PEP. It adds that locating the animal for quarantine or testing may prevent unnecessary PEP. When shots are needed, DPH describes a series of vaccines over a 14-day period. Your treating physician makes that call, not the owner and not an adjuster.</p>'
         '<h4>Rabid Wildlife Confirmed Around Charleston in 2026</h4>'
         "<p>Charleston's rabies risk comes mostly from wildlife. On September 3, 2026, DPH announced a rabid raccoon near Swan Avenue and Swallow Drive in Charleston, and one dog was exposed. Eight days later, it announced another near Starfish Drive and River Road on Johns Island. That raccoon was the 11th animal in Charleston County to test positive in 2026.</p>"
         '<h4>Who Pays for Rabies Shots While Your Claim Is Open</h4>'
         "<p>Section 47-5-150 requires DPH to make human rabies vaccine and globulin available to people exposed to an animal found or suspected to have rabies. DPH may seek reimbursement from the patient's health insurance, Medicaid or Medicare. In a bite claim, the cost of shots sits with the other medical bills. Whether the owner's insurer pays them depends on the records and the policy, which a lawyer reviews first.</p>"
         '<h2>When Does a Charleston Dog Count as a Dangerous Animal?</h2>'
         f"<p>Only when it fits the definition in Section 47-3-710, part of <a href=\"{CODE_47_3}\" rel=\"noopener\" target=\"_blank\">South Carolina's dangerous animal law</a>. One unprovoked bite that punctures the skin can qualify, as long as it happens away from the place where the dog is confined. In unincorporated Charleston County, Sheriff's Office animal control officers enforce that law under County Code Section 3-12. The label brings strict rules for the owner, and by itself it does not require putting the dog down.</p>"
         '<p>Four routes lead into the definition.</p>'
         '<ul><li>The owner knows, or reasonably should know, that the dog tends to attack unprovoked or endanger people or domestic animals.</li><li>The dog makes an unprovoked attack that injures a person away from the place where it is confined.</li><li>Away from its confinement, the dog acts in an unprovoked way that makes a person reasonably expect an attack.</li><li>Someone owns, harbors or trains the dog for fighting.</li></ul>'
         '<p>Exclusions matter just as much. A dog that attacks a trespasser is not dangerous under the statute, and neither is an animal used only for agriculture. Section 47-3-710(C) adds that no animal is dangerous solely because of its breed.</p>'
         '<h3>Two Details That Decide Whether the Label Fits</h3>'
         '<p>The definition turns on two words a reader might skim past, injury and confinement. Both are narrower than everyday speech. A bite can support a full injury claim under Section 47-3-110 and still fall short of the dangerous animal definition. That gap is why a claim can move forward even when the dog never gets the label. Here is how each word works in practice.</p>'
         '<h4>Bodily Injury Means Broken Bones, Lacerations or Punctures</h4>'
         '<p>Section 47-3-710(E) defines bodily injury as broken bones, lacerations, punctures of the skin, or any physical injury resulting in death. A deep bruise from a jump may not meet that test. The civil statute reaches further, because it covers a person “bitten or otherwise attacked.” A knockdown that breaks your wrist fits both laws.</p>'
         '<h4>A Bite Inside a Secure Pen Can Fall Outside It</h4>'
         "<p>The bite route covers attacks away from the place where the dog is confined under Section 47-3-720. That section means indoors, or inside a securely enclosed fence or locked pen. A bite at the dog's own pen may not make it dangerous on that route, unless the owner already knew of its tendency to attack. An invited guest bitten on the property can still bring a civil claim.</p>"
         '<h3>Who Enforces the Law Inside and Outside Charleston City Limits</h3>'
         '<p>The address of the bite decides which officers respond. Parts of West Ashley, James Island and Johns Island sit inside the City of Charleston, and other parts do not. A bite on one block can belong to the city while a bite nearby belongs to the county. Ask the dispatcher which agency took the call, because you will need that name to request the report.</p>'
         '<h4>Charleston Police Animal Control Inside the City</h4>'
         "<p>Inside city limits, the Charleston Police Department has its own Animal Control officers. A July 2025 CPD release describes them at a scene near Radcliffe Place Drive and Bees Ferry Road. Charleston Animal Society's guide sends found city strays to its shelter at 2455 Remount Road in North Charleston. The county ordinance below covers only unincorporated areas, so it does not govern a bite inside city limits.</p>"
         "<h4>Charleston County Sheriff's Office Animal Control Outside the City</h4>"
         "<p>In unincorporated Charleston County, the Sheriff's Office runs Animal Control. Its page says the unit enforces both local ordinances and state laws on domestic animals. Chapter 3 of the Charleston County Code, amended in September 2025, makes deputies and others the Sheriff's Office designates its animal control officers.</p>"
         '<h5>Impoundment of a Dangerous or Loose Dog</h5>'
         "<p>County Code Section 3-5 lets an officer impound any dangerous animal, at-large animal or stray. An unclaimed stray can be euthanized after five working days or placed for adoption, at the shelter's discretion. An identifiable dog gets more time, because Section 47-3-540 requires notice to the owner and two weeks to respond. Charleston Animal Society's guide sends found strays from unincorporated areas to Pet Helpers at 1447 Folly Road on James Island.</p>"
         '<h5>A Court Action to Stop a Repeat Threat</h5>'
         "<p>County Code Section 3-18 calls a dog that repeatedly chases, snaps at or attacks pedestrians a public nuisance. Anyone specifically damaged may file a civil action in magistrate or circuit court to abate it. That remedy aims at stopping the behavior. It stays separate from a claim for your injuries, and whether it fits depends on the dog's history.</p>"
         '<h3>What a Dangerous Label Requires of the Owner</h3>'
         '<p>The label puts the owner under tighter rules, and none of them is euthanasia. Section 47-3-720 requires confinement indoors or in a locked pen marked as holding a dangerous animal. Section 47-3-730 bars taking the dog off the premises unless it is safely restrained. Under Section 47-3-760(E), the owner must also register the dog with county law enforcement. That registration needs liability insurance or a surety bond of at least $50,000 for injuries the dog inflicts.</p>'
         '<h2>Can a Court Order a Dog Destroyed After a Charleston Bite?</h2>'
         "<p>Yes, under the dangerous animal law, and never automatically. Section 47-3-760(C) allows a destruction order when, in the court's judgment, a dangerous animal that attacked is a continuing threat of serious harm. The statute says “may,” so the court weighs the dog and the facts. That decision belongs to the criminal case against the owner, not to your injury claim.</p>"
         '<p>The owner\'s criminal exposure depends on what the dog did. Section 47-3-760 sets three tiers.</p>'
         '<ul><li>Breaking the confinement, restraint or registration rules carries up to $200 or 30 days for a first offense.</li><li>Owning a dangerous dog that attacks and injures a person carries up to $5,000 or three years for a first offense.</li><li>A second offense of that kind is a felony with up to $10,000 or five years.</li></ul>'
         '<p>Law enforcement brings the charge, and the court decides it. You may be asked for a statement, but you do not control the outcome.</p>'
         '<h3>Seizure While the Criminal Case Is Pending</h3>'
         '<p>Section 47-3-750 lets an officer act before trial. With probable cause that a dangerous animal is kept in violation of the confinement or registration rules, the officer can ask the court to impound it. If the dog is off its premises without safe restraint, the officer can seize it directly. Impoundment holds the dog while the trial is pending. It is a holding step, and it decides nothing about the charge itself.</p>'
         '<h3>Medical Bills a Criminal Court Can Order Repaid</h3>'
         '<p>Section 47-3-760(D) requires a person found guilty under the dangerous animal law to pay the expenses tied to the case. The list includes the medical expenses a victim incurred from the attack. It does not name pain or scarring. Those losses belong to the civil claim, and what a claim may bring turns on facts a lawyer has to review.</p>'
         "<h2>Why the Dog's Record Matters to a Charleston Dog Bite Lawyer</h2>"
         "<p>South Carolina gives no dog a free first bite. Section 47-3-110 makes the owner liable without proof of an earlier attack. Frost Law Group's page on <a href=\"[[dog-bite-attorneys-in-summerville/dog-bite-strict-liability-lawyers-in-summerville]]\">strict liability for dog bites</a> walks through its limits. Even so, the dog's record can change how a claim is valued, and by how much depends on the evidence.</p>"
         "<p>Punitive damages are where the record counts most. Section 15-32-520(D) allows them only on clear and convincing evidence of willful, wanton or reckless conduct. In setting the amount, a jury may consider the defendant's awareness and similar past conduct under Section 15-32-520(E). An owner who ignored an earlier quarantine gives a jury something real to weigh. Still, no lawyer can predict a punitive award in any case.</p>"
         "<p>Frost Law Group's page for <a href=\"[[personal-injury-attorneys-in-charleston-county/charleston-personal-injury-lawyers]]\">Charleston personal injury lawyers</a> covers city police reports and the courts on Broad Street. <a href=\"[[attorneys/jack-frost]]\">Jack C. Frost's years with the Charleston County Sheriff's Office</a> give the firm a practical read on how an incident file gets built.</p>"
         '<h2>Questions Charleston Bite Victims Ask About the Dog</h2>'
         '<p>These questions come up most when the dog belongs to someone the victim knows. They also come up when a family is still deciding whether to make a claim at all. Each answer comes from the statute or ordinance that controls it. For your own bite, a short call can sort out which rule applies.</p>'
         '<h3>Can I Stop the Quarantine if the Dog Belongs to a Friend?</h3>'
         '<p>No. Section 47-5-100 says the county health department “shall serve notice” on the owner, so the victim has no veto. The notice can allow the quarantine on the owner\'s premises, which can make it easier on a friend.</p>'
         '<h3>Does a Dog With No Rabies Shot Have to Be Put Down?</h3>'
         "<p>Not automatically. The ten-day quarantine in Section 47-5-100 applies to any dog that bites a person, vaccinated or not. A missing shot is the owner's violation of Section 47-5-60, and it can weigh on your doctor's decision about rabies shots.</p>"
         '<h3>Is There a Record When a Police Dog Bites Someone?</h3>'
         "<p>Yes. Since May 15, 2026, Section 47-3-640, added by Act No. 130 of 2026, has required an officer whose police dog bites a person to keep a detailed report with images of the bite. The Freedom of Information Act applies to it, and a claim against the agency follows the Tort Claims Act's own deadlines.</p>"
         '<h3>How Long Do I Have to File a Dog Bite Claim in South Carolina?</h3>'
         '<p>Most bite claims must be filed within three years under Section 15-3-530(5). A Charleston County suit goes to the Court of Common Pleas at the Judicial Center, 100 Broad Street. Children and government claims follow different timing rules, so check the deadline early.</p>'
         '<h2>Call a Charleston Dog Bite Lawyer About the Bite, Not the Dog</h2>'
         "<p>Your claim is about your injuries. A Charleston dog bite lawyer at Frost Law Group can deal with the owner's insurer while the health department and animal control handle the dog. You can care about the dog and still ask for your medical bills to be paid.</p>"
         '<p>Tara L. Frost and Jack C. Frost practice from 128 Linwood Lane, Summerville, SC 29483, and they take bite cases from across Charleston County. Call Frost First at ' + TEL + ' for a free consultation. The line is answered 24/7, and you reach an attorney, not a call center.</p>'
         '<p>Would you rather write? Send a few lines about the bite through the firm\'s <a href="[[contact]]">contact page</a>, and the office will reach out. Have the quarantine notice, the owner\'s name and any photos of the wound ready if you have them.</p>'
     ),
     sources=[("S.C. Code §§ 47-3-110, 47-3-540, 47-3-640 and 47-3-710 to 47-3-760 (dog attacks and dangerous animals)", CODE_47_3, False),
              ("S.C. Code §§ 47-5-20 to 47-5-200 (Rabies Control Act)", CODE_47_5, False),
              ("S.C. General Assembly, Act No. 146 of 2026 (H.4189)", SC_ACT_146, False),
              ("S.C. General Assembly, Act No. 130 of 2026 (H.3034)", SC_ACT_130, False),
              ("S.C. Department of Public Health, reporting bites and rabies treatment", DPH_BITES, False),
              ("S.C. Department of Public Health, World Rabies Day 2026", DPH_RABIES_DAY_2026, False),
              ("S.C. Department of Public Health, rabid raccoon near Swan Avenue (September 3, 2026)", DPH_RACCOON_SEP3, False),
              ("S.C. Department of Public Health, rabid raccoon on Johns Island (September 11, 2026)", DPH_RACCOON_SEP11, False),
              ("Charleston County Ordinance No. 2358 (Chapter 3, animals, September 2025)", CHS_ORD_2358, False),
              ("Charleston County Sheriff's Office, Animal Control", CCSO_COMMUNITY, False),
              ("Charleston Animal Society, where to take found stray animals", CAS_STRAYS, False),
              ("S.C. Code §§ 15-3-530 and 15-3-535 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code § 15-32-520 (punitive damages)", CODE_15_32, False),
              ("S.C. Judicial Branch, Charleston County courthouse", SCCOURTS_CHARLESTON, False)],
     related=[DOG, DOG + "/dog-bite-insurance-claim-lawyers-in-summerville", DOG + "/dog-bite-strict-liability-lawyers-in-summerville",
              CHS + "/charleston-personal-injury-lawyers"])
faq_ld(p11, 'Questions Charleston Bite Victims Ask About the Dog')

# ----------------------------------------------------------------------------- 12. Summerville wrongful death, a child's share
# November 2, 2026 draft from Legal Leads Group, published November 2. Same conversion as the October batch: the office
# number replaced the draft's tracking number in both places, and the draft's metadata block stays out of the page copy.
# The title and description are the draft's own. The draft named Tara's probate judgeship in the opening and her "time on
# the Dorchester County bench" in the conservator section, both beside probate court procedure, so both now name only her
# Magistrate Judge service, as Final QA set for the wrongful death and survival pages. The photos under H2s 2 and 5 are
# listed in images.json under this post's slug. The statutes, Act No. 200 of 2024 (H.4234), the Dorchester and Berkeley
# probate court addresses and the Town's three-county wording were checked against the sources below on November 2.
# Eight sentences were corrected to match them: the survival settlement standard is 15-51-42(B) and (G) only defers
# accountings, 62-3-915 says "authorized by this Code or otherwise", the application contents are 62-5-402(B), the
# expense account's activity is reported "as required by the court" (62-5-409), Act 200 applies to cases filed on or
# after May 21, 2024, 62-5-405(A)(1) names an annuity contract and a suitable trust without the draft's added terms,
# 15-50-80(B)(1) reaches a parent or guardian only when no conservator is appointed, and the 180-day guardianship
# filing is 62-5-303(C), not 62-5-101(11).
WDP = "wrongful-death-attorneys-in-summerville"
CODE_15_1 = "https://www.scstatehouse.gov/code/t15c001.php"
CODE_15_50 = "https://www.scstatehouse.gov/code/t15c050.php"
CODE_15_51 = "https://www.scstatehouse.gov/code/t15c051.php"
CODE_62_2 = "https://www.scstatehouse.gov/code/t62c002.php"
CODE_62_3 = "https://www.scstatehouse.gov/code/t62c003.php"
CODE_63_5 = "https://www.scstatehouse.gov/code/t63c005.php"
SC_ACT_200_2024 = "https://www.scstatehouse.gov/sess125_2023-2024/bills/4234.htm"
SUMMERVILLE_GIP = "https://www.summervillesc.gov/DocumentCenter/View/125/Final-Approved-Green-Infrastructure-Plan-PDF"

p12 = post(hero_image='talk-with-a-summerville-wrongful-death-lawyer-before-the-check-is-divided.jpg',
     hero_caption="A mother wearing a backpack holds her young daughter's hand as they walk toward a red brick school entrance.",
     category='Wrongful death', date='2026-11-02', modified='2026-11-02',
     title='Protect Kids With a Summerville Wrongful Death Lawyer',
     description="A Summerville wrongful death lawyer explains who holds a child's share, the $15,000 line, conservator duties and what happens at 18. Call Frost First today.",
     h1="Who Controls a Child's Share After a Summerville Wrongful Death Lawyer Settles the Case?",
     summary="A caregiver can take up to $15,000 a year for a child. Above that, the probate court steps in. Who holds a child's share of a death settlement, and what changes at 18.",
     body=(
         "<p>A conservator or another arrangement the probate court approves does, once the money passes $15,000 net a year. When a Summerville wrongful death lawyer settles a parent's death claim, Section 62-5-103 of the South Carolina Code limits what a caregiver may receive. The limit is $15,000 net a year, and anything larger requires a protective proceeding in probate court.</p>"
         "<p>Frost Law Group is a husband-and-wife injury firm at 128 Linwood Lane, Summerville, SC 29483. Attorneys Tara L. Frost and Jack C. Frost represent families after fatal crashes in Summerville and across Dorchester, Berkeley and Charleston counties. Tara is a former Dorchester County Magistrate Judge. Here is how a child's money travels from the settlement check to a protected account, and what changes on the child's 18th birthday.</p>"
         "<p>If a parent's death left children in your family, call Frost Law Group at " + TEL + " for a free consultation. An attorney answers your questions, not a call center, and the call commits you to nothing.</p>"
         "<h2>How a Summerville Wrongful Death Lawyer Figures Each Child's Share</h2>"
         f"<p>Every child's share starts with a statute, not a negotiation. Section 15-51-20 of the South Carolina Code gives the wrongful death claim to the spouse and children first. The executor or administrator brings it for them. The <a href=\"[[{WDP}]]\">wrongful death attorneys at Frost Law Group</a> name those beneficiaries and their shares before anyone talks about money.</p>"
         "<p>Section 15-51-40 then divides the recovery as if the parent had died without a will. Under Section 62-2-102, a surviving spouse takes half when there are children. The children split the rest equally under Section 62-2-103. With no surviving spouse, the children take everything. Picture a divorced father in Summerville who leaves two young daughters. Each girl is entitled to half of the wrongful death recovery, and neither one can manage that money on her own.</p>"
         "<h3>The Personal Representative Receives the Money First</h3>"
         "<p>Only a duly appointed personal representative can settle a death claim, under Section 15-51-42(A). After a court approves the settlement, subsection (E) releases the insurer once it pays the personal representative. The insurer has no duty to see how the money is divided. From that moment, protecting each child's share falls to the personal representative and the probate court. Section 62-3-915 lets the representative meet that duty by paying the child's conservator or another person the law authorizes to give a valid receipt.</p>"
         "<h3>Survival Money Takes a Different Route</h3>"
         f"<p>A death case often carries a second claim for what the parent suffered before dying. That survival claim belongs to the estate. Under Section 15-51-42(B), a survival settlement must be fair, reasonable and in the best interests of the estate. Subsection (G) lets the probate court hold off on estate accountings until the survival claim ends. The estate's creditors come into that picture. Frost Law Group's page on <a href=\"[[{WDP}/survival-action-lawyers-in-summerville]]\">survival action claims in Summerville</a> covers the order an estate pays its bills. Whatever reaches a child from either claim still runs through the minor rules below.</p>"
         "<h2>When Does a Child's Wrongful Death Share Need a Conservator?</h2>"
         f"<p>It needs a protective proceeding when the net amount due the child in a single year passes $15,000. That case may end with a conservator or another court-approved arrangement. <a href=\"{CODE_62_5}\" rel=\"noopener\" target=\"_blank\">South Carolina Code Section 62-5-103</a> puts it plainly. When the net aggregate amount to be paid in a given year exceeds $15,000, “a protective proceeding is required.” Below that line, the personal representative may pay a caregiver directly. Above it, the probate court steps in before the money moves.</p>"
         "<p>The word net matters here. Section 62-5-101(15) defines the net aggregate amount as the total due after subtracting outstanding reimbursements and relevant deductions. A child's gross share and net share can look very different on paper. Which deductions count in a particular settlement is something a lawyer works through with the court.</p>"
         "<h3>Shares of $15,000 or Less in a Year</h3>"
         "<p>Smaller shares can skip the conservatorship. Section 62-5-103(A) covers the case where the representative knows of no conservator, appointed or pending. It allows payments of up to $15,000 net a year to one of three recipients. Each one comes with its own rules, and the representative picks the one that fits the child.</p>"
         "<ul><li>The person who has care and custody of the child, and lives with the child, can receive the money.</li><li>A guardian of the child can receive the money.</li><li>A financial institution can take it as a deposit to a federally insured savings account. The account can be in the child's sole name or held under the Uniform Transfers to Minors Act.</li></ul>"
         "<p>Each route protects the person paying. Under subsection (C), someone who pays this way is not responsible for how the money is later spent. That protection makes the caregiver's own duties all the more important.</p>"
         "<h4>Rules a Caregiver Must Follow With a Child's Money</h4>"
         "<p>A caregiver who takes a child's money becomes a fiduciary under Section 62-5-103(B). The money must be spent for the child. The caregiver weighs how long the minority will last and the household's usual standard of living. Subsection (C) bars caregivers from paying themselves, except to reimburse out-of-pocket costs for things the child needs. It also bars using the money to cover a support obligation the caregiver already owes the child. Whatever is left must be saved and turned over when the child reaches majority.</p>"
         "<h4>Custodial Accounts Under South Carolina's Transfers to Minors Act</h4>"
         "<p>Section 63-5-630 lets a personal representative move a child's share to a custodian under the South Carolina Uniform Transfers to Minors Act. The representative must consider the transfer to be in the child's best interest. A court must approve the custodian, and it must authorize any transfer worth more than $15,000. One detail is easy to miss. Under Section 63-5-700, property a personal representative transfers this way goes to the child at majority, not at 21. Section 15-1-320 sets majority at 18.</p>"
         "<h3>Shares Over $15,000 in a Year</h3>"
         "<p>Larger shares go to the probate court in a protective proceeding. Section 62-5-402(A) allows a conservator when funds must be obtained and managed for a minor's health, education, maintenance and support. Under subsection (B), the verified application names the child, where the child has lived for the past six months and the person proposed to serve. It also estimates the value of the child's assets. The court may rule with or without a hearing, always on the child's best interests. Under subsection (F), it may also appoint a guardian ad litem when the child's interests are not adequately represented.</p>"
         "<h2>Which Probate Court Handles a Summerville Child's Share?</h2>"
         "<p>The probate court for the county where the child lives handles it. Section 62-5-401 places a minor's protective proceeding in the county where the minor child resides. The parent's estate may sit in a different court. Section 62-3-201 opens the estate in the county where the parent was domiciled at death.</p>"
         f"<p>That split matters in Summerville. The Town of Summerville describes its boundaries as lying in portions of three counties, Dorchester, Charleston and Berkeley. A Summerville mailing address does not tell you which probate court has the case. Frost Law Group's page for <a href=\"[[{DORCH}]]\">Dorchester County personal injury attorneys</a> explains which county courts sit in St. George and which sit in Summerville.</p>"
         "<h3>When the Estate and the Children Sit in Different Counties</h3>"
         f"<p>Take a father who lived on the Dorchester County side of Summerville and died after a crash. His children live with their mother in Moncks Corner, the Berkeley County seat. His estate opens in Dorchester County, because that was his domicile. A conservatorship for the children would open in Berkeley County, because that is where they live. The firm's page on <a href=\"[[{BERK}]]\">Berkeley County injury claims</a> covers the Moncks Corner courthouse. One settlement can involve two probate files in two different counties.</p>"
         "<h3>Probate Courts That Serve Summerville Families</h3>"
         "<p>The South Carolina Judicial Branch lists each county's probate judge with an office address. A family may deal with one of these courts, or with two of them in the situation above. Here is where each one sits.</p>"
         f"<ul><li>The Dorchester County Probate Court sits at 5200 East Jim Bilton Boulevard in St. George, per the <a href=\"{SCCOURTS_DORCHESTER}\" rel=\"noopener\" target=\"_blank\">Judicial Branch's Dorchester County listing</a>.</li><li>The Berkeley County Probate Court sits at 300-B California Avenue in Moncks Corner.</li><li>The Charleston County Probate Court serves children who live on the Charleston County side of town.</li></ul>"
         "<p>Children who live outside South Carolina follow a different rule. Section 62-5-401(2) then places the case in a county where the child has property or the right to take legal action. Which court fits a particular family turns on addresses a lawyer confirms from deeds, leases and school records.</p>"
         "<h2>What a Conservator Must Do With a Child's Settlement Money</h2>"
         "<p>A conservator answers to the court for every dollar. Section 62-5-414(A) requires the conservator to act as a fiduciary and follow the standards of care that apply to trustees. Section 62-5-417 vests title in the conservator as trustee for the child. The court keeps watch over the account until the child turns 18.</p>"
         "<p>Who serves depends on Section 62-5-408. A parent sits on its priority list, so a surviving mother or father can ask to serve. That parent then takes on the same bond, reporting and spending rules as anyone else. The court may still pass over a higher-priority person when the child's best interests call for it. Tara L. Frost's years as a Dorchester County Magistrate Judge are described on <a href=\"[[attorneys/tara-frost]]\">her attorney profile</a>.</p>"
         "<h3>Bond, a Restricted Account or Both</h3>"
         "<p>Section 62-5-402(D) requires the court to order a bond, a restricted account or both, unless it finds good cause not to. A restricted account blocks unapproved spending, and the bond's sureties answer for losses. The statute leaves the mix to the judge. A large share and a modest one may get very different orders. Each tool has its own mechanics under Section 62-5-409.</p>"
         "<h4>How the Court Sets the Bond Amount</h4>"
         "<p>When bond is required, the conservator files a sworn estimate of the child's personal estate and the income expected over the next calendar year. The bond must be at least that estimate. The court approves the sureties. A surety can be a company, or individuals whose promise is backed by pledged property, a mortgage or other adequate security. Under Section 62-5-410, the sureties are jointly and severally liable with the conservator.</p>"
         "<h4>Restricted Accounts and a Separate Expense Account</h4>"
         "<p>The court may reduce the bond by money deposited with a domestic financial institution in a way that blocks unauthorized withdrawals. That is a restricted account. The court may also allow an unrestricted account for the child's ordinary expenses. The conservator must still report all activity in that account as the court requires.</p>"
         "<h3>Spending on Health, Education and Support</h3>"
         "<p>A conservator may spend for the child's health, education, maintenance and support without asking the court each time. Section 62-5-423(A) sets the conditions. The spending must fit a financial plan the court already approved. The conservator also weighs the size of the estate, the child's usual standard of living and other money available for the child's support. The statute even allows paying in advance for services when advance payment is customary or reasonably necessary.</p>"
         "<h4>The Financial Plan the Court Can Require</h4>"
         "<p>Under Section 62-5-414(B), the court may require a written financial plan for managing, spending and distributing the child's money. The plan must be tailored to the child and revised as needs change. It estimates whether the money will cover current and future needs and projects expenses against resources. The court can approve it, reject it or change it.</p>"
         "<h5>When a Parent's Request Benefits the Parent</h5>"
         "<p>The conservator must consider a parent's recommendations about the child's care. Section 62-5-423(A)(2) protects a conservator who pays providers on those recommendations, with two exceptions. One is actual knowledge that the parent is getting a personal financial benefit, including relief from the parent's own duty of support. The other is a recommendation clearly against the child's best interests.</p>"
         "<h5>Allowances and Debit Cards for an Older Child</h5>"
         "<p>Teenagers sometimes need money in hand. Section 62-5-423(A)(5) lets a conservator give funds to the child through checks, cash, a debit card or an allowance. Every dollar provided this way still goes on the accountings the court requires. An older child gets some practice with money while the court keeps watch.</p>"
         "<h4>The 30-Day Inventory and Yearly Reports</h4>"
         "<p>Section 62-5-415 gives the conservator 30 days from appointment to file a complete inventory, under oath. Section 62-5-416 then requires a report every year, listing receipts, payments, the assets and where they are held. Once the child turns 14 and can understand it, the child gets a copy. So does the parent the child lives with.</p>"
         "<h2>What Happens to the Money When the Child Turns 18?</h2>"
         "<p>The conservator pays it out to the new adult. Section 62-5-423(B)(1) requires the conservator to distribute all remaining funds as soon as practical once the child reaches 18. The exceptions are a protective order based on incapacity or a pending petition about the child. Section 62-5-428 lets the conservator ask the court to close the conservatorship and approve a final accounting.</p>"
         "<p>For a family, that means an 18-year-old can receive the entire balance at once. Some families are comfortable with that. Others would rather the money arrive in stages. The time to arrange stages is before the settlement is paid out, not after the birthday.</p>"
         "<h3>A Trust or Annuity That Reaches Past 18</h3>"
         "<p>Section 62-5-405 lets the probate court approve a protective arrangement, with or without a conservator, once a formal proceeding shows a basis for one. Act No. 200 of 2024 changed that section for cases filed on or after May 21, 2024. A conservator may now be authorized to create or fund an irrevocable trust for a minor that lasts past the age of majority. The arrangements the statute names include these.</p>"
         "<ul><li>The court can approve an annuity contract for the child.</li><li>The court can approve a deposit contract or a contract for training and education.</li><li>The court can approve adding to or setting up a suitable trust for the child.</li></ul>"
         "<p>Which structure fits depends on the size of the share, the child's age and the child's needs. A lawyer reviews those facts with the family before asking the court for anything.</p>"
         "<h3>Selling Structured Settlement Payments Later</h3>"
         "<p>Companies sometimes offer cash now for a child's future annuity payments. South Carolina's Structured Settlement Protection Act puts a judge between the family and that sale. Section 15-50-40 says no transfer is effective without a court order made in advance. For a minor, the court must also find the money will be used only for the child's support, care, education, health and welfare. Section 15-50-80(B)(1) requires the court to appoint an attorney as guardian ad litem when a conservator proposes selling a minor's payments. The same rule applies to a parent or guardian when no conservator has been appointed.</p>"
         "<h3>A Child Who Receives SSI or Medicaid</h3>"
         "<p>A sudden lump sum can put needs-based benefits at risk, and the Probate Code addresses it directly. Section 62-5-402(E) lets the court limit access to a minor's funds to prevent payments that would disqualify the child. For a disabled minor, Section 62-5-432(B) lets the court create a special needs trust that continues past 18. If a disabled child will need a guardian as an adult, Section 62-5-303(C) lets the family file up to 180 days before the child turns 18.</p>"
         "<h2>Questions Summerville Families Ask About a Child's Wrongful Death Money</h2>"
         "<p>These questions come from parents and grandparents raising children after a death. Most arrive before any settlement exists. Each answer below comes from the statute that controls it. Your own family's facts may change the answer, so treat these as a starting point for a conversation.</p>"
         "<h3>What if a Relative Thinks the Money Is Being Misused?</h3>"
         "<p>Anyone interested in the child's welfare can send the probate court a written request for relief under Section 62-5-413. Under Section 62-5-428, the court can also require an accounting or remove a conservator for good cause. The sureties on the bond answer for a conservator's breach of duty.</p>"
         "<h3>Can a 14-Year-Old Pick the Conservator?</h3>"
         "<p>A child who is at least 14 and able to make a reasoned choice may nominate a conservator under Section 62-5-408(A)(2). The nomination carries weight, but the court makes the final decision based on the child's best interests.</p>"
         "<h3>What if the Children Live in Another State?</h3>"
         "<p>Section 62-5-401(2) allows a South Carolina case in a county where the child has property or the right to take legal action. Section 62-5-429 also lets money go to a conservator appointed in the child's home state. That payment requires proof of appointment and an affidavit.</p>"
         "<h3>Who Pays the Costs of a Conservatorship?</h3>"
         "<p>Section 62-5-412 entitles a conservator to reasonable compensation from the child's estate, as the court decides. Under Section 62-5-105(C), petitioners pay their own attorney's fees and costs unless the court orders otherwise. Ask about those costs at the start, so they are planned into the settlement.</p>"
         "<h2>Talk With a Summerville Wrongful Death Lawyer Before the Check Is Divided</h2>"
         "<p>The best time to protect a child's share is before the settlement is approved. A Summerville wrongful death lawyer at Frost Law Group can line up the probate filings in the right counties. That way, a protected account is ready the day the money is paid.</p>"
         "<p>Tara L. Frost and Jack C. Frost meet families at 128 Linwood Lane, Summerville, SC 29483. Call Frost First at " + TEL + " for a free consultation. The line is answered 24/7, and you talk with an attorney, not a call center.</p>"
         "<p>Would you rather write first? Send a short note through the firm's <a href=\"[[contact]]\">contact page</a>, and the office will reach out. Have each child's age and address handy, along with any letters from the probate court or an insurer.</p>"
     ),
     sources=[("S.C. Code §§ 62-5-101 to 62-5-433 (minors, conservators and protective arrangements)", CODE_62_5, False),
              ("S.C. General Assembly, Act No. 200 of 2024 (H.4234)", SC_ACT_200_2024, False),
              ("S.C. Code §§ 15-51-20, 15-51-40 and 15-51-42 (wrongful death and survival)", CODE_15_51, False),
              ("S.C. Code §§ 62-2-102 and 62-2-103 (intestate shares)", CODE_62_2, False),
              ("S.C. Code §§ 62-3-201 and 62-3-915 (estate venue and distribution to a minor)", CODE_62_3, False),
              ("S.C. Code §§ 63-5-630 and 63-5-700 (Uniform Transfers to Minors Act)", CODE_63_5, False),
              ("S.C. Code § 15-1-320 (age of majority)", CODE_15_1, False),
              ("S.C. Code §§ 15-50-40 and 15-50-80 (Structured Settlement Protection Act)", CODE_15_50, False),
              ("S.C. Judicial Branch, Dorchester County courthouse", SCCOURTS_DORCHESTER, False),
              ("S.C. Judicial Branch, Berkeley County courthouse", SCCOURTS_BERKELEY, False),
              ("Town of Summerville, Green Infrastructure Plan (the Town's three counties)", SUMMERVILLE_GIP, False)],
     related=[WDP, WDP + "/survival-action-lawyers-in-summerville", WDP + "/fatal-car-accident-lawyers-in-summerville", DORCH])
faq_ld(p12, "Questions Summerville Families Ask About a Child's Wrongful Death Money")

# ----------------------------------------------------------------------------- 13. Goose Creek catastrophic injury, who can act for an injured adult
# November 9, 2026 draft from Legal Leads Group, published November 9. Same conversion as the October batch: the office
# number replaced the draft's tracking number in both places, and the draft's metadata block stays out of the page copy.
# The title and description are the draft's own. Both "you talk with an attorney, not a call center" lines came out,
# because a 24/7 intake team takes the calls (2026-11-09). The draft named Tara's probate judgeship in the opening and her
# "time on the Dorchester County bench" in the conservatorship section, both beside probate court procedure, so both now
# name only her Magistrate Judge service, as the November 2 post did. The photos under H2s 2 and 3 are listed in
# images.json under this post's slug. The statutes, 2025 Act No. 42, SCRCP 17, 45 C.F.R. 164.502, the Berkeley and
# Charleston probate court addresses, the Goose Creek Police Department records rules, SCDMV, the DPH trauma list and
# the Census place-by-county file were checked against the sources below on November 9. Nine passages were corrected
# to match them: 62-5-102 consolidation has no "only" and 62-1-303 allows a transfer, the Tort Claims Act turns on an
# employee acting in the scope of duty (15-78-70) and not on who owned the vehicle, 56-5-1270 reaches county officers
# too and the Sheriff's Office report route was unconfirmed, 62-8-109(c) bars the agent only after incapacity,
# 62-8-403(c) applies the law in effect before the act, the act is 2016 Act No. 279 effective 2017, 44-66-20(8) says
# certified by two licensed physicians, HIPAA's "treat as the individual" is 164.502(g)(1), and the Probate Code link
# now opens Chapter 5. The draft's 62-5-403A to 62-5-403D are separate Code sections and keep those numbers.
CODE_15_5 = "https://www.scstatehouse.gov/code/t15c005.php"
CODE_15_75 = "https://www.scstatehouse.gov/code/t15c075.php"
CODE_44_66 = "https://www.scstatehouse.gov/code/t44c066.php"
CODE_62_8 = "https://www.scstatehouse.gov/code/t62c008.php"
SCRCP_17 = "https://www.sccourts.org/resources/judicial-community/court-rules/civil/rule-17/"
CFR_164_502 = "https://www.law.cornell.edu/cfr/text/45/164.502"
CODE_62_1 = "https://www.scstatehouse.gov/code/t62c001.php"

p13 = post(hero_image='talk-with-a-goose-creek-catastrophic-injury-lawyer-about-who-can-act.jpg',
     hero_caption="A woman sits at a patient's bedside in a hospital room with tall windows, her hands folded on the white sheets.",
     category='Catastrophic injuries', date='2026-11-09', modified='2026-11-09',
     title='Who Signs? Ask a Goose Creek Catastrophic Injury Lawyer',
     description="When a crash leaves a loved one unable to decide, a Goose Creek catastrophic injury lawyer explains who can sign and which deadlines still run. Call today.",
     h1="Who Can Hire a Goose Creek Catastrophic Injury Lawyer When the Injured Person Cannot?",
     summary="A recorded power of attorney, a Berkeley County conservator or a guardian ad litem can act for an injured adult. Who can sign, which court acts and which deadlines keep running.",
     body=(
         "<p>An agent named in a durable power of attorney can, once the document is recorded. Without one, a relative asks the probate court where your loved one lives, Berkeley County for a Goose Creek home, to appoint a conservator. A Goose Creek catastrophic injury lawyer can also ask a court to name a guardian ad litem for the lawsuit.</p>"
         "<p>Frost Law Group is a husband-and-wife injury firm at 128 Linwood Lane, Summerville, SC 29483. Attorneys Tara L. Frost and Jack C. Frost represent people hurt in serious crashes in Goose Creek and across Berkeley, Charleston and Dorchester counties. Tara is a former Dorchester County Magistrate Judge. Here is who can sign for an injured adult, which court acts and which deadlines keep running while a family waits.</p>"
         "<p>If someone you love is in the hospital and cannot speak for themselves, call Frost Law Group at " + TEL + " for a free consultation. The call commits your family to nothing.</p>"
         "<h2>Who Can Sign for an Injured Adult in South Carolina?</h2>"
         f"<p>Three kinds of representatives can usually act on an injured adult's claim in South Carolina. One is an agent under a durable power of attorney, whose claims powers come from Section 62-8-212 of the South Carolina Code. Another is a conservator the probate court appoints. The third is a guardian ad litem appointed for the lawsuit under Rule 17 of the South Carolina Rules of Civil Procedure. The <a href=\"[[{CATP}]]\">catastrophic injury attorneys at Frost Law Group</a> start by learning which of the three already exists.</p>"
         "<p>Marriage alone does not carry the power to sign for an adult. Even after a court appoints a conservator, Section 62-5-407 says the person keeps every right the order does not remove. The right to bring a lawsuit is one of the rights the order can remove. Which path fits your family depends on documents and medical records a lawyer has to review first.</p>"
         "<h3>A Durable Power of Attorney Signed Before the Crash</h3>"
         "<p>A financial power of attorney may already answer the question. South Carolina's Uniform Power of Attorney Act took effect January 1, 2017. Under Section 62-8-104, a power of attorney created under it is durable unless it says incapacity ends it. A document that lets the agent do every act the principal could do includes the general claims power, under Section 62-8-201(c). Check a home safe, a file drawer or the office of the lawyer who drafted it for the original.</p>"
         "<h4>What the Claims and Litigation Power Lets an Agent Do</h4>"
         "<p>Section 62-8-212 spells out the claims power in plain terms. Unless the document narrows it, an agent holding the general claims power can take each of these steps for the injured person.</p>"
         "<ul><li>The agent can bring and maintain a claim or lawsuit to recover the damages the principal suffered.</li><li>The agent can settle the claim, propose a compromise or accept one.</li><li>The agent can sign the release and the other papers tied to a settlement.</li><li>The agent can receive the money paid to resolve the claim.</li></ul>"
         "<p>Section 62-8-201(g) makes those acts bind the principal as if the principal had acted personally. If a court later finds the person incapacitated, Section 62-5-433 requires court approval of any settlement over $25,000.</p>"
         "<h4>Recording the Document in Berkeley County Before the Agent Acts</h4>"
         "<p>Here is a step that is easy to miss. Section 62-8-109(c) lets an agent act after the principal's incapacity only if the power of attorney has been recorded like a deed. It goes on record in the county where the principal lives at the time of recording. For a Goose Creek resident, that office is the Berkeley County Register of Deeds in Moncks Corner. Recording can happen before or after the incapacity. After the incapacity, though, the agent cannot use the document until it is recorded.</p>"
         "<p>Some documents take effect only on a future event, such as incapacity. If the document names no one to make that call, Section 62-8-109(a)(2) accepts a written finding from a physician or licensed psychologist. A document signed before 2017 follows the law in effect before the act, under Section 62-8-403(c).</p>"
         "<h3>Why a Hospital Consent Form Does Not Reach the Injury Claim</h3>"
         "<p>A hospital may ask a spouse to sign consent forms under South Carolina's Adult Health Care Consent Act. Section 44-66-30 ranks who decides health care for a patient unable to consent. A court-appointed guardian and a health care agent come first, then a spouse, adult children and parents. Under Section 44-66-20(8), two licensed physicians who have each examined the patient must confirm the inability to consent, with an exception for emergencies.</p>"
         "<p>That statute covers health care decisions and nothing else. It says nothing about lawsuits, contracts with lawyers or insurance releases. A health care agent gets the patient's own access to medical records under Section 62-5-505. Federal privacy rules in 45 C.F.R. 164.502(g)(1) and (g)(2) treat a person with legal power over an adult's health care decisions as the patient for the records relevant to that role. Neither rule grants any power over a money claim.</p>"
         "<h2>How Does a Goose Creek Family Ask the Probate Court for a Conservator?</h2>"
         "<p>A relative files a summons and petition in the probate court of the county where the injured adult lives. Section 62-5-403 calls for one when no agent under a durable power of attorney can protect the person's property, and Section 62-5-401 fixes the county. The judge must find a basis by clear and convincing evidence, under Section 62-5-404(B). A conservator may then prosecute and settle claims under Section 62-5-422, subject to Section 62-5-433.</p>"
         "<p>Section 62-5-408 sets the order in which the court considers candidates. After anyone another court has already appointed as conservator, the list runs this way.</p>"
         "<ul><li>A person the injured adult nominated before the incapacity comes first.</li><li>An agent named in a financial power of attorney comes next.</li><li>The spouse follows the agent.</li><li>An adult child, then a parent, follow the spouse.</li><li>The nearest relative willing to serve comes after the parents.</li></ul>"
         f"<p>The court may pass over a higher-priority person when the injured adult's best interest calls for it, under Section 62-5-408(B). A spouse may also nominate someone else in writing to serve in the spouse's place. The full text sits in the <a href=\"{CODE_62_5}\" rel=\"noopener\" target=\"_blank\">South Carolina Probate Code's rules for persons under disability</a>.</p>"
         "<h3>Which Probate Court Hears a Goose Creek Case</h3>"
         "<p>Goose Creek sits wholly inside Berkeley County. The Census Bureau's 2020 place-by-county file lists the city in Berkeley County only. Summerville and Ladson, by contrast, each cross into Charleston County. The guardianship and conservatorship statutes use different venue rules, though, so a family may start out in two probate courts. Which two depends on where your loved one lives and where they are being treated.</p>"
         "<h4>Berkeley County for the Conservatorship</h4>"
         f"<p>Section 62-5-401 places a protective proceeding in the county where the alleged incapacitated individual resides. For a home inside Goose Creek city limits, that is the Berkeley County Probate Court at 300-B California Avenue in Moncks Corner. Frost Law Group's page on <a href=\"[[{BERK}]]\">Berkeley County injury claims</a> covers that courthouse, and the Judicial Branch's <a href=\"{SCCOURTS_BERKELEY}\" rel=\"noopener\" target=\"_blank\">Berkeley County courthouse listing</a> shows the probate judge's office there. A Goose Creek mailing address outside the city limits still needs a county check before anyone files.</p>"
         "<h4>Charleston County When the Patient Is at MUSC</h4>"
         f"<p>Guardianship, which covers decisions about the person, follows a looser rule. Section 62-5-302 allows a guardianship case where the adult resides or is present. The Department of Public Health lists MUSC in Charleston as the Lowcountry's Adult Level I trauma center and Trident Medical Center as Adult Level II. A Goose Creek patient admitted to MUSC is present in Charleston County while there. A guardianship petition may then go to the Charleston County Probate Court at 100 Broad Street. The conservatorship still belongs in Berkeley County. Section 62-5-102 allows the two to be consolidated when both are pending in the same court. Under Section 62-1-303, a probate judge may also transfer a case to another county's probate court in the interest of justice. The firm also handles <a href=\"[[{CHS}]]\">Charleston County injury claims</a>.</p>"
         "<h3>What Happens After the Petition Is Filed</h3>"
         "<p>The process protects the injured adult as much as the family. Under Section 62-5-403A, the petitioner serves the summons, the petition and a notice of the right to counsel on the injured adult. If no lawyer the adult chose appears within 15 days after the proof of service is filed, Section 62-5-403B has the court appoint one. Within 30 days of that filing, the court also appoints a guardian ad litem and an examiner. Tara L. Frost's years as a Dorchester County Magistrate Judge are described on <a href=\"[[attorneys/tara-frost]]\">her attorney profile</a>.</p>"
         "<h4>The Examiner's Report and the Hearing</h4>"
         "<p>The examiner must be a physician or nurse practitioner, or at the court's discretion a physician assistant or psychologist. Section 62-5-403D requires a notarized report on the incapacity, a diagnosis and the person's ability to exercise the rights a court might remove. It is due at least 48 hours before any hearing that uses it, and it may rest on an examination from the 90 days before filing. In an uncontested case, Section 62-5-403C allows a temporary consent order that becomes final after 30 days unless someone asks for a formal hearing.</p>"
         "<h4>Emergency and Temporary Orders</h4>"
         "<p>A full case takes time a family may not have when evidence is at risk or bills are due. Section 62-5-108 offers two faster routes, and each one carries its own proof rules. The judge decides which fits. The court may also treat an emergency motion as a motion for temporary relief instead.</p>"
         "<h5>Emergency Orders Without Notice</h5>"
         "<p>An emergency order needs a verified petition showing immediate and irreparable harm before notice can be given. It must include an affidavit from a physician or nurse practitioner, or in the court's discretion a physician assistant or psychologist, who examined the adult within 30 days before filing. A hearing follows within 10 days of the order unless the court finds good cause for another date. An order continued after that hearing lasts no more than six months unless it says otherwise.</p>"
         "<h5>Temporary Orders After Notice</h5>"
         "<p>A temporary hearing comes with notice to the adult, the adult's counsel and the guardian ad litem. It may not be held sooner than 10 days after service on all interested parties, unless the court finds a shorter time reasonable. The supporting medical affidavit can rest on an examination from the prior 45 days. Temporary orders expire six months after they issue unless the order sets another term.</p>"
         "<h2>Does the Three-Year Deadline Stop While Someone Is Incapacitated?</h2>"
         "<p>Sometimes, and only within tight limits. Section 15-3-530(5) gives most injury claims three years. If a person entitled to sue is “insane” when the claim accrues, Section 15-3-40 leaves the time of that disability out of the count. It also caps the extension at five years, and it ends the extension one year after the disability ceases.</p>"
         "<p>The statute does not define insane, and it asks about the person's condition when the claim accrued. A brain injury that begins with the crash itself raises a question a court decides on the facts. Treat the three-year date as real until a lawyer has tested the tolling argument against the medical records. No one can promise a judge will accept it.</p>"
         "<h3>How the Five-Year Cap and One-Year Limit Work Together</h3>"
         "<p>Say a crash on Red Bank Road in March 2026 leaves a man unable to manage his affairs until March 2030. His normal deadline, March 2029, passes while he is incapacitated. If the tolling rule applies, subsection (b) still stops the extension at March 2031, one year after he recovers. If he never recovers, subsection (a) stops it at five years past the normal date, in March 2034. A short incapacity often adds nothing, because one year after recovery can fall before the normal three-year date.</p>"
         "<h3>Claims Against the City of Goose Creek, Berkeley County or SCDOT</h3>"
         "<p>Government defendants fall under the South Carolina Tort Claims Act. Section 15-78-110 requires suit within two years after the loss was or should have been discovered. It allows three years if a verified claim was filed first, and Section 15-78-80(d) requires that claim within one year. Section 15-78-110 opens with the words “except as provided for in Section 15-3-40,” so the disability rule reaches these claims too. Section 15-78-120 caps recovery at $300,000 per person and $600,000 per occurrence. Whether the act applies turns on whether an on-duty government employee caused the crash or a public road's condition did.</p>"
         "<h2>Can a Guardian ad Litem Bring the Lawsuit Instead?</h2>"
         "<p>Yes. Rule 17(c) of the South Carolina Rules of Civil Procedure lets a conservator sue for an incompetent person, and a person with no appointed representative may sue through a guardian ad litem. Under Rule 17(d)(1), the court hearing the case, the probate judge, the clerk of court or the master-in-equity can make the appointment. For a Goose Creek resident, that includes the Berkeley County Clerk of Court and Master-in-Equity in Moncks Corner. A 1986 amendment lets the appointment come before the suit is filed.</p>"
         "<p>A relative or friend applies under Rule 17(d)(5), after notice to the person's guardian or, if there is none, to whoever the person lives with. Under Rule 17(d)(2), the guardian ad litem can have no interest adverse to the injured adult and no ties to the defense lawyer.</p>"
         "<p>A guardian ad litem can carry a case, but the money needs a home. Once the injured adult has been found incapacitated, Section 62-5-433 sends any settlement over $25,000 to the circuit court where the person lives or the suit is pending. The approval order routes payment through a conservator or a probate court protective order.</p>"
         "<h2>Can a Spouse File a Separate Claim After a Catastrophic Injury?</h2>"
         "<p>Yes. Section 15-75-20 of the South Carolina Code lets a person sue for a tortious violation of the right to the companionship, aid, society and services of a spouse. That is the spouse's own claim, often called loss of consortium. The spouse can hire a lawyer for it without any court appointment. The statute bars it from including damages the injured spouse already recovered.</p>"
         "<p>The spouse's claim keeps its own clock. Section 15-3-40 pauses time only for a person under a disability, and a healthy spouse is not under one. Plan around the three-year limit in Section 15-3-530(5) for that claim. What it adds depends on the marriage and the evidence, which a lawyer reviews with the family.</p>"
         "<h2>How Does a Family Get the Goose Creek Crash Report?</h2>"
         f"<p>It depends on which agency worked the crash. Section 56-5-1260 has drivers report an injury crash inside a municipality to the local police department. Outside one, the report goes to the county sheriff or the nearest Highway Patrol office. Inside city limits, that means the Goose Creek Police Department at 519 North Goose Creek Boulevard, Building C. Frost Law Group's guide on <a href=\"[[{CARP}/how-to-get-a-south-carolina-accident-report]]\">how to get a South Carolina accident report</a> covers the statewide steps.</p>"
         f"<p>The department keeps collision reports from the past 14 days in its office. A not-at-fault party who asks in person gets a free copy, as does a parent or guardian when that party is a juvenile. Everyone else pays $5, and federal Driver's Privacy Protection Act limits apply. The firm's page on <a href=\"[[{BERK}/goose-creek-car-accident-lawyers]]\">Goose Creek car accident claims</a> covers that records counter too.</p>"
         "<p>Every investigating officer, whether city, county or state, must send the report to SCDMV within 24 hours after finishing the investigation, under Section 56-5-1270. Any report sent there, including a Highway Patrol report, can be requested online or on Form FR-50. A mailed request costs $10 per report.</p>"
         "<h2>Questions Goose Creek Families Ask When a Loved One Cannot Decide</h2>"
         "<p>These questions come from spouses, parents and adult children sitting in hospital waiting rooms. Each answer below names the rule behind it, so you can read the source yourself or bring it to a consultation. Your own family's facts can change the result, so use these as a starting point for a conversation.</p>"
         "<h3>Does a Power of Attorney Stop Working When Someone Is in a Coma?</h3>"
         "<p>Not if it is durable. Section 62-8-104 makes a power of attorney created under the act that took effect in 2017 durable unless it says incapacity ends it. The agent still has to record it in the county where the person lives before acting, under Section 62-8-109(c).</p>"
         "<h3>What if the Injured Person Dies Before the Case Ends?</h3>"
         f"<p>The injury claim survives. Section 15-5-90 carries it to the personal representative of the estate. If the injuries caused the death, Section 15-3-530(6) gives three years from the date of death to bring a wrongful death claim. Frost Law Group's page on <a href=\"[[{WDP}/survival-action-lawyers-in-summerville]]\">survival action claims</a> explains how the two fit together.</p>"
         "<h3>Can the Defense Blame Someone Who Is Not in the Lawsuit?</h3>"
         "<p>For claims arising or accruing after January 1, 2026, yes, within limits, because 2025 Act No. 42 rewrote Section 15-38-15. A jury can now assign fault to someone outside the lawsuit whom the defense discloses within 180 days after suit begins, or later for good cause. The defense must prove that party's fault unless you add it as a defendant. A defendant under 50% at fault pays only its share, unless its conduct was willful, wanton, reckless or intentional or involved illegal drugs.</p>"
         "<h3>Who Pays the Costs of a Conservatorship Case?</h3>"
         "<p>Section 62-5-105(C) makes petitioners responsible for their own attorney's fees and the costs of the case unless the court orders otherwise. Under subsection (B), the court sets reasonable pay for the guardian ad litem, appointed counsel and the examiner. Subsection (A) lets the court award costs from the protected person's assets when justice and equity require it.</p>"
         "<h2>Talk With a Goose Creek Catastrophic Injury Lawyer About Who Can Act</h2>"
         "<p>A family should not have to guess who can sign for someone they love while that person is in a hospital bed. A Goose Creek catastrophic injury lawyer at Frost Law Group can look for a power of attorney, start the right probate filing and track each deadline while doctors work out the prognosis.</p>"
         "<p>Tara L. Frost and Jack C. Frost meet families at 128 Linwood Lane, Summerville, SC 29483. Call Frost First at " + TEL + " for a free consultation. The line is answered 24/7.</p>"
         "<p>Would you rather write first? Send a short note through the firm's <a href=\"[[contact]]\">contact page</a>. Have the crash date, the hospital's name and any power of attorney you can find close at hand.</p>"
     ),
     sources=[("S.C. Code §§ 62-8-104 to 62-8-403 (Uniform Power of Attorney Act)", CODE_62_8, False),
              ("S.C. Code §§ 62-5-102 to 62-5-505 (persons under disability, guardians and conservators)", CODE_62_5, False),
              ("S.C. Code § 62-1-303 (probate venue and transfer)", CODE_62_1, False),
              ("S.C. Code §§ 44-66-20 and 44-66-30 (Adult Health Care Consent Act)", CODE_44_66, False),
              ("45 C.F.R. § 164.502(g)(1) and (g)(2) (personal representatives under HIPAA)", CFR_164_502, False),
              ("S.C. Rule of Civil Procedure 17 (guardians ad litem)", SCRCP_17, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (disability tolling and filing deadlines)", CODE_15_3, False),
              ("S.C. Code §§ 15-78-80, 15-78-110 and 15-78-120 (Tort Claims Act)", CODE_15_78, False),
              ("S.C. Code § 15-75-20 (loss of consortium)", CODE_15_75, False),
              ("S.C. Code § 15-5-90 (survival of actions)", CODE_15_5, False),
              ("S.C. Code § 15-38-15 (fault of nonparties, as amended by 2025 Act No. 42)", CODE_15_38, False),
              ("S.C. Code §§ 56-5-1260 and 56-5-1270 (crash reports)", CODE_56_5, False),
              ("SCDMV, collision reports", DMV_REPORTS, False),
              ("S.C. Judicial Branch, Berkeley County courthouse", SCCOURTS_BERKELEY, False),
              ("S.C. Department of Public Health, trauma system", DPH_TRAUMA, False)],
     related=[CATP, BERK + "/goose-creek-car-accident-lawyers", BERK, WDP + "/survival-action-lawyers-in-summerville"])
faq_ld(p13, 'Questions Goose Creek Families Ask When a Loved One Cannot Decide')

# ----------------------------------------------------------------------------- 14. Ladson rideshare crashes, suing Uber or Lyft in court
# November 16, 2026 draft from Legal Leads Group, published November 16. Same conversion as the October batch: the office
# number in the site's tel format replaced the draft's two phone links, the draft's bold answer block became a plain first
# paragraph, its full URLs became internal links, and its metadata block stays out of the page copy. The title and
# description are the draft's own. The photos under H2s 5 and 6 are listed in images.json under this post's slug.
# The TNC Act, both apps' terms (Uber's last modified November 4, 2026, Lyft's last updated February 9, 2026), 15-48-10,
# 9 U.S.C. 2 and 402, Zabinski, Dean, Soil Remediation, Cox, Nelson, the venue, magistrate, crash report and deadline
# statutes, the courthouse and small claims addresses and the Census geocoder results were checked against the sources
# below on November 16. These passages were corrected to match them. Uber's injury and third-party quotes now carry the
# use-of-the-app condition the terms attach, its self-definition names representatives, and its small claims and
# intellectual property exceptions read as written. The guest scenario notes Uber's delegation clause, and the bystander
# paragraph says Uber's injury clause turns on the account holder's own use. Lyft's FAA clause governs the arbitration
# agreement only, its small claims exception ends on removal or appeal, and its driver opt-out is a signed, dated email
# from a driver with no earlier chance. 58-23-1630(D) also reaches a policy that falls short, the 58-23-1660(A)(3)
# receipt lists time and distance, and 58-23-1630(H) covers being logged on and names who may ask. 38-77-140 sets the
# South Carolina policy floor. Dean reversed and remanded and overruled Timms (footnote 6), and Cox itself still went to
# arbitration. 15-7-30(C) looks to where the driver lived when the claim arose, and 56-5-1260 turns on where the crash
# happens. Public Law 117-90 is now active voice, and "usually" qualifies the Zabinski consent point.
RIDEP = "rideshare-accident-attorneys-in-summerville"
CODE_58_23 = "https://www.scstatehouse.gov/code/t58c023"
CODE_15_48 = "https://www.scstatehouse.gov/code/t15c048"
USC_9_2 = "https://www.law.cornell.edu/uscode/text/9/2"
USC_9_402 = "https://www.law.cornell.edu/uscode/text/9/402"
UBER_TERMS = "https://www.uber.com/us/en/legal/general-terms-of-use/"
LYFT_TERMS = "https://www.lyft.com/terms"
DEAN = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/27401.pdf"
CENSUS_GEOCODER = "https://geocoding.geo.census.gov/geocoder/"

p14 = post(hero_image='talk-with-a-ladson-rideshare-accident-lawyer-before-uber-moves-to-arbitrate.jpg',
     hero_caption="A young woman wearing a seat belt looks down at her phone in the back seat of a car while the driver faces forward.",
     category='Rideshare accidents', date='2026-11-16', modified='2026-11-16',
     title='Ladson Rideshare Accident Lawyer | See If You Can Sue',
     description="Uber and Lyft terms push injury claims into arbitration. A Ladson rideshare accident lawyer explains who you can still sue in court. Call for a free review.",
     h1="Can a Ladson Rideshare Accident Lawyer Sue Uber or Lyft in Court?",
     summary="Uber's and Lyft's app terms send most claims against the companies to an arbitrator, but a negligent driver can still be sued in court. Who you can sue, what the terms say and which Ladson courthouse hears the case.",
     body=(
         "<p>Yes against the at-fault driver, and usually not against Uber or Lyft directly. A Ladson rideshare accident lawyer can sue a negligent rideshare driver in Berkeley or Charleston County, where the app's insurance stands behind that driver. A claim aimed at the company itself meets the arbitration clause in the rider's app terms, which sends it to an arbitrator.</p>"
         "<p>Frost Law Group is a husband-and-wife injury firm at 128 Linwood Lane, Summerville, SC 29483. Attorneys Tara L. Frost and Jack C. Frost represent riders, drivers and others hurt in rideshare crashes in Ladson and across Berkeley, Charleston and Dorchester counties. Jack spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office. Here is what Uber's and Lyft's terms say, how South Carolina law treats them and which court hears a Ladson case.</p>"
         "<p>If an Uber or Lyft crash near Ladson hurt you, call Frost Law Group at " + TEL + " for a free consultation. The line is answered 24/7, and the call commits you to nothing.</p>"
         "<h2>Who Can You Sue After an Uber or Lyft Crash in Ladson?</h2>"
         f"<p>You can sue the driver whose negligence caused the crash, whether that is the rideshare driver or another motorist. South Carolina's Transportation Network Company Act, Sections 58-23-1610 to 58-23-1720, requires insurance behind the rideshare driver and says nothing about arbitration. Uber and Lyft can also be named, but their own app terms push direct claims against them toward an arbitrator. The <a href=\"[[{RIDEP}]]\">rideshare accident attorneys at Frost Law Group</a> sort out those targets first, because that choice decides where the case is heard.</p>"
         "<p>Insurance is the reason the driver matters most. Under Section 58-23-1630(C), a prearranged ride carries at least $1 million in primary liability coverage for death, bodily injury and property damage. Section 58-23-1610(9) starts that ride when the driver accepts the request and ends it when the last rider leaves the car. Section 58-23-1630(D) covers a driver whose own policy lapsed or falls short of the required coverage. The company's insurer then covers the claim from the first dollar and defends it.</p>"
         "<p>A rideshare crash near Ladson can involve several possible defendants, and each one points to a different forum.</p>"
         "<ul><li>The rideshare driver can be sued in court, with the coverage tier set by the app status under Section 58-23-1630.</li><li>Another motorist who caused the crash can be sued in court, and Section 38-77-140 sets the floor for a South Carolina policy at $25,000 per person.</li><li>Uber or Lyft can be named for the company's own conduct, but a rider's app terms usually route that claim to arbitration.</li></ul>"
         "<p>Whether any claim reaches a jury depends on the terms you accepted, who was hurt and facts a lawyer has to review.</p>"
         "<h2>What Uber's Arbitration Agreement Says About Injury Claims</h2>"
         "<p>Uber's U.S. Terms of Use, last modified November 4, 2026, send disputes “in any way arising between you and Uber” to “binding individual arbitration.” That means a decision outside any court of law. The covered disputes expressly include “incidents or accidents resulting in personal injury or death to you or anyone else.” The clause ties those incidents to your use of the app, or someone else's use at your invitation. Uber defines itself to include its subsidiaries, representatives, affiliates, officers and directors. The terms also reach disputes that arose before you agreed to them.</p>"
         f"<p>In arbitration, a private arbitrator decides the claim instead of a Berkeley or Charleston County jury. That changes the setting, not the injury law. Frost Law Group's page on <a href=\"[[{RIDEP}/uber-accident-lawyers-in-summerville]]\">Uber passenger injury claims</a> explains which policy pays. Whether Uber's clause controls a given Ladson claim turns on the version you accepted and on facts a lawyer reviews.</p>"
         "<h3>Riders, Guests and Bystanders Under the Uber Clause</h3>"
         "<p>Uber's terms bind the account holder, and they try to reach further. Section 2(a)(5) says the agreement “shall include any claims brought by or against any third parties, including but not limited to your guests.” It reaches claims that “arise out of or relate to your use of the Services or their use of the Services at your invitation.” Whether a court enforces that against someone who never clicked agree is a separate question. The Supreme Court of South Carolina wrote in Zabinski v. Bright Acres Associates (2001) that “a party cannot be required to submit to arbitration any dispute which he has not agreed to submit.”</p>"
         "<h4>Guests Riding on Someone Else's Account</h4>"
         "<p>Say your sister books an Uber for you from her phone after an event at Exchange Park. South Carolina's TNC Act still treats you as a passenger. Section 58-23-1610(6) includes a person whose ride was arranged by someone else. Uber may point to its guest language, and you may answer that you never accepted the terms. Uber's terms give an arbitrator the power to decide how the clause applies, but a court usually decides first whether you agreed at all. Keep the booking screenshots for that fight.</p>"
         "<h4>Pedestrians and Drivers Who Never Accepted the Terms</h4>"
         "<p>A pedestrian crossing College Park Road or a driver rear-ended on Highway 78 usually has no agreement with Uber or Lyft. Under Zabinski, arbitration rests on consent, so a person who never used the app usually has no clause for the company to enforce. There is one wrinkle. Uber's clause covers disputes “in any way arising between you and Uber.” A bystander who holds an Uber account for other reasons may see Uber raise it. That bystander can answer that Uber's injury clause covers incidents tied to the account holder's own use of the app. How that argument fares depends on the facts and the terms that person accepted.</p>"
         "<h3>Claims That Stay Out of Uber Arbitration</h3>"
         "<p>Uber's terms leave several kinds of claims out of arbitration. Most are narrow, but each can matter to a rider in the right case. Section 2(b) of the terms says the arbitration agreement does not require arbitration of these three.</p>"
         "<ul><li>Individual claims brought in small claims court stay out of arbitration “so long as the matter remains in such court and advances only on an individual basis.”</li><li>Individual claims of sexual assault or sexual harassment connected with your use of the app stay out of arbitration.</li><li>Requests for court orders to prevent the infringement or misuse of copyrights, trademarks, trade secrets, patents or other intellectual property can go to court.</li></ul>"
         "<p>Section 2(a)(1) calls these three the only exceptions to Uber's arbitration agreement. A separate clause in Section 4 still matters in almost every crash, because it covers the person behind the wheel.</p>"
         "<h4>A Suit Against the Driver Alone</h4>"
         "<p>Section 4 of Uber's terms applies its arbitration rules in place of other providers' terms, with one exception. That exception covers “claims that are solely against the Third-Party Provider,” and Section 3 lists “independent drivers” among those providers. The wording supports keeping a suit against the driver alone in court. Section 2(a)(5)'s third-party language gives the defense an argument the other way. Naming Uber beside the driver invites a motion to compel arbitration, so the choice of defendants is a strategy call a lawyer makes with you.</p>"
         "<h4>Small Claims and Sexual Assault Exceptions</h4>"
         "<p>Two of the Section 2(b) exceptions keep certain Ladson claims in a courtroom. Each one has limits set by state or federal law. Neither fits most serious injury cases from a crash on I-26 or Highway 78. Both are still worth knowing before anyone signs a release or answers an arbitration demand.</p>"
         "<h5>Magistrate Small Claims Courts and the $7,500 Ceiling</h5>"
         "<p>South Carolina magistrates hear personal injury claims when the damages claimed do not exceed $7,500, under Section 22-3-10(2). Berkeley County runs a Small Claims South magistrate office at 653 Red Bank Road in Goose Creek. Charleston County's North Area Small Claims Court sits at 4045 Bridge View Drive. A claim worth more than $7,500 does not fit there, so this exception helps mainly with minor injuries or property losses.</p>"
         "<h5>Sexual Assault and Harassment Claims Under Federal Law</h5>"
         "<p>Public Law 117-90, signed March 3, 2022, amended the Federal Arbitration Act. Under 9 U.S.C. 402(a), a person alleging sexual assault or sexual harassment may choose to make an arbitration agreement signed before the dispute unenforceable for that case. Section 402(b) says a court, not an arbitrator, decides whether that rule applies. Uber's and Lyft's terms both carve out these claims as well.</p>"
         "<h3>Where an Uber Arbitration Takes Place and Which Law Applies</h3>"
         "<p>Uber's terms say a U.S. resident's arbitration “will be conducted in the county where you reside.” For a Ladson rider, that means the county of the rider's home address, often Berkeley or Charleston. Another clause says personal injury claims are governed by the laws of the state where the incident or accident occurred. So South Carolina's fault rules still decide the claim, even without a jury. What an arbitrator awards depends on the evidence and the injuries, which a lawyer reviews with you.</p>"
         "<h2>How Lyft's Terms Treat a Rider's Injury Claim</h2>"
         "<p>Lyft's Terms of Service, dated February 9, 2026, also require arbitration of “all Claims” between you and Lyft. The listed claims include “all other federal and state statutory and common law claims,” and a negligence claim is a common law claim. Unlike Uber's version, Lyft's list does not use the words personal injury. Lyft's arbitration agreement says the Federal Arbitration Act, 9 U.S.C. sections 1 to 16, governs it. The American Arbitration Association runs the case under its Consumer Arbitration Rules.</p>"
         "<p>Lyft's terms share some features with Uber's and differ in others.</p>"
         "<ul><li>Individual small claims within a small claims court's jurisdiction stay out of arbitration. That holds only while the case is not removed or appealed to a court of general jurisdiction.</li><li>Individual claims of sexual assault or sexual harassment tied to the Lyft platform stay out as well.</li><li>Claims excepted from arbitration must be filed in the state or federal courts of the state where the incident or accident occurred.</li><li>The agreement names Lyft's service providers, such as background check providers and payment processors, as intended third-party beneficiaries, and it does not name drivers.</li></ul>"
         f"<p>Lyft's opt-out window is written for drivers. A driver who never had an earlier chance to opt out can email Lyft a signed, dated notice within 30 days after accepting the agreement. Riders get no matching window in that section. The <a href=\"[[{RIDEP}/lyft-accident-lawyers-in-summerville]]\">Lyft passenger claims</a> the firm handles still start with the TNC Act's coverage rules, which apply whichever forum hears the claim against the company.</p>"
         "<h2>Does South Carolina Law Keep Injury Claims Out of Arbitration?</h2>"
         f"<p>Only when state arbitration law governs the agreement. <a href=\"{CODE_15_48}\" rel=\"noopener\" target=\"_blank\">Section 15-48-10 of the South Carolina Uniform Arbitration Act</a> says the act does not apply to “any claim arising out of personal injury, based on contract or tort.” That exemption loses force when the Federal Arbitration Act governs instead. Both Uber's and Lyft's terms say it does.</p>"
         "<p>The federal act reaches a written arbitration provision in “a contract evidencing a transaction involving commerce.” Under 9 U.S.C. 2, that provision is “valid, irrevocable, and enforceable,” subject to the defenses that can undo any contract. How that review comes out depends on the facts and the version of the terms, which a lawyer has to read.</p>"
         "<h3>How Dean v. Heritage Healthcare Applied the Federal Act</h3>"
         "<p>The Supreme Court of South Carolina decided Dean v. Heritage Healthcare of Ridgeway on June 18, 2014. A daughter, acting for her mother's estate, brought wrongful death and survival claims against a nursing home. The circuit court refused to send them to arbitration. The Supreme Court reversed and sent the case back for the circuit court to decide the remaining defenses. Relying on the U.S. Supreme Court's Allied-Bruce decision, it explained that the federal act applies whenever an arbitration agreement involves interstate commerce, unless the parties agreed otherwise. A footnote noted that the Court's 1993 Timms v. Greene decision could not compel arbitration under state law, because the state act excludes personal injury claims. Dean then overruled Timms in its entirety. Expect Uber and Lyft to argue that an app run across state lines involves interstate commerce.</p>"
         "<h3>The First-Page Notice Rule Federal Law Displaces</h3>"
         "<p>Section 15-48-10(a) adds a second state protection. Under the state act, the first page of the contract must carry a notice in underlined capital letters or a prominent rubber stamp. Without it, the contract is not subject to arbitration under that chapter. In Soil Remediation Co. v. Nu-Way Environmental (1996), the Supreme Court of South Carolina said the federal act preempts that notice rule when the federal act covers the agreement. So a missing first-page notice on an app screen usually does not defeat a clause that federal law governs.</p>"
         "<h3>Uninsured Motorist Claims Stay in Court</h3>"
         "<p>Your uninsured motorist claim follows a different rule. Section 38-77-200 says the uninsured motorist provision “may not require arbitration of any claim arising under it.” It also bars any restriction on hiring a lawyer or filing suit. The TNC Act requires uninsured motorist coverage in both app-on tiers, under Section 58-23-1630(B)(2) and (C)(2).</p>"
         f"<p>Section 15-48-10(b)(4) separately exempts claims of “any insured or beneficiary under any insurance policy.” In Cox v. Woodmen of the World Insurance Co. (2001), the Court of Appeals concluded that this insurance language “reverse pre-empts” the federal act through the McCarran-Ferguson Act. Cox itself still went to arbitration, because a separate insurance statute kept that exemption from reaching fraternal benefit societies like Woodmen. Frost Law Group's page on <a href=\"[[{CARP}/uninsured-motorist-coverage-in-south-carolina]]\">uninsured motorist coverage in South Carolina</a> explains how that coverage pays when the at-fault driver has none.</p>"
         "<h2>Which Court Hears a Ladson Rideshare Accident Lawyer's Lawsuit?</h2>"
         f"<p>A Court of Common Pleas hears it, usually in the county where the crash happened or where a South Carolina driver lived when the claim arose. Section 15-7-30(C) allows either county for a defendant domiciled in South Carolina. For a driver domiciled elsewhere, Section 15-7-30(D) allows the county where the most substantial part of the act occurred. It also allows the county where you lived when the claim arose. Ladson has no town government, so the exact crash spot often decides the county. Frost Law Group's page for <a href=\"[[{BERK}/ladson-car-accident-lawyers]]\">Ladson car accident lawyers</a> covers that county line in detail.</p>"
         "<p>The Census Bureau's address geocoder shows how quickly the answer changes. It places 200 College Park Road, Ladson, in Berkeley County. Exchange Park, at 9850 Highway 78 in Ladson, comes back in Charleston County. And 3800 Ladson Road, which carries a Ladson mailing address, sits inside the city limits of North Charleston.</p>"
         "<h3>Crashes on the Berkeley County Side of Ladson</h3>"
         f"<p>A suit filed in Berkeley County goes to the Berkeley County Courthouse at 300-B California Avenue in Moncks Corner, in the Ninth Judicial Circuit. The Judicial Branch's <a href=\"{SCCOURTS_BERKELEY}\" rel=\"noopener\" target=\"_blank\">Berkeley County courthouse listing</a> confirms that address. Outside town and city limits, Section 56-5-1260 sends the crash notice to the county sheriff or the nearest Highway Patrol office. Frost Law Group handles claims at Moncks Corner through its <a href=\"[[{BERK}]]\">Berkeley County injury practice</a>.</p>"
         "<h3>Crashes on the Charleston County Side of Ladson</h3>"
         f"<p>Charleston County cases go to the Charleston County Courthouse at 100 Broad Street, also in the Ninth Judicial Circuit. Exchange Park sits on this side, so a rideshare crash on Highway 78 near the fairgrounds can land there. When a Ladson crash happens inside North Charleston's city limits, Section 56-5-1260 sends the notice to the local police department instead. The firm's <a href=\"[[{CHS}]]\">Charleston County injury attorneys</a> file at Broad Street, and its guide on <a href=\"[[{CARP}/how-to-get-a-south-carolina-accident-report]]\">how to get a South Carolina accident report</a> covers each agency's records.</p>"
         "<h2>What to Save Before Uber or Lyft Raises Arbitration</h2>"
         "<p>A motion to compel arbitration comes after a lawsuit names the company, and it rests on the terms you accepted. The records that answer it are probably on your phone right now. South Carolina's TNC Act requires some of them, which makes them easier to find later.</p>"
         "<p>Gather these before you talk with any insurer about the crash.</p>"
         "<ul><li>Save the electronic receipt, which must list the origin, destination, total time and distance, total fare and driver's first name under Section 58-23-1660(A)(3).</li><li>Note whose account booked the ride, because Uber's guest language turns on that fact.</li><li>Write down roughly when you opened your Uber or Lyft account, since both companies revise their terms over time.</li><li>Record what the driver said about the app. Section 58-23-1630(H) requires the driver, on request, to tell directly interested parties, insurers and police whether the driver was logged on or on a prearranged ride.</li><li>Mark the nearest cross street, since the county line around Ladson can decide the courthouse.</li></ul>"
         "<p>None of these items settles the arbitration question alone. Together they let a lawyer test whether a clause applies to you before anyone signs anything.</p>"
         "<h2>Questions Ladson Riders Ask About Suing Uber and Lyft</h2>"
         "<p>These questions come up after Uber and Lyft crashes on Highway 78, College Park Road and I-26 around Ladson. Each answer names the rule behind it, so you can check the source yourself. Your own claim still turns on the terms you accepted and the facts of the crash.</p>"
         "<h3>Can I Opt Out of Uber's Arbitration Agreement?</h3>"
         "<p>Not in the usual way under the November 4, 2026, terms. Uber's terms describe a 30-day opt-out only after an arbitrator finds that a party violated the mass action waiver. That written notice must be signed by you, not by an attorney.</p>"
         "<h3>Does Arbitration Change the Three-Year Deadline in South Carolina?</h3>"
         "<p>Section 15-3-530(5) gives three years for most injury actions in South Carolina. Nothing in the TNC Act extends that period because a claim might go to arbitration. A lawyer tracks the date from the crash, whatever the forum.</p>"
         "<h3>What if I Was Partly at Fault for the Rideshare Crash?</h3>"
         f"<p>You can still recover if your negligence is not greater than the combined negligence of the defendants. Nelson v. Concrete Supply Co. (1991) set that rule, and your award shrinks by your share. Uber's terms apply the law of the state where the accident occurred, so the same rule follows the claim into arbitration. Read <a href=\"[[{CARP}/how-comparative-negligence-works-in-south-carolina]]\">how comparative negligence works in South Carolina</a> for the details.</p>"
         "<h3>What if a Teenager Was Riding Alone in the Uber?</h3>"
         "<p>Uber's terms bar an account holder from letting anyone under 18 ride without an adult, apart from teen accounts for ages 13 to 17. A child's own injury claim also gets extra time under Section 15-3-40, and that added time ends one year after the child turns 18. Bring the account details to a lawyer, since who accepted which terms can change the arbitration analysis.</p>"
         "<h2>Talk With a Ladson Rideshare Accident Lawyer Before Uber Moves to Arbitrate</h2>"
         "<p>An arbitration clause does not end a rideshare claim, but it can change who decides it and where. A Ladson rideshare accident lawyer at Frost Law Group can read the terms you accepted, choose the defendants and file in the right county.</p>"
         "<p>Tara L. Frost and Jack C. Frost meet clients at 128 Linwood Lane, Summerville, SC 29483. Call Frost First at " + TEL + " for a free consultation. The line is answered 24/7.</p>"
         "<p>Prefer to write first? Describe the crash through the firm's <a href=\"[[contact]]\">contact page</a>. Keep your trip receipt, the crash location and any letters from Uber, Lyft or an insurer close at hand. No lawyer can promise how a judge or an arbitrator will rule.</p>"
     ),
     sources=[("S.C. Code §§ 58-23-1610 to 58-23-1720 (Transportation Network Company Act)", CODE_58_23, False),
              ("Uber U.S. Terms of Use, last modified November 4, 2026", UBER_TERMS, False),
              ("Lyft Terms of Service, last updated February 9, 2026", LYFT_TERMS, False),
              ("S.C. Code § 15-48-10 (Uniform Arbitration Act, scope and exclusions)", CODE_15_48, False),
              ("9 U.S.C. § 2 (Federal Arbitration Act)", USC_9_2, False),
              ("9 U.S.C. § 402 (sexual assault and sexual harassment disputes)", USC_9_402, False),
              ("Dean v. Heritage Healthcare of Ridgeway, LLC, S.C. Sup. Ct. Op. No. 27401 (2014)", DEAN, False),
              ("S.C. Code §§ 38-77-140 and 38-77-200 (liability limits and uninsured motorist coverage)", CODE_38_77, False),
              ("S.C. Code § 15-7-30 (venue)", CODE_15_7, False),
              ("S.C. Code § 22-3-10 (magistrates' civil jurisdiction)", CODE_22_3, False),
              ("S.C. Code § 56-5-1260 (crash reports)", CODE_56_5, False),
              ("S.C. Code §§ 15-3-40 and 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("U.S. Census Bureau, address geocoder", CENSUS_GEOCODER, False),
              ("S.C. Judicial Branch, Berkeley County courthouse", SCCOURTS_BERKELEY, False),
              ("S.C. Judicial Branch, Charleston County courthouse", SCCOURTS_CHARLESTON, False)],
     related=[RIDEP, RIDEP + "/uber-accident-lawyers-in-summerville", RIDEP + "/lyft-accident-lawyers-in-summerville", BERK + "/ladson-car-accident-lawyers"])
faq_ld(p14, 'Questions Ladson Riders Ask About Suing Uber and Lyft')

# ----------------------------------------------------------------------------- 15. Moncks Corner motorcycle crashes, suing over a defective part
# November 23, 2026 draft from Legal Leads Group, published November 23. Same conversion as the earlier posts: the office
# number in the site's tel format replaced the draft's two phone links, its full URLs became internal links, and its
# metadata block stays out of the page copy. The title and description are the draft's own. The photos under H2s 2 and 4
# are listed in images.json under this post's slug.
# The products statute and its comments section, Branham, Watson, the UCC warranty, notice, exclusion and limitations
# sections, 49 U.S.C. 30120, 56-19-480, Cole Vision, 56-5-1260, the 2024 Fact Book figures, the Troop Six and Moncks
# Corner Police Department pages, SCDMV's FR-50, 15-7-30, the Berkeley County courthouse listing, 28 U.S.C. 121, 1332
# and 1441, Nelson, 15-38-15 as rewritten by 2025 Act No. 42, the deadline, lemon law and punitive damages sections
# were checked against the sources below on November 23. 102 claims were checked, and two passages were corrected to
# match them, each re-verified independently. The three defect types now come from Watson, with 15-73-30 stated
# separately, because the 402A comments do not set out that list. The removal paragraph now adds the complete diversity
# rule, so a South Carolina rider who also sues a South Carolina shop or dealer reads that the case can stay in state
# court. nhtsa.gov refuses automated requests, so the lookup page itself was not read. NHTSA's recall records show both
# makers' recalls are VIN-searchable, the labels Harley-Davidson and Yamaha Motorcycles come from search-engine copies of
# the page, and the 15-year limit comes from NHTSA's 2026 recalls handout.
BRANHAM = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/26860.htm"
WATSON = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/26786.htm"
COLE_VISION = "https://www.sccourts.org/media/opinions/HTMLFiles/SC/26988.htm"
CODE_36_2 = "https://www.scstatehouse.gov/code/t36c002.php"
CODE_56_19 = "https://www.scstatehouse.gov/code/t56c019.php"
CODE_56_28 = "https://www.scstatehouse.gov/code/t56c028.php"
USC_30120 = "https://www.law.cornell.edu/uscode/text/49/30120"
USC_121 = "https://www.law.cornell.edu/uscode/text/28/121"
FACTBOOK_2024 = "https://scdps.sc.gov/sites/scdps/files/Documents/ohsjp/2024%20Fact%20Book.pdf"
SCHP_TROOP6 = "https://scdps.sc.gov/about/contact-information/highway-patrol-troop-offices/troop-six"
MONCKS_PD = "https://monckscornersc.gov/government/police-department"
CODE_15_73 = "https://www.scstatehouse.gov/code/t15c073"
NHTSA_RECALLS = "https://www.nhtsa.gov/recalls"
p15 = post(hero_image='talk-with-a-moncks-corner-motorcycle-accident-lawyer-before-the-bike-is-gone.jpg',
     hero_caption="A close view of a motorcycle's front wheel shows a drilled steel brake disc and a gold brake caliper.",
     category='Motorcycle accidents', date='2026-11-23', modified='2026-11-23',
     title='Moncks Corner Motorcycle Accident Lawyer | Ask Who Pays',
     description="Did a brake or tire fail? A Moncks Corner motorcycle accident lawyer explains when the maker, dealer or shop pays and why to keep the bike. Call today.",
     h1="Can a Moncks Corner Motorcycle Accident Lawyer Sue When a Defective Part Causes Your Crash?",
     summary="When brakes, a tire or another part fails, South Carolina's product statute reaches the maker and every business that sold it. Who can be sued, how a recall helps, why the bike must be kept and where a Moncks Corner case is filed.",
     body=(
         "<p>Yes. A Moncks Corner motorcycle accident lawyer can sue the manufacturer, and any business that sold the defective bike or part, under South Carolina Code Section 15-73-10. You do not have to prove anyone was careless. A shop that botched a repair can face a negligence claim. Keep the motorcycle, because it is the main evidence.</p>"
         "<p>Frost Law Group is a husband-and-wife injury firm at 128 Linwood Lane, Summerville, SC 29483. Attorneys Tara L. Frost and Jack C. Frost represent riders hurt in Moncks Corner and across Berkeley County, and you work directly with an attorney. Jack spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office.</p>"
         "<p>If brakes, a tire or another part failed before your crash near Moncks Corner, call Frost Law Group at " + TEL + " for a free consultation. The phone is answered 24/7, so you can call tonight.</p>"
         "<h2>When Can You Sue Over a Defective Motorcycle Part in South Carolina?</h2>"
         f"<p>You can sue when the bike or part was sold in a defective condition that made it unreasonably dangerous, and that defect hurt you. South Carolina Code Section 15-73-10 sets that rule. For a rider talking with <a href=\"[[{MOTO}]]\">Frost Law Group's motorcycle accident attorneys</a>, the useful part is what the statute leaves out. It never asks whether the maker was careful. Subsection (2)(a) applies the rule even when the seller “has exercised all possible care.”</p>"
         f"<p>Read <a href=\"{CODE_15_73}\" rel=\"noopener\" target=\"_blank\">South Carolina's chapter on sellers of defective products</a>, and you will find four things a rider has to show.</p>"
         "<ul><li>The product was sold in a defective condition unreasonably dangerous to the user or the user's property.</li><li>The seller was engaged in the business of selling that kind of product.</li><li>The product was expected to reach you, and did, without substantial change in the condition it was sold in.</li><li>The defect caused physical harm to you or your property.</li></ul>"
         "<p>Subsection (2)(b) adds that you need no contract with the seller. So a rider who bought the bike used can still claim against the company that built it. Whether a failure meets all four elements depends on facts a lawyer reviews with an engineer.</p>"
         "<h3>Three Ways a Motorcycle Part Can Be Defective</h3>"
         "<p>Defect claims usually take one of three forms, and each is proven differently. A manufacturing claim compares your part to the maker's own design. A design claim says the design itself was the problem. A warning claim says the danger was real and nobody told you. The Supreme Court of South Carolina listed these three defect types in Watson v. Ford Motor Co. in 2010. Section 15-73-30 separately adopts the comments to Section 402A of the Restatement (Second) of Torts as the chapter's legislative intent.</p>"
         "<h4>A Manufacturing Flaw in One Bike or One Batch</h4>"
         "<p>A manufacturing defect means this part came off the line different from the design. Think of a fork weld that never fused, or a brake hose crimped short at the factory. Proof usually starts with the failed part, compared against an intact one from the same model. A lost or discarded part can sink the claim before it begins.</p>"
         "<h4>A Design Flaw Under the Risk-Utility Test From Branham v. Ford</h4>"
         "<p>A design claim argues that every bike of that model carries the same danger. In Branham v. Ford Motor Co., decided August 16, 2010, the Supreme Court of South Carolina held that “the exclusive test in a products liability design case is the risk-utility test with its requirement of showing a feasible alternative design.” The case involved a 1987 Ford Bronco II, and the court judged its design as of the 1986 manufacture date, not with hindsight.</p>"
         "<h4>Warnings and Instructions That Left Out the Danger</h4>"
         "<p>A warning claim fits when the part worked as designed but carried a risk the rider needed to know about. If the maker knew of a danger and the manual said nothing, that silence can be the defect. Whether a warning was adequate turns on what the maker knew and when.</p>"
         "<h3>Warranty Claims That Ride Alongside the Product Statute</h3>"
         "<p>Under Section 36-2-314, a merchant seller impliedly warrants that goods are “fit for the ordinary purposes for which such goods are used.” Section 36-2-318 extends that warranty to any natural person expected to use or be affected by the goods, and a seller may not limit that reach. Section 36-2-607(3)(a) requires no notice of a personal injury from consumer goods. One caution applies to used bikes. Under Section 36-2-316(3)(a), specific language that makes plain there is no implied warranty can exclude one.</p>"
         "<h2>Who Else Can Answer for a Motorcycle That Failed on the Road?</h2>"
         "<p>Any business that sold the defective bike or part can answer under Section 15-73-10, not only the company whose name is on the tank. The statute reaches a seller “engaged in the business of selling such a product.” A shop can also answer for careless work. A private owner who sold you one used motorcycle usually falls outside the statute, because selling bikes is not that person's business.</p>"
         "<p>A failed-part claim near Moncks Corner may name several businesses.</p>"
         "<ul><li>The manufacturer can answer for defects built into the motorcycle.</li><li>A component maker can answer when its caliper, wheel or tire failed.</li><li>The dealer can answer if the defect existed when it sold you the bike.</li><li>A helmet maker can answer for a shell or strap that failed, since a helmet is a product too.</li></ul>"
         f"<p>Each target has its own insurer and defenses. Frost Law Group's page on <a href=\"[[{MOTO}/motorcycle-helmet-law-injury-lawyers-in-summerville]]\">motorcycle helmet law injury claims</a> explains what a damaged helmet can show.</p>"
         "<h3>The Shop That Last Worked on Your Brakes or Tires</h3>"
         "<p>Picture a rider who picks up the bike from a shop with new front brake pads, then heads out SC 6 toward Lake Moultrie. A few miles later, the front brake drags and locks in a curve. If the pads were defective, the shop that sold them may answer under Section 15-73-10. If the pads were sound and the caliper went back on wrong, the claim against the shop is ordinary negligence.</p>"
         "<h3>Aftermarket Parts and the Substantial Change Defense</h3>"
         "<p>Expect the manufacturer to ask what changed after the bike left the factory. Section 15-73-10(1)(b) covers a product that reaches the rider “without substantial change in the condition in which it is sold.” A new exhaust or lowered suspension gives the maker room to blame the change. If the aftermarket part is what broke, its own maker and seller become the targets. Section 15-73-20 bars a rider who discovered the defect, knew the danger and still rode unreasonably.</p>"
         "<h2>How a Recall Shapes a Moncks Corner Motorcycle Accident Lawyer's Case</h2>"
         "<p>A recall means the manufacturer decided, or federal regulators ordered, that a safety defect must be fixed. Under 49 U.S.C. 30120(a), the manufacturer must remedy it “without charge” when the vehicle is presented. A recall helps a claim, but it does not prove that the recalled defect caused your crash. That link still has to come from the failed part and the scene.</p>"
         f"<p>Run the VIN first. <a href=\"{NHTSA_RECALLS}\" rel=\"noopener\" target=\"_blank\">NHTSA's recall lookup</a> takes the 17-character VIN and shows unrepaired recalls from the manufacturers on its list, including Harley-Davidson and Yamaha Motorcycles. It does not show safety recalls more than 15 years old, unless the manufacturer offers more coverage.</p>"
         "<p>The free fix has limits. Section 30120(g) drops it when the first purchaser bought the vehicle more than 15 calendar years before the recall notice, or a tire more than 5 calendar years before. Section 30120(i) bars a dealer from selling a new bike under recall notice until the defect is remedied. The dealer rule covers new vehicles, not used ones, so a used bike can change hands with a recall still open.</p>"
         "<h2>Keep the Motorcycle Before Anyone Repairs, Scraps or Sells It</h2>"
         "<p>The motorcycle is the evidence, and it can leave your control quickly. When an insurer acquires a totaled vehicle in settling a claim, Section 56-19-480(B) has it send the title to SCDMV. The company later reports whom it transferred the vehicle to.</p>"
         "<p>If you accept a total loss offer but keep the title, the insurer may apply for a salvage title after 30 days and two written attempts to get it from you. For title purposes, subsection (G) treats a vehicle as a total loss when repairs equal or exceed 75% of its fair market value.</p>"
         "<h3>Lost Evidence and Cole Vision Corp. v. Hobbs</h3>"
         "<p>In Cole Vision Corp. v. Hobbs, decided June 20, 2011, the Supreme Court of South Carolina held that the state “does not recognize an independent tort for the negligent spoliation of evidence, third-party or otherwise.” A court can still sanction a party to the case or give the jury an adverse instruction. But if a salvage buyer loses your bike, you may have no separate claim against it.</p>"
         "<h3>Who Holds the Motorcycle After a Crash Near Moncks Corner?</h3>"
         "<p>It may be a storage lot, an insurer or a shop, and the bike can change hands more than once. The Highway Patrol's Regulatory Compliance Unit oversees rotation wrecker regulation, and a rotation wrecker may haul the bike from a state highway crash. If the bike went back to a shop, that shop has it. Each holder should hear from you in writing before the bike moves again.</p>"
         "<h4>A Written Hold Request to the Insurer, Storage Lot and Shop</h4>"
         "<p>A short letter asking each holder to keep the motorcycle unrepaired and unsold puts them on notice. Send it to the other driver's insurer, your own carrier, the storage lot and any shop. Ask the insurer to hold the bike even after it pays a total loss. A lawyer can follow with a formal demand naming the parts an engineer needs.</p>"
         "<h4>Parts, Photos and Records Worth Saving</h4>"
         "<p>Some proof sits in your garage or on your phone, not on the bike. A manufacturer will ask for it later, so gather it now. Start with these items.</p>"
         "<ul><li>Broken pieces from the scene go in a labeled bag.</li><li>Photos of the bike and the road keep their time stamps.</li><li>The VIN, purchase papers and any recall letter go in one folder.</li></ul>"
         "<h5>Service Records and Work Orders</h5>"
         "<p>Maintenance history answers the first defense a maker raises, which is owner neglect. Gather oil change receipts, tire purchase records and every shop work order. Dates show when a part went on and how many miles it ran. A complete file closes off an easy argument.</p>"
         "<h5>The Helmet, Riding Gear and Any Video</h5>"
         "<p>Keep the helmet, jacket, gloves and boots as they came off you. Scrapes and impact marks can show how the bike went down. A helmet camera or a following rider's footage can show the moment a part failed. Copy any video to a second device the same day.</p>"
         "<h2>What the Crash Report Can Say About a Vehicle Defect</h2>"
         "<p>Section 56-5-1260 tells drivers to report an injury crash inside a town to the local police, and otherwise to the sheriff or the nearest Highway Patrol office. In 2024, the Moncks Corner Police Department at 118 Carolina Avenue investigated 622 Berkeley County collisions, per the South Carolina Traffic Collision Fact Book. The Highway Patrol worked 3,468, and its Troop Six covers Berkeley County.</p>"
         "<p>Form TR-310, the state's collision report, has a primary contributing factor field plus room for four more. Its vehicle defect codes include these.</p>"
         "<ul><li>Code 70 marks brakes.</li><li>Code 71 marks steering.</li><li>Code 73 marks tires and wheels.</li><li>Code 80 marks the fuel system.</li></ul>"
         f"<p>Statewide in 2024, officers listed a vehicle defect as the primary factor in 1,739 of 143,801 collisions. Tires and wheels led with 682, and brakes followed with 295. The Fact Book says it relies on the officer's judgment for that field. So a report coded Ran Off Road does not settle whether a part failed. Frost Law Group's page on <a href=\"[[{CARP}/how-to-get-a-south-carolina-accident-report]]\">how to get a South Carolina accident report</a> covers the SCDMV Form FR-50 request.</p>"
         "<h2>Where a Moncks Corner Motorcycle Defect Lawsuit Gets Filed</h2>"
         "<p>A serious injury suit in South Carolina goes to the Court of Common Pleas, the civil side of circuit court, in a county the venue statute allows. Section 15-7-30 sets those rules. Against a South Carolina company, subsection (E) allows its principal place of business or the county where the most substantial part of the act or omission occurred.</p>"
         f"<p>Subsection (B) lets a case with several defendants proceed in any county proper for one of them. So a Berkeley County shop or dealer named in the suit can make Berkeley a proper county for the whole case. Frost Law Group's page for <a href=\"[[{BERK}/moncks-corner-car-accident-lawyers]]\">Moncks Corner car accident lawyers</a> lists the court buildings in town. The right county depends on every defendant's home and business, which a lawyer checks first.</p>"
         "<h3>Filing at the Berkeley County Courthouse in Moncks Corner</h3>"
         f"<p>The Berkeley County Courthouse sits at 300-B California Avenue in Moncks Corner, in the Ninth Judicial Circuit, according to the South Carolina Judicial Branch. Berkeley County recorded 114 motorcyclist victims in 2024, including 4 killed and 14 with suspected serious injuries, per the Fact Book. Frost Law Group's page on <a href=\"[[{BERK}/motorcycle-accident-lawyers-in-berkeley-county]]\">motorcycle accident lawyers in Berkeley County</a> covers filing in Moncks Corner.</p>"
         "<h3>When a Manufacturer Moves the Case to Federal Court in Charleston</h3>"
         "<p>An out-of-state manufacturer may try to move the case to federal court. Under 28 U.S.C. 1332(a), federal courts hear cases between citizens of different states when more than $75,000 is in controversy. Section 1441(b)(2) closes that route if a properly joined and served defendant is a South Carolina citizen. Removal on that basis also needs every named defendant to be from a different state than every plaintiff, served or not. So a South Carolina rider who also sues a South Carolina shop or dealer can keep the case in state court. A removed case goes to the division that includes the place where it was pending, per Section 1441(a). For Berkeley County, 28 U.S.C. 121 names the Charleston Division, which sits in Charleston.</p>"
         "<h2>When a Defect and a Careless Driver Both Played a Part</h2>"
         "<p>Plenty of crashes have two causes. Say a pickup pulls out on US 52, the rider brakes hard, and a defective front brake fails to stop the bike. The driver and the manufacturer can both be defendants. US 52 logged 653 collisions and 10 fatal crashes in Berkeley County in 2024, the most fatal crashes on the county's top five road list in the Fact Book.</p>"
         f"<p>Your own share of fault matters too. In Nelson v. Concrete Supply Co. (1991), the Supreme Court of South Carolina held that a plaintiff in a negligence action may recover if his or her negligence is not greater than the defendant's. The award shrinks by that share. Frost Law Group's page on <a href=\"[[{CARP}/how-comparative-negligence-works-in-south-carolina]]\">how comparative negligence works in South Carolina</a> explains the math. How a jury divides fault turns on the evidence, and no lawyer can predict the split.</p>"
         "<h3>Fault Shared Among Defendants After January 1, 2026</h3>"
         "<p>Section 15-38-15, rewritten by 2025 Act No. 42, applies to claims arising or accruing after January 1, 2026. A defendant less than 50% at fault pays only its percentage. Under subsection (F), a defendant whose conduct was willful, wanton, reckless or intentional stays liable for all the damages. Subsection (G) lets a defendant ask the jury to assign fault to someone never sued. That person must be disclosed within 180 days after the suit begins, unless good cause allows more time.</p>"
         "<h3>Why Strict Liability Claims Keep Unsued Parties Off the Verdict Form</h3>"
         "<p>Under Section 15-38-15(H)(4), a nondefendant tortfeasor shall not be added to the verdict form when “the causes of action involve strict liability.” A product claim under Section 15-73-10 is a strict liability claim. So a manufacturer sued on that theory may not be able to put an unsued driver or shop on the verdict form. The rule is new, so expect disputes over cases that mix strict liability and negligence counts.</p>"
         "<h2>How Long Do You Have to File a Defective Motorcycle Claim in South Carolina?</h2>"
         "<p>Three years for most injury claims, and up to six years for a warranty claim on the sale. Section 15-3-535 starts the injury clock when you knew or should have known you had a claim. Section 36-2-725 runs the warranty clock from when the breach is or should have been discovered. The uniform sales code uses four years from delivery, so South Carolina gives riders more time.</p>"
         "<ul><li>The injury claim runs three years under Sections 15-3-530(5) and 15-3-535.</li><li>A warranty claim runs six years under Section 36-2-725.</li><li>A rider under 18 gets added time under Section 15-3-40, and that added time ends no later than one year after the rider turns 18.</li><li>A wrongful death claim runs three years from the date of death under Section 15-3-530(6).</li></ul>"
         "<p>Which clock controls depends on the claim and the dates, which a lawyer checks with you before any of them runs out.</p>"
         "<h2>Questions Moncks Corner Riders Ask About Defective Motorcycle Parts</h2>"
         "<p>Riders around Moncks Corner, from the US 52 corridor to the SC 6 run toward Lake Moultrie, ask these questions after a part fails. Each answer names its source so you can check it. Your own case still turns on the bike, the paperwork and the crash.</p>"
         "<h3>Does South Carolina's Lemon Law Cover Motorcycles?</h3>"
         "<p>Yes. Section 56-28-10, as amended by 2016 Act No. 157 effective April 21, 2016, includes a motorcycle sold and registered in South Carolina. Section 56-28-30 covers a new vehicle that fails to conform to its warranty within the first 12 months or 12,000 miles, whichever comes first, and is reported during the warranty term. The lemon law offers repair, replacement or refund, and an injury is a separate claim.</p>"
         "<h3>Can I Still Sue if I Bought the Motorcycle Used?</h3>"
         "<p>Often, yes, against the manufacturer. Section 15-73-10(2)(b) applies the product rule even if you never bought from that seller. Specific sale language that makes plain there is no implied warranty may exclude one under Section 36-2-316(3)(a). The strict liability claim then rests on proving the defect existed when the bike left the maker.</p>"
         "<h3>Can a Motorcycle Maker Owe Punitive Damages in South Carolina?</h3>"
         "<p>Only on clear and convincing proof of willful, wanton or reckless conduct, under Section 15-32-520(D). Section 15-32-530 generally caps the award at the greater of three times compensatory damages or $500,000, adjusted each year with the Consumer Price Index. The cap rises to four times or $2 million when the conduct was motivated primarily by unreasonable financial gain and a managing agent, officer or policymaker knew of or approved the danger.</p>"
         "<h3>Should I Let a Shop Fix My Motorcycle Before a Lawyer Sees It?</h3>"
         "<p>Not if you suspect a part failed. A repair can replace or discard the exact part an engineer needs, and under Cole Vision Corp. v. Hobbs a lost part usually leaves no separate claim. Have the bike photographed and inspected first, then decide on repairs.</p>"
         "<h2>Talk With a Moncks Corner Motorcycle Accident Lawyer Before the Bike Is Gone</h2>"
         "<p>A failed brake or tire can turn a careful ride into a claim against a company you have never met. A Moncks Corner motorcycle accident lawyer at Frost Law Group can trace the part to its maker and sellers, then file in the right court on time.</p>"
         "<p>Tara L. Frost, a former Dorchester County Magistrate Judge, and Jack C. Frost meet clients at 128 Linwood Lane, Summerville, SC 29483. Call Frost First at " + TEL + ", day or night, for a free consultation.</p>"
         "<p>Would you rather write first? Describe what failed through the firm's <a href=\"[[contact]]\">contact page</a>. No lawyer can promise how a court or a jury will rule.</p>"
     ),
     sources=[("S.C. Code §§ 15-73-10 to 15-73-30 (sellers of defective products)", CODE_15_73, False),
              ("Branham v. Ford Motor Co., S.C. Sup. Ct. Op. No. 26860 (2010)", BRANHAM, False),
              ("Watson v. Ford Motor Co., S.C. Sup. Ct. Op. No. 26786 (2010)", WATSON, False),
              ("S.C. Code §§ 36-2-314, 36-2-316, 36-2-318, 36-2-607 and 36-2-725 (sales warranties)", CODE_36_2, False),
              ("49 U.S.C. § 30120 (remedies for defects and noncompliance)", USC_30120, False),
              ("NHTSA, recall lookup by VIN", NHTSA_RECALLS, False),
              ("S.C. Code § 56-19-480 (total loss and salvage titles)", CODE_56_19, False),
              ("Cole Vision Corp. v. Hobbs, S.C. Sup. Ct. Op. No. 26988 (2011)", COLE_VISION, False),
              ("S.C. Code § 56-5-1260 (crash reports)", CODE_56_5, False),
              ("SCDPS, 2024 South Carolina Traffic Collision Fact Book", FACTBOOK_2024, False),
              ("South Carolina Highway Patrol, Troop Six", SCHP_TROOP6, False),
              ("Town of Moncks Corner, Police Department", MONCKS_PD, False),
              ("SCDMV, collision reports", DMV_REPORTS, False),
              ("S.C. Code § 15-7-30 (venue)", CODE_15_7, False),
              ("S.C. Judicial Branch, Berkeley County courthouse", SCCOURTS_BERKELEY, False),
              ("28 U.S.C. § 1332 (diversity jurisdiction)", USC_1332, False),
              ("28 U.S.C. § 1441 (removal)", USC_1441, False),
              ("28 U.S.C. § 121 (District of South Carolina divisions)", USC_121, False),
              ("S.C. Code § 15-38-15 (fault allocation, as amended by 2025 Act No. 42)", CODE_15_38, False),
              ("S.C. Code §§ 15-3-40, 15-3-530 and 15-3-535 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code §§ 56-28-10 and 56-28-30 (lemon law)", CODE_56_28, False),
              ("S.C. Code §§ 15-32-520 and 15-32-530 (punitive damages)", CODE_15_32, False)],
     related=[MOTO, BERK + "/motorcycle-accident-lawyers-in-berkeley-county", MOTO + "/motorcycle-helmet-law-injury-lawyers-in-summerville", BERK + "/moncks-corner-car-accident-lawyers"])
faq_ld(p15, 'Questions Moncks Corner Riders Ask About Defective Motorcycle Parts')

# ----------------------------------------------------------------------------- 16. Goose Creek slip and fall on federal property
# November 30, 2026 draft from Legal Leads Group, published November 30. Same conversion as the earlier posts: the office
# number in the site's tel format replaced the draft's two phone links, its full URLs became internal links, and its
# metadata block stays out of the page copy. The title and description are the draft's own. The photos under H2s 3 and 5
# are listed in images.json under this post's slug.
# The FTCA sections in 28 U.S.C. (1346, 2671 to 2680, 2401, 2402, 1402 and 121), 28 C.F.R. Part 14, the Navy's claim
# rules in 32 C.F.R. Part 750, the Postal Service's in 39 C.F.R. Part 912, Wintersteen, McNeil, Orleans, Feres, 15-3-530
# and 15-78-30, the Census geocoder, the DoD installation directory, DeCA's two store pages, the Berkeley County
# courthouse listing and GSA's SF 95 page were checked against the sources below on November 30. About 100 claims were
# checked, and seven passages were corrected to match them. The commissary item now names both DeCA stores, because
# the Weapons Station store at 1797 Red Bank Road is in Goose Creek. The contractor paths add Williams v. United States
# (4th Cir. 1995), which rejected a nondelegable duty argument over a contractor-maintained lobby floor. Wintersteen
# restated an older test, 2675(a) also allows a deemed denial after six months, Orleans called control "a critical
# element", the denial clock runs from the actual mailing, and 2680 holds more than two exceptions. The Navy Exchange
# address comes from a search-engine copy of the base facilities page and the Census geocoder, because
# mynavyexchange.com and the base site refuse automated requests. "Certified or registered mail" trips the build's
# Rule 7.4 word check, so that phrase was reworded.
USC_2675 = "https://www.law.cornell.edu/uscode/text/28/2675"
GSA_SF95 = "https://www.gsa.gov/reference/forms/claim-for-damage-injury-or-death"
USC_1346 = "https://www.law.cornell.edu/uscode/text/28/1346"
USC_FTCA = "https://www.law.cornell.edu/uscode/text/28/part-VI/chapter-171"
USC_2401_LII = "https://www.law.cornell.edu/uscode/text/28/2401"
USC_2402 = "https://www.law.cornell.edu/uscode/text/28/2402"
USC_1402 = "https://www.law.cornell.edu/uscode/text/28/1402"
CFR_28_14 = "https://www.ecfr.gov/current/title-28/chapter-I/part-14"
CFR_32_750 = "https://www.ecfr.gov/current/title-32/subtitle-A/chapter-VI/subchapter-E/part-750"
CFR_39_912 = "https://www.ecfr.gov/current/title-39/chapter-I/subchapter-N/part-912"
MCNEIL = "https://www.law.cornell.edu/supremecourt/text/508/106"
ORLEANS = "https://www.law.cornell.edu/supremecourt/text/425/807"
FERES = "https://www.law.cornell.edu/supremecourt/text/340/135"
WILLIAMS_4TH = "https://www.courtlistener.com/opinion/7031860/williams-v-united-states/"
MOS_JBLG = "https://installations.militaryonesource.mil/military-installation/joint-base-charleston"
MOS_JBLG_HEALTH = "https://installations.militaryonesource.mil/military-installation/joint-base-charleston/health/health-care"
MOS_JBLG_HOUSING = "https://installations.militaryonesource.mil/military-installation/joint-base-charleston/housing/housing"
DECA_NWS = "https://corp.commissaries.com/shopping/store-locations/jblg-nws"
DECA_AB = "https://corp.commissaries.com/shopping/store-locations/jblg-ab"
p16 = post(hero_image='call-a-goose-creek-slip-and-fall-lawyer-before-the-federal-deadline-runs.jpg',
     hero_caption="A woman in a denim jacket and red sneakers grabs the railing as she falls on an indoor staircase.",
     category='Slip and fall', date='2026-11-30', modified='2026-11-30',
     title='Goose Creek Slip and Fall Lawyer | See the 2-Year Rule',
     description="Fell at the Navy Exchange or a post office? A Goose Creek slip and fall lawyer explains the federal claim form, the 2-year deadline and who pays. Call now.",
     h1="Can a Goose Creek Slip and Fall Lawyer Help After a Fall on Federal Property?",
     summary="A fall at the Navy Exchange, a post office or other federal ground near Goose Creek runs through the Federal Tort Claims Act. Who the claim names, what goes on Standard Form 95, the two-year deadline and when a contractor answers instead.",
     body=(
         "<p>Yes, when federal workers caused or ignored the hazard. A Goose Creek slip and fall lawyer can bring that claim against the United States under the Federal Tort Claims Act. That covers falls at the Navy Exchange or a post office. South Carolina premises law decides fault, and the claim must reach the right agency within two years.</p>"
         "<p>Frost Law Group is a husband-and-wife injury firm at 128 Linwood Lane, Summerville, SC 29483. Attorneys Tara L. Frost and Jack C. Frost represent people hurt in falls across Berkeley County, and you work directly with an attorney. Tara is a former Dorchester County Magistrate Judge. Jack spent 14 years in law enforcement with the Summerville Police Department and the Charleston County Sheriff's Office.</p>"
         "<p>Did you fall on the Weapons Station, at a post office or on other federal ground near Goose Creek? Call Frost Law Group at " + TEL + " for a free consultation, any hour of the day.</p>"
         "<h2>Can You Sue the United States for a Fall in South Carolina?</h2>"
         f"<p>Yes. Under 28 U.S.C. 1346(b)(1), federal courts hear injury claims caused by a federal employee's negligence on the job. The test is whether a private person in the same spot would be liable under local law. For a fall in Goose Creek, that means South Carolina law. So the rules Frost Law Group's <a href=\"[[{SLIPP}]]\">slip and fall attorneys</a> use against a store also decide whether the government owes you.</p>"
         "<p>Section 2674 makes the United States liable “in the same manner and to the same extent as a private individual under like circumstances.” That sounds simple. It is not. The government brings its own forms, deadlines and limits, and they trip up anyone who treats a fall on base like a store claim.</p>"
         "<h3>South Carolina Premises Rules Still Decide Fault</h3>"
         "<p>The Supreme Court of South Carolina restated its long-standing test in Wintersteen v. Food Lion, Inc., filed February 26, 2001. A hurt shopper has to show one of two things. Either a specific act of the owner created the danger, or the owner knew or should have known about it and failed to fix it. The court added that a merchant is not an insurer of its customers' safety. A puddle by the Navy Exchange registers gets judged like a puddle at any Goose Creek grocery store.</p>"
         "<h3>A Federal Judge Decides the Case, Not a Jury</h3>"
         "<p>Section 2402 says these cases “shall be tried by the court without a jury.” One federal judge hears the evidence and decides fault and damages. Section 2674 also bars punitive damages and interest before judgment. Your photos and medical records go to that judge, not to a jury of your neighbors. What a judge awards still turns on proof a lawyer has to gather and test.</p>"
         "<h3>Why the Claim Names the Government and Not the Employee</h3>"
         "<p>Section 2679(b)(1) makes the claim against the United States the exclusive remedy when a federal employee caused the injury on the job. Any other suit for money against that employee over the same facts is barred. So the cashier who left a spill is not the defendant. Neither is the worker who skipped a floor check. The United States answers for both.</p>"
         "<h2>Where Federal Property Sits in and Around Goose Creek</h2>"
         "<p>In Goose Creek, the federal ground most people visit sits off Red Bank Road. That road leads to the Weapons Station side of Joint Base Lindsey Graham, formerly Joint Base Charleston. The Defense Department's online installation directory uses the new name. The Navy Exchange at 1765 Red Bank Road sits inside Goose Creek city limits, in Berkeley County, according to a Census Bureau address lookup.</p>"
         "<p>Not every building near the base is federal in the same way. The difference decides who gets your claim. Here is how the main places sort out.</p>"
         "<ul><li>The Navy Exchange is a Navy store, and its employees count as federal workers for injury claims.</li><li>Naval Health Clinic Charleston on the Weapons Station is one of two clinics the base directory lists.</li><li>The Defense Commissary Agency runs two commissaries on the joint base. A Census lookup places the Weapons Station store at 1797 Red Bank Road in Goose Creek and the Air Base store at 103 Lawson Drive in North Charleston.</li><li>A fall in a post office lobby or on its steps goes through the Postal Service's own claim rules.</li><li>Base family housing looks federal, but private companies run it, and that changes the claim.</li></ul>"
         "<p>The Exchange and the housing cause the most confusion, so take them one at a time.</p>"
         "<h3>Why the Navy Exchange Counts as the Federal Government</h3>"
         "<p>Navy claim rules answer this one directly. Under 32 C.F.R. 750.23(c)(3), Navy Exchanges run on their own revenue, not money Congress appropriates. The rule notes that courts have found them to be arms of the federal government. A claim over an Exchange employee's act on the job is handled under the Federal Tort Claims Act. So a spill an Exchange worker left in an aisle is a federal claim, even though the store looks like any big retailer.</p>"
         "<h3>Base Housing Run by a Private Company</h3>"
         "<p>Weapons Station family housing is JBWS Charleston Homes, a Balfour Beatty community, per the housing page in that same directory. The same page says Hunt Military Communities manages the privatized Air Base housing. Section 2671 leaves “any contractor with the United States” out of the definition of a federal agency. So a fall on a broken step outside a base home may mean a claim against the housing company and its insurer. A lawyer reads the lease and the ownership papers to confirm which one.</p>"
         "<h2>What a Goose Creek Slip and Fall Lawyer Puts on the Federal Claim Form</h2>"
         f"<p>Before any lawsuit, the claim goes to the agency on paper. <a href=\"{USC_2675}\" rel=\"noopener\" target=\"_blank\">Section 2675 of Title 28</a> bars a suit until the agency has the claim and has finally denied it in writing, or has let six months pass without deciding. The Supreme Court enforced that order in McNeil v. United States, decided May 17, 1993. McNeil sued first and sent the agency his claim four months later, and the Court held his suit could not go forward.</p>"
         f"<p>Most claimants use <a href=\"{GSA_SF95}\" rel=\"noopener\" target=\"_blank\">Standard Form 95, the federal Claim for Damage, Injury, or Death</a>. The General Services Administration ties the form to 28 C.F.R. 14.2. It looks short. Every box matters, and one box matters more than the rest combined.</p>"
         "<h3>What Counts as Presenting the Claim</h3>"
         "<p>Under 28 C.F.R. 14.2(a), a claim is presented when the agency receives a signed Standard Form 95 or other written notice of the incident. It must ask for money damages in a sum certain, meaning one exact dollar amount. The word that matters is “receives.” A claim mailed on the last day that arrives a week later is a week late.</p>"
         "<h4>The Sum Certain Sets Your Ceiling</h4>"
         "<p>Section 2675(b) says a suit cannot ask for more than the amount presented to the agency. That is the box that matters most. Write a low number, learn later that you need surgery, and the lawsuit generally cannot ask for the difference. Two parts of the rules soften that, and both have limits.</p>"
         "<h5>When Treatment Is Still Going On</h5>"
         "<p>Filing early can lock in a number that misses a later surgery or months of therapy. Filing late risks the two-year deadline. A lawyer weighs those two risks against your treatment plan and the date of the fall. The Navy's rules ask for a statement of expected future treatment costs, so that figure belongs in the claim.</p>"
         "<h5>Newly Discovered Evidence and Intervening Facts</h5>"
         "<p>Section 2675(b) allows a higher amount only for newly discovered evidence that was not reasonably discoverable at filing. Proof of intervening facts about the amount also qualifies. A diagnosis already sitting in your chart will not count. A complication that first showed up after filing may, depending on the facts.</p>"
         "<h4>Amending the Amount Before the Agency Decides</h4>"
         "<p>Under 28 C.F.R. 14.2(c), you may amend a pending claim before the agency takes final action. You can also amend before you choose to treat its silence as a denial. The amendment must be in writing and signed. It gives the agency six more months to decide, which can be worth it when the medical picture changes.</p>"
         "<h3>Sending the Claim to the Right Agency</h3>"
         "<p>Under 28 C.F.R. 14.2(b)(1), a claim goes to the federal agency whose activities gave rise to it. An agency that gets a claim meant for another must transfer it when it can identify the right one. Here is the catch. The claim counts as presented on the date the right agency receives it. On a joint base where the Navy runs the Exchange and another agency runs the commissary, a wrong address can eat weeks.</p>"
         "<h4>Navy Exchange and Other Navy Claims</h4>"
         "<p>Under 32 C.F.R. 750.6(b), Navy tort claims should go to the Tort Claims Unit Norfolk. They may also go to the Navy's claims division in Washington or to the commanding officer of the Navy activity involved. Section 750.4(c) says the Tort Claims Unit Norfolk provides forms and tells claimants where to file. Its claims officers may explain the process but may not advise you on whether to file.</p>"
         "<h4>Post Office Claims and the District Coordinator</h4>"
         "<p>The Postal Service has its own rules in 39 C.F.R. Part 912. Section 912.4 sends a claim to the Tort Claims Coordinator for the district where the accident happened. It may also be filed at any post office or with the USPS National Tort Center in St. Louis. Under Section 912.5, the claim is presented when the Postal Service receives it with a sum certain.</p>"
         "<h3>Proof the Agency Will Ask For</h3>"
         "<p>Navy claim rules spell out what an injured claimant may be asked to send. Under 32 C.F.R. 750.27(a)(2), expect requests for these.</p>"
         "<ul><li>A written report from your doctor covers the injury, the treatment, any disability and the prognosis.</li><li>Itemized medical, dental and hospital bills, or receipts for payments, show the cost so far.</li><li>A statement of expected expenses covers future treatment you still need.</li><li>A written statement from your employer itemizes the time and wages you lost.</li></ul>"
         "<p>The same rule lets the government require an exam by a federal agency's physician. You can get a copy of that report by written request. What a claim is worth depends on this proof, so it comes together before anyone picks the sum certain.</p>"
         "<h2>How Long Do You Have After a Fall on Federal Property?</h2>"
         "<p>Two years to get the written claim to the agency, under 28 U.S.C. 2401(b). That is a year shorter than the three years South Carolina allows for most injury suits under Section 15-3-530(5). The safest assumption is that the federal 2-year clock started the day you fell. A Goose Creek resident who waits on the state deadline can lose the federal claim for good.</p>"
         "<p>More than one clock runs on a federal fall claim. Here is how they line up.</p>"
         "<ul><li>The written claim must reach the right agency within two years, under Section 2401(b).</li><li>After six months with no decision, you may treat the silence as a denial, under Section 2675(a).</li><li>A lawsuit must start within six months after the agency mails its final denial, under Section 2401(b).</li><li>A timely request for reconsideration gives the agency six more months, under 28 C.F.R. 14.9(b).</li></ul>"
         "<p>Which clocks apply depends on who caused the hazard and when the agency acts. A lawyer charts them all from the date of the fall.</p>"
         "<h3>Six Months of Agency Silence</h3>"
         "<p>Under Section 2675(a), an agency that has not decided within six months may be treated as having denied the claim. That choice belongs to you. You may keep waiting if talks look productive, or you may file suit once six months pass. An amendment under 28 C.F.R. 14.2(c) restarts that six-month window. Filing suit too early, before either a denial or six full months, is the mistake McNeil made.</p>"
         "<h3>Six Months After a Written Denial</h3>"
         "<p>Under 28 C.F.R. 14.9(a), a final denial must be in writing and sent by registered mail or another tracked Postal Service method the rule names. It must tell you that you may sue in a U.S. District Court within 6 months after the mailing date. The count starts on the day the agency mailed the denial, not the day you open it. Section 14.9(b) lets you ask the agency to reconsider before that window closes.</p>"
         "<h2>When a Contractor Mopped the Floor or Ran the Building</h2>"
         "<p>Who was holding the mop? On federal property, that question can move the whole claim. Section 2671 leaves “any contractor with the United States” out of the definition of a federal agency. The Navy's rules say it plainly in 32 C.F.R. 750.23(c)(2). The United States is generally not liable for the negligence of its contractors.</p>"
         "<p>Contracting is a big part of how federal work gets done. In United States v. Orleans, decided June 1, 1976, the Supreme Court said billions of federal dollars go to contractors each year. If a contract cleaning crew mopped the floor and left no warning, your claim may belong against that company under South Carolina law.</p>"
         "<h3>The Control Test From United States v. Orleans</h3>"
         "<p>Orleans looked at the government's power “to control the detailed physical performance of the contractor.” The Court called that power a critical element in telling an agency from a contractor. The real question is whether the government supervises the day-to-day work. Federal money and federal standards alone do not make a contractor an agency. So the contract, and how the work actually ran, decide which side a cleaning crew falls on.</p>"
         "<h3>Three Narrow Paths Back to the Government</h3>"
         "<p>The Navy's rules list three limited exceptions. Courts in some jurisdictions have used them to allow a claim against the United States despite a contractor's role. Section 750.23(c)(2) names them.</p>"
         "<ul><li>The contracted work counts as an inherently dangerous activity.</li><li>The law created a nondelegable duty that stays with the government.</li><li>The government kept control over parts of the contract and failed to use that control reasonably.</li></ul>"
         "<p>None of the three is automatic. The federal appeals court that hears South Carolina's cases has narrowed them. In Williams v. United States, decided March 31, 1995, the Fourth Circuit rejected a nondelegable duty argument over a fall on a wet lobby floor that a contractor maintained. Each path turns on the contract, the court and the facts of your fall.</p>"
         "<h3>Filing Against the Contractor in Berkeley County</h3>"
         "<p>A claim against a private contractor follows South Carolina's ordinary injury rules, including the three years in Section 15-3-530(5). The South Carolina Judicial Branch lists the Berkeley County Courthouse at 300-B California Avenue in Moncks Corner. It sits in the Ninth Judicial Circuit. Whether a suit belongs there or in another county depends on the state's venue rules. When it is unclear who caused the hazard, a lawyer can pursue both tracks at once so neither deadline runs out.</p>"
         "<h2>Defenses the Government Raises After a Fall on Base</h2>"
         "<p>Two of the government's defenses can end a claim before anyone measures the puddle. One looks at the decision behind the hazard. The other looks at who got hurt and why that person was on base.</p>"
         "<p>Neither defense is automatic. Each depends on facts that are easy to lose. Who set the floor-cleaning schedule? Who wrote the inspection policy? Why were you on base that day? Pin those answers down early, while the people who know them still work in the same building.</p>"
         "<h3>Decisions Protected as Discretionary Functions</h3>"
         "<p>Section 2680(a) excludes claims based on “a discretionary function or duty,” whether or not the discretion was abused. The government may argue that how a floor was designed, or how often it was inspected, was a protected policy choice. A worker who walked past a known spill raises a different question. Where that line falls for your hazard is something a lawyer has to research.</p>"
         "<h3>Active-Duty Members and the Feres Doctrine</h3>"
         "<p>Feres v. United States was decided December 4, 1950. The Supreme Court held the government not liable “for injuries to servicemen where the injuries arise out of or are in the course of activity incident to service.” A spouse, a child, a retiree or a civilian visitor is not a service member. So that holding does not reach their falls. Whether an active-duty sailor's off-duty fall at the Exchange was incident to service depends on the facts.</p>"
         "<h2>Where a Federal Fall Claim Goes if the Agency Says No</h2>"
         "<p>A denied claim goes to the U.S. District Court for the District of South Carolina, not a county courthouse. Under 28 U.S.C. 1402(b), the suit belongs in the district where you live or where the fall happened. South Carolina is one district. Under 28 U.S.C. 121(1), Berkeley County sits in the Charleston Division, and court for that division is held at Charleston.</p>"
         f"<p>Falls are not the only federal claims that start near the gate. Frost Law Group's page for <a href=\"[[{BERK}/goose-creek-car-accident-lawyers]]\">Goose Creek car accident lawyers</a> covers a crash with a federal driver near the Weapons Station. The same claim form and the same two-year rule apply there.</p>"
         "<p>Many claims never reach court. Section 2672 lets an agency settle on its own. A settlement over $25,000 needs the Attorney General's prior written approval unless that power was delegated to the agency. Accepting is final, and the statute calls it a complete release of the United States and the employee. Read any offer closely before you sign.</p>"
         "<h2>Questions Goose Creek Residents Ask About Falls on Federal Property</h2>"
         "<p>These questions come up after falls at the Exchange on Red Bank Road, at the commissary or at a post office. Each answer names its source. Your own claim still turns on where you fell, who caused the hazard and when the agency got your form.</p>"
         "<h3>Does South Carolina's Tort Claims Act Cover a Fall on Base?</h3>"
         "<p>No. Section 15-78-30 defines a governmental entity as the State of South Carolina and its political subdivisions. The federal government is neither, so the federal Act and its two-year claim rule control.</p>"
         "<h3>Can I Get Punitive Damages From the Federal Government?</h3>"
         "<p>No. Section 2674 says the United States is not liable for punitive damages or for interest before judgment. Damages for your actual losses remain available under South Carolina law.</p>"
         "<h3>What if I Sent My Claim to the Wrong Federal Office?</h3>"
         "<p>Under 28 C.F.R. 14.2(b)(1), the agency that got it must transfer it when it can identify the right agency. The claim still counts as presented only when the right agency receives it. Close to the deadline, that gap can sink the claim.</p>"
         "<h3>Can a Spouse File the Federal Claim for an Injured Family Member?</h3>"
         "<p>Under 28 C.F.R. 14.3(b), the injured person, an authorized agent or a legal representative may present an injury claim. Section 14.2(a) requires the signer to state their title or legal capacity and attach proof of the right to act. A spouse without that proof should not sign alone.</p>"
         "<h2>Call a Goose Creek Slip and Fall Lawyer Before the Federal Deadline Runs</h2>"
         "<p>A fall at the Navy Exchange or a post office runs on federal rules from the first day. A Goose Creek slip and fall lawyer at Frost Law Group can find the right agency and help set the sum certain. The firm also tracks every clock that applies.</p>"
         "<p>Tara L. Frost and Jack C. Frost meet clients at 128 Linwood Lane, Summerville, SC 29483. Call Frost First at " + TEL + ", day or night, for a free consultation.</p>"
         "<p>Would you rather write first? Tell the firm where you fell and when through the <a href=\"[[contact]]\">contact page</a>. No lawyer can promise how an agency or a federal judge will rule.</p>"
     ),
     sources=[("28 U.S.C. § 1346 (Federal Tort Claims Act jurisdiction)", USC_1346, False),
              ("28 U.S.C. §§ 2671 to 2680 (Federal Tort Claims Act procedure and exceptions)", USC_FTCA, False),
              ("28 U.S.C. § 2401 (time limits)", USC_2401_LII, False),
              ("28 U.S.C. § 2402 (trial without a jury)", USC_2402, False),
              ("28 U.S.C. § 1402 (venue)", USC_1402, False),
              ("28 U.S.C. § 121 (District of South Carolina divisions)", USC_121, False),
              ("28 C.F.R. Part 14 (administrative claims)", CFR_28_14, False),
              ("32 C.F.R. Part 750 (Navy tort claims)", CFR_32_750, False),
              ("39 C.F.R. Part 912 (Postal Service tort claims)", CFR_39_912, False),
              ("GSA, Standard Form 95", GSA_SF95, False),
              ("Wintersteen v. Food Lion, Inc., S.C. Sup. Ct. Op. No. 25254 (2001)", WINTERSTEEN, False),
              ("McNeil v. United States, 508 U.S. 106 (1993)", MCNEIL, False),
              ("United States v. Orleans, 425 U.S. 807 (1976)", ORLEANS, False),
              ("Feres v. United States, 340 U.S. 135 (1950)", FERES, False),
              ("Williams v. United States, 50 F.3d 299 (4th Cir. 1995)", WILLIAMS_4TH, False),
              ("S.C. Code § 15-3-530 (filing deadlines)", CODE_15_3, False),
              ("S.C. Code § 15-78-30 (Tort Claims Act definitions)", CODE_15_78, False),
              ("Census Bureau Geocoder", CENSUS_GEOCODER, False),
              ("Military OneSource, Joint Base Lindsey Graham", MOS_JBLG, False),
              ("Military OneSource, Joint Base Lindsey Graham health care", MOS_JBLG_HEALTH, False),
              ("Military OneSource, Joint Base Lindsey Graham housing", MOS_JBLG_HOUSING, False),
              ("Defense Commissary Agency, Weapons Station commissary", DECA_NWS, False),
              ("Defense Commissary Agency, Air Base commissary", DECA_AB, False),
              ("S.C. Judicial Branch, Berkeley County courthouse", SCCOURTS_BERKELEY, False)],
     related=[SLIPP, SLIPP + "/retail-slip-and-fall-lawyers-in-summerville", BERK + "/goose-creek-car-accident-lawyers", "who-can-a-moncks-corner-slip-and-fall-lawyer-hold-liable-for-your-fall"])
faq_ld(p16, 'Questions Goose Creek Residents Ask About Falls on Federal Property')
