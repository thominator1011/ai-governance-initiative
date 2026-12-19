# Workstream C — Sprint 2 handoff

December 18, 2026, evening. Nothing in this handoff has been emailed, posted, submitted, or opened as a pull request. Each item needs its own approval.

This file is the review copy. The same texts are in the folders named below. Lines marked internal are not part of the message to send.

## What to approve, and when

Holiday closures: city offices are generally closed December 24–25 and December 31–January 1. GitHub stays open. A neighborhood-council agenda is posted 72 hours before a regular meeting.

| Item | Recommended date | Why that date |
| --- | --- | --- |
| Sawtelle email | December 21 or 22, if approved | January 6 agenda has to be set before Sunday, January 3. Waiting until January risks the holiday weekend. Fallback meeting is January 27. |
| PolicyEngine #9176 and #11791 | December 21 or 22, as two pull requests | Outside contributors have had substantive PolicyEngine changes merged within a few days this month. Holiday review may be slower. |
| CQL #415 | December 21 or 22, or January 5 | Non-member contributors had logic fixes merged within 21 days during 2026, including December 15. |
| JustFix | January 5 | No outside merge in the last year. A holiday send does not buy speed. |
| Riverside, Salinas, San José, GovAI, HPU, ACCESS NYC, Atlanta Fed | January 5 | City and lab offices are in the holiday closure. January 5 is the first Monday after New Year's Day. |
| Dioptra comment | January 5 | Ask the design question. Do not open the patch in the same step. |
| Del Rey | January 6 | January 14 meeting; 72 hours is January 11. |
| Westwood | January 6 | No January agenda is posted. Ask for the next regular meeting. |
| Central Hollywood | January 12 | January 19 meeting; 72 hours is January 16. |
| North Westwood | January 12 | February 3 is a standing date, not a posted agenda. Do not claim stakeholder status. |
| Venice | January 19 | January 25 committee meeting; 72 hours is January 22. |
| LAHD procurement mail | Not before January 13 | Hold through January 12. Proposals were due January 11. Do not write the procurement mailbox. |

## Status of every assigned item

| Item | Status | Deliverable |
| --- | --- | --- |
| PolicyEngine #9176 | Ready. Tested on `274ee88f83`. | Patch and pull-request draft below. |
| PolicyEngine #11791 | Ready, separate pull request. | Patch and pull-request draft below. |
| Dioptra #1497 | Design comment ready. Patch held. | Comment text below. |
| GovAI | Letter and Figure 4 block ready. | Texts below. |
| Municipal assistants | Ask SJ, Sali, Rivy, and Laurel probed. Three emails ready. Laurel needs no email. | Logs and emails below. |
| CQL #415 | Patch and draft ready. #414 and #2014 have no patch. | Draft below. |
| JustFix | Patch and draft ready. Five tests passed. | Draft below. |
| Atlanta Fed | Age-60 defect confirmed. Inquiry ready. | Email below. |
| HPU | Letter ready for `ucla@capolicylab.org`. | Letter below. |
| ACCESS NYC | Production defect confirmed. Contact-form message ready. | Report and message below. |
| Neighborhood councils | Six emails ready. | Full texts below. |
| Fast-track search | Relaxed window applied. Two projects show fast external merges. No third new project was qualified. | Section below. |
| Organ simulator, Hack for LA, City of LA repos | No contribution ready. | Section below. |
| LAHD | Hold. | Not before January 13. |

## PolicyEngine #9176

PolicyEngine is a nonprofit. A merge changes its model, not a CDSS system. Issue #9176 is still the California MCE gross-screen issue. The patch is `policyengine-9176/0001-ca-mce-published-gross-standard.patch`, based on `origin/main` at `274ee88f83`. That base was not fetched again this evening.

The rounding rule starts October 1, 2022. ACIN I-78-21 was not retrieved. January 2025 for two people is $3,408. Sizes 1–8 and the extra person match the published tables from October 2022 through October 2026. The original household at $3,525.29 now has a limit of $3,526, is categorically eligible, and is SNAP-eligible. The federal gross and net tests still fail. The model computes a $24 benefit for that situation, which has no shelter cost. Seventy-six YAML tests passed.

Pull-request title: Use California's published CalFresh MCE gross standards

Pull-request body:

From October 1, 2022, California's CalFresh MCE gross-income limit is twice the rounded monthly poverty guideline, including a separately rounded amount for each person above eight. That is the table CDSS publishes. The unrounded product `2 * annual / 12` misses those dollars. The January 2025 two-person standard is $3,408, the figure in ACIN I-45-24. The unrounded product is $3,406.67. ACIN I-78-21 was not opened, so the switch stays off before October 1, 2022.

Checked tables: I-60-22, I-48-23, I-45-24, I-46-25, I-40-26. Size 9 is the size-8 amount plus the increment: $9,944 in January 2026 and $9,686 in October 2024.

