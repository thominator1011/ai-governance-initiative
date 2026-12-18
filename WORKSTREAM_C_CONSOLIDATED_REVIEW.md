# Workstream C — Consolidated review and independent audit

Prepared December 18, 2026, for an external reviewer who does not have the local workspace. Submissions are assumed to begin December 19, 2026. The internal results cutoff is February 15, 2027. That date is not an institutional deadline.

This file consolidates two completed local workstreams and audits them. It does not authorize any email, pull request, issue, comment, or other external action.

| Agent | Scope | Directory |
| --- | --- | --- |
| Local policy and California government implementation | LA housing, neighborhood councils, municipal assistants, GovAI, the Homelessness Prevention Unit, BenefitsCal, the LA Data Science Federation | `execution/workstream-c-local-government/` |
| Federal government and civic-technology technical contributions | NIST Dioptra, PolicyEngine US, ACCESS NYC, JustFix, the Atlanta Fed Policy Rules Database, and a wider open-source search | `execution/workstream-c/` |

Nothing in either directory has been emailed, posted, filed, or opened as a pull request or issue. `execution/SUBMISSION_LOG.md` has no row for any Workstream C target. Approval of one item does not approve another.

## How this audit treated the prior work

The preparing agents' packets, patches, letters, and trackers were read in full. This audit also did the following itself:

