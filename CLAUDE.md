# Frost Law Group injury site, summervilleaccidentattorney.com

This repository builds the personal injury website for Frost Law Group, LLC in Summerville, South Carolina. The work is done by Legal Leads Group (LLG), and Daylin Rockwood, Head of SEO, owns it. The client is a law firm, so every page is written for people who need legal help.

The firm's estate planning, probate and criminal defense work lives on a separate site, frostlawgroupsc.com. That site is never offered here except through the one designed cross-link in the header and footer.

## How This Repo Works

- **Generator.** `site/build_site.py` generates the static site into `website/` and writes `vercel.json`. Run `python3 site/build_site.py` after every change. It exits 1 on any hard compliance failure or cannibalization, and 0 when clean. It needs `pip install pillow`.
- **Commits.** Commit the source (`site/`, `llg/`) and the built output (`website/`, `vercel.json`) together. Vercel has no build step and serves `website/` exactly as committed.
- **Deploys.** Production is the `main` branch, served at www.summervilleaccidentattorney.com since October 9, 2026, and still at summervilleaccident-pi.vercel.app. Vercel also builds a preview for every other branch.
- **Branches.** The default branch is `main`, here and in `daylinrockgto/frost-audit`, and it always stays `main`. Work on a branch and open a pull request. Never push to `main` directly. Claude merges its own pull request into `main` once `python3 site/build_site.py` exits 0 and every check passes. Merging publishes to the live site, so never merge a failing build.
- **Long-form pages.** The 74 long-form pages come from `llg/pages/*.html`, synced into `site/content/pages/`. See `llg/README.md` for the edit, check, sync and build workflow. Never edit `site/content/pages/*.html` by hand.
- **Other pages.** Team, bios, contact, reviews, the blog index and the legal pages are in `site/content/core.py`. Blog posts are in `site/content/posts.py`. Their titles and descriptions are in `site/content/meta.py`. Firm facts, navigation defaults and the form endpoint are in `site/content/firm.py`. The case results are in `site/content/results.py`. The redirect map is `site/content/redirects.json`.
- **Page design.** `site/design.py` turns the long-form copy into sections, H3 accordions, a table of contents, photos and navigation cards at build time. Page photos and their alt text are listed in `site/content/images.json`. The CSS is in `site/assets/site.css`. Never change copy to change the design.
- **Legacy page.** `site/content/legacy.py` is the old workers' compensation page, kept at its old address with its old copy and linked from nowhere. Never edit it and never link to it.
- **Build notes.** `site/BUILD-NOTES.md` has the launch checklist and the open items.
- **PPC landers.** Hand-written landers live in `site/landers/<name>/` and serve at `/lp/<name>/`. The 27 South Carolina statewide Search landers are generated from `site/landers/_sc/` and `site/content/sc_landers.py` into `/lp/sc/<geo>/<slug>/`; `PPC-SC-STATEWIDE.md` lists them. Every lander is noindex, shares the parts in `site/landers/_parts/`, and must say the firm's one office is in Summerville.

## Hard Rules

`site/checks.py` and `llg/tools/frost_check.py` enforce most of these. A page that breaks one is not deliverable.

**Phone**

- The phone is always `<a href="tel:+18432420821">(843) 242-0821</a>`. The display format is locked, because CallRail's number swap matches it.
- Never write the CallRail tracking number, (843) 983-2304, anywhere.

**Rule 7.4 and proof**

- Never write specialist, specializes, expert, certified or authority about the attorneys. Write "focuses on", "handles" or "practices in".
- No outcome promises. Never call the firm best, top, leading, premier, number one or award-winning.
- The approved proof points are "rated 4.8 stars on Google", with no review count, and the case results in `site/content/results.py` (settled 2026-10-29). There are no verdicts, client counts or case counts.
- Case results appear only in the results bands on the home page and the PPC landers, built from `results.py`. Long-form copy, blog posts and metadata never state a result or a recovery total. Never show a figure that is not a row in the client's spreadsheet.
- The home page's results band carries no disclaimer of its own. Daylin decided that on 2026-10-29, knowing SC Rule 7.1(b) and (d)(4), read with Comment [3], call for a clear and conspicuous one beside advertised results. Since 2026-11-09 the landers' bands carry "Prior results do not guarantee a similar outcome." under the figures, at the firm's direction. The footer carries the same sentence on every page, and `checks.py` fails any page with a `data-results` block whose footer loses it.
- Daylin decided on 2026-09-28 to keep the Google review quotes on the home and reviews pages.