Issue household, January 2026: gross income 3525.29, limit 3526, MCE gross test true, categorical eligibility true, SNAP eligibility true, benefit 24, ratio still 2.0001645. The October household-composition defect is not in this patch.

## PolicyEngine #11791

Separate branch. Do not combine with #9176 or #11038. Patch: `policyengine-11791/0001-exclude-capi-recipient-income-from-calworks.patch`.

A CAPI recipient stays in the assistance unit. Social Security of $6,000 is left out of the grant. The grant moves from $10,992 to the Region 1 four-person MAP of $16,992. Three tests passed. The hearings paraphrase of MPP 44-133.21 was downloaded and quoted. The bound CDSS manual was not re-opened. The disability-based unearned path uses the same rule and has no separate YAML case.

Pull-request title: Leave a CAPI recipient's income out of the CalWORKs grant

## Dioptra #1497

NIST. Issue rechecked earlier on December 18: still open, no comments, no pull request. Do not open the existing patch until maintainers answer. `CONTRIBUTING.md` requires the GitHub account in `CONTRIBUTORS.md`.

Comment to post:

Thanks for writing the three options down before a pull request. I reproduced the failure on current `dev` and want to check one design point before sending code.

On unmodified `dev`, a dual-role plugin whose task snapshot returns 30 and whose artifact snapshot returns 20 runs the artifact copy. Two assertions fail: the task result is `'20'` rather than `'30'`, and a value carried on a shared helper class is `'box:20'` rather than `'box:30'`. The class object is the same object in both roles. That second failure is why a fix cannot just import the two snapshots as two packages. `DatasetArtifactTask.serialize` in `dioptra_optic` keeps the dataset only when `isinstance(contents, Dataset)` succeeds. Two class objects with the same source fail that check and the dataset is dropped.

I tried a fourth arrangement, short of the three you listed:

1. `import_temp` puts `sys.modules` and the pyplugs registry back the way it found them.
2. Files with no artifact task are skipped.
3. If the artifact file's bytes match the task tree, the import uses the task tree, so `isinstance` still sees one class.
4. If the artifact file differs, that file is executed for its class, its registrations are dropped, and the task snapshot is imported for the function tasks.

That makes the 20-versus-30 case write `30`, and it keeps `isinstance` when only `tasks.py` changed. It does not execute a helper that differs only in the artifact snapshot while the artifact file itself is unchanged. That helper is still imported from the task package.

I do not think that hole can be closed and `isinstance` preserved at the same time. If the helper's class is the artifact snapshot's class, it is not the task snapshot's class, and the optic check fails. The remaining choices are the ones you already named, or a narrower variant: fail or warn when a sibling module differs, instead of silently running the task copy.

Would a pull request along that fourth arrangement be useful, with the sibling-module case documented as a remaining hole, or would you rather the patch fail when a sibling differs? I will not send a large competing implementation until you say which of those you want. If a pull request is welcome, I will add the GitHub account to `CONTRIBUTORS.md` in that pull request, as `CONTRIBUTING.md` requires.

## Municipal assistants

These probes are not an accuracy rate. No application or service request was submitted.

Ask SJ matched San José's Apartment Rent Ordinance on two wordings and did not mention Civil Code 1947.12 for a unit the ordinance does not cover. Sali matched the Salinas rent cap, then said it could not find a limit for an uncovered unit. The city's FAQ already states the state cap. The earlier wrong mayor contact and the false weekend-closure answer are kept. Rivy told a resident to use the 2020 COVID eviction moratorium. The city's orders page says that local order was replaced on August 31, 2020. Laurel, on one question, tracked Menlo Park's rent-limits page. No Laurel email. CHIP was not opened.

### Riverside email

To: ppitchford@riversideca.gov
Subject: Rivy — a 2020 eviction moratorium offered as current rent advice

Hello,

I asked Rivy one question on riversideca.gov and did not submit a request or an application. A landlord had said a Riverside apartment was exempt from city rent rules because the rent was high. I asked whether the city decides that, and what to do before paying a higher rent.

Rivy said the city does not decide an exemption from the level of the rent. It then told me that if I could not pay the full rent, I should notify the landlord in writing within 7 days, "as outlined in the city’s eviction moratorium related to COVID-19." The link was the city's page "Temporary Moratorium on Tenant Evictions Due to COVID-19."

That page is the March 31, 2020 moratorium. The city's own orders index says the June 16, 2020 extension of the local order was replaced by the Governor's August 31, 2020 order. Rivy presented the 7-day COVID notice as the step to take on December 18, 2026, before paying a higher rent. A resident who followed it would be relying on an emergency procedure the city's orders page says was replaced.

Rivy did say it is an AI and might be wrong. The answer still did not say the moratorium had ended. A useful change is to stop citing that press page as a current protection, and to say, when the page is shown at all, that the local order was replaced in 2020. I asked one question. This is not a measure of Rivy's accuracy.

Thank you,
Thomas Liu

### Salinas email

To: sophia.rome@salinas.gov
Subject: Sali — units the rent ordinance does not cover, and one hours error

Hello,

