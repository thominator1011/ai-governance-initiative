# Verification log — 2026-12-14

Checked from the GitHub API, the current AISVS `1.02-dev` file, Exchange `main` `b9387524`, DPV `dev` `5a50dad`, https://www.w3.org/TR/gpc/, https://www.w3.org/TR/webdriver2/, and the wpt.fyi result files for pull request 65548. Nothing in this file was posted.

Statuses stay separate. A review approval is not a merge. A merge into a development draft is not a numbered release. A filed comment is not an adopted document. A prepared reply is not a submission.

The 2026-11-21 snapshot remains `execution/sprint7/ADMISSIONS_VERIFICATION_LOG.md`. This file does not replace that snapshot.

## C-001 — AISVS C9.5.8

| Status | Date | Evidence |
| --- | --- | --- |
| Proposed | before 2026-11-18 | Local issue and patch. Not the text that merged. |
| Submitted | 2026-11-18 | https://github.com/OWASP/AISVS/issues/1232 |
| Maintainer agreed | 2026-11-19 | Comment by `jmanico` |
| Merged into the development draft | 2026-11-21 | Maintainer pull request https://github.com/OWASP/AISVS/pull/1236, commit `cd93e2e5c08f37188b6c8032d5335153828c2976`. Not authored by this project. |
| Still in the draft on re-read | 2026-12-14 | `1.02-dev/en/0x10-C09-Orchestration-and-Agentic-Action.md`, row 9.5.8: "Verify that when the policy decision point for an agent action does not return a decision within the defined timeout, the runtime blocks the action." Level 2. |
| Formally released | Not happened | Newest release tags are v1.0 and v1.01, both published 2026-10-16. Neither contains this row. |

## C-002 — Exchange unreachable policy engine

| Status | Date | Evidence |
| --- | --- | --- |
| Proposed | before 2026-11-18 | `contributions/T002-Exchange/` |
| Submitted | 2026-11-18 | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 |
| Review approved | 2026-11-20 | `RogerS-UI1`, state `APPROVED` |
| Further comment, not an approval and not a rejection | 2026-11-27 | `DanPazlev`, break-glass wording, and an explicit option to keep the approved text |
| Merged | Not happened | Open on 2026-12-14. Head still the one-clause diff. `main` `b9387524` line 761 still offers the fail-open choice. |
| Published page updated | Not happened | https://owaspai.org/go/leastmodelprivilege is the check after a merge. |
| Reply prepared | 2026-12-14 | `execution/sprint8/workstream-d/EXCHANGE_287.md`. Not sent. |

## C-003 — DPV category membership

| Status | Date | Evidence |
| --- | --- | --- |
| Proposed comment | before 2026-11-18 | `contributions/T003-DPV-Membership/COMMENT.md` |
| Submitted | 2026-11-18 | https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608 |
| Maintainer response | 2026-11-25 | `coolharsh55`: the comment is too verbose; add short examples in the primer and a special-category check in the PD extension |
| Primer or PD text changed | Not happened | Templates on `dev` `5a50dad` still have the pre-existing extension paragraph, example E0002, and `owl:subClassOf` in both subtype tables. |
| Documentation patch prepared | 2026-12-14 | `execution/sprint8/workstream-d/0001-dpv-category-membership.patch`. Not opened. |
| Accepted or published | Not happened | No commit. DPV 2.3 is unchanged. |

## C-005 — GPC navigation-cache test

| Status | Date | Evidence |
| --- | --- | --- |
| Specification question submitted | 2026-11-18 | https://github.com/w3c/gpc/issues/165 |
| Editor replied and closed the question | 2026-11-19 | `SebastianZimmeck` quoted the cache rule. He did not edit the specification. |
| Test submitted | 2026-11-20 | https://github.com/web-platform-tests/wpt/pull/65548 |
| Reviewer assigned or approved | Not happened | `reviewDecision: REVIEW_REQUIRED`. The only comment is `wpt-pr-bot`. |
| Test merged | Not happened | Open. `mergeable: MERGEABLE`. Blocked on the missing review, not on a conflict. |
| Specification amended | Not happened | https://www.w3.org/TR/gpc/ is still the 24 September 2026 Working Draft. |
| Formally released as a W3C Recommendation | Not happened | The document is a Working Draft. A merged test would not change that. |
| Reviewer request prepared | 2026-12-14 | `execution/sprint8/workstream-d/WPT_65548.md`. Not sent. |

