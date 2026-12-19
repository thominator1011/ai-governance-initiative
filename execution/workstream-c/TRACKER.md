# Workstream C tracker

Sprint 2 status, 2026-12-18 afternoon: the decision list is `execution/workstream-c-sprint2/APPROVAL_QUEUE.md`. The narrative of what changed is `execution/workstream-c-sprint2/WORKSTREAM_C_SPRINT2_HANDOFF.md`. Nothing has been emailed, posted, or opened as a pull request. The rows below are the morning pass. Where they disagree with the sprint 2 queue, the queue wins. In particular, Dioptra is a design comment rather than a pull request, the CalFresh patch now starts October 1, 2022 and expects $3,408 for January 2025, and a separate CalWORKs CAPI patch exists.

2026-12-18. Nothing in this directory has been opened as a pull request, issue, comment, or email. Approval of one item does not approve another.

Two patches are ready for a yes-or-no. The rest of the list was read far enough to decide whether a patch this week would be a real decision-logic fix with a plausible review, and not far enough to invent a third patch.

| ID | Target | Category | Why |
| --- | --- | --- | --- |
| C-DIO-1497 | NIST Dioptra, issue #1497 | Ready for immediate submission | Tested patch. The recorded task-plugin snapshot is not the code that runs. Outside pull requests on this repo are sitting unread. |
| C-PE-9176 | PolicyEngine US, issue #9176 | Ready for immediate submission | Tested patch. A California household at CDSS's published CalFresh MCE dollar limit is ineligible. PolicyEngine is a nonprofit, not CDSS. |
| C-NYC | ACCESS NYC rules | High-ceiling, unlikely before 2027-02-15 | The live Drools rules are current. The Python replatform is behind them, and outside accuracy pull requests were closed without merge. |
| C-JF | JustFix Good Cause screener | Requires further technical work | Two coverage errors were reproduced against HPD and DHCR. No first-time external merge in the last year. JustFix is not a city agency. |
| C-PRD | Atlanta Fed Policy Rules Database | Requires maintainer clarification | Staff still commit. No merged pull request from an outsider was found. One age comparison disagrees with 7 CFR 271.2; it is not patched here. |
| C-CQL | Clinical Quality Language engines | Requires further technical work | Best external review times found (1–15 days). No patch written. Not a federal repository. |
| C-OASIM | HHRI organ-allocation simulator | Requires further technical work | One outside waitlist fix merged in 7 days. No open issue to pick up. Not the federal HHS/OASim codebase. |
| C-MFB | MyFriendBen | High-ceiling, unlikely before 2027-02-15 | Live eligibility engine and a separate AI service. No public contributing guide, no merged outsider pull request, AI service repo is private. |
| C-SEBT | Code for America Summer EBT portal | Rejected | Active, and tied to DC and Colorado deployments. It does not compute eligibility. No eligibility error was reproduced. |
| C-USA | USAGov Benefit Finder | Rejected | The eligibility questionnaire was removed from `usagov-2021` on 2026-09-15. The live page is category search. |
| C-NAVA | Nava OSCER | Rejected for this window | Medicaid eligibility bugs exist and are unfixed. Recent merges are Nava staff only. |
| C-HFLA | Hack for LA / City of LA | Not started | No repository was audited in this pass. |

## Ready

### C-DIO-1497 — Dioptra runs the artifact-plugin snapshot

Packet: `dioptra/PACKET.md`. Draft: `dioptra/PULL_REQUEST.md`. Patch: `dioptra/0001-run-the-task-plugin-snapshot.patch`.

Federal. NIST, CC BY 4.0. `dev` `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4`.

On unmodified `dev`, the issue's case writes `20` instead of `30`. After the patch, 5 new tests and the 3 existing worker tests pass (`8 passed`). The patch also keeps a shared helper class as one object, which `dioptra_optic` needs for `isinstance`.

Issue #1497's author asked maintainers which of three designs to use and has not opened a pull request. This patch is a fourth design and says so. Do not open it without that context.

Staff pull requests merge the same day. Outside pull requests #1459 (since 2026-11-18), #1496, #1511, #1514, and #1516 have no reviews. A merge by 2027-02-15 is possible. A merge inside three weeks is not the pattern. A merge to `dev` is not release 1.2.4.

Do not also file #1518 or #1519. Those were opened 2026-12-16 by francisco-carneiro. #1518 matches `metric.value = metric_value` in `JobIdMetricsService.update`.