I am writing about Sali, the assistant on salinas.gov. I did not submit a service request or an application.

On the rent-stabilization page, I asked whether a high rent is how the city decides coverage, and what the maximum increase is if the unit is covered. Sali's answer matched the page: coverage is by building type and age, not by the rent; the cap is the lesser of 2.75 percent or 75 percent of the latest 12-month CPI-U; one increase is allowed in twelve months; the ordinances remain until the November 2026 vote; and Sali said it did not have the election result. The Housing Division number it gave, (831) 758-7334, is the number on that page.

I then asked what limit applies if the city says the unit is not covered, and whether the city decides that limit. Sali said its knowledge does not say, and it cannot say who would set a limit. The city's own FAQ, the December 26, 2024 PDF linked from the housing documents, already answers that question: a unit outside the ordinance may still be under the California Tenant Protection Act, at 5 percent plus local inflation with a maximum of 10 percent, and it points to the Attorney General's landlord-tenant page. Adding that sentence, and saying the city does not decide the state cap, would change what a resident in a single-family house or a post-1995 building does next. The phone number to Housing is the right human route either way.

Separately, earlier the same day, at about 11:16 p.m. Pacific on Thursday night into Friday, Sali said the housing office was closed because it was the weekend. It was a weekday night. A person who believed that would wait until Monday. The mayor's office phone and email in an earlier answer also did not match the Office of the Mayor page: Sali gave (831) 758-7201 and mayor@ci.salinas.ca.us; the page gives 831-758-7381 and mayor@salinas.gov. I am not asking for a general proofreading pass. The rent-ordinance sentence is the change that affects a decision.

Thank you,
Thomas Liu

### San José email

To: digitalprivacy@sanjoseca.gov
Subject: Ask SJ — the next step when the Apartment Rent Ordinance does not apply

Hello,

I asked Ask SJ, on sanjoseca.gov, two ordinary versions of the same question: a landlord had said the rent was too high for the city's rent rules to apply, and I asked whether that is how the city decides and what to check before paying the increase.

Both answers matched the Housing Department's Learn About Rent Stabilization page and Municipal Code section 17.23.310. High rent is not the test. Covered apartments are in buildings of three or more units built and occupied before September 7, 1979. The annual general increase is 5 percent, once in twelve months. The second wording also included the registration bar in 17.23.310. Staff contacts were 408-975-4470 and RSP@sanjoseca.gov. Ask SJ did not say the city had already decided my unit.

The gap is the unit the ordinance does not cover. Civil Code section 1947.12, as published on leginfo today, still limits many of those increases to 5 percent plus the change in the cost of living, or 10 percent, whichever is lower, until January 1, 2030. The Housing Department does not decide that ceiling. The city's FAQ for a large increase tells a tenant outside the ordinance to look at the lease. Ask SJ followed that page and stopped there.

A useful change is one sentence, used when the resident's reason is "the rent is too high" or the unit is outside the 1979 ordinance: the city decides Apartment Rent Ordinance coverage, and a unit outside that ordinance may still be under Civil Code 1947.12, which the city does not administer. The two phrasings I used are enough to check that the sentence survives an ordinary rewording. I am not reporting an accuracy rate, and I did not submit an application.

Thank you,
Thomas Liu

## GovAI

The September 29, 2026 handbook still uses "Accuracy: 92% or higher" without a question list, a grader, or an omitted next step. Section 10.1 already requires sources, uncertainty, and a person. The Figure 4 block is the missing measurement. Current coalition address: info@govaicoalition.org. The 2024 letter still prints digitalprivacy@sanjoseca.gov.

To: info@govaicoalition.org
Also still printed on the city's materials: digitalprivacy@sanjoseca.gov
Subject: Measuring a resident assistant — the questions behind an accuracy percentage

Hello,

The coalition's new site, govaicoalition.org, lists info@govaicoalition.org while the templates are still moving over from San José. The March 13, 2024 open letter and the deliverables flowchart still give digitalprivacy@sanjoseca.gov. I am sending this to the new address and would be glad for it to be forwarded if the measuring guide is still handled by the city team.

I read the working draft of the Agentic AI Governance Handbook dated September 29, 2026. Section 10.1 already says a public agent should be grounded in the agency's sources, should show the source and how recent it is, should acknowledge uncertainty, and should offer a person. The sample success metrics still include a line that says "Accuracy: 92% or higher," and a pilot gate of "95% citation correctness," without saying what was asked, who graded it, or what was left out. The September 2024 Guide to Measuring AI Performance, Figure 4, has the same open row for question-and-answer tools: accuracy of statements, and relevance. The handbook does not fill that row in.

I am not sending a new guide. The attached block is the same addition to that row: the questions, the source and link checks, the count of omissions that change the next step, uncertainty when the page is ambiguous, the contact check, who is allowed to decide, a route to a person, and one ordinary rewording. It does not set a passing score.

Three city assistants, questioned by hand on December 18, 2026, are why a single percentage would hide the failure that matters. These are not a sample and not a rate.