**Rule 7.2**

- The footer on every page names the attorney responsible for the site, Tara L. Frost at 128 Linwood Lane, from `RESPONSIBLE_ATTORNEY` in `site/content/firm.py` (Rule 7.2(d)). Keep it.
- Every version that goes live is kept for two years after it last ran (Rule 7.2(b)). Log each production merge in `site/ADVERTISING-RECORD.md`.

**Fees and the consultation**

- Page copy carries no fee language. The site template carries "No fee unless we win". The footer on every page and the terms page carry the client's approved fee wording from `FEE_HEADLINE` and `FEE_TEXT` in `site/content/firm.py`, then the Rule 7.2(f) costs sentence in `FEE_COSTS`, which the client confirmed word for word on 2026-10-12. Never reword them, and never add a cost sentence that contradicts them.
- `FEE_BASIS` stays empty until the client confirms from the fee agreement whether the percentage fee is figured before or after expenses come out of a recovery. Never guess it.
- Never write "first consultation", "initial consultation" or "first meeting". The consultation is free and confidential, with no obligation.

**Tara Frost**

- Tara L. Frost is a former Dorchester County Magistrate Judge and a former Dorchester County Associate Probate Judge. Write it in the past tense, as courtroom perspective only.
- Never write "Judge Frost". Never imply influence or a better outcome.
- Never put her probate judgeship next to any probate court procedure or settlement approval.
- Her South Carolina Bar number is 100610, and she was admitted November 13, 2012.

**Jack Frost**

- Jack C. Frost spent fourteen years with the Summerville Police Department and the Charleston County Sheriff's Office.
- Never write a retirement year for him.
- Never claim inside access or police relationships.
- His South Carolina Bar number is 103633, and he was admitted November 27, 2018.

**Geography and content**

- South Carolina only. No Georgia or Savannah places, courts or hospitals anywhere. Beaufort County needs extra care.
- No workers' compensation content or links anywhere.
- Do not lead injury pages with the comfort dogs.
- Every local detail must come from `llg/context/county-research-pack.md`, `llg/research/`, or a primary source recorded in the page sidecar. Never invent intersections, statistics, hospitals or courthouses.

## Naming Rules

- The H1 and the slug are the same string, lowercased and hyphenated.
- Parents use Attorneys and sit at the root, for example `/car-accident-attorneys-in-summerville/`.
- Children use Lawyers and nest under their parent.
- City pages are children of their county parent. Ladson sits under Berkeley County.
- Answer pages use the question as the H1 and the slug, and the first paragraph answers it in 40 to 60 words.
- Blog posts sit at the root, never under `/blog/`. A post's slug is its H1, lowercased and hyphenated, with punctuation dropped and every word kept, for example `/how-does-a-north-charleston-truck-accident-lawyer-figure-out-what-your-claim-is-worth/`. `/blog/` stays as the blog index page.
- `/practice-areas/`, `/locations/` and `/questions/` are menu pages. Their H1s do not have to match their slugs.
- SEO titles are the exact keyphrase, then `|`, then a call to action of two or more words, 60 characters or fewer.
- Meta descriptions run 150 to 156 characters and end in a call to action, with no phone number.

## Settled Decisions

- **2026-09-15. Slugs.** Nick Ryan approved the slugs, and the manifest is the controlling reference.
- **2026-09-15. Frost First.** "Frost First" is client approved for headings, metadata and CTAs.
- **2026-09-28. Architecture.** The site follows Page Manifest v7: the September 15 manifest plus 8 city pages, the Spanish car accident page, 19 answer pages, and the Pedestrian and Catastrophic Injury parents. Distracted Driving replaced the car catastrophic child. See `llg/v2/`.
- **2026-09-28. Fee line and reviews.** "No fee unless we win" and the Google review quotes stay.
- **2026-09-28. Workers' compensation.** The old page keeps its old copy at its old address, unlinked.
- **2026-09-29. Launch.** PR 5 merged the Manifest v7 build into `main`.
- **2026-10-07. Client confirmations.**
  - The home page keeps the firm's own photos.
  - Repeated closing photos are fine as long as no exact photo repeats.
  - The unused generated images are deleted.
  - The client's fee wording replaces the old cost sentence.
  - The attorneys approve the blog bylines.
  - "Available 24/7" is true.
  - Both bar numbers and admission dates are confirmed from the SC Judicial Branch directory.

  `site/BUILD-NOTES.md` has the details.