Academic link: an evaluation record names one plugin version and the worker executed another. Acceptance would make the federal measurement runtime use the version it records, for this dual-role case.

### C-PE-9176 — California MCE gross limit

Packet: `policyengine-us/PACKET.md`. Draft: `policyengine-us/PULL_REQUEST.md`. Patch: `policyengine-us/0001-ca-mce-published-gross-standard.patch`.

Nonprofit. Not a California or federal system. BEA uses the model for tax statistics. The Atlanta Fed memorandum is a validation arrangement with the Policy Rules Database. Neither owns this repository. A merge does not change CDSS.

`main` `be17e29199a17ec43d924ea28320c93b6a8316a8`. Unmodified formula: a two-person household at the published $3,526 January 2026 limit is ineligible (`[0, 0]` against `[1, 0]`). The published figures checked are ACIN I-46-25 via the LA County chart ($2,610 / $3,526) and ACIN I-40-26 via the Santa Clara County chart ($3,608 for two people from October 1, 2026). After the patch, both YAML files pass (`68 passed`), including the existing Hawaii and other-state cases.

Repeat contributors have been merged the same day. One outside pull request took 37 days (#10774, 2026-11-10 to 2026-12-17). February 15 is plausible. Two weeks is not guaranteed.

Two further California CalWORKs errors were run on policyengine-us 2.238.9 and are not patched here.

- Issue #11037. A Los Angeles parent and child with countable applicant income exactly equal to the Region 1 MBSAC ($18,312) is paid $2,904. CDSS MPP 44-207.11 requires income less than the MBSAC. One dollar over already yields $0. Pull request #11038 has been open since 2026-11-16 and has a changes-requested review. Do not open a second patch.
- Issue #11791. No pull request. An elder receiving CAPI stays in the assistance unit, which MPP 44-133.21 allows, and the model still counts the elder's $6,000 of Social Security. The grant is $10,992 instead of $16,992. The exclusion is a local change to the three CalWORKs income formulas. That is the next PolicyEngine patch if a third one is wanted.

Among merged pull requests since 2026-06-18 from people outside the core maintainer list, the median time from open to merge was about 3 days. None of those authors had association `NONE`. A first-time account is rarer than that median.

Academic link: a computational eligibility test rejects a household the state's published monthly table includes. Acceptance would be a correction to that determination in the model, not a change to a government eligibility system.

## Not ready

### C-NYC — ACCESS NYC

`NYCOpportunity/ACCESS-NYC-Rules` describes itself as the Drools rules for https://access.nyc.gov/eligibility. Last push 2026-12-03, release 1.49, Joy Lan only. `benefits-screening-rules` is a Python replatform. Its `main` still has Fair Fares size-1 at `23940` (`src/rules/thresholds.yaml`). Current Drools `S2R034.drl` uses `31920`, which is the City's 2026 one-person figure (200% of $15,960). The Python `prod` branch last moved 2025-07-02. Max Ghenis's accuracy pull requests in May 2026 were closed without merge. There is no license and no contributing guide. A Python correction would not, on this evidence, change the screener New Yorkers use.

Drools sizes 1–8 match the City Fair Fares page. Neither engine applies the City's extra $11,360 past eight people. That gap was read, not patched.

### C-JF — JustFix Good Cause

https://github.com/JustFixNYC/gce-screener. Nonprofit. Live site `goodcausenyc.org` returned HTTP 200. Last push 2026-12-01. No `author_association` NONE merge in the last year.

A local Node check against the current expressions: a certificate of occupancy dated `2009-01-15` is treated as covered, because the cutoff is `new Date(2009, 1, 1)` (February 1) and a date-only string parses as UTC. HPD's page says homes built on or after January 1, 2009 are exempt. The studio rent cutoff in code is $6,193; the DHCR August 2026 notice's NYC efficiency figure at 245% of fair market rent is $6,196, and rent equal to the cutoff is treated as not covered. HPD's wording is "more than" 245%.

A patch is justified. It was not written in this pass. Review depends on a JustFix member. There is no evidence a first outside pull request lands inside three weeks.

### C-PRD — Atlanta Fed

https://github.com/Research-Division/policy-rules-database. GPL-3.0. The org display name is the Atlanta Fed research division. `main` `4768cca5247ec3136c5ea6605e7c9fef938034ee`, 2026-12-11, staff. CLIFF Snapshot, Dashboard, and Planner are hosted apps, not this repository. No `CONTRIBUTING` file. No merged pull request with `author_association` NONE was found. Closed outsider pull requests were not merged.

A read of `functions/benefits_functions.R` at that commit reported `agePerson > 60` where 7 CFR 271.2 defines elderly as 60 or older. That comparison was not re-run here and is not a patch. Ask `cliff@atl.frb.org` only if Thomas wants a maintainer path; do not treat a pull request as likely to be reviewed.

### C-CQL — next place to look for a fast review

`cqframework/cql-execution` and `cqframework/clinical_quality_language`. Not federal. The Clinical Quality Language README describes a CMS and ONC public-private partnership. Non-member logic fixes were merged in 1 to 15 days in late 2026 (for example cql-execution #423, 14 days; #387, 1 day; clinical_quality_language #1973, 15 days).

Unclaimed bugs named in that search, not reproduced here: cql-execution #414 (invalid date components) and #415 (`Message` with severity `Error` does not stop evaluation), and clinical_quality_language #2014 (`Log(1000, 10)` floored to 2.99999999). Several other December correctness pull requests are already open. Do not stack another one on top of those.

### C-OASIM — organ allocation, narrow

https://github.com/HHRI-Transplantation/organ-allocation-simulator. Last push 2026-12-08. This is not `HHS/OASim`. The link used here is that an HHRI collaborator also works on the HRSA-funded federal match-run repo, and this Python tree calls itself oasim. Pull request #3, an outside waitlist-staleness fix, was merged in 7 days (2026-11-19 to 2026-11-25). No open issue. A contribution would have to be a new tested defect. `HHS/OASim` itself has only documentation merges from other federal open-source staff.

Other federal or federal-adjacent repos checked in the same pass and not queued: `DSACMS/MedicareClaimsPricerSource` (outsider merges were housekeeping; maintenance is marked internal), `projecttacoma/fqm-execution` (a real zero-value bug, #381, acknowledged by MITRE and still open; merges are MITRE staff), `usnistgov/ai-metrology-submissions` (last push 2026-09-14; outside metric pull requests from September onward are still open), and `PolicyEngine/policybench` (evaluation bugs filed by the founder, who also merges the pull requests).

### C-MFB — MyFriendBen

`MyFriendBen/benefits-api` moved on 2026-12-18. `MyFriendBen/benefits-calculator` moved on 2026-12-17. Gary Community Ventures incubated it. The screener uses PolicyEngine for some calculations. The marketing site says it is offered in nine states and that national partners include state governments, without naming the agencies or the scope. That sentence is not a government software contribution. The AI service (`mfb-ai-service`) is not a public repository. `screener/assistant.py` is a proxy that is supposed to recommend only programs the results page already shows. No eligibility bug was verified. GitHub search found no merged `author_association` NONE pull request.

## Rejected

### C-SEBT

`codeforamerica/sebt-self-service-portal`. README names Colorado and DC as deployments. The DC site https://sunbucks.dc.gov/ returned HTTP 200. The portal asks a state connector whether a child is already enrolled. Income eligibility stays in the state system. No decision in this repo was shown to contradict a Summer EBT rule. Merges in the last year are staff, members, and bots. License is PolyForm Noncommercial.

### C-USA

`GSA/px-benefit-finder` is archived (2026-02-05) and its README says the tool moved into `usagov/usagov-2021`. That claim is stale. Commit `150b37bca3` on 2026-09-15 deleted `sources/benefit-finder/` and the Drupal benefit-finder module. Current `dev` (`d98349d`, 2026-12-17) ranks CMS-tagged pages in `benefitSearch.js`. https://www.usa.gov/benefit-finder on 2026-12-18 is "Find benefits by category." No open issue is about eligibility misclassification. No merged `author_association` NONE pull request was found. There is no eligibility function left to patch.

### C-NAVA

`navapbc/oscer` is Nava PBC's Medicaid community-engagement tool, pushed 2026-12-14. Issues #983, #846, and #845 are real-looking logic bugs. Merges in the recent window are Nava staff. Not a path that has accepted an outsider.

## Not started

Hack for LA and other City of Los Angeles repositories were not audited. `CityOfLosAngeles/tdm-calculator` was only named, not read.