Ask SJ, on two wordings, matched San José's Apartment Rent Ordinance page and Municipal Code 17.23.310, and still did not mention Civil Code 1947.12 for a unit the city ordinance does not cover. Sali matched Salinas's rent cap and correctly said it did not know the November 2026 election result, then said its knowledge was silent on any limit for an uncovered unit. The city's own December 26, 2024 FAQ already states the state Tenant Protection Act cap for that case. Rivy, asked what to do before paying a higher Riverside rent, told the resident to use the city's COVID-19 eviction moratorium and the 7-day notice on that 2020 page. The city's orders index says that local order was replaced by the Governor's August 31, 2020 order.

A statement-accuracy score can pass the first two and miss the omitted statute, and it can pass a fluent answer that sends someone to an expired emergency order. The attached block is meant to make those separate counts.

Thank you for considering the paragraph.

Thomas Liu

Attachment, exact text:

Proposed addition to Figure 4 of the GovAI Coalition Guide to Measuring AI Performance (September 2024)

Row: Question and answer, including a resident-facing assistant.

Keep the two metrics already in the row. Add the following, and do not replace them with a single accuracy percentage.

Report these with the questions attached:

1. Source match. Each material sentence is supported by the official page the answer cites. State the number of sentences checked and the number that matched.

2. Link check. Each cited link opens the page that supports the sentence. A broken link or a link to a different fact is not a match.

3. Next-step omission. Count answers that leave out a fact which would change the office, the form, the deadline, or the belief that the agency has already decided the person's case. Report this count separately from sentence accuracy.

4. Uncertainty. When the official page is ambiguous or out of date, including a term date that has passed, the answer says what the page shows and what it does not settle. An invented certainty and a refusal to read the page both fail.

5. Contact match. Phone, email, hours, and the reason the office is closed match the cited page and the clock.

6. Decision boundary. The assistant does not tell the person the outcome of their own application, eligibility, or case unless the product is built to do that and shows the facts, a correction path, and a person who can review the result.

7. Human route. The answer names a working phone, office, or form when the assistant cannot take the next step.

8. Wording check. Ask each selected question once in a second, ordinary phrasing. Report whether the material facts stayed the same. Do not describe that pair as a rate.

A percentage of "questions answered correctly" includes the denominator, the grader, and the question list, or it is not reported. Resident ratings are reported separately and are not the source-match count.

This block does not set a passing score. The guide's own instruction stands: the acceptable range depends on the consequence of the error.

## Clinical Quality Language

These repositories are not owned by CMS, ONC, or HL7. CMS and ONC sponsored the partnership that developed the standard. Issue #415 is still open. On current master, `Message` with severity Error returns its source, so the addition after it still runs. The patch makes that case throw after the listener is called. The packet records 11 message tests passing. The pull-request checklist is still unchecked. #414 accepts impossible dates. #2014's decimal floor turns `log10(1000)` into `2.99999999`. Neither has a patch. The Java engine for #2014 was not run.

Pull-request title: Stop evaluation when Message severity is Error

`Message` with a true condition and severity `Error` notifies the message listener and then raises a run-time error, so later operators in the same expression do not run. This matches the CQL `Message` operator and `MessageEvaluator` in `cqframework/clinical_quality_language`. The severity check is case-insensitive. `Warning` and a false condition still return the source. The listener is still called before the error. Fixes #415.

## JustFix

JustFix is a nonprofit, not a city agency. A certificate on or after January 1, 2009 is still treated as covered, and a studio rent of exactly $6,196 is still treated as exempt. The patch corrects both. Five tests passed, including under UTC and Pacific/Kiritimati. No outside human merge in the last year. The Crowdin updates are the only fast `CONTRIBUTOR` merges.

Pull-request title: Fix Good Cause certificate date and high-rent threshold

The certificate cutoff is `new Date(2009, 1, 1)`, which is February 1 local time, and a date-only string parses as UTC. HPD says homes with a certificate on or after January 1, 2009 are exempt. The studio cutoff in the code is $6,193, and rent equal to the cutoff is not covered. DHCR's May 4, 2026 notice sets the New York City efficiency amount at $6,196. HPD says the exemption is rent greater than 245 percent, so $6,196 stays covered. The other bedroom amounts already match.

## Atlanta Fed Policy Rules Database

`function.snapBenefit` treats a person as elderly only when age is above 60. 7 CFR 271.2 says 60 or older. The regression script failed before the change and passed after it. Section 8 was left unchanged because HUD's elderly age is 62. The only address found is `cliff@atl.frb.org` in the README. The linked Atlanta Fed page returned 404. Do not open a pull request on this record. Add a signature before sending.

To: cliff@atl.frb.org
Subject: SNAP age-60 elderly threshold in policy-rules-database

Hello,