## S1 — approval-screen content, issue 291 and pull request 305

| Status | Date | Evidence |
| --- | --- | --- |
| Proposed | before 2026-11-20 | `execution/sprint2/owasp/S1-approval-span/` |
| Submitted as an issue | 2026-11-20 | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/issues/291 by `thominator1011` |
| Implementation pull request, other author | 2026-11-24, head updated 2026-12-12 | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305 by `vaibhavrvalakunde2006-gif`. The head credits issue 291. |
| Review approved | Not happened | `harshit1907` commented 2026-11-26. `DanPazlev` commented 2026-11-28. Neither is an approval. |
| Merged | Not happened | Open on 2026-12-14. |
| Comment prepared | 2026-12-14 | `execution/sprint8/workstream-d/EXCHANGE_305.md`. Not sent. |

## Not a result

Prepared text is not acceptance. A posted comment is not a merge. An open pull request is not incorporation.

## Executed 2026-12-15T02:55Z

Posted as `thominator1011` (user id 125628460). Nothing was merged.

| Item | Outcome | URL |
| --- | --- | --- |
| Exchange 287 | Comment posted. No new commit. The approved one-line diff is unchanged. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287#issuecomment-7721685555 |
| WPT 65548 | Reviewer request posted to `SebastianZimmeck`. Assertions unchanged. | https://github.com/web-platform-tests/wpt/pull/65548#issuecomment-7721685907 |
| DPV 484 | Pull request opened against `dev`. Commit `bbe6baec12d3ffc38e83294ed5dbbb3dc72f688b` on `thominator1011:dpv-484-category-membership`. Four Jinja templates. Generated HTML was rendered locally and not committed. Not merged. | https://github.com/w3c-cg/dpv/pull/502 |
| Exchange 305 | No comment. Head still `d2829be`. The author credited issue 291. The remaining "shaped the proposal" clause sits inside a sentence that already requires showing what the agent read, with reassign-or-deny when the reviewer cannot see that content. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305 |

SSH push to `thominator1011/dpv` failed because the machine key is a different GitHub account whose email is unverified. The branch was created with the GitHub API as `thominator1011`. That push failure is not a block on the pull request.

## Recheck 2026-12-15 morning

No new review on 287, 305, or 65548. No second reminder was sent.

| Item | State | What changed |
| --- | --- | --- |
| Exchange 287 | Open, mergeable, Roger's approval still stands. Our comment is the latest. | No reply from Dan or Rob. |
| Exchange 305 | Open, mergeable. Latest comment still Dan, 2026-11-28. | No new review. No comment added. |
| WPT 65548 | Open. Review still required. Our request is the latest human comment. | No reviewer reply. |
| DPV 502 | Open, mergeable, `mergeStateStatus: CLEAN`. No CI checks. | `coolharsh55` replied 2026-12-15T11:34:02Z. He will keep the pull request for discussion and apply the wording himself. He objects to renaming the OWL table cell from `owl:subClassOf` to `rdfs:subClassOf`. Reply posted: https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736467094. Not merged. |

## Narrowed 2026-12-15T13:33Z

The table rename does not match how the group names the OWL relation. The RDF serialisation of DPV-OWL uses `rdfs:subClassOf` (zero `owl:subClassOf` triples). The Manchester file uses `SubClassOf:`. Those are different layers. The documentation cell stays `owl:subClassOf`.

What the files do say, re-read on `5a50dad`: `pd:BloodType skos:broader pd:MedicalHealth` only. `pd:MedicalHealth skos:broader dpv:SpecialCategoryPersonalData, pd:External`. No `skos:broaderTransitive` triples. `pd-owl:BloodType rdfs:subClassOf pd-owl:MedicalHealth`, and Medical Health is `rdfs:subClassOf dpv-owl:SpecialCategoryPersonalData`. Both concepts are also `rdf:type` the special-category class.

Commit `cd13ecad89a0142fe517ae9ff0d71a9b2aa3b809`. Net diff is the primer aside `example-broader-parents` and the PD special-category example. Primer and PD HTML were generated with `300_generate_HTML.py` and not committed. Note: https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736704941. Status: revised submission, maintainer feedback received, not approved, not merged, not in the published primer.