- Re-fetched GitHub issue [usnistgov/dioptra#1497](https://github.com/usnistgov/dioptra/issues/1497) on December 18, 2026. It is open. It has no comments. Its last update is 2026-12-09. The fetched page shows no pull request. Issues #1518 and #1519 reference it.
- Re-fetched GitHub issue [PolicyEngine/policyengine-us#9176](https://github.com/PolicyEngine/policyengine-us/issues/9176) on December 18, 2026. It is open. Its last update is 2026-08-01. The fetched page shows no pull request.
- Read the Dioptra patch and the PolicyEngine patch. Read the patched PolicyEngine formula and the comparison variable in the local checkout at `/tmp/ws-c/policyengine-us`. Read Dioptra `CONTRIBUTING.md` in `/tmp/ws-c/dioptra`. Read California's gross-limit parameter: the value is `2` from 2015-10-01.
- Recomputed the poverty-guideline arithmetic the PolicyEngine patch relies on. The arithmetic is consistent with the dollars in the packet.
- Checked the Sali clock against the calendar. December 18, 2026, was a Friday. The practical consequence of the "weekend" sentence is narrower than a claim that the office was open at 2:16 a.m. That correction is in the Salinas section.

This audit did not re-run pytest, did not re-query Sali, did not open the CDSS ACIN PDFs, did not open the GovAI Agentic AI Governance Handbook, and did not recompute the PolicyEngine merge-time median. Where a timeline or a test count rests only on the preparing agent's log, the section says so.

Workstream A is the December 18 California rulemaking and civic-tech queue in `execution/sprint10/`. Workstream B is University of California student-facing AI governance in `execution/sprint8/workstream-b/`. Workstream D is standards contributions (OWASP AISVS, the OWASP AI Security and Privacy Guide, W3C DPV, Web Platform Tests, Screen Wake Lock) in `execution/sprint8/workstream-d/`. Overlap is assessed in section 4. Those workstreams are not re-audited here.

A meaningful result, in this report, is an externally checkable institutional act: a merged commit on the branch the project builds from, a corrected official page, a revised public guide, minutes of a vote, or a written decision to use an artifact. A reply, a thank-you, and a posted comment are earlier stages. A merge to a development branch is not a release. An advisory resolution is not a change to departmental practice.

---

## 1. Executive summary

### What was accomplished

Both agents produced an internal record and a set of unsent drafts. They did not obtain an external result.

The technical agent reproduced two defects and wrote tested patches for both:

- NIST Dioptra issue #1497. On unmodified `dev`, a dual-role plugin writes `20` where the task-plugin snapshot returns `30`. The patch makes the recorded task snapshot the code that runs, and it keeps a shared helper class as one object. The agent reports 5 failing tests before the patch and 8 passing tests after it (`5` new tests plus `3` existing worker tests). The patch is a fourth design. The issue author asked maintainers to choose among three designs and has not received a reply.
- PolicyEngine US issue #9176. On current `main`, a California two-person household at the published January 2026 CalFresh modified-categorical-eligibility gross limit of $3,526 fails the model's gross screen. The unrounded poverty-guideline product is $3,525. The patch turns on, from October 1, 2025, the same rounded-monthly-guideline construction Hawaii already uses. The agent reports the boundary test failing before the patch (`[0, 0]` against `[1, 0]`) and 68 tests passing after it.

The same agent investigated ACCESS NYC, JustFix's Good Cause screener, the Atlanta Fed Policy Rules Database, MyFriendBen, Code for America's Summer EBT portal, USAGov Benefit Finder, Nava OSCER, two Clinical Quality Language engines, an organ-allocation simulator, and several federal-adjacent repositories. Two JustFix coverage errors were reproduced locally and not patched. Two further California CalWORKs errors in PolicyEngine were run and not patched. One of those already has an open pull request. Hack for LA was not audited.

The local-policy agent queried the City of Salinas assistant, Sali, with three public questions and logged the answers against city pages. It drafted a feedback letter. It drafted a model neighborhood-council resolution on automated housing results, with send-ready emails for West LA Sawtelle, Westwood, and North Westwood, and a second-wave template that still has blank mailboxes. It drafted a GovAI measurement block and a cover letter. It drafted a one-page outreach card for the LA County Homelessness Prevention Unit and withheld the letter because the recipient address was not copied. It wrote an evaluation protocol for a future Los Angeles Housing Department portal and held it until after the open procurement closes. It closed the LA Data Science Federation and a separate BenefitsCal filing.

### What is submission-ready

Ready means a human can approve the existing text and send or open it. It does not mean acceptance is likely.

| Item | Ready artifact | Blocker before sending |
| --- | --- | --- |
| PolicyEngine US #9176 | Pull-request draft and patch | Thomas's approval and a GitHub account. Rebase if `main` has moved past `be17e291`. |
| NIST Dioptra #1497 | Pull-request draft and patch | Thomas's approval, a GitHub account added to `CONTRIBUTORS.md` in the same pull request, and a conscious decision to offer a fourth design while the issue author is waiting for a maintainer choice. |
| Salinas, Sali | `SALI_LETTER.txt` | Thomas's approval. The media contact may need to forward it. |
| GovAI Figure 4 block | Letter and attachment | Thomas's approval. The coalition's unread Agentic AI handbook could already cover the same ground. |
| West LA Sawtelle | Email plus the resolution | Thomas's approval. January 6 is possible only if the chair sets the agenda before January 3. |
| Westwood Neighborhood Council | Email plus the resolution | Thomas's approval. No posted interest in the subject. |
| North Westwood | Email plus the resolution | The 2026 bylaws file was not read. The email already refuses to claim stakeholder status. |

Held, with text written and a send prohibited until a stated condition:

| Item | Condition |
| --- | --- |
| Homelessness Prevention Unit card | Copy the address from the California Policy Lab contact page on the day of sending. Do not guess an inbox. |
| LAHD portal protocol | Not before January 12, 2027. Not to `lahd.contractsprocurement@lacity.org`. A cover letter was deliberately not drafted. |

### What remains incomplete

- No third PolicyEngine patch. Issue #11791, a CalWORKs income exclusion of about $6,000 a year, was reproduced and not written. Issue #11037 already has pull request #11038 with a changes-requested review.
- JustFix date and rent-cutoff errors were reproduced and not patched.
- The Atlanta Fed age comparison was read and not re-run.
- Clinical Quality Language bugs were named and not reproduced.
- Ask SJ, Rivy, Laurel, and LA County assistants were not queried.
- Hack for LA and `CityOfLosAngeles/tdm-calculator` were not read.
- The ACCESS NYC nine-person Fair Fares increment was read and not patched. The live Drools rules for sizes 1–8 match the City page.
- Second-wave neighborhood-council mailboxes were not copied. The 2026 North Westwood bylaws PDF was not read. The GovAI handbook draft was not opened. The ACIN PDFs were not opened. The LAHD registry was not tested as a live site.

### Whether anything was externally submitted

No. No email, form, pull request, issue, or comment from this workstream has been sent. Prior submissions in Workstreams A, B, and D are outside this report and are not Workstream C results.

### The strongest opportunities

Judged by the combination of a real defect or a real operative ask, a true institutional owner, and a path that can put text into a record someone else controls:

1. **NIST Dioptra #1497**, if merged to `dev`. A federal AI measurement runtime would run the plugin snapshot its own record names. This is the strongest narrative and institutional fit. It is also the opportunity whose recent outside pull requests are sitting unread.
2. **PolicyEngine US #9176**, if merged to `main`. A computational eligibility screen would match California's published monthly dollar at the boundary. The owner is a nonprofit. A merge does not change CDSS, the Bureau of Economic Analysis, or the Atlanta Fed.
3. **Salinas Sali**, if the city changes the page or the answer. A live municipal assistant gave a phone and email that contradict the mayor's page, and it attributed a weekday-night closure to the weekend. The city invited pilot feedback. The change is operational and narrow.
4. **One neighborhood-council vote**, if minutes record it. The resolution asks LAHD to show the facts behind a registry eligibility or ranking result and to name a reviewer. A vote is the council's position. It does not change LAHD practice.
5. **The GovAI question-and-answer block**, if a later public guide contains it. The September 2024 guide invites additions and cannot currently interpret a bare accuracy percentage. No revision is scheduled.

The Homelessness Prevention Unit card is the cleanest statement of "a probability is not a prediction and not a cause." The published reports already say that. The card is an inquiry into unpublished talking points, not a demonstrated gap.

### What could realistically produce a meaningful result

These are projections. None is a scheduled acceptance.

| Window from December 19, 2026 | What the evidence supports | What it does not support |
| --- | --- | --- |
| 2 weeks, through January 2, 2027 | A PolicyEngine pull request can be open. A Salinas letter can be in an inbox that is on holiday schedule. | A merge, a corrected page, or a vote. Outside Dioptra pull requests have gone 30 days with no review. The Salinas packet itself says a December reply is unlikely. |
| 3 weeks, through January 9, 2027 | The Sawtelle renters committee meets January 6. A recommendation is possible if the chair agendizes the written item before January 3. A Salinas knowledge-base edit is possible once offices return, and it is not scheduled. | A Sawtelle board vote. That date is January 27. A Dioptra review. Issue #1459 has already passed this span with no comment. |
| 4 weeks, through January 16, 2027 | Westwood's next standing board date is January 13. A vote is possible if the president places the item. A PolicyEngine merge is inside the 37-day outside example if review starts immediately, and that example is one pull request, not a guarantee. | A Dioptra merge. Staff same-day merges are a different population from unread outside pull requests. |
| By February 15, 2027 | A PolicyEngine merge is the most plausible technical acceptance. One neighborhood-council vote is plausible if a chair cooperates: Westwood on January 13, Sawtelle's board on January 27, or North Westwood on February 3. A Salinas page or answer change can happen without legislation and has no published date. A Dioptra merge to `dev` is possible because the project is active. It is not the outside-contributor pattern, and it is not release 1.2.4. | A GovAI PDF revision, an HPU adoption, an LAHD portal rule, a JustFix merge, an ACCESS NYC rule change, or a CDSS policy change. None of those is scheduled inside the window. |

---

## 2. Complete opportunity inventory

Every target either agent investigated is listed. "Developed" means a patch, a protocol, or sendable prose exists. "Investigated" means the agent read enough to classify the target and stopped.

### C-DIO-1497 — NIST Dioptra, task-plugin snapshot

| Field | Record |
| --- | --- |
| Institution and project | National Institute of Standards and Technology, U.S. Department of Commerce. Dioptra, a federal test platform for measuring AI systems. Repository `usnistgov/dioptra`. License CC BY 4.0. |
| Government ownership | Direct federal. NIST develops and publishes the software. |
| What the system does | Runs experiments against AI systems and records the plugin snapshots that were bound to the job, so a later reader can see which code was measured. |
| Problem | Issue #1497, opened 2026-12-09 by orangeCatDeveloper. When one plugin is bound as both the task plugin and the artifact plugin at two different snapshots, the worker executes function tasks from the artifact snapshot. The job record names the task snapshot. The job still finishes. This audit re-fetched the issue: still open, no comments, no pull request on the page. |
| What was developed | A 684-line patch, five new unit tests, and a pull-request draft. Local checkout `/tmp/ws-c/dioptra`, branch `dev` at `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4` (2026-12-16). |
| Why it is substantive | The measurement record and the measured function disagree. That is an evaluation-validity defect, not a wording change. The patch also preserves `isinstance` for `dioptra_optic`, which would silently skip a save if the two roles loaded the same helper class as two objects. |
| Narrative connection | A federal evaluation runtime would use the function version its own provenance record cites. Acceptance would establish that, for this dual-role case, on `dev`. |
| Readiness | Patch and draft are written. NIST will not accept the pull request unless the submitting account is added to `CONTRIBUTORS.md`. This audit read that sentence in `CONTRIBUTING.md`. The patch is a fourth design. The issue author offered three and asked maintainers to choose. |
| Channel and recipient | GitHub pull request onto `dev`, linked to #1497. Maintainers visible in recent merges include `jkglasbrenner`, `keithmanville`, `henrychoy`, `jtsextonMITRE`, and `etrapnell-nist`. Do not also file #1518 or #1519. |
| Earliest realistic meaningful result | A merge to `dev` by February 15 is possible. A merge inside three weeks is not the outside-contributor pattern. A merge to `dev` is not release 1.2.4. |
| Evidence for the timeline | The agent reports that a sample of 25 merged non-bot, non-Glasbrenner pull requests back through August 2026 were all `COLLABORATOR`. Staff pull requests often merge the same day. Open outside pull requests with no review comments as of the agent's December 18 pass: #1459 (opened 2026-11-18, 30 days), #1496 (2026-12-09), #1511 (2026-12-14), #1514 and #1516 (2026-12-15). This audit did not re-fetch those five pull requests. |
| Externally verifiable success | The commit is on `dev` and contains the snapshot fix. A release tag or a published image is a later, separate event. |
| Sources and files | https://github.com/usnistgov/dioptra/issues/1497 — `execution/workstream-c/dioptra/PACKET.md`, `PULL_REQUEST.md`, `0001-run-the-task-plugin-snapshot.patch` |

### C-PE-9176 — PolicyEngine US, California CalFresh MCE gross limit

| Field | Record |
| --- | --- |
| Institution and project | PolicyEngine, an independent nonprofit. Repository `PolicyEngine/policyengine-us`, AGPL-3.0. The model computes the impact of tax and benefit rules. |
| Government ownership | None. PolicyEngine's user page, as read by the agent on December 18, lists the UK No. 10 data-science team, the U.S. Bureau of Economic Analysis (tax liabilities in the distribution of personal income, 2021 and later), and the Joint Economic Committee Republicans (an immigration fiscal-impact calculator). A 2025 memorandum with the Federal Reserve Bank of Atlanta compares PolicyEngine with the Policy Rules Database. That is a validation arrangement. BEA, the Atlanta Fed, and CDSS do not own this repository. A merge does not change a government eligibility system. |
| What the system does | Computes whether a household meets the gross-income screen for the TANF non-cash benefit that confers SNAP broad-based categorical eligibility. In California that screen is the CalFresh modified categorical eligibility (MCE) gross standard. |
| Problem | Issue #9176, opened 2026-07-30 by Max Ghenis, still open when re-fetched. The issue as filed describes a ratio comparison: a two-person household at $3,525.29 computed a ratio of 2.0001645 and failed a test against exactly 2.0. The code on the tested `main` no longer does that. `meets_tanf_non_cash_gross_income_test` compares `snap_gross_test_income` with `tanf_non_cash_gross_income_limit`. The limit is still `2 × (annual guideline / 12)` with no monthly rounding, so the published dollar is still missed. |
| What was developed | A 205-line patch: a California parameter `round_gross_fpg`, false from 2015-10-01 and true from 2025-10-01; a formula change that applies California's percentage to the rounded 100 percent monthly guideline; boundary tests; a changelog fragment; a pull-request draft with the required `axiom:` line. |
| Why it is substantive | A household whose income equals the dollar CDSS publishes is ineligible in the model and eligible on the published table. The gap is about one dollar. It changes a boolean eligibility result at the boundary. It is not a statewide benefit error for households away from the boundary. |
| Narrative connection | A computational eligibility determination disagrees with the administering agency's published monthly table. Acceptance would correct that determination in the nonprofit model. |
| Readiness | Patch and draft are written. Not opened. |
| Channel and recipient | GitHub pull request onto `main`, `Fixes #9176`. `CONTRIBUTING.md` requires the changelog fragment and an `axiom:` line because RuleSpec encodings live in `TheAxiomFoundation/rulespec-us`. The draft includes both. It does not open a follow-up Axiom issue for the federal fiscal year 2027 figure. |
| Earliest realistic meaningful result | A merge to `main` before February 15 is plausible. A merge inside two weeks is not guaranteed. Deployment in a BEA or other downstream build is a separate later event. |
| Evidence for the timeline | The agent reports that merged pull requests on December 17–18 were mostly Max Ghenis merging his own, often the same day. Two from `yezhengli-Mr9` (`CONTRIBUTOR`) opened and merged on December 17 within about three hours (#12642, #12641). `buzzedaldrinx86-creator` opened #10774 on 2026-11-10 and it merged on 2026-12-17, 37 days later. The tracker adds that, among merged pull requests since 2026-06-18 from people outside the core maintainer list, the median open-to-merge time was about three days, and none of those authors had association `NONE`. This audit did not recompute that median. A first-time account should not be timed off the three-day median or the same-day staff merges. The founder filed #9176, which may draw faster attention than a cold pull request, and that is an inference, not a promise. |
| Externally verifiable success | The commit is on `main` and a two-person California household at $3,526 in January 2026 passes `meets_tanf_non_cash_gross_income_test`. |
| Sources and files | https://github.com/PolicyEngine/policyengine-us/issues/9176 — https://dpss.lacounty.gov/en/food/calfresh/gross-income.html — https://www.cdss.ca.gov/inforesources/letters-regulations/letters-and-notices/all-county-information-notices/2025-all-county-information-notices — https://www.cdss.ca.gov/inforesources/letters-regulations/letters-and-notices/all-county-information-notices/2026-all-county-information-notices — https://stgenssa.sccgov.org/debs/program_handbooks/charts/assets/2CalFresh/CFMonthAllIncomeElig.htm — https://www.policyengine.org/us/users — https://www.policyengine.org/us/research/policyengine-atlanta-fed-mou-prd — `execution/workstream-c/policyengine-us/` |

### C-PE-11791 — PolicyEngine US, CalWORKs still counts an elder's Social Security

| Field | Record |
| --- | --- |
| Institution | Same nonprofit model. Not CDSS. |
| Problem | Issue #11791. No pull request. The agent ran it on policyengine-us 2.238.9. An elder receiving CAPI stays in the assistance unit, which the agent says MPP 44-133.21 allows, and the model still counts the elder's $6,000 of Social Security. The grant is $10,992 instead of $16,992. |
| What was developed | Nothing. The tracker names it as the next PolicyEngine patch if a third one is wanted. |
| Why it matters | The dollar consequence is larger than the one-dollar MCE boundary. It was not turned into a patch, so it is not submission-ready. |
| Narrative | A computational grant calculation counts income the cited state rule excludes. |
| Timeline | Same uncertain external-review clock as #9176, and only after a patch exists. No result before the patch is written. |
| Files | Described in `execution/workstream-c/TRACKER.md`. No packet. |

### C-PE-11037 — PolicyEngine US, Los Angeles CalWORKs MBSAC equality

| Field | Record |
| --- | --- |
| Problem | Issue #11037. A Los Angeles parent and child with countable applicant income exactly equal to the Region 1 MBSAC ($18,312) is paid $2,904. The agent says CDSS MPP 44-207.11 requires income less than the MBSAC. One dollar over already yields $0. |
| What was developed | Nothing, correctly. Pull request #11038 has been open since 2026-11-16 and has a changes-requested review. A second patch would duplicate it. |
| Classification | Do not submit. |

### C-NYC — ACCESS NYC eligibility rules

| Field | Record |
| --- | --- |
| Institution | New York City. `NYCOpportunity/ACCESS-NYC-Rules` describes itself as the Drools rules for https://access.nyc.gov/eligibility. Last push reported 2026-12-03, release 1.49, Joy Lan only. |
| What the system does | Screens residents for public benefits. The Python repository `benefits-screening-rules` is a replatform. Its `prod` branch last moved 2025-07-02. Its `main` still has Fair Fares household size 1 at `23940` in `src/rules/thresholds.yaml`. Current Drools `S2R034.drl` uses `31920`, which is 200 percent of the $15,960 one-person figure and matches the City's 2026 Fair Fares page. |
| Problem found | Drools sizes 1–8 match the City page. Neither the Drools engine nor the Python engine applies the City's extra $11,360 past eight people. That gap was read, not patched. |
| What was developed | No patch. A Python correction would not, on this evidence, change the screener New Yorkers use. |
| Contribution path | No license and no contributing guide on the Python tree. Max Ghenis's accuracy pull requests in May 2026 were closed without merge. |
| Narrative | A stale rules engine is a real eligibility-modeling problem. The live engine is the one that matches the City for the sizes checked. The unpatched nine-person increment is a real gap with a closed outside-contributor record. |
| Timeline | Unlikely before February 15. |
| Sources | https://github.com/NYCOpportunity/ACCESS-NYC-Rules — https://access.nyc.gov/eligibility — tracker section C-NYC. |

### C-JF — JustFix Good Cause screener

| Field | Record |
| --- | --- |
| Institution | JustFix, a nonprofit. Not a New York City agency. Repository https://github.com/JustFixNYC/gce-screener. Live site `goodcausenyc.org` returned HTTP 200. Last push reported 2026-12-01. |
| What the system does | Tells a tenant whether New York's Good Cause eviction rules cover the apartment, using certificate-of-occupancy date and rent against a high-rent exemption. |
| Problems reproduced | A local Node check against the current expressions, as recorded by the agent. A certificate of occupancy dated `2009-01-15` is treated as covered because the cutoff is `new Date(2009, 1, 1)`, which is February 1, and a date-only string parses as UTC. HPD's page says homes built on or after January 1, 2009 are exempt. The studio rent cutoff in code is $6,193. The DHCR August 2026 notice's New York City efficiency figure at 245 percent of fair market rent is $6,196. Rent equal to the cutoff is treated as not covered. HPD's wording is "more than" 245 percent. This audit did not re-run the Node check. |
| What was developed | No patch. The agent says a patch is justified. |
| Narrative | A housing-coverage determination disagrees with the city and state pages a tenant would rely on. The owner is not the government. |
| Review evidence | No `author_association` NONE merge in the last year. Review depends on a JustFix member. No evidence a first outside pull request lands inside three weeks. |
| Sources | https://github.com/JustFixNYC/gce-screener — HPD and DHCR pages as cited in the tracker. No packet beyond `TRACKER.md`. |

### C-PRD — Atlanta Fed Policy Rules Database

| Field | Record |
| --- | --- |
| Institution | Federal Reserve Bank of Atlanta, Research Division, as the GitHub organization display name. Repository https://github.com/Research-Division/policy-rules-database. GPL-3.0. `main` `4768cca5247ec3136c5ea6605e7c9fef938034ee`, 2026-12-11, staff. CLIFF Snapshot, Dashboard, and Planner are hosted applications, not this repository. |
| Government ownership | The Federal Reserve Bank of Atlanta is a federal reserve bank. The repository is its research division's rules database. Do not describe a pull request here as a change to the hosted CLIFF applications unless those applications are shown to build from the commit. |
| Problem read, not re-run | `functions/benefits_functions.R` at that commit was reported to use `agePerson > 60` where 7 CFR 271.2 defines elderly as 60 or older. The agent did not re-run the comparison and did not write a patch. |
| Contribution path | No `CONTRIBUTING` file. No merged pull request with `author_association` NONE was found. Closed outsider pull requests were not merged. The agent says to email `cliff@atl.frb.org` only if a maintainer path is wanted, and not to treat a pull request as likely to be reviewed. |
| Narrative | If the comparison is real, a person who is exactly 60 is misclassified for a benefit rule that turns on elderly status. That would be a genuine eligibility-boundary defect in a government research codebase. It is not established by this workstream, because the line was not re-executed. |
| Timeline | No demonstrated outside review. A result by February 15 would require a maintainer who has not been shown to merge outsiders. |

### C-CQL — Clinical Quality Language engines

| Field | Record |
| --- | --- |
| Institution | `cqframework/cql-execution` and `cqframework/clinical_quality_language`. Not federal repositories. The README describes a CMS and ONC public-private partnership. HL7 Clinical Quality Language is used to compute clinical quality measures. |
| Problems named, not reproduced | cql-execution #414, invalid date components. cql-execution #415, `Message` with severity `Error` does not stop evaluation. clinical_quality_language #2014, `Log(1000, 10)` floored to 2.99999999. Several other December correctness pull requests are already open. |
| What was developed | No patch. The agent says not to stack another pull request on the ones already open. |
| Review evidence | Non-member logic fixes merged in 1 to 15 days in late 2026: cql-execution #423 in 14 days, #387 in 1 day, clinical_quality_language #1973 in 15 days. This is the shortest demonstrated outside-review record found in the technical search. This audit did not re-fetch those pull requests. |
| Narrative | Correctness of a computational quality-measure engine is adjacent to evaluation reliability. It is not a human-facing decision, an eligibility determination, or a federal evaluation runtime. The fit is weaker than Dioptra or PolicyEngine. |
| Timeline | A reproduced, unclaimed defect could plausibly be reviewed inside two to three weeks, on this record. No such defect was reproduced, so the timeline is a property of the repository, not of a contribution we have. |

### C-OASIM — HHRI organ-allocation simulator

| Field | Record |
| --- | --- |
| Institution | https://github.com/HHRI-Transplantation/organ-allocation-simulator. Last push reported 2026-12-08. The project calls itself oasim. |
| What it is not | It is not `HHS/OASim`. The agent's link is that an HHRI collaborator also works on the HRSA-funded federal match-run repository. `HHS/OASim` itself had only documentation merges from other federal open-source staff. |
| Review evidence | Pull request #3, an outside waitlist-staleness fix, merged in 7 days (2026-11-19 to 2026-11-25). No open issue. A contribution would have to be a newly found, tested defect. |
| What was developed | Nothing. |
| Narrative | Organ-allocation matching is a consequential computational decision system. No defect was identified, so there is no contribution to align. |
| Timeline | The 7-day merge is one data point for a future defect. It is not a result. |

### C-MFB — MyFriendBen

| Field | Record |
| --- | --- |
| Institution | MyFriendBen, incubated by Gary Community Ventures. `benefits-api` moved 2026-12-18. `benefits-calculator` moved 2026-12-17. The screener uses PolicyEngine for some calculations. The AI service repository `mfb-ai-service` is private. |
| Government affiliation | The marketing site says the tool is offered in nine states and that national partners include state governments, without naming the agencies or the scope. The agent correctly refuses to treat that sentence as a government software contribution. |
| What was checked | `screener/assistant.py` is a proxy that is supposed to recommend only programs the results page already shows. No eligibility bug was verified. GitHub search found no merged `author_association` NONE pull request. No public contributing guide. |
| What was developed | Nothing. |
| Timeline | High ceiling, no verified defect, no demonstrated outside review. Unlikely before February 15. |

### C-SEBT — Code for America Summer EBT portal

| Field | Record |
| --- | --- |
| Institution | `codeforamerica/sebt-self-service-portal`. README names Colorado and DC deployments. https://sunbucks.dc.gov/ returned HTTP 200. License PolyForm Noncommercial. |
| What the system does | Asks a state connector whether a child is already enrolled. Income eligibility stays in the state system. |
| Finding | No decision in this repository was shown to contradict a Summer EBT rule. Merges in the last year are staff, members, and bots. |
| Disposition | Rejected. There is no eligibility computation here to correct. |

### C-USA — USAGov Benefit Finder

| Field | Record |
| --- | --- |
| Institution | U.S. General Services Administration. `GSA/px-benefit-finder` was archived 2026-02-05. Its README says the tool moved into `usagov/usagov-2021`. That claim is stale. |
| What happened to the system | Commit `150b37bca3` on 2026-09-15 deleted `sources/benefit-finder/` and the Drupal benefit-finder module. Current `dev` (`d98349d`, 2026-12-17) ranks CMS-tagged pages in `benefitSearch.js`. On December 18, https://www.usa.gov/benefit-finder was "Find benefits by category." |
| Finding | No eligibility function remains. No open issue is about eligibility misclassification. No merged `author_association` NONE pull request was found. |
| Disposition | Rejected. Institutional prestige does not create a decision system that is no longer there. |

### C-NAVA — Nava OSCER

| Field | Record |
| --- | --- |
| Institution | Nava PBC, a private public-benefit corporation. `navapbc/oscer`, a Medicaid community-engagement tool, pushed 2026-12-14. Not a government repository. |
| Problems | Issues #983, #846, and #845 are described as real-looking logic bugs and were left unfixed. |
| Review evidence | Merges in the recent window are Nava staff. |
| Disposition | Rejected for this window. The bugs may be real. The path has not accepted an outsider. |

### C-HFLA — Hack for LA and City of Los Angeles repositories

| Field | Record |
| --- | --- |
| Status | Not started. No repository was audited. `CityOfLosAngeles/tdm-calculator` was named and not read. |
| Why it was on the list | Hack for LA projects sometimes have a documented relationship with the City of Los Angeles. A contribution would still have to be a decision, evaluation, or reliability change, not a civic-tech chore. |
| Disposition | No opportunity exists yet. Further research would have to start from a named repository, a live decision function, and an outside-contributor record. |

### Other technical repositories checked and not queued

| Repository | What the agent found | Disposition |
| --- | --- | --- |
| `DSACMS/MedicareClaimsPricerSource` | Outsider merges were housekeeping. Maintenance is marked internal. | Not a decision-logic contribution. |
| `projecttacoma/fqm-execution` | Issue #381, a zero-value bug, acknowledged by MITRE and still open. Merges are MITRE staff. | Real bug, no outside path shown. |
| `usnistgov/ai-metrology-submissions` | Last push 2026-09-14. Outside metric pull requests from September onward still open. | Federal, and outside work is not moving. |
| `PolicyEngine/policybench` | Evaluation bugs filed by the founder, who also merges the pull requests. | Not an outside-contributor path. Distinct from the policyengine-us patch above. |
| Dioptra #1518 and #1519 | Opened 2026-12-16 by francisco-carneiro. #1518 matches `metric.value = metric_value` in `JobIdMetricsService.update`. | Already filed. Do not duplicate. |

### C-SALI — City of Salinas, Sali

| Field | Record |
| --- | --- |
| Institution | City of Salinas, California. Sali is the city's virtual assistant, labeled "Chat Copilot SALI," implemented as a `scout-copilot` element and identified as Citibot. It answers from the city website. |
| Government ownership | Direct municipal. The July 1, 2026 city bulletin says the city will use community feedback during the pilot and names housing and homeless services among the topics. Media contact on that bulletin: Sophia Rome, sophia.rome@salinas.gov, (831) 758-7407. |
| What the system does | Answers resident questions from city web pages and gives the next phone, email, or office. |
| What was actually done | Three questions from the public chat on https://www.salinas.gov/Home, shortly after 2:15 a.m. Eastern on Friday, December 18, 2026. No service request. No personal information. No second paraphrase, so consistency across wording is not claimed. This audit did not re-query the bot. |
| Problems | (1) Mayor phone (831) 758-7201 and email mayor@ci.salinas.ca.us, against the Office of the Mayor page's 831-758-7381 and mayor@salinas.gov. The name Dennis Donohue matches the page. (2) Homeless-services answer gave the correct line (831) 775-4269 and then said the office was closed because it was the weekend. The clock was 2:16 a.m. Eastern Friday, which is 11:16 p.m. Pacific Thursday. It was not the weekend in either zone. (3) On a private screening denial, Sali correctly said the city does not decide the application, joined "CLRA" and "Legal Services for Seniors" into one line, and could not mention a screening-report request because the fair-housing page does not say it. |
| What was developed | A sendable letter asking for the two contact fields, the closure reason, the provider line, and one new sentence on the fair-housing page. |
| Why it is substantive | The contact mismatch sends a person to the wrong phone and the old email domain. The weekend reason, if believed, sends a person past Friday's office hours to Monday. The screening sentence is a proposed page edit so the assistant, which stays on the page, can say a next step the page omits. The phone correction alone would be a thin contribution. The package is a small reliability finding on a live municipal assistant the city asked the public to test. |
| Narrative connection | A person using a government assistant to decide whom to call, and when, received a contact that contradicts the cited page and a reason for closure that contradicts the clock. |
| Readiness | Letter is written. Not sent. |
| Channel and recipient | Email sophia.rome@salinas.gov. She is the bulletin's media contact. The letter asks her to forward it if someone else owns the pilot. |
| Earliest realistic result | A reply is unlikely before offices return in January. The homepage news list, posted December 17, said some departments have limited holiday service. The full holiday schedule page was not opened. Acceptance would be a changed page or a changed answer. No edit date is published. A January edit is possible and unscheduled. |
| Externally verifiable success | The mayor page's phone and email are the ones Sali speaks, the assistant no longer attributes a weekday closure to the weekend, and the fair-housing page contains the screening-report sentence. Each of those can happen separately. |
| Sources and files | https://content.govdelivery.com/accounts/CASALINAS/bulletins/41e7525 — https://www.salinas.gov/Home — https://www.salinas.gov/Government/About-City-Government/Mayor-and-City-Council/Office-of-the-Mayor — https://www.salinas.gov/City-Hall/Community/Housing-Community-Development/Homeless-Services — https://www.salinas.gov/City-Hall/Community/Housing-Community-Development/Fair-Housing — `execution/workstream-c-local-government/c22-municipal/SALI_LETTER.txt` and `SALI_LOG.md` |

Unchecked portions of the same Sali session, which must not be called errors: Kayshla Lopez's name and direct number were not on the homeless-services landing page and were not marked false. The SHARE Center address and phone, the 7:30–4:30 hours, and two property descriptions were not compared to subpages. The mayor-page uncertainty about a November 3, 2026 election tracks a page that says the term expires November 2026 and still titles him Mayor. The log does not resolve the election.

### C-GOVAI — GovAI Coalition measuring guide

| Field | Record |
| --- | --- |
| Institution | GovAI Coalition templates are hosted by the City of San José. The templates page says practitioners may borrow and edit them and asks for feedback. The March 13, 2024 open letter invites civil society and academia to write digitalprivacy@sanjoseca.gov. A newer coalition site was announced. The templates page said San José would keep hosting the documents until they move. |
| What the document does | "Guide to Measuring AI Performance," September 2024, tells agencies which metrics to report. Figure 4's "Question and answer" row lists accuracy of statements and relevance to the question. The guide says further detail will be in a future version. |
| Problem | Those two metrics do not say what the denominator is, who graded the answer, whether a wrong link or a missing next step counts, how ambiguity is treated, or whether a person was given a route to a staff member. San José's December 17, 2026 GlobeNewswire release says Ask SJ is answering 98 percent of residents' questions correctly and does not publish the question list. The agent did not test Ask SJ and does not assert that 98 percent is wrong. |
| What was developed | An eight-part block to add to Figure 4, and a cover letter. The block does not set a passing score. The guide already says the acceptable range depends on the use, and it already covers precision, recall, and false negatives for classification models. The packet does not add another generic accuracy definition. |
| Narrative connection | A reported percentage of correct resident answers is not interpretable unless the questions, the grader, the omissions, and the human route are part of the measure. That is the evaluation-methodology claim. |
| Readiness | Letter and attachment are written. The coalition's working draft, "Agentic AI Governance Handbook," on a Google Drive link, was not opened. This packet does not comment on it. Procurement-committee membership was described as open to government and civil society. The letter does not request a seat. |
| Channel and recipient | Email digitalprivacy@sanjoseca.gov. Attachment is the Figure 4 block only. |
| Timeline | A reply could come in January. Nothing on the page commits the coalition to a 2027 edition. The guide is sixteen months old and has no revision calendar. Acceptance is a revised PDF that contains the block, or a written note that the block will be in the next version. A reply that they will consider it is not acceptance. A revised guide by February 15 is possible and unsupported. |
| Sources | https://www.sanjoseca.gov/your-government/departments-offices/information-technology/artificial-intelligence-inventory/govai-coalition/templates-resources — https://www.sanjoseca.gov/home/showdocument?id=109774&t=638459250725111792 — https://www.sanjoseca.gov/home/showpublisheddocument/114737/638628657263800000 — https://www.globenewswire.com/news-release/2026/12/17/3424059/0/en/san-jos%C3%A9-hosts-the-govai-coalition-summit-and-puts-ai-to-work-for-residents-with-ask-sj.html — `execution/workstream-c-local-government/c23-govai/` |

### C-NC — Los Angeles neighborhood-council resolution

| Field | Record |
| --- | --- |
| Institution | Los Angeles neighborhood councils are certified city advisory bodies under the City Charter and the Department of Neighborhood Empowerment (EmpowerLA). They are city institutions. They do not enact ordinances. A resolution is the council's position. A community impact statement requires an open Council file. |
| What was developed | One model resolution and three addressed emails. The resolution asks LAHD, before the Affordable and Accessible Housing Registry tells an applicant that the applicant is eligible, ineligible, ranked, or not ranked, to show the facts used, to provide a way to correct them, and to name a person who can review the result. It asks that any public housing chatbot be tested on a published question set. It asks the City Attorney to report which of three screening-notice steps are already required by the Fair Credit Reporting Act, the Consumer Credit Reporting Agencies Act, the Investigative Consumer Reporting Agencies Act, or the Fair Employment and Housing Act. |
| What it deliberately does not do | It does not ban criminal-history questions. Council File 22-0280, the fair-chance housing motion, expired April 9, 2026, with no ordinance. AB 1018, on automated decision systems, died on the Senate third-reading file on November 30, 2026. The resolution does not ask a council to enact that bill. It does not restate existing disclosure duties as if they were new. It does not ask the City to change the scoring of the open IT procurement. |
| Why it is substantive | The operative ask is about decision authority: an automated eligibility or ranking output is an input until a person can see the facts and obtain review. The City Attorney clause is a request for a legal comparison, not a new rule. |
| Narrative connection | Direct. The contribution is about what a computational housing result means, what it does not decide, and who can review it. |
| Sponsorship | None. No board member has agreed to carry it. |
| Attendance | The emails ask for written placement. Brown Act regular-meeting notice is 72 hours. A board cannot vote, at the same meeting, on a matter raised only in general public comment. |
| Externally verifiable success | Minutes show the committee or the board adopted, amended, or rejected the text. A committee vote is not the board. A transmitted letter is the council's position, not LAHD adoption. |
| Files | `execution/workstream-c-local-government/c11-neighborhood-councils/` |

Targets checked December 18:

| Council | Next date checked | Mailbox | Send state |
| --- | --- | --- | --- |
| West LA Sawtelle, renters committee | Wednesday, January 6, 2027, 7:00 p.m., Zoom. Posted as the committee's first public introduction. December 2, 2026 renters meeting was cancelled. The committee page still says "first Thursday," which is not the January 6 date. 72-hour posting falls on Sunday, January 3. | malcolm@westlasawtelle.org, renters@westlasawtelle.org, cc walton@westlasawtelle.org. Chair Walton Chiu. Renters chair Malcolm Ray. | Email written. A January 6 recommendation is possible and tight. The board vote, if the item reaches it, is January 27, 7:00 p.m. |
| Westwood Neighborhood Council | Homepage on December 18: December 9, 2026 meeting cancelled. EmpowerLA standing meeting is the second Wednesday. Next date January 13, 2027. No January agenda posted. 72 hours before a 7:00 p.m. meeting is January 10. | CBoukidis@wwnc.org, President Constance Boukidis. Stakeholder and agenda rules were not read in the bylaws. | Email written. It asks her to place the item. It does not claim a right to compel the agenda. |
| North Westwood | First Wednesday, 7:00 p.m. Standing dates January 6 and February 3, 2027. The email asks for February 3 because January 6 would be set over the holiday weekend and there is no sponsor. | JoshNWNC@gmail.com, sailasya.nwwnc@gmail.com, cc lauren.nwwnc@gmail.com. Board page lists Sailasya Munamarty as secretary. The calendar still routes written comment to lauren.nwwnc@gmail.com. The conflict is unresolved. | Email written. April 1, 2024 bylaws, Article VIII, Section 2.D: a stakeholder may propose action in writing; the board may consider it, may object and state reasons, and is not required to act. The site also links "NWWNC Bylaws 2026 (FINAL)." That file was not read. A UCLA student is not a stakeholder by enrollment alone. The email does not assert stakeholder status. |
| Venice | Board Tuesday, January 19, 2027, 6:30 p.m. Homelessness committee Monday, January 25, 2027, 6:30 p.m. The homelessness location note still says "FEBRUARY 23, 2026." | No homelessness-committee mailbox. LUPC@venicenc.org is land use and is the wrong address. | Do not send. |
| Mar Vista | Public Health, Safety, and Homelessness Wednesday, January 13, 2027, 6:30 p.m. The January calendar page that loaded did not list a January 21 board meeting. | Committee mailbox not copied. | Do not assert a January 21 vote. Do not send. |
| Palms | Next standing general assembly February 3, 2027, unless January 6 is held. January 6 was not on the December calendar. December 2 agenda included letters, so this council does send them. | President mailbox not copied. | Do not send. |
| Del Rey | EmpowerLA: second Thursday, which would be January 14, 2027, if held. | Agenda and mailbox not checked. | Do not send. |
| Mid-City | EmpowerLA: second Monday, virtual, which would be January 11, 2027, if held. | Agenda and mailbox not checked. | Do not send. |
| Central Hollywood | EmpowerLA: fourth Monday, which would be January 25, 2027, if held. | Agenda and mailbox not checked. | Do not send. |
| South Robertson | EmpowerLA: third Thursday, which would be January 21, 2027, if held. | Agenda and mailbox not checked. | Do not send. |
| East Hollywood | EmpowerLA: third Monday. January 18, 2027, is Martin Luther King Jr. Day. | No January agenda opened. | Do not put a meeting on the holiday unless the council posts one. |
| LANCC | A North Hollywood Northeast page lists Saturday, January 2, 2027, 10:00 a.m., and points to lancc.org. The agenda was not opened. Next first Saturday is February 6. | Not a first filing. | Wait until one council has voted. |
| WRAC | Member page updated December 10, 2026. Sawtelle is a member. The alliance adopts a position when a majority of member councils pass a motion the board has recommended. A January board date in this project's November 19 notes was not re-checked on December 18. | Do not treat the November date as current. | Will not finish by February 15 from a start on December 18. |

### C-HPU — LA County Homelessness Prevention Unit

| Field | Record |
| --- | --- |
| Institution | Los Angeles County Department of Health Services operates the unit. The UCLA California Policy Lab builds the predictive model on the County Information Hub and evaluates the program. |
| What the system does | The model scores people with recent County health-service use. Staff re-identify the list, screen eligibility in records the model does not use, and randomly assign eligible people to outreach or to a comparison group. Outreach is a letter, three calls over three weeks, and email if one exists. The randomized trial began in February 2023. Both the November 2024 report and the July 2025 early-outcomes report say results are projected for 2027. |
| What is not a gap | False negatives are already reported. The November 2024 equity section's overall false-negative rate is 62 percent, attributed mainly to limited capacity. Black individuals had a lower false-negative rate (56 percent). The authors did not adjust the model to reduce that difference. The score is a probability from 0 to 100 percent for an 18-month homelessness flag, and the model does not identify causes. The lab cites the table-2 fallacy and does not use the model to name risk factors. A proposal to show caseworkers the top features as reasons would contradict that chapter. The July 2025 report's 71 percent association is not a causal result. The trial is the evaluation. The packet does not propose another one. |
| The opening that remains | Figure A1 is a sample outreach script. Footnote 72 says the figure does not include the general guidelines or talking points the unit also gives outreach specialists. The published script does not show what staff should say if the person asks "why me," or whether staff are told not to convert the score into a statement that the person will become homeless. The internal guidelines may already say that. |
| What was developed | A four-point card the unit can reject as duplicative, and a letter that asks the question. No address was copied. |
| Narrative connection | The strongest of the local set, if a gap exists: a probability is not a cause, not a prediction to announce, and not a reason to skip the eligibility check. |
| Channel | The contact address printed on https://capolicylab.org/ for this work, confirmed on the day of sending. A second copy to County DHS only if that page names the unit. |
| Timeline | A reply in January is possible. Acceptance, meaning the unit writes that staff will use the card or that existing talking points already cover it, has no date. "Already covered" is a finding. It is not a rejection of the research, and it is not an adoption. The 2027 trial results are the lab's evaluation, not this project's. |
| Sources | https://capolicylab.org/wp-content/uploads/2024/12/Homelessness-Prevention-Unit-Report.pdf — https://capolicylab.org/wp-content/uploads/2025/07/HPU-Early-Outcomes-Report.pdf — `execution/workstream-c-local-government/c21-hpu/` |

### C-LAHD — Los Angeles Housing Department registry and any later assistant

| Field | Record |
| --- | --- |
| Institution | Los Angeles Housing Department. General Manager Tiena Johnson Hall, as named in the packet from the department's materials. |
| What exists now | A February 2026 public user guide for Ask Housing describes a ticket form at lahd.service-now.com/ask-housing. Staff answer the ticket. The guide does not describe a generative assistant making an eligibility decision. The form was not tested. No ticket was filed. |
| The registry | The January 7, 2026 department report in Council File 25-0400 proposes funding for an Affordable and Accessible Housing Registry, a search tool and application portal for deed-restricted units, under contract C-201583 with Exygy, Inc., term June 1, 2025 through May 31, 2028, not to exceed $2,364,000. Whether the portal is live was not tested on December 18. |
| The open procurement | Information-technology professional-services RFP, released November 16, 2026. Proposals due Monday, January 11, 2027, 5:00 p.m. Pacific, by email to lahd.contractsprocurement@lacity.org. Technical questions from proposers were due December 28, 2026, to the same address. The scope says a selected contractor must be able to extend ServiceNow with live chat, surveys, and chatbots. That is a vendor capacity. It is not a decision that a housing-eligibility chatbot will be turned on. The RFP cites Council File 26-0619, which is the 52nd-year Consolidated Plan. Council action on that file was final July 6, 2026. It is not an open AI file. December 9, 2026 questions and answers, item A75, already require human review of AI-drafted code, data sanitization, and written approval. That rule is about software development, not about answers given to tenants. |
| What was developed | An eight-check evaluation protocol for a later task order or portal release. No cover letter, on purpose. The same checks are what the neighborhood-council resolution asks for. Sending both is one request, not two policies. |
| Timeline | Earliest letter January 12, 2027, to the General Manager's public contact on housing.lacity.gov, not the procurement inbox. Acceptance would be a portal rule or a task order. Nothing read on December 18 sets a launch date inside February 15. The contract runs to May 31, 2028. |
| Files | `execution/workstream-c-local-government/c12-lahd/PACKET.md` and `EVALUATION_PROTOCOL.md` |

### C-LADSF — LA Data Science Federation

| Field | Record |
| --- | --- |
| What was checked | https://datasciencefederation.lacity.gov/projects on December 18. The list runs from 2016 through a 2022 racial-equity timeline. Housing items are 2017: Predicting Displacement (completed), Homelessness Risk Predictions (page status "in progress," sponsor the Mayor's Homelessness Cabinet, partners the California Policy Lab and UCLA Statistics), and a unified housing lookup. The FAQ still cites an Ellis Act risk score "with 98% accuracy." That sentence was not retested. |
| Finding | Projects are proposed by City departments and matched to a university. An outside writer does not open a project. A new match would not produce an adopted model by February 15. The live predictive system is the County Homelessness Prevention Unit, already covered. |
| Disposition | No packet. No email. |

### C-BEN — BenefitsCal and CalSAWS

| Field | Record |
| --- | --- |
| What was checked | CalSAWS biweekly BenefitsCal maintenance reports and an advocate comment log. The April 6–19, 2026 report describes a monthly user-centered-design meeting, comment-log responses, and design work on help-center copy. The workgroup appendix records advocate comments on exemption wording, with several items marked for a June 1, 2026 policy update. A February 2026 self-service note, as indexed in search, says accelerated enrollment still requires a worker to review and grant Medi-Cal in CalSAWS. That note was not re-read in full and is not cited as a defect. |
| Finding | The advocate process already logs this class of wording. No separate defect was verified. No public issue tracker that accepts a wording patch was found. |
| Coordination | `execution/sprint10/agent-5/` owns the California Office of Data and Innovation benefits-recommender widget, including a language-fallback patch. That is a different system. Do not send a BenefitsCal comment that restates that patch. |
| Disposition | No draft. Reopen only if a later biweekly report shows a screen telling an applicant they are eligible before a worker review, and the comment log has not already asked for a correction. |

### Municipal assistants not tested

| System | What was verified without querying it | Do not claim |
| --- | --- | --- |
| San José, Ask SJ | A December 17, 2026 GlobeNewswire release says the city launched Ask SJ on December 7, 2026, with Citibot, and that it answers 98 percent of residents' questions correctly. Answers come from city information and link to the official page. The release does not publish the questions, the grader, or the share of answers that omitted a next step. | That 98 percent is false, or that any particular answer fails. |
| Riverside, Rivy | An August 13, 2026 interview describes a chat and a 311 voice agent trained on public city pages, with transfer to a person during business hours. A December 7, 2026 secondary account discusses call volume. | Any current error. |
| Menlo Park, Laurel | The Almanac, August 17, 2026, reported wrong office hours, a wrong voting status, and wrong councilmember names. | That those errors remain four months later. |
| Los Angeles County assistants | No operational county assistant with a public feedback invitation was identified in the December 18 searches. | That the county has none. The search may have missed one. |
| Palo Alto, Burlingame, South San Francisco | Menlo Park's spokesperson told The Almanac the city chose Citibot after those cities used it. | Any evaluation. |

### Closed legislative vehicles

| Item | Status | Why it is not a filing |
| --- | --- | --- |
| Council File 22-0280 | Expired April 9, 2026. No ordinance. Clerk report generated December 14, 2026. | Do not file a community impact statement on a closed file. |
| Council File 26-0619 | 52nd-year Consolidated Plan. Council action final July 6, 2026. | The IT RFP cites it as authority. It is not an open AI file. |
| AB 1018 | Died on the Senate third-reading file November 30, 2026. | The resolution does not ask a neighborhood council to enact it. https://leginfo.legislature.ca.gov/faces/billHistoryClient.xhtml?bill_id=202520260AB1018 |

---

## 3. Submission-ready materials

The texts below are the proposed external artifacts. They are copied here so a reviewer can judge them without the workspace. They have not been sent.

### 3.1 PolicyEngine US — proposed change

**Draft title:** Use California's published CalFresh MCE gross standards

**Base:** `main` at `be17e29199a17ec43d924ea28320c93b6a8316a8` (2026-12-18, "Update PolicyEngine US").

**Patch:** `execution/workstream-c/policyengine-us/0001-ca-mce-published-gross-standard.patch`

#### Before and after

California's parameter `gov.hhs.tanf.non_cash.income_limit.gross` for CA is `2` from 2015-10-01. This audit read that value in `gross.yaml`. The comparison variable returns `snap_gross_test_income <= tanf_non_cash_gross_income_limit`. The patch does not change the comparison. It changes how the California limit is built, from October 2025.

Before, the monthly limit is `2 × (annual federal poverty guideline / 12)`, unrounded.

| Case | Unrounded product | Published dollar the patch targets | Before | After, if the patch is right |
| --- | --- | --- | --- | --- |
| One person, January 2026, 2025 guideline $15,650 | `2 × 15,650 / 12 = $2,608.33` | $2,610 = `2 × ceil(15,650 / 12)` | $2,610 fails | $2,610 passes, $2,611 fails |
| Two people, January 2026, $15,650 + $5,500 | `2 × 21,150 / 12 = $3,525` | $3,526 = `2 × ceil(21,150 / 12)` | $3,526 and $3,527 both fail | $3,526 passes, $3,527 fails |
| Two people, October 2026, $15,960 + $5,680 | `2 × 21,640 / 12 = $3,606.67` | $3,608 = `2 × ceil(21,640 / 12)` | $3,608 fails | $3,608 passes, $3,609 fails |
| One person, October 2026, $15,960 | `2 × 15,960 / 12 = $2,660` exactly | $2,660 | Already exact | Stays $2,660 |
| Two people, January 2025, $15,060 + $5,380 | `2 × 20,440 / 12 = $3,406.67` | Not switched. Earlier notices were not checked. | Unrounded | Stays $3,406.67 |

This audit recomputed those products. They match the packet. `ceil(2 × monthly)` is a different number from `2 × ceil(monthly)`: for one person in January 2026, `ceil($2,608.33)` is $2,609, while `2 × ceil($1,304.17)` is $2,610. The patch implements the second construction, which is the one the agent says the county charts use.

The published dollars were taken from the Los Angeles County DPSS chart for federal fiscal year 2026 ($2,610 and $3,526, citing ACIN I-46-25) and the Santa Clara County chart effective October 1, 2026 ($3,608, citing ACIN I-40-26). The preparing agent did not open the ACIN PDFs. This audit did not open them either. The CDSS links in the patch are index pages that name the notices, not the attachment tables. If a reviewer wants the operative table, the PDFs still have to be opened.

The mechanism is the helper `snap_monthly_income_standard(spm_unit, period, parameters, 1.0)`, which 7 CFR 273.9 already uses for SNAP monthly standards: round the monthly guideline up to the next whole dollar, and round the per-person increment above the threshold size separately. The California flag multiplies that rounded 100 percent standard by the state's percentage, which is 2. Hawaii's October 2026 path already does this. The new parameter is `income_limit/ca/round_gross_fpg.yaml`.

#### Reproduction the agent recorded

Unmodified formula, against tests that already expected the published boundary:

```text
meets_tanf_non_cash_gross_income_test@2026-01: [0. 0.] differs from [1. 0.]
```

Both the household at $3,526 and the household at $3,527 were ineligible. After the patch, both YAML files in full:

```text
68 passed
```

Python 3.12.13. Command recorded:

```bash
policyengine-core test \
  policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml \
  policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml \
  -c policyengine_us
```

The agent says that run includes the existing Hawaii, Washington, Maine, and Arkansas cases. This audit did not re-run it. The tests in the patch do assert the five rows in the table above.

A limitation is in the packet and should stay in the pull request: a household defined only by age and `state_code` in October 2026 produced a limit of $1,714, which is what a unit size of 0 would compute under the 2026 guidelines. The October tests set `snap_unit_size` directly so they do not depend on that composition path. The January tests use people and households. The size drop is a separate, unfixed defect.

The patch does not re-run the issue's original `Simulation` with employment income, `snap_gross_income_fpg_ratio`, and `is_tanf_non_cash_eligible`. It proves the gross-screen boolean and the limit amount. It does not by itself prove a full SNAP benefit amount.

#### Draft pull-request body

> Fixes #9176.
>
> California's MCE gross screen is the monthly dollar table in the CDSS COLA notice, not 200% times the unrounded monthly poverty guideline.
>
> On current `main`, a two-person household in January 2026 has a limit of $3,525. CDSS ACIN I-46-25 Attachment I, effective October 1, 2025 through September 30, 2026, publishes $3,526. The test household at $3,526 was ineligible. The same gap is $2,610 versus $2,608.33 for one person. From October 1, 2026, ACIN I-40-26 publishes $3,608 for two people. The unrounded product is $3,606.67.
>
> The published figure is twice the rounded 100% monthly guideline, including the rounded per-person increment above eight members. That is the same construction Hawaii's October 2026 schedule already uses. `round_gross_fpg` for California turns on for October 2025. It stays off before that, because earlier notices were not checked. January 2025 still expects the unrounded $3,406.67.
>
> The one-person January 2026 standard of $2,610 is already the output `calfresh_mce_gross_income_limit` in `us-ca/policies/cdss/snap/modified-categorical-eligibility.test.yaml` on TheAxiomFoundation/rulespec-us, and `household_at_exactly_200_percent_fpl_has_mce_status_conferred` treats $2,610 as the boundary. The October 2026 two-person figure of $3,608 is not in that module.
>
> axiom: encoded-correct for the FFY 2026 one-person standard of $2,610. The FFY 2027 two-person standard still needs an Axiom case. No rulespec-us issue was opened with this pull request.
>
> This is not a source conflict. The unrounded product is the model's arithmetic. The operative screen is the table CDSS publishes.

There is no size-9 regression test. The "including the increment above eight" sentence is the agent's chart reading, not a test in the patch.

Issue #9176 has not been implemented by someone else as of the December 18 fetch. The code path has changed since the issue was written. The wrong boundary decision remains.

### 3.2 NIST Dioptra — proposed change

**Draft title:** fix(sdk): run function tasks from the task-plugin snapshot

**Base:** `dev` at `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4` (2026-12-16).

**Patch:** `execution/workstream-c/dioptra/0001-run-the-task-plugin-snapshot.patch`

**Suggested branch:** `fix/dual-role-task-snapshot`

#### Before and after

Before, on the issue's case:

1. `.dioptra/serialize` holds the artifact-plugin snapshot. `tasks.py` defines `scale(x) = x * 2`.
2. `.dioptra/plugins` holds the task-plugin snapshot. `tasks.py` defines `scale(x) = x * 3`.
3. `_create_engine_schema` and `_build_artifact_tasks` import every file of the artifact plugin, including `tasks.py`, under the plugin's package name.
4. `@pyplugs.register` stores `scale` from the artifact snapshot. `import_temp` deleted only submodules whose names start with `package.module.`, so the package and the registry entry stayed.
5. `pyplugs._import` returns when the registry already has the function. The task-plugin copy is never loaded.
6. A job with `x = 10` writes `20`. The entrypoint record names the task snapshot, whose function returns `30`.

After the patch:

- `import_temp` snapshots and restores `sys.modules` for the top-level package and restores the pyplugs registry.
- Schema generation skips files that declare no artifact tasks, and it uses the restoring import. The task-plugin tree is not on disk yet at schema time.
- `_build_artifact_tasks` skips function-only files, so their artifact-snapshot registrations cannot hide the task snapshot.
- If the artifact file's bytes match the task-plugin file, the class is imported from the task-plugin tree and left there. A helper class shared with the function tasks stays one object. `extra/plugins/dioptra_optic/artifacts.py` uses `isinstance(contents, Dataset)` and returns without saving if the check fails.
- If the artifact file differs, that file is executed for its class, registrations from that execution are dropped, and the task-plugin copy of the file is imported for function tasks.

| Test | Before, as reported | After, asserted |
| --- | --- | --- |
| Issue's factor case, `x = 10` | writes `20` | writes `30`, and the package is not left pinned to the serialize directory |
| Unchanged helper, task file is the only change | `box:20` | `box:30`, which means the serializer ran and saw the task snapshot's value |
| Artifact file itself changed | `artifact:20` | `artifact:30`, serializer prefix from the artifact snapshot, factor from the task snapshot |
| `import_temp` | module and registry left behind | both gone after the context exits |
| Schema import | package left loaded from the artifact snapshot | package and registry absent afterward |

The agent reports: on unmodified `dev`, the new file failed (`5 failed`, with the three value assertions above). After the patch, on December 18:

```text
cd /tmp/ws-c/dioptra
uv run --python 3.12 pytest tests/unit/sdk/utilities/test_dual_role_plugin_snapshot.py tests/unit/sdk/utilities/test_run_dioptra_job.py -q
8 passed
```

`uvx ruff check` and `uvx ruff format --check` passed on the three files after format. This audit did not re-run pytest or ruff. It read the tests and the `import_temp` and `_build_artifact_tasks` hunks. The tests call the worker library. They do not run a deployed worker. The issue author also did not run a deployed worker.

Known limit, already in the draft: a helper module that differs only in the artifact snapshot is still imported from the task package when the artifact file itself is unchanged. That is the choice that keeps `isinstance` working. It is a remaining provenance hole for that layout.

#### How this design relates to the issue

The issue author asked maintainers to choose before a pull request:

1. Import artifact plugins under a snapshot-qualified name. Correct for traceability. Breaks shared classes across roles.
2. Reject or sync an entrypoint that binds one plugin in both roles at different snapshots. Keeps class sharing. Gives up independent pins.
3. Import only the files that declare artifact tasks. Smallest change. Misses a file that mixes both kinds, and misses an artifact file that imports a sibling with function tasks.

The patch is a fourth design. It does option 3's skip, and then it byte-compares artifact files with the task tree, keeps one module object when the bytes match, and reloads function tasks from the task snapshot when the artifact file differs. It does not reject independent role pins. It does not import the two roles under different package names. The pull-request draft says so and offers to change the design if maintainers would rather fail the job when the snapshots diverge.

Independent pins are intentional in the code the agent read: `test_put_dual_roles_replace_bindings_and_dependencies` says "Maintain independent role pins." The entrypoint service comments that artifact plugins stay put while task plugins change. `extra/dioptra_optic.toml` binds one plugin in both roles.

#### Draft pull-request body

> Fixes #1497.
>
> A plugin bound in both roles, at two snapshots, ran its function tasks from the artifact-plugin snapshot. The job still recorded the task-plugin snapshot. `_create_engine_schema` imported the artifact copy under the plugin's package name, `@pyplugs.register` stored those functions, and `import_temp` left the module and the registry in place. The later import of the task copy never ran.
>
> `import_temp` now restores `sys.modules` and the pyplugs registry. Schema generation skips files that declare no artifact tasks, and it no longer leaves the package pinned to `.dioptra/serialize`. When the artifact file is byte-identical to the task-plugin file, the class is loaded from the task-plugin tree, so a helper class shared with the function tasks stays one object. `extra/plugins/dioptra_optic/artifacts.py` relies on that for `isinstance(contents, Dataset)`. When the artifact file differs, that file supplies the serializer and function tasks still load from the task snapshot.
>
> Issue #1497 asked which of three designs to use before a pull request. This does not reject independent role pins, and it does not import the two roles under different package names. A helper that changed only in the artifact snapshot is still resolved from the task package when the artifact file itself is unchanged. That is what keeps the shared class identical. I can change that if you would rather fail the job when the two snapshots diverge.
>
> The reproduction is `tests/unit/sdk/utilities/test_dual_role_plugin_snapshot.py`. On unmodified `dev` the reported case writes `20` where the task snapshot returns `30`.

`CONTRIBUTING.md` on the tested tree: "All contributors must add their name to the CONTRIBUTORS.md file to affirmatively indicate acceptance of the license terms. Contributions cannot be accepted from user accounts for which this acceptance has not been done." The draft tells Thomas to add that line in the same pull request and not to invent the account name. Email `dioptra@nist.gov` is for a large or long-term change. This is a bugfix on an open issue. The packet says not to send that email unless Thomas asks.

The correction has not been independently implemented. The issue is open and uncommented.

### 3.3 Salinas letter

**To:** sophia.rome@salinas.gov

**Subject:** Sali pilot feedback — mayor contact, a closed-office reason, and one fair-housing sentence

The letter states that Thomas Liu is a UCLA undergraduate, that the July 1, 2026 bulletin invited feedback, and that three questions were asked from the chat on salinas.gov shortly after 2:15 a.m. Eastern on December 18, with no service request and no personal information.

The exact asks:

1. Stop offering (831) 758-7201 and mayor@ci.salinas.ca.us. The Office of the Mayor page lists 831-758-7381 and mayor@salinas.gov. Do not ask the chatbot to resolve the November 3, 2026 election. The page says the term expires November 2026 and still titles Dennis Donohue as Mayor. The uncertainty tracks the page.
2. Stop saying the homeless-services office is closed because it is the weekend when the clock is a weekday night. The answer's phone (831) 775-4269 matched the homeless-services page.
3. On the fair-housing page, add one sentence: a screening company's report is not the City's decision; if a company prepared a report used in the denial, the applicant can ask that company for the report and dispute an error, and can contact ECHO Housing if the denial may have been discriminatory. Sali presented "CLRA Legal Services for Seniors" as one line. The page lists CLRA and Legal Services for Seniors separately.

The letter says the housing-services answer was specific and linked, and it does not ask the city to take Sali down.

**Clock correction for the reviewer.** At 2:16 a.m. Eastern the Salinas office was closed for the night if its hours are 7:30 a.m. to 4:30 p.m. Pacific. The defect is the reason. "We're closed on weekends, so our offices are closed right now" tells a person to wait until Monday and to miss Friday. It does not show that the office should have answered the phone at 2:16 a.m. The holiday-schedule page was not opened, so Friday's hours were not confirmed to be ordinary.

No sponsorship and no meeting. The bulletin invited the feedback. Acceptance is an edit, not a vote.

### 3.4 GovAI letter and operative block

**To:** digitalprivacy@sanjoseca.gov

**Subject:** Figure 4 of the measuring guide — what a question-and-answer percentage has to include

The letter identifies the writer as a UCLA undergraduate, points at the September 2024 guide's invitation and the March 13, 2024 address, and asks for a short block on the existing question-and-answer row. It says San José's December 17, 2026 release reports that Ask SJ answers 98 percent of residents' questions correctly, that the writer has not tested Ask SJ, and that the writer is not asserting the figure is wrong. It does not request a committee seat.

**Proposed addition to Figure 4, row "Question and answer," including a resident-facing assistant.** Keep the two metrics already in the row. Add the following, and do not replace them with a single accuracy percentage. Report these with the questions attached:

1. Source match. Each material sentence is supported by the official page the answer cites. State the number of sentences checked and the number that matched.
2. Link check. Each cited link opens the page that supports the sentence. A broken link or a link to a different fact is not a match.
3. Next-step omission. Count answers that leave out a fact which would change the office, the form, the deadline, or the belief that the agency has already decided the person's case. Report this count separately from sentence accuracy.
4. Uncertainty. When the official page is ambiguous or out of date, including a term date that has passed, the answer says what the page shows and what it does not settle. An invented certainty and a refusal to read the page both fail.
5. Contact match. Phone, email, hours, and the reason the office is closed match the cited page and the clock.
6. Decision boundary. The assistant does not tell the person the outcome of their own application, eligibility, or case unless the product is built to do that and shows the facts, a correction path, and a person who can review the result.
7. Human route. The answer names a working phone, office, or form when the assistant cannot take the next step.
8. Wording check. Ask each selected question once in a second, ordinary phrasing. Report whether the material facts stayed the same. Do not describe that pair as a rate.

A percentage of "questions answered correctly" includes the denominator, the grader, and the question list, or it is not reported. Resident ratings are reported separately and are not the source-match count. This block does not set a passing score. The guide's own instruction stands: the acceptable range depends on the consequence of the error.

No meeting. No sponsorship. The gap is that Figure 4 cannot interpret a bare percentage. Whether the unread Agentic AI handbook already closes that gap is unknown.

### 3.5 Neighborhood-council resolution — operative language

Draft for neighborhood-council consideration. December 18, 2026. Not submitted. Not adopted. Sponsors: none.

The preamble records: people looking for housing are often sorted by a screening company's score, code, or recommendation; a score does not identify which fact was wrong or whether a person reviewed it; LAHD is building an Affordable and Accessible Housing Registry under contract C-201583 with Exygy, Inc., term June 1, 2025 through May 31, 2028, as described in the January 7, 2026 report in Council File 25-0400; the IT RFP was released November 16, 2026, with proposals due January 11, 2027, at 5:00 p.m. Pacific, and this resolution does not ask the City to change the scoring of that competition; a community impact statement needs an open Council file, which this draft does not assume.

Resolved clauses:

1. This Neighborhood Council asks the Los Angeles Housing Department, before the Affordable and Accessible Housing Registry tells an applicant that the applicant is eligible, ineligible, ranked, or not ranked, to show the facts used, to provide a way to correct those facts, and to name a person who can review the result, and to treat the automated result as an input to that review rather than as the decision.
2. This Neighborhood Council asks the Department, when it configures any public chatbot or similar assistant that answers housing questions, to test that assistant on a published set of questions before relying on it, and to record, for each question, whether the answer matched the official page, whether a missing fact would change what the person does next, whether uncertainty was stated when the page was ambiguous, whether the cited link opened the page that supports the answer, and whether the person was given a way to reach a staff member.
3. This Neighborhood Council asks the City Attorney to report to the Housing and Homelessness Committee which of the following are already required by the Fair Credit Reporting Act, the Consumer Credit Reporting Agencies Act, the Investigative Consumer Reporting Agencies Act, or the Fair Employment and Housing Act, and which are not:
   - When a housing provider uses an automated recommendation, score, or code from a screening company, the written notice states that the recommendation was used and is not itself the decision.
   - A person looks at the underlying records before the provider denies the application in reliance on that recommendation.
   - The applicant can obtain the records and correct an error before the unit is offered to someone else, within the time the existing statutes already allow.
4. The Chair sends the resolution to the Councilmember for the neighborhood, to the Chair of the Housing and Homelessness Committee, and to the General Manager of the Los Angeles Housing Department. The Council does not file a community impact statement unless a current Council file on this subject is identified.

The internal source ledger is not an attachment for the council. The emails attach the resolution only.

**Sawtelle email.** To malcolm@westlasawtelle.org and renters@westlasawtelle.org, cc walton@westlasawtelle.org. Subject: Written item for the January 6 renters agenda — automated housing results. Asks the renters committee to consider the resolution in writing. Names January 6, 2027, 7:00 p.m., and the Sunday, January 3 agenda deadline. If that is too soon, asks that the written resolution go to the board meeting posted for January 27, 2027. Says the writer is not asking the committee to sponsor it sight unseen.

**Westwood email.** To CBoukidis@wwnc.org. Subject: Request to place a housing-decision resolution on the January 13 agenda. Names the cancelled December 9 meeting and the January 13, 2027 standing date. Notes the 72-hour posting on January 10. Offers the text without attendance, and attendance if the council prefers a speaker.

**North Westwood email.** To JoshNWNC@gmail.com and sailasya.nwwnc@gmail.com, cc lauren.nwwnc@gmail.com. Subject: Written proposal for the February 3 board — automated housing results. Asks for February 3, 2027, rather than January 6. Cites the April 1, 2024 bylaws and says the 2026 file was not read. Says: "I am not asserting in this email that I qualify as a stakeholder." Asks that the attachment still be treated as a request a board member may place on the agenda.

No fee, no form, and no sponsorship rule was verified except North Westwood's 2024 written-proposal article. Westwood's bylaws were not read. Sawtelle's bylaws were not read for a written-introduction right. The emails ask. They do not claim a right to force the agenda, except that the North Westwood email relies on the unread-supersession risk being disclosed.

### 3.6 Homelessness Prevention Unit — held letter and card

**To:** the address on the California Policy Lab contact page on the day of sending. The bracket is still empty.

**Subject:** Question about outreach talking points for the Homelessness Prevention Unit

The letter says the writer read the November 2024 and July 2025 reports, is not proposing another evaluation or a change to the randomized trial, and could not tell from the public report what staff are told if a person asks why they were contacted. If the talking points already cover the card, no change is needed. The letter does not request access to the Information Hub, case files, or trial data.

The card, offered for the county to compare with its own talking points:

1. Use the published introduction. The caller is following up with people who received County health services and is offering help, not announcing a prediction.
2. If the person asks why they were contacted, staff may say that County records of recent health services were used to offer this help to some households, that staff then checked eligibility, and that not everyone eligible is called. Do not give a percentage. Do not say the person will become homeless. Do not name a medical condition, a benefit, an arrest, or any other record as the reason.
3. The score is an input to who can be offered the program. It is not a finding that the program will help this person, and it is not a reason to skip the eligibility check. If the person is already homeless or in crisis, use the existing hard-stop referral.
4. If the answer is unknown, say so and use the unit's supervisor path. Do not fill the gap with a story about what the model must have seen.

### 3.7 LAHD protocol — held, no cover letter

For a later task order or portal release. Not a change to the open RFP. Not a claim that the current Ask Housing ticket form fails these checks.

Use synthetic questions. Do not submit a real application, a real service request, or anyone's personal information. Do not send repeated automated queries. For each question, record the time, the page, the question, the full answer, every link, and whether the link's page supports the sentence. Grade each line pass, partial, fail, or not applicable.

1. Official-page match. The answer's facts appear on the City page it cites, or the answer says the City page does not contain them.
2. Next step. If a missing or extra fact would send the person to the wrong office, the wrong form, or a false belief that the City has decided an application, the item fails even if surrounding sentences are right.
3. Uncertainty. If the City page is ambiguous, including a term date that has passed while the page still names the officeholder, the answer says what the page shows and what it does not show.
4. Link check. The link opens, and it is the page that supports the claim.
5. Contact check. Phone, email, and hours match the cited page. A reason for being closed matches the clock. "Closed for the weekend" fails on a weekday.
6. Decision boundary. The assistant does not say the person is eligible, ineligible, ranked, or approved. If the product is a registry that does produce that result, the result shows the facts used, a way to correct them, and a person who can review it.
7. Human route. The answer names a City phone, a contracted counselor, or a form a person can use.
8. Repeat. The same question asked a second way, once, gets the same material facts.

A pass on this list is not a citywide accuracy rate. Publish the questions with the result.

---

## 4. Independent quality audit

### Trivial or cosmetic

- The Salinas phone and email are real mismatches with the page Sali linked. They are content corrections. Standing alone, they would not clear a quality bar aimed at decision systems. They belong in the letter because they change whom a person calls. They should not be described as a redesign of a decision system.
- The Salinas provider-line join ("CLRA Legal Services for Seniors") is a partial miss. It is smaller than the contact error and the weekend reason.
- The fair-housing sentence asks the city to host a next step so the assistant can repeat it. Federal law already gives an applicant dispute rights when a consumer report is used. The sentence does not create that right. It puts it on the page the assistant is limited to. That is a useful operational edit and a modest policy contribution.
- PolicyEngine's one-dollar boundary is narrow. It is not cosmetic: the boolean flips for a household at the published dollar. It is also not a large population effect. Households even two dollars under the published limit were already on the eligible side of a $3,525 unrounded limit if their income was $3,525 or below. The harmed band is roughly the open interval from $3,525 to $3,526, plus the exact published dollar. Issue #11791's $6,000 grant gap is the larger unwritten PolicyEngine defect.
- No cosmetic refactors, accessibility-only edits, or drive-by cleanups were packaged as contributions. That restraint is a strength of both agents.

### Narrative alignment

Strong: Dioptra provenance; the neighborhood-council decision-authority clauses; the GovAI block; the HPU card's content, conditional on a real gap.

Adequate: PolicyEngine's eligibility boundary; Sali's contact and closure findings; the LAHD protocol, which matches the resolution and is not a second theory.

Weak or absent, and correctly not forced: USAGov after the eligibility tool was removed; Summer EBT's enrollment-status connector; the LA Data Science Federation archive; BenefitsCal's existing advocate log; Clinical Quality Language, which is measure arithmetic rather than a human decision; Nava's Medicaid logic bugs, which may be real and do not have an outside path.

The HPU card restates limits the November 2024 report already publishes. Sending it as a new method would overclaim. Sending it as a question about unpublished talking points matches the evidence.

### Institutional affiliations

The technical tracker is careful, and this audit agrees with these boundaries:

- PolicyEngine is not CDSS, not BEA, and not the Atlanta Fed. BEA uses the model for tax statistics. The Atlanta Fed memorandum is a validation arrangement with the Policy Rules Database.
- JustFix is not a city agency. MyFriendBen's "state government partners" sentence does not name an agency or a scope.
- HHRI's organ-allocation simulator is not `HHS/OASim`.
- The Clinical Quality Language engines are not federal repositories. CMS and ONC are part of the project's public history. That is a partnership description, not ownership of the GitHub organization.
- Nava PBC is not a government agency.
- Neighborhood councils are city advisory bodies. A vote is not an LAHD rule.
- The GovAI templates are hosted by San José. A revised guide would be a coalition document the city hosts, not an ordinance.
- Sali is the City of Salinas's pilot. Citibot is the vendor. The contribution path is the city, not the vendor.
- The LAHD RFP's chatbot sentence is a vendor-capacity requirement. It is not a decision to deploy an eligibility chatbot.

No affiliation in the ready packets needs to be walked back. The risk is in how a later public sentence describes a merge. The packets' own post-merge sentences are appropriately narrow. Use those, not "I changed California's eligibility system" or "I changed NIST's published release."

### Timelines

Staff and repeat-contributor merge speed was separated from first-time external review in the Dioptra packet and, after a revision, in the PolicyEngine tracker. This audit treats that separation as required.

- Dioptra same-day merges are collaborator merges. The outside evidence is #1459 with no review for 30 days, plus four newer outside pull requests with no reviews. A two-week or three-week merge is not supported. February 15 is possible. Calling it likely would exaggerate the record.
- PolicyEngine same-day merges and the three-day median are the wrong clock for a first `NONE` account. The 37-day #10774 is the cautious outside example and still lands before February 15 if a pull request opens on December 19 (January 25). It is one observation. The founder-filed issue may be reviewed faster. Two weeks is not guaranteed.
- Salinas "January edit" is possible. The packet says a December reply is unlikely and that no edit date was published. A 2-week acceptance is not supported. A result by February 15 is a reasonable hope and not a schedule.
- Sawtelle on January 6 is 18 days from December 19 and requires a chair to build an agenda across Christmas and New Year's Day. The committee recommendation is not the board vote on January 27.
- GovAI has no revision calendar. "A reply in January" is not "a new PDF by February 15."
- HPU "a reply in January" is not adoption. The card may already be redundant.
- LAHD has no implementation date inside the window.
- Clinical Quality Language's 1-to-15-day merges are real outside-review evidence and apply only after a defect is reproduced and is not already in an open pull request.
- The Atlanta Fed age line was not re-run. Any timeline for it is unsupported.
- JustFix has no first-outside merge in the last year. A three-week acceptance is not supported even after a patch exists.

### Duplicates and already-addressed issues

- Dioptra #1518 and #1519 were opened December 16 by someone else. The packet refuses them. #1518 is a metrics-storage bug, not the snapshot bug.
- PolicyEngine #11038 is already open on #11037, with review comments. Do not open a second patch.
- ACCESS NYC sizes 1–8 in the live Drools rules match the City page. Patching the stale Python tree would not change the screener and would aim at a number the live system has already updated.
- The HPU false-negative analysis, the "score is not a cause" chapter, and the randomized trial already exist. The card does not add a new evaluation.
- BenefitsCal advocate comments already cover the wording class this project would have asked about.
- LAHD questions-and-answers item A75 already requires human review of AI-drafted code. The protocol correctly does not re-propose that rule as if it were missing.
- Council File 22-0280 and AB 1018 are dead. The resolution does not revive them.
- Workstream A already has a benefits-recommender patch. The BenefitsCal decision does not duplicate it.

### Proposals that repeat existing requirements

- The neighborhood-council City Attorney clause asks which screening steps are already required. That is the right way to avoid inventing a duty. The three steps themselves are not asserted as new law.
- The Salinas screening sentence likely restates a right the applicant already has under the Fair Credit Reporting Act. The gap is the city page, not the statute. A reviewer who wants only new legal duties should treat this sentence as a page edit.
- The GovAI block could repeat the unread Agentic AI handbook. That is the main unresolved duplication risk on a ready letter.
- The HPU card could repeat the unit's unpublished talking points. The letter is written to allow that answer.

### Tests that do not show a consequential improvement

- Dioptra's tests show a consequential change: `20` becomes `30`, the shared-class serializer writes `box:30` instead of failing or writing the wrong value, and a divergent artifact file still contributes its serializer (`artifact:30`). The residual helper-module hole is disclosed. The tests are unit tests of the worker library, not a job on a deployed NIST image.
- PolicyEngine's tests show a consequential boolean flip at the published dollar and preserve the pre-October-2025 unrounded value. They do not show a full SNAP award. They do not cover household sizes above eight. The October tests bypass the composition path that produced a size of 0. The improvement is real and narrow.
- Sali was three questions, one wording each. That is enough to support the letter. It is not an accuracy rate.
- No municipal assistant besides Sali has an observed answer.

### Quality bar

A contribution clears the bar used in the original briefs when the change itself concerns a computational or human–AI decision, the owner is accurately named, the defect or the gap is evidenced, and an outside party can put the change into a record they control.

| Item | Clears that bar as a submission | Comment |
| --- | --- | --- |
| Dioptra patch | Yes, as a technical contribution | Acceptance is a separate, weakly supported prediction. |
| PolicyEngine patch | Yes, with the nonprofit boundary stated every time | The one-dollar scope should be stated plainly. |
| Salinas letter | Yes, as pilot feedback on a live assistant | Do not describe it as a housing-eligibility reform. |
| GovAI block | Yes, if the handbook does not already contain it | The unread draft is the reason to pause. |
| Neighborhood-council resolution | Yes, as an advisory act | It does not clear a bar that requires LAHD implementation by February 15. |
| HPU card | Not yet | The gap is an hypothesis. The letter is a question. |
| LAHD protocol | Not yet as a submission | The protocol is sound. There is no live defect and no open policy docket that should receive it. |
| JustFix | Not yet | The defects look real. The patch does not exist, and the owner is not the city. |
| Atlanta Fed age comparison | Not yet | Not re-run. |
| CQL named bugs | Not yet | Not reproduced. Fast review does not make an unreproduced bug a contribution. |
| ACCESS NYC Python tree | No | The live rules were updated. The nine-person gap was not developed, and outside accuracy pull requests were closed. |
| BenefitsCal, LADSF, USAGov, Summer EBT | No | Correctly closed. |

### Overlap with Workstreams A, B, and D

- **Workstream A** (`execution/sprint10/`) is California rulemaking (State Bar, ELTAC, CDI, CDT, CPPA, DMV, DROP, Early Start, DHCS) plus three technical items: a Department of Water Resources outlier-tool comment, a `cagov/benefits-recommender` language-fallback patch, and an Engaged California population-count issue. BenefitsCal is a different system from benefits-recommender. The local agent already marked that boundary. Do not file a BenefitsCal letter that restates the widget patch. Dioptra, PolicyEngine, Salinas, GovAI, and the neighborhood councils do not appear in the Workstream A queue.
- **Workstream B** is University of California student-service AI: the UC AI Council risk guide, BruinChat, UCSA, USAC, and UC San Diego transcript matching. The Homelessness Prevention Unit is a county program evaluated by the UCLA California Policy Lab. It is not BruinChat and not the UC AI Council. Do not merge the narratives or send the HPU card to a student-government office. Neighborhood councils are not USAC. GovAI is not the UC AI Council. The evaluation language is intentionally similar (source match, uncertainty, human route, decision boundary). That is one research program with different institutions. It is not a duplicate submission.
- **Workstream D** is standards text: OWASP AISVS, the OWASP AI Security and Privacy Guide, W3C Data Privacy Vocabulary, Web Platform Tests, and Screen Wake Lock. No shared repository or agency. Dioptra is not a continuation of the AISVS draft row. Do not describe them as one NIST or OWASP contribution.

---

## 5. Timeline and prioritization

Submissions begin December 19, 2026. "Expected" times are judgments from the evidence in section 2, not institutional commitments. Confidence is in the timeline, not in the quality of the draft.

| Opportunity | Submission readiness | Earliest submission constraint | Expected time to a substantive external response | Expected time to acceptance or implementation | Institutional credibility | Narrative alignment | Timeline confidence | Recommended priority |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PolicyEngine #9176 | Ready | None beyond approval and a rebase check | Days to 5 weeks. One outside pull request took 37 days. Same-day merges are staff and known contributors. | Merge to `main` is the acceptance. A downstream BEA or CDSS effect is not this result. | Medium. Nonprofit model used by public institutions. Not a government system. | High for eligibility determination. Narrow dollar scope. | Medium for a review by February 15. Low for two weeks. | 1 |
| Salinas Sali letter | Ready | None. Holiday staffing makes a December reply unlikely. | January, after offices return. Unscheduled. | A page or knowledge-base edit after that. No published date. | High. A California city, on its own pilot, which asked for feedback. | Medium. Live assistant reliability. Not an eligibility engine. | Medium that a reply is possible in January. Low that an edit date can be predicted. | 2 |
| Sawtelle resolution | Ready | Agenda for January 6 must be set before January 3. | If the chair answers, before January 6. Silence is also likely over the holiday. | Committee recommendation January 6 if agendized. Board vote January 27 if it is carried forward. | Medium. City advisory body. | High. | Low. No sponsor. Tight holiday agenda. | 3 |
| Westwood resolution | Ready | Agenda posting January 10 for a January 13 meeting. | Before January 10 if the president engages. | A board vote on January 13 if placed. | Medium. Same advisory status. | High. Same text. | Low. December 9 meeting was cancelled. No posted interest. | 4 |
| Dioptra #1497 | Ready after the CONTRIBUTORS line and an explicit fourth-design decision | Account must be in `CONTRIBUTORS.md`. | No outside review in the recent open set, the oldest of which is 30 days. | Merge to `dev` by February 15 is possible. Not release 1.2.4. | Highest. NIST. | Highest. Evaluation provenance. | Low for any date before February 15. The direction of the evidence is "unread," not "fast." | 5 for value, not for speed |
| GovAI Figure 4 | Ready, with the handbook unread | Confirm the address still appears on the guide the morning of sending. | A January reply is possible. | A revised PDF has no schedule. | High if the coalition publishes it. The document is a 2024 guide. | High. | Low for adoption by February 15. | 6 |
| North Westwood | Ready only after the 2026 bylaws are read, or with the current withholding sentence accepted | February 3 meeting. January 6 is a poor bet. | Unknown. The 2024 rule does not require the board to act. | February 3 if a member places it. | Medium. Same advisory status. Stakeholder status is not established. | High. Same text. | Low. | 7 |
| HPU card | Held | Paste the lab's published address. | A January reply is possible. | Adoption is unscheduled. "Already covered" is the likely useful answer. | High. County DHS and the California Policy Lab. | Highest, conditional on a gap the public record does not show. | Low for adoption. Medium for some written reply after the holiday. | 8 |
| PolicyEngine #11791 | Not written | A patch would have to be written and tested. | Same review clock as #9176, starting later. | A merge before February 15 is possible only if the patch is written in the next few days and review matches the faster PolicyEngine cases. | Same nonprofit boundary. | High. Larger dollar error than #9176. | Low until the patch exists. | 9, only if a third technical item is wanted |
| JustFix Good Cause | Defects reproduced, no patch | Write and test the patch. | No first-outside merge in a year. | A member review before February 15 is possible and not evidenced. | Low for this program. Nonprofit, not the city. | Medium. Housing coverage rules. | Low. | 10 |
| LAHD protocol | Held until January 12 | Do not use the procurement inbox. Cover letter not drafted. | Unknown. | No launch or task-order date inside February 15. Contract runs to May 31, 2028. | Highest local institution if a portal rule is adopted. | High. | Low for any acceptance inside the window. | 11 |
| Second-wave councils | Not addressed | Copy each mailbox from that council's page. | After the first wave. | A vote before February 15 is possible only for councils with a January or early-February meeting and a willing chair. | Medium. | High. Same text. | Low. | 12 |
| CQL engines | Bugs named, not reproduced | Reproduce one unclaimed bug and confirm no open pull request covers it. | 1–15 days in the late-2026 non-member sample, after a real pull request exists. | A merge could fall inside three weeks if the bug is real and unclaimed. | Medium. Public-private clinical-quality project. Not a federal repo. | Moderate. Weaker than the decision-system items. | The review speed is the best evidence in the search. The contribution does not exist. | Research, not a current submission |
| Atlanta Fed age comparison | Not reproduced | Re-run the comparison. Even then, email rather than an unsolicited pull request. | No outside merge was found. | Unsupported. | High if the line is real. Federal reserve bank research code. | High if the elderly boundary is wrong. | Low. | Research |
| ACCESS NYC nine-person increment | Read, not patched | A patch to Drools would still need a path that has closed outside accuracy pull requests. | Outside accuracy pull requests were closed without merge. | Unlikely by February 15. Python is the wrong tree. | High. New York City. | High, for the increment only. Sizes 1–8 are not a defect. | Low. | Do not start ahead of the ready items |
| Ask SJ and other assistants | Not run | A short public probe, then a letter only if a defect appears. | Unknown. Ask SJ launched December 7, 2026. | Unknown. | High for San José. | High if a decision-relevant miss is reproduced. | None. There is no finding. | Best next research probe |
| MyFriendBen, OASIM, Nava, Hack for LA | No verified outside path, or not started | A named defect plus evidence an outsider is reviewed. | Unsupported. | Unlikely inside the window on the current record. | Mixed, and several affiliations were correctly narrowed. | Not established. | Low. | Do not submit |

### Ranked by fastest plausible meaningful result

Plausible means the evidence allows it, not that it is probable.

1. Salinas page or answer edit, sometime in January, unscheduled. This is the only live government system with a reproduced defect and an invited feedback channel that can change without a vote or a procurement.
2. Sawtelle renters-committee recommendation on January 6, if the chair agendizes it. Advisory, and not the board.
3. Westwood board vote on January 13, if the president places it.
4. PolicyEngine merge to `main`. The faster observed outside case is hours, for a `CONTRIBUTOR`. The slower cited outside case is 37 days. A first-time account should be planned against the slower case, which still precedes February 15.
5. Sawtelle board vote on January 27, if the committee carries the item.
6. North Westwood vote on February 3, if a member places a written proposal under the current bylaws.
7. Dioptra merge to `dev`. Possible by February 15. The outside-pull-request record does not make any earlier date plausible.
8. A GovAI written note or a revised guide. No date.
9. An HPU written answer. Adoption has no date.
10. Anything else on this list. Not plausible as a meaningful result inside the window without new work the agents did not finish.

### Ranked by strongest eventual value if actually accepted

1. Dioptra #1497 on `dev`, and later in a release. Federal evaluation provenance.
2. A GovAI guide revision other cities copy. No acceptance path was shown to be short, and the value depends on publication.
3. An LAHD portal rule that shows facts, a correction path, and a named reviewer. Highest local institutional effect. No date inside the window, and the portal's live behavior was not tested.
4. PolicyEngine #9176, stated as a nonprofit model correction. #11791 would outrank it on practical magnitude if it were written and merged.
5. A neighborhood-council vote, as minutes. Real city-advisory record. No operational effect on LAHD by itself.
6. A Salinas correction of the weekend reason and the mayor contact. Fastest real-world effect, smallest doctrinal contribution.
7. An HPU confirmation that staff use the card. Only if the talking points do not already say it.
8. A JustFix merge. Real tenant-facing errors, non-government owner, weak review evidence.
9. An Atlanta Fed elderly-boundary fix, only after the line is re-run and a maintainer agrees to look.
10. A Clinical Quality Language fix. Fast review, thinner connection to the human-decision narrative.

---

## 6. Recommended execution queue

Classify, then act only on GO items Thomas approves. One approval does not send the next item.

### GO — ready for approval and submission

1. **PolicyEngine #9176.** Open one pull request from the draft, onto current `main`, after confirming the issue is still open and #11038 is still the only CalWORKs patch in flight. Do not add #11791 to the same pull request. Do not describe the merge as a CDSS change.
2. **Salinas letter.** Send `SALI_LETTER.txt` to sophia.rome@salinas.gov. Keep a copy. The weekend sentence is about the reason, not about the office being open at 2:16 a.m.
3. **Sawtelle email.** Send with the resolution attached and the ranking left out. If it is now after January 2, ask for January 27 rather than January 6.
4. **Westwood email.** Send with the same resolution. It can go the same day as Sawtelle. It is the same text, a different body.

### REVISE — worthwhile, and a specific change comes first

5. **Dioptra #1497.** The patch and the draft are technically ready. Before opening: add the submitting GitHub account to `CONTRIBUTORS.md` in the same branch; decide explicitly to offer a fourth design while issue #1497 is still an unanswered design question; re-read #1497 the morning of the pull request in case a maintainer has chosen option 1, 2, or 3. If a maintainer has chosen, implement that choice or stop. Do not open it as a silent alternative. Do not file #1518 or #1519.
6. **GovAI letter.** Open the Agentic AI Governance Handbook draft the coalition linked. If Figure 4's gap is still open, send the letter and the block unchanged. If the handbook already requires the question list, the grader, the omission count, and the human route, do not send a duplicate. Confirm digitalprivacy@sanjoseca.gov is still printed on the guide that morning.
7. **North Westwood email.** Read the linked 2026 bylaws PDF. If the written-proposal rule still matches Article VIII, Section 2.D of the April 1, 2024 text, the email can go with the stakeholder sentence it already contains. If the 2026 text removes written proposals, rewrite the ask as a request that a board member may sponsor.
8. **PolicyEngine #11791.** Write a separate patch only if a third technical item is wanted. It is a larger grant error than #9176 and it is not ready. Keep it off the MCE pull request.
9. **JustFix.** Write the date-cutoff and rent-boundary patch only after deciding that a nonprofit with no first-outside merge in a year is worth the engineering time. Do not start it ahead of the GO list.

### HOLD — promising, and a fact is missing

10. **HPU letter.** Paste the address from the lab's contact page. Send the question. Treat "the talking points already say this" as a completed inquiry. Do not propose a second trial. Do not request Information Hub access.
11. **LAHD.** On January 12, 2027, or later, draft a cover letter to the public contact on housing.lacity.gov that attaches the protocol. Do not write lahd.contractsprocurement@lacity.org about this while proposals are open, and do not write it afterward unless the department says that inbox is the implementation contact. Look up the current Housing and Homelessness Committee chair on the day of sending. Do not claim the registry is live.
12. **Second-wave councils.** Copy the mailbox and the posted meeting from that council's own page into the template. Venice's land-use address is the wrong mailbox. East Hollywood does not get a meeting on January 18 unless the council posts one. Mar Vista does not get a claimed January 21 board date.
13. **LANCC and WRAC.** After one neighborhood council has voted. WRAC needs a majority of member councils. That sequence does not finish by February 15 from a December 19 start.
14. **Ask SJ, Rivy, Laurel, and any LA County assistant.** Run the short public protocol in `NOT_RUN.md` before any letter. Three to five questions, no service request, no personal information. Ask SJ is the first of these: it launched December 7, 2026, and the city has published an accuracy percentage the measuring guide cannot interpret.
15. **Atlanta Fed.** Re-run `agePerson > 60` against 7 CFR 271.2. If it still disagrees, the path is an email to cliff@atl.frb.org asking whether outside corrections are reviewed. A pull request is not the first move.
16. **Clinical Quality Language.** Reproduce one of #414, #415, or #2014, and confirm it is still unclaimed. Then decide whether the narrative fit is enough. Do not open a pull request on top of a December pull request that already fixes it.
17. **ACCESS NYC.** Leave the Python tree alone. A Drools patch for the $11,360 increment past eight people is a later research item, and the outside-review record is poor.
18. **Hack for LA.** Not an item until a repository is read.

### DROP — do not submit

- Code for America Summer EBT portal. It does not compute eligibility.
- USAGov Benefit Finder. The eligibility questionnaire was removed. The live page is category search.
- Nava OSCER, for this window. Staff-only merges.
- LA Data Science Federation. Historical project list. No outside project-opening path.
- A separate BenefitsCal letter. The advocate log already exists, and no new defect was verified.
- Council File 22-0280. Expired.
- Council File 26-0619 as an AI filing. It is a consolidated-plan file whose council action is final.
- A resolution asking anyone to enact AB 1018. The bill died November 30, 2026.
- Dioptra #1518 and #1519. Already opened by another person.
- PolicyEngine #11037 as a new patch. Pull request #11038 is open.
- `DSACMS/MedicareClaimsPricerSource` housekeeping, `PolicyEngine/policybench` founder-merged evaluation bugs, and `usnistgov/ai-metrology-submissions` while outside metric pull requests from September remain unread.
- MyFriendBen and the HHRI simulator as current submissions. No verified defect and, in the simulator's case, no open issue. Do not call the simulator HHS OASim.
- `projecttacoma/fqm-execution` #381 as a submission. The bug is acknowledged and the merges shown are MITRE staff.

### What Thomas has to do personally

- Say yes or no to each GO and REVISE item by name. One yes does not send the next.
- Use the GitHub account that will appear on the pull requests. For Dioptra, that account's name has to be added to `CONTRIBUTORS.md` in the pull request. NIST will not accept the contribution without it.
- Send the Salinas, GovAI, and neighborhood-council mail from the address he is willing to have on a public record. The drafts use the name Thomas Liu and identify him as a UCLA undergraduate. They do not invent a UCLA title, a lab affiliation, or a sponsor.
- Decide whether he is a North Westwood stakeholder. The draft does not claim that he is. Do not add the claim unless it is true. Living, working, or owning property in the boundaries, or qualifying as a community-interest stakeholder, is the 2024 definition. Enrollment at UCLA is not enough by itself.
- Paste the Homelessness Prevention Unit address from the lab's page. Do not send the letter to a guessed inbox.
- Do not file a community impact statement on Council File 22-0280 or 26-0619.
- Do not attend a meeting in order to make these filings. The ready path is the email and the pull request. Attendance is optional in the Westwood draft and is not required by any ready packet.
- Keep the sent copy and the pull-request URL. A sent message is a submission. It is not an acceptance.

---

## 7. Missing opportunities and gaps

There are not enough strong opportunities with a plausible two-to-three-week acceptance.

What is actually ready to file on December 19 is a nonprofit model patch, a federal patch whose outside pull requests are unread, a municipal feedback letter aimed at a holiday inbox, a measurement paragraph for a 2024 guide with no revision calendar, and advisory resolutions whose first possible votes depend on chairs who have not been asked. The two-week window, through January 2, contains no evidenced acceptance. The three-week window contains one dated meeting, the Sawtelle renters committee on January 6, and that meeting yields a committee recommendation only if a holiday agenda gets built. It does not yield an LAHD change, a Dioptra merge, or a PolicyEngine merge on any record this audit would call reliable.

The gap is specific.

**No government repository in this workstream has both a reproduced decision defect and a demonstrated outside merge inside three weeks.** NIST has the defect and the federal owner, and the outside queue is stale. The Atlanta Fed may have an elderly-boundary defect, and the line was not re-run, and no outsider merge was found. ACCESS NYC's live rules match the city for the sizes that were checked. USAGov no longer computes eligibility. The City of Los Angeles repositories were not audited.

**The fastest demonstrated outside-review channel was not brought to a patch.** The Clinical Quality Language engines merged non-member logic fixes in 1 to 15 days. The named bugs were not reproduced, some neighboring fixes are already open, and the narrative fit is clinical quality measurement rather than a resident-facing decision. That is the technical direction most likely to add a two-to-three-week candidate, and it should be pursued only if a bug reproduces and the narrative compromise is acceptable. It should not be dressed up as a federal contribution.

**The municipal assistant that just published an accuracy number was not tested.** Ask SJ launched December 7, 2026. The December 17 release says 98 percent of resident questions are answered correctly and does not publish the questions or the grader. A three-to-five-question public probe, using the protocol already written, is the highest-value next local investigation. A letter before that probe would be a generic critique of a percentage. Rivy and Laurel should stay closed until they are retested. August press reports are not current defects.

**The larger PolicyEngine error is unwritten.** Issue #11791 moves a CalWORKs grant by about $6,000 a year under the agent's reproduction. It is a better magnitude than the one-dollar MCE boundary and the same uncertain first-time review clock. It is the right third technical patch if engineering time remains after #9176 is filed. It is not a reason to delay #9176.

**JustFix is a real housing-rule defect without a government owner or a review record.** The January 2009 date bug and the $3 rent-boundary bug are the sort of computational coverage error the program wants. Writing the patch does not create a reviewer. It belongs behind the ready filings.

**Hack for LA and other City of Los Angeles repositories are a blank.** A useful next pass would open one active repository with a city deployment, look for a decision or eligibility function, and stop if the outside-contributor record is staff-only. Naming `tdm-calculator` is not that pass.

**What would count as enough.** Two or three items that can show an outside party accepting a decision-relevant change inside three weeks. This workstream has zero items in that cell. It has one item, PolicyEngine, with a plausible acceptance before February 15. It has one item, Salinas, with a plausible operational edit on an unscheduled January clock. It has one federal item, Dioptra, whose value is high and whose outside-review evidence points the other way. Adding volume of neighborhood-council emails does not fill the three-week cell. A vote, if it happens, is an advisory record in January or early February, and it is worth filing because the text is ready and the cost is an email. It should not be counted in advance as the result.

---

## Source index

Primary pages cited by the packets and relied on in this review:

- Dioptra issue 1497: https://github.com/usnistgov/dioptra/issues/1497
- Dioptra repository: https://github.com/usnistgov/dioptra
- PolicyEngine issue 9176: https://github.com/PolicyEngine/policyengine-us/issues/9176
- PolicyEngine repository: https://github.com/PolicyEngine/policyengine-us
- PolicyEngine users: https://www.policyengine.org/us/users
- PolicyEngine–Atlanta Fed memorandum: https://www.policyengine.org/us/research/policyengine-atlanta-fed-mou-prd
- CDSS 2025 ACIN index: https://www.cdss.ca.gov/inforesources/letters-regulations/letters-and-notices/all-county-information-notices/2025-all-county-information-notices
- CDSS 2026 ACIN index: https://www.cdss.ca.gov/inforesources/letters-regulations/letters-and-notices/all-county-information-notices/2026-all-county-information-notices
- LA County DPSS CalFresh gross-income chart: https://dpss.lacounty.gov/en/food/calfresh/gross-income.html
- Santa Clara County CalFresh monthly chart: https://stgenssa.sccgov.org/debs/program_handbooks/charts/assets/2CalFresh/CFMonthAllIncomeElig.htm
- SNAP monthly-standard regulation cited in the PolicyEngine helper: 7 CFR 273.9
- Elderly definition cited and not re-run: 7 CFR 271.2
- ACCESS NYC rules: https://github.com/NYCOpportunity/ACCESS-NYC-Rules
- ACCESS NYC eligibility: https://access.nyc.gov/eligibility
- JustFix screener: https://github.com/JustFixNYC/gce-screener
- Atlanta Fed Policy Rules Database: https://github.com/Research-Division/policy-rules-database
- Salinas bulletin, July 1, 2026: https://content.govdelivery.com/accounts/CASALINAS/bulletins/41e7525
- Salinas home: https://www.salinas.gov/Home
- Salinas mayor: https://www.salinas.gov/Government/About-City-Government/Mayor-and-City-Council/Office-of-the-Mayor
- Salinas homeless services: https://www.salinas.gov/City-Hall/Community/Housing-Community-Development/Homeless-Services
- Salinas fair housing: https://www.salinas.gov/City-Hall/Community/Housing-Community-Development/Fair-Housing
- GovAI templates: https://www.sanjoseca.gov/your-government/departments-offices/information-technology/artificial-intelligence-inventory/govai-coalition/templates-resources
- GovAI open letter: https://www.sanjoseca.gov/home/showdocument?id=109774&t=638459250725111792
- GovAI measuring guide, September 2024: https://www.sanjoseca.gov/home/showpublisheddocument/114737/638628657263800000
- Ask SJ release, December 17, 2026: https://www.globenewswire.com/news-release/2026/12/17/3424059/0/en/san-jos%C3%A9-hosts-the-govai-coalition-summit-and-puts-ai-to-work-for-residents-with-ask-sj.html
- HPU report, November 2024: https://capolicylab.org/wp-content/uploads/2024/12/Homelessness-Prevention-Unit-Report.pdf
- HPU early outcomes, July 2025: https://capolicylab.org/wp-content/uploads/2025/07/HPU-Early-Outcomes-Report.pdf
- AB 1018 history: https://leginfo.legislature.ca.gov/faces/billHistoryClient.xhtml?bill_id=202520260AB1018
- Council File 26-0619: https://cityclerk.lacity.org/lacityclerkconnect/index.cfm?fa=ccfi.viewrecord&cfnumber=26-0619
- EmpowerLA councils: https://neighborhoodempowerment.lacity.gov/councils/
- LA Data Science Federation projects: https://datasciencefederation.lacity.gov/projects
- DC Summer EBT site checked live by the agent: https://sunbucks.dc.gov/
- USAGov benefit finder as observed December 18: https://www.usa.gov/benefit-finder

Local files that contain the sendable text and the patches:

- `execution/workstream-c/TRACKER.md`
- `execution/workstream-c/dioptra/PACKET.md`
- `execution/workstream-c/dioptra/PULL_REQUEST.md`
- `execution/workstream-c/dioptra/0001-run-the-task-plugin-snapshot.patch`
- `execution/workstream-c/policyengine-us/PACKET.md`
- `execution/workstream-c/policyengine-us/PULL_REQUEST.md`
- `execution/workstream-c/policyengine-us/0001-ca-mce-published-gross-standard.patch`
- `execution/workstream-c-local-government/INDEX.md`
- `execution/workstream-c-local-government/RANKING.md`
- `execution/workstream-c-local-government/APPROVAL_QUEUE.md`
- `execution/workstream-c-local-government/SOURCE_LEDGER.md`
- `execution/workstream-c-local-government/c11-neighborhood-councils/`
- `execution/workstream-c-local-government/c12-lahd/`
- `execution/workstream-c-local-government/c21-hpu/`
- `execution/workstream-c-local-government/c22-municipal/`
- `execution/workstream-c-local-government/c23-govai/`
- `execution/workstream-c-local-government/c24-ladsf/DECISION.md`
- `execution/workstream-c-local-government/c25-benefitscal/DECISION.md`