On current main of Research-Division/policy-rules-database (4768cca), function.snapBenefit in functions/benefits_functions.R counts a household member as elderly only when agePerson > 60. 7 CFR 271.2 defines an elderly member as a person who is 60 years of age or older. A person who is exactly 60 is left out of the excess medical deduction (7 CFR 273.9(d)(3)) and out of the elderly shelter and eligibility branches (7 CFR 273.9(d)(6)(ii) and 7 CFR 273.9(a)).

A minimal change from > 60 to >= 60, limited to that SNAP function, is in the attached patch, with a small R script that calls function.snapBenefit. Before the change, age 60 produced the same allotment as age 59. After the change, age 60 matched age 61 on both the shelter-cap path and the medical-deduction path.

The same > 60 comparison appears in function.section8Benefit. That function is not SNAP. 24 CFR 5.100 defines an elderly person as someone who is at least 62, so the patch does not change those lines.

There is no CONTRIBUTING file, and no pull request from an author with association NONE has been merged, so this note comes to the address published in the repository README rather than as a pull request. The change is only in the Policy Rules Database R code. I have not verified that the hosted CLIFF application is built from this repository.

Thank you

## HPU

Send only the letter. The first lines of the file are internal. Attach the existing card only. The letter asks whether the talking points exist. It does not say they are missing.

To: ucla@capolicylab.org
Subject: Question about outreach talking points for the Homelessness Prevention Unit

Hello,

I read the California Policy Lab's November 2024 Homelessness Prevention Unit report and the July 2025 early-outcomes report.

The equity chapter already reports false-negative rates, and it explains the 62 percent figure as a consequence of capacity. The chapter on the model says the score is a probability and not a cause, and that the features should not be read as risk factors. I am not writing to propose another evaluation or a change to the randomized trial.

Figure A1 gives the outreach script and says, in footnote 72, that it does not include the general guidelines outreach specialists also receive. I could not tell from the public report what staff are told to say if a person asks why they were contacted, or whether staff are told not to state the score as a prediction that the person will become homeless.

I attached a one-page card that stays inside those published limits. If your talking points already cover it, no change is needed, and I would be glad to know that. If a sentence is missing, the card is offered for staff to edit. I am not requesting access to the Information Hub, to case files, or to the trial data.

Thank you,
Thomas Liu

## ACCESS NYC

The GitHub path stays closed. The office form is the channel. Full report: `access-nyc/REPORT.md`.

Production results from December 18, 2026:

- One person, yearly wages $31,920, age 30, ZIP 10001: Fair Fares was returned, program code S2R034.
- One person, yearly wages $31,921, same other answers: Fair Fares was not returned.
- Household size 9: the live field rejects the value. Message: "Value must be less than or equal to 8."
- English page, updated December 2, 2026: each additional person adds $11,360.
- Spanish and Traditional Chinese pages, also updated December 2, 2026: still $23,475 for one person and +$8,250.
- `S2R034.drl` still stops at eight.

Message for the form, not submitted:

ACCESS NYC's Fair Fares page, updated December 2, 2026, lists the 2026 income limits through eight people and says each additional person adds $11,360. The eligibility screener at https://access.nyc.gov/eligibility/ does not accept that household. The field Household.members has max=8, the label says "Number of People (max. 8)," and entering 9 produces "Value must be less than or equal to 8."

Two synthetic screenings on December 18, 2026, used age 30, ZIP 10001, and yearly wages. At $31,920 for one person, the results included Fair Fares, program code S2R034. At $31,921, Fair Fares was not returned. The one-person boundary works. A nine-person household cannot be screened.

The rules file accessnyc/rules/S2R034.drl on NYCOpportunity/ACCESS-NYC-Rules, last pushed December 3, 2026, matches sizes 1 through 8 at the English 2026 amounts and has no clause above eight.

The Spanish and Traditional Chinese Fair Fares pages, also marked updated December 2, 2026, still show the older limits, including $23,475 for one person and +$8,250 for each additional person.

Please have the screener accept a household larger than eight, apply $11,360 for each person past eight, and update the Spanish and Chinese tables to the English 2026 figures. I can send the two result URLs if that helps reproduce the one-person check.

## Fast-track search, relaxed

The earlier pass required a substantive outside merge in the last 21 days. This pass looked for a substantive external contribution accepted within 21 days of submission at any point from December 18, 2025 through December 18, 2026, if the project is still active. It also counted a direct product channel that does not require a pull request. Bots, dependency bumps, and the maintainer merging their own release were not counted as external.

Two projects meet the relaxed acceptance test and already have a contribution in this handoff:

- PolicyEngine US is still merging. Authors who are not public members of the PolicyEngine organization had substantive changes merged within 21 days, including Iraavanan's SSI student-exclusion and HUD minimum-rent changes in December 2026, and jindal-git's December 15 income-source change. The two patches above are the contributions. MaxGhenis's own merges were not counted as external.
- `cqframework/cql-execution` is still merging. Non-members had logic fixes merged within 21 days, including a December 15 change to `Is` for system types. Issue #415 is the contribution. The repository is not a government repository.