WPT 65548 at the same time: still open, review required, mergeable, no reply after the 2026-12-15 request. No second reminder. No additional W3C issue or pull request was opened. Nearby open DPV fixes (494–501) and GPC issues (172–175) already have other authors.

Issue 329's claim that the Exchange has no OWASP LLM reference is not current: `2_threats_through_use.md` already cites LLM01:2026, and `ai_security_references.md` links the LLM Top 10. No pull request was opened for 329 or 331. AISVS 7.3.5 was requested by a maintainer on issue 1249 and is already written up by that author as issue 1261. It was not taken over.

## Hold 2026-12-15 evening

`coolharsh55` at 2026-12-15T13:38:19Z: the pull request does not need to be updated. After discussion the group will edit the documents. https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736848159. That follows the development guide: discuss first; minor wording is often applied by the group; do not edit generated HTML or RDF. https://github.com/w3c/dpv/wiki/Contribution-Guide#development-guide

No comment and no push in this pass. The public branch already contains `cd13ecad` from earlier the same day. That commit is a submitted diff, not an accepted change. The same net diff is the local patch `0001-dpv-category-membership.patch`. Leave it there until he asks for it.

WPT 65548 rechecked the same evening: still open, review required, head `939b4c943464a8767b128a6614634cb632d2e21d`. Latest human comment is still the 2026-12-15 request. No reminder.

Backup opportunities, not filed:

- Screen Wake Lock #389. Submitted as pull request 390 on 2026-12-15. See the section below. Not merged.
- Screen Orientation #291. Edgar Chen, 2026-12-09. The note and the existing tests (`event-before-promise.html`, `onchange-event.html`) put the change event before the promise resolves. The algorithm does the opposite. Marcos has not answered. Do not open a pull request until he says which order is intended. He is active here: he merged external fixes in November and opened WPT #66406 on 2026-12-10 for a different bug (#294), so #294 is his.
- Geolocation #210. Devices and Sensors resolved on 2026-10-29 to keep WGS84 and add a note about implementations that still report sea level. Marcos replied on 2026-11-12 that a WebKit patch is the better use of time. Do not open a spec pull request against that reply.

Not taken: GPC #114 (Anne and the last comment disagree, and it would sit in the same review queue as #65548). ARIA practices #2544 and #2446 already have open pull requests. Screen orientation #284 is one Marcos said he would send.

## Screen Wake Lock pull request 390 — 2026-12-15

Issue #389 was still open, with no comments and no other pull request. `gh-pages` is `120086cfc1`. Nothing after 18 November adds a queued task. Reilly's review on pull request 366 (comment 1556736121, 2024-04-09) asked for a task on the screen wake lock task source around the steps that change the document. Marcos agreed. The 2026 issue adds the constraint that `release()` stays synchronous.

The release algorithm still runs directly from `WakeLockSentinel.release()`. `wakelock-onrelease.https.html` asserts the event fired before `release()` returns. The new sentence is only in "Auto-releasing wake locks": when the user agent releases a sentinel on its own, it queues a global task on the screen wake lock task source with the document's relevant global object, and that task runs the existing algorithm. Visibility, loss of full activity, and permission revocation are not changed.

HTML Tidy 5.8.0, using `.tidyrc`, reported no warnings. The diff is `index.html` only. Pull request: https://github.com/w3c/screen-wake-lock/pull/390. Commit `962b8db9528898d8b1288c02867695494754393c`. Mergeable. No review. Not merged. A new WPT was not opened: the synchronous method is already tested, and no WebDriver command starts a user-agent release.

Rechecked the same night, no action taken: DPV 502 still open at `cd13ecad`, last comment still `coolharsh55` at 13:38Z. WPT 65548 still open, review required, head `939b4c9`, no reply after the 15 December request.

## IPR on pull request 390

The only GitHub status is `ipr`, state `failure`: "The following users' affiliation could not be determined: @thominator1011." https://labs.w3.org/repo-manager/pr/id/w3c/screen-wake-lock/390. That is the unknown-user case in https://www.w3.org/guide/github/repo-management.html. No review. The patch was not marked non-substantive. No further commit.