- **2026-10-08. Blog URLs.** Daylin moved every blog post out of `/blog/` to the root, with the post's title as its slug. `post()` in `site/content/posts.py` derives the slug from the H1, and each old `/blog/` post address redirects to the new one. Manifest v7 in `llg/v2/` was updated to match.
- **2026-10-08. Blog covers.** The four September blog covers, which were generated illustrations, are now licensed Canva stock photos made the same way as the October covers, so the site carries no generated images. `site/BUILD-NOTES.md` lists all eight covers.
- **2026-10-08. One-hop redirects.** Every old address reaches its new page in one permanent hop, with or without the trailing slash. `vercel.json` adds trailing slashes with a rule placed after the redirect map instead of Vercel's `trailingSlash` setting, which ran first and added a hop. `site/verify_live.py` fails any redirect that takes more than one hop.
- **2026-10-08. Final QA decisions.** Daylin approved these from the final QA report.
  - The contact form offers no "Injured at work" option.
  - Tara's probate judgeship is gone from the four passages that sat in the same section as probate or settlement approval content (home, wrongful death parent, fatal car, survival action). Those name only her Magistrate Judge service.
  - "First meeting" is gone from the home page and the rideshare parent.
  - Five titles and seven descriptions in `meta.py` changed. The seven keyphrase-only titles stay.
  - About and Contact carry no fee clauses and no self-referential lines. Reviews says "each client review".
  - The Spanish page and the car accident parent carry an hreflang pair, with English as `x-default`.
  - Each long-form page's featured photo is its share image. Home and the core pages keep `og.jpg`.
  - The car, motorcycle and dog bite parents end with a "From the blog" card (`FROM_BLOG` in `site/design.py`).
  - Local TV news is an approved, followed source for posts.
  - The Spanish header and footer wait for a Spanish reader (`site/SPANISH-CHROME.md`). WebP comes after launch.
  - The CallRail tag sits just before `</body>` on every page, as CallRail's install guide says. Its tracking number's only source is Organic Search, so a direct visit always shows the office number.
  - Canva stock photos for this site follow the `weekly-legal-blogs` method: search Canva, take the `MA` stock ID, then swap it into a copy of template DAHS3fxddsA. From a cloud session the search runs on Daylin's PC through Desktop Commander (`site/BUILD-NOTES.md` has the command). Never use Canva's design generator.
  - The Goose Creek motorcycle post's cover is Canva stock MAHBjhWn0Ug, Daylin's pick, replacing a scooter photo.
  - Daylin's co-worker adds the domain and moves DNS once staging is ready. Claude does not.
- **2026-10-08. Long-form edits without the kit zip.** `sync_pages.py` runs from git alone, and `frost_check.py` runs every check except the sidecar check. An edit that only removes or rewords words, with no new fact, can go through without the kit zip. A new fact still needs the zip for its sidecar entry.
- **2026-10-12. Review fixes.** Daylin approved these from a co-worker's post-launch review. `site/BUILD-NOTES.md` has the details.
  - The footer adds the `FEE_COSTS` sentence, which the client confirmed word for word the same day, and the responsible attorney line. `FEE_BASIS` stays empty.
  - Spanish is spoken at the firm, and the 24/7 intake line answers in Spanish (Jon, 2026-11-13). The top bar says "Se habla español" and links the Spanish page, and the firm markup lists English and Spanish.
  - The home page, the practice parents and children, and the county parents, county children and city pages carry a short inline form after the intro. It posts to the same Formspree form as the contact page.
  - The footer column labels are plain text, not headings.
  - The logo, the photo cards and the blog card covers carry alt text, with `aria-hidden` on the logo and card photos so each link still reads as its visible label.
  - frostlawgroupsc.com now links `/car-accident-attorneys-in-summerville/` directly. That site builds from the `daylinrockgto/frost-audit` repository.