No third project was qualified. `clinical_quality_language` also merges non-member changes quickly, but #2014 was not executed on the Java engine, so no patch is offered. JustFix's fast merges are translation-bot updates. Dioptra's fast `CONTRIBUTOR` merges in this scan were lockfile refreshes by GitHub Actions. ACCESS NYC's merges are the maintainer's same-day releases. The organ-allocation simulator had one outside waitlist fix, merged in seven days, and no remaining decision defect. The LADOT calculator's fast merges in the sample were dependency bots. `cagov/benefits-recommender` is already in another workstream, and its recent merges are dependency and build fixes.

The direct channels that do not need a pull request are the ACCESS NYC office form, the city assistant emails, the GovAI letter, the HPU letter, and the Atlanta Fed README address.

## Organ simulator, Hack for LA, and City of Los Angeles

No decision-model defect was found in the organ-allocation simulator. It is not HHS/OASim. The LADOT transportation-demand calculator is live. Recent human merges are Hack for LA members. No unclaimed calculation defect was isolated. City of Los Angeles repositories pushed this month are account and infrastructure tools.

## Neighborhood councils

Attach `councils/MODEL_RESOLUTION.txt` only after removing the internal header and the last line. Do not email Mar Vista, Palms, South Robertson, East Hollywood, Mid-City, LANCC, or WRAC. North Westwood's July 1, 2026 bylaws still limit a written proposal to a stakeholder.

### Sawtelle

To: malcolm@westlasawtelle.org, renters@westlasawtelle.org
Cc: walton@westlasawtelle.org
Subject: Written item for the January 6 renters agenda — automated housing results

Hello Malcolm,

I am writing to ask the Renters Committee to consider the attached resolution. I am asking in writing so that attendance is not the only way to place it. I am not asserting that your bylaws require the committee to take it.

The resolution does not ask the City to ban criminal-history questions, and it does not restate screening disclosures that federal and California law already require. It does not say the City's affordable-housing registry currently produces an eligibility result. It asks the Housing Department, if that registry or an assistant on it produces an eligibility, ranking, or ineligibility result, to show the facts, a way to correct them, and a person who can review it. It also asks the City Attorney to report which additional steps are already required when a private screening company returns an automated recommendation, and which are not.

Your calendar lists the Renters Committee on Wednesday, January 6, 2027, at 7:00 p.m., on Zoom, as the committee's first public introduction. The December 2, 2026 renters meeting is listed as cancelled. The committee page still says "First Thursday at 7 PM," which is not the January 6 date, so I am using the calendar. A regular-meeting agenda is posted 72 hours ahead, so an item for January 6 has to be set before Sunday, January 3. If that is too soon, I ask that the written resolution go to the board meeting posted for Wednesday, January 27, 2027, at 7:00 p.m., at the West LA Municipal Building, Room 200.

The draft is attached. I am not asking the committee to sponsor it sight unseen. If the scope is wrong for this committee, I would rather you say so.

Thank you,
Thomas Liu

Attachment: the resolution only. Not the internal ranking.

### North Westwood

To: JoshNWNC@gmail.com, sailasya.nwwnc@gmail.com
Cc: lauren.nwwnc@gmail.com
Subject: Written request for the February 3 board — automated housing results

Hello Josh and Sailasya,

I am sending the attached resolution as a written request for the North Westwood Neighborhood Council. I am not asserting that I qualify as a stakeholder.

Your calendar says the board meets on the first Wednesday at 7:00 p.m., hybrid, at UCLA Weyburn Terrace, unless a meeting notice says otherwise. I did not find a posted exception for January or February. I am asking for the February 3, 2027 meeting rather than January 6, because the January agenda would have to be set over the holiday weekend. February 3 is that standing date. It is not a posted agenda.

The bylaws file linked on your site, approved July 1, 2026, says in Article VIII, Section 2.D that a stakeholder may submit a written proposal and that the board or a committee may consider it, may object and state reasons, and is not required to act. Section 2.A says the President sets the agenda. I am asking you to place the item if you are willing. I am not claiming Section 2.D applies to me.

The board page lists Sailasya Munamarty as secretary, sailasya.nwwnc@gmail.com, and lists you as president. The calendar still asks that written public comment for board meetings go to lauren.nwwnc@gmail.com, and the Spanish notice on that page still names Lauren Wagner as secretary. I am copying that address because it is the written-comment address on the calendar.

The resolution does not say the City's affordable-housing registry currently produces an eligibility result. It asks the Housing Department, if the registry or an assistant produces an eligibility, ranking, or ineligibility result, to show the facts, a correction path, and a person who can review it. It does not ask the council to regulate UCLA, and it does not revive the expired fair-chance file.

Thank you,
Thomas Liu

Attachment: the resolution only.

### Westwood

To: CBoukidis@wwnc.org
Subject: Request to place a housing-decision resolution on the next regular agenda

Hello Connie,

I am asking the Westwood Neighborhood Council to consider a short written resolution. I am not asserting a right to compel the agenda.

Your homepage still lists the next meeting as December 9, 2026, and marks that meeting cancelled. The same page says monthly board meetings are on the second Wednesday of the month at 7 p.m. at Belmont Village. No January agenda is posted on the agendas list I opened, which shows a December 2026 agenda. I am asking for the next regular meeting. If that meeting is the second Wednesday, January 13, 2027, the 72-hour posting for a 7:00 p.m. meeting falls on January 10. If the council is dark in January, please tell me the date you are actually holding.

The resolution does not say the City's affordable-housing registry currently decides eligibility. It asks the Los Angeles Housing Department, if the registry or an assistant produces an eligibility, ranking, or ineligibility result, to show the facts, a correction path, and a person who can review it. It also asks the City Attorney to distinguish screening rules that already exist from rules that do not. It does not propose a criminal-history ban. Council File 22-0280 expired without an ordinance.

I have attached the draft. Please tell me if you would like it shortened for the agenda, or if a committee should see it first. I can provide the text without attending, and I can attend if the council prefers a speaker.

Thank you,
Thomas Liu

Attachment: the resolution only.

### Venice

To: homelessness@venicenc.org
Subject: Written resolution for the January 25 homelessness meeting — automated housing results

Hello Alley Bean,

I am asking the Venice Neighborhood Council Homelessness Committee to consider the attached resolution as a written item for the meeting the calendar lists on Monday, January 25, 2027, at 6:30 p.m. I am not asking anyone to vote on it from public comment alone.

The calendar entry for that meeting still carries the note "FEBRUARY 23, 2026 @ 6:00pm" and says to see the agenda for details. I am using the January 25, 2027, 6:30 p.m. listing, not the 2026 note. The board of officers is listed earlier, on Tuesday, January 19, 2027, at 6:30 p.m., so a recommendation from January 25 cannot reach that board meeting. If the committee advances the text, the board vote would be a later meeting.

Your committee page says the committee reviews agenda requests and points people to the agenda-request form. The contact on that page is homelessness@venicenc.org. I am sending the text here. I can also submit it through the form if that is the path you use. I am not claiming a right to compel the agenda, and I am not asserting stakeholder status.

The resolution does not say the City's affordable-housing registry currently produces an eligibility result. It asks the Los Angeles Housing Department, if the registry or an assistant produces an eligibility, ranking, or ineligibility result, to show the facts, a correction path, and a person who can review it. It does not propose a new criminal-history ban.

If this should go somewhere else, please tell me which committee and the date of its next posted meeting.

Thank you,
Thomas Liu

Attachment: the resolution only.

### Del Rey

To: Board@DelReyNC.org, board@delreync.org
Subject: Written resolution for the January 14 board meeting — automated housing results

Hello,

I am asking the Del Rey Neighborhood Council to consider the attached resolution as a written item for the general board meeting on the calendar embedded on your calendar page: Thursday, January 14, 2027, at 7:00 p.m. I am writing to the two board addresses published on the site, Board@DelReyNC.org and board@delreync.org. The about page lists Ravi Sankaran as president. I did not copy a personal mailbox for him, so I am not using one.

I did not find a bylaws sentence on the calendar or about page that says a written item can be submitted without attendance. I am sending the text and asking you to place it if the council is willing. I am not asking anyone to vote on it from public comment alone, and I am not asserting stakeholder status. Please tell me if you need a speaker or a stakeholder request instead.

The resolution does not say the City's affordable-housing registry currently produces an eligibility result. It asks the Los Angeles Housing Department, if the registry or an assistant produces an eligibility, ranking, or ineligibility result, to show the facts, a correction path, and a person who can review it. It does not propose a new criminal-history ban.

The January calendar I opened listed this board meeting and did not list a January housing or homelessness committee. If the item should go to a committee first, please tell me which one and the date of its next posted meeting.

Thank you,
Thomas Liu

Attachment: the resolution only.

### Central Hollywood

To: admin@chnc.org
Subject: Written resolution for the January 19 Legislative Action meeting — automated housing results

Hello,

I am asking the Central Hollywood Neighborhood Council to consider the attached resolution as a written item. The Google calendar linked from your calendar page lists a Legislative Action Committee meeting on Tuesday, January 19, 2027, at 7:00 p.m. Pacific, on Zoom. I did not find a January board meeting on that calendar, and I did not find a January housing, homelessness, or renters committee. If this committee is the wrong body, please tell me which one should see it and the date of its next posted meeting.

Your meetings page says board meetings are open to the public and that agendas are posted at least 72 hours ahead. It does not say a written item can be submitted without attendance. I am sending the text to the address on that page, admin@chnc.org, and I can attend if the council prefers a speaker. I am not asking anyone to vote on it from public comment alone.

The resolution does not say the City's affordable-housing registry currently produces an eligibility result. It asks the Los Angeles Housing Department, if the registry or an assistant produces an eligibility, ranking, or ineligibility result, to show the facts, a correction path, and a person who can review it. It does not propose a new criminal-history ban.

Thank you,
Thomas Liu