- **2026-10-14. Phone number.** The firm's number is now (843) 242-0821, replacing (843) 419-6653 on every page, in the structured data, the landers, the checks and these rules. LLG updates CallRail's swap target and the Google Business Profile to match. The old number appears only in the historical copies under `llg/v2/legacy/` and `llg/v2/retired/` and in the superseded notes in the grammar profile.
- **2026-10-29. Case results.** Daylin had the case results Dustin Douglas sent for Tara on October 29 ("Case Settlements.xlsx", whose "Net Settlement Proceeds" column Daylin confirmed is each case's total settlement, all from the firm's own injury cases) added to the home page and the seven PPC landers. This replaces the old "no case results" rule.
  - The home page shows a results band under the hero with the total and the four largest results across wrongful death, car accidents and slip and fall (the $350,000 premises case, which Daylin confirmed was a slip and fall). Each lander shows car results only, under its trust bar, because every lander is a car accident ad.
  - The sheet's workers' compensation row is left out of `results.py`. The medical malpractice and insurance claim rows count toward the total but get no card, because the site markets neither.
  - Totals round down to a tenth of a million after "More than", and figures drop cents, so no number reads higher than the sheet.
  - The disclaimer that first sat under the figures was removed at Daylin's direction the same day. See the Rule 7.4 and proof rules above.

  `site/BUILD-NOTES.md` has the details and the open questions.

- **2026-11-04. PPC lander fixes (Jon's handoff).** A personal injury lander at `/lp/summerville-personal-injury/` whose results band shows the overall total and the home page's four picks, because it is not a car accident ad; the car lander's band stays car-only. Keyword variants of both landers are rendered at build time (`LANDER_KW` in `build_site.py`) and served for `?kw=` by the generated `middleware.js` (Vercel Edge Middleware, because `vercel.json` rewrites do not beat a file that exists on disk), canonical on the base page, with a client-side H1 fallback in `lp.js`. On phones the hero orders H1, subhead, call band, form first. The lander consent box is optional and the lead records "checked" or "not checked"; the firm confirmed that on 2026-11-09. `site/BUILD-NOTES.md` has the details.
- **2026-11-09. Lander claims and Quality Score (Jon's second handoff, confirmed by the firm).** Every CallRail number forwards to a 24/7 intake team, so the landers no longer say an attorney answers the phone, reads the form or calls first. The build fails a lander that carries one of the phrases in `LANDER_FORBIDDEN`. The hero bullet reads "Injury line answered 24/7", the "Why" card reads "Handled by our attorneys: Tara and Jack personally handle every case the firm accepts", which the firm confirmed, and both main landers carry a "How Your Free Case Review Works" section (call or form, intake questions, the attorneys review and call back) in the firm's confirmed wording. The lander footer names both attorneys with their bar numbers and "Licensed in South Carolina" and links the About and FAQ landers. The results bands on the landers carry the prior-results sentence. A failed form submission shows a "Call (843) 242-0821 now" link. `site/BUILD-NOTES.md` has the details.
- **2026-11-19. SC statewide Search landers (Jon's handoff).** 27 generated landers at `/lp/sc/<geo>/<slug>/` for the statewide campaign: seven statewide pages and five each for Charleston, Columbia, Greenville and Myrtle Beach, car and truck. Their local figures come from the SCDPS 2024 Fact Book and are cited on each page. Metro pages say "serving <City> from our Summerville office", never "local" or "near you". The firm's confirmation that it takes Columbia, Greenville and Myrtle Beach cases is still owed before those ad groups run. The lander reviews part carries the testimonials disclaimer. `PPC-SC-STATEWIDE.md` and `site/BUILD-NOTES.md` have the details.
- **2026-12-01. Lander audit fixes.** `PPC-AUDIT-2026-12-01.md` is the audit. On phones every lander must show its H1, the call band and at least one form button on the first screen (390 by 664): the eyebrow is one short line there, and the sticky bar waits until the hero call band scrolls away. The 27 statewide landers lead their subhead with the visitor and name the geo and the Summerville office on its second line, and each carries a "Where Crashes Happen" section built from the 2024 Fact Book tables in `sc_landers.py`. Tag Manager on the landers loads on the first interaction or 3 seconds after load, with one early call tap replayed for the container's click listener; test all three paths in `site/BUILD-NOTES.md` before changing that loader. Landers are `noindex, follow`.

## Voice

Warm, plain-spoken and direct. The firm is two attorneys who grew up in Summerville and practice together, and the attorneys handle every case the firm accepts. Never promise that an attorney answers the phone or reads a form first; a 24/7 intake team takes the calls (2026-11-09). Write short, active sentences, and explain each legal term the first time it appears. Page copy uses no colons, semicolons, bullets or dashes as punctuation. `llg/context/WRITER-BRIEF.md` is binding for page copy.