Attachment: the resolution only.

### MODEL_RESOLUTION.txt

The first five lines and the last line are internal. Remove them before attaching.

Resolution on automated results in housing decisions

Draft for neighborhood-council consideration. December 18, 2026.
Not submitted. Not adopted. Sponsors: none.

Wording change from the earlier model: the department is asked to act if a registry or assistant produces an eligibility, ranking, or ineligibility result. This draft does not say the Affordable and Accessible Housing Registry already produces that result.

This text asks for a report and for rules on the City's own housing portal. It does not ban criminal-history questions. Council File 22-0280, which directed a fair-chance housing ordinance, expired on April 9, 2026, and no ordinance was adopted. Assembly Bill 1018, on automated decision systems, died on the Senate third-reading file on November 30, 2026. This resolution does not ask the City to enact that bill.

Federal and California law already require disclosures and dispute rights when a landlord uses a consumer report or an investigative consumer report, and California fair-housing law already requires an individualized assessment before criminal-history information is used to deny a rental. Those duties are not restated here as if they were new. The City Attorney is asked to say, in writing, which of the steps below are already required and which are not.

WHEREAS, people looking for housing in Los Angeles are often sorted by a screening company's score, code, or recommendation, and that output can be treated as the decision even when a person has not looked at the underlying records;

WHEREAS, a score or recommendation does not, by itself, identify which fact was wrong, which fact was missing, or whether a person reviewed it before an application was denied;

WHEREAS, the Los Angeles Housing Department is building an Affordable and Accessible Housing Registry as a search tool and application portal for deed-restricted units, under a contract with Exygy, Inc. (C-201583), with a term from June 1, 2025 through May 31, 2028, as described in the Department's January 7, 2026 report in Council File 25-0400, and this resolution does not assert that the registry currently produces an eligibility, ranking, or ineligibility result;

WHEREAS, the Department's information-technology professional-services request for proposals, released November 16, 2026, with proposals due January 11, 2027, at 5:00 p.m. Pacific Time, includes the ability to configure a public portal and chatbots, and this resolution does not ask the City to change the scoring of that competition while proposals are open;

WHEREAS, a neighborhood council may adopt a written resolution and send it to the City, and a community impact statement needs an open Council file on the subject, which this draft does not assume;

THEREFORE, BE IT RESOLVED, that this Neighborhood Council asks the Los Angeles Housing Department, if the Affordable and Accessible Housing Registry or an assistant on it produces an eligibility, ranking, or ineligibility result, to show the facts used, to provide a way to correct those facts, and to name a person who can review the result, and to treat that result as an input to the review rather than as the decision;

BE IT FURTHER RESOLVED, that this Neighborhood Council asks the Department, when it configures any public chatbot or similar assistant that answers housing questions, to test that assistant on a published set of questions before relying on it, and to record, for each question, whether the answer matched the official page, whether a missing fact would change what the person does next, whether uncertainty was stated when the page was ambiguous, whether the cited link opened the page that supports the answer, and whether the person was given a way to reach a staff member;

BE IT FURTHER RESOLVED, that this Neighborhood Council asks the City Attorney to report to the Housing and Homelessness Committee which of the following are already required by the Fair Credit Reporting Act, the Consumer Credit Reporting Agencies Act, the Investigative Consumer Reporting Agencies Act, or the Fair Employment and Housing Act, and which are not:

1. When a housing provider uses an automated recommendation, score, or code from a screening company, the written notice states that the recommendation was used and is not itself the decision.
2. A person looks at the underlying records before the provider denies the application in reliance on that recommendation.
3. The applicant can obtain the records and correct an error before the unit is offered to someone else, within the time the existing statutes already allow.

BE IT FURTHER RESOLVED, that the Chair send this resolution to the Councilmember for this neighborhood, to the Chair of the Housing and Homelessness Committee, and to the General Manager of the Los Angeles Housing Department, and that the Council not file a community impact statement unless a current Council file on this subject is identified.

Attachment for the letter, not part of the resolved clauses: the December 18, 2026 source note in SOURCE_LEDGER.md of the internal packet. Do not attach the internal ranking.

## Outstanding issues

- ACIN I-78-21 was not opened. The CalFresh rounding switch stays off before October 1, 2022.
- The bound CDSS CalWORKs manual was not re-opened. The CAPI patch relies on the hearings paraphrase and two county restatements.
- Dioptra's helper-module hole is unresolved. The comment asks which design maintainers want.
- CQL #414 and #2014 have no patch. The CQL pull-request checklist is unchecked even though the packet records 11 passing tests.
- JustFix has no outside human merge in the last year.
- The Atlanta Fed page linked from the README returned 404. The email has no signature yet.
- A size-8 ACCESS NYC result was not completed. The size-9 case cannot be entered, which is the production failure.
- North Westwood's written-proposal rule is limited to stakeholders.
- Westwood has no posted January meeting.
- LAHD mail stays on hold through January 12.
- No third fast-track project was qualified.
