# Submission log

Submitted on 2026-11-18 by GitHub account `thomasLiu963`, later renamed `thominator1011` (user id 125628460). Status words stay separate: drafted, reviewed, approved, submitted, merged, published, numbered release.

C-001 is merged into the AISVS 1.02 development draft. It is not in a numbered release. C-002 is review-approved and not merged. C-003 and C-005 are submitted and not accepted.

The SSH key on this Mac still authenticates as `thomasRespan`. It was not used. Issues, the comment, the fork, the branch, and the pull request were created with the `thomasLiu963` login over HTTPS.

## Results

| ID | Register | Institution | State | Public URL | External feedback | Acceptance criterion | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T001 | C-001 | OWASP AISVS | merged into the 1.02 development draft; not a numbered release | https://github.com/OWASP/AISVS/pull/1236 | Maintainer agreed 2026-11-19 and authored the pull request | Met for the development draft on 2026-11-21. | None. Do not file a duplicate. |
| T002 | C-002 | OWASP AI Exchange | submitted; review approved; not merged | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 | Approved by `RogerS-UI1` on 2026-11-20. DanPazlev commented 2026-11-27. Reply posted 2026-12-15. | A merge that removes the fail-open choice and denies the action when the policy engine is unreachable. | Wait for a merge. https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287#issuecomment-7721685555 |
| T003 | C-003 | W3C Data Privacy Vocabulary | pull request open; maintainer feedback; not merged | https://github.com/w3c-cg/dpv/pull/502 | `coolharsh55` 2026-12-15T13:38Z: do not update the pull request; the group will edit the documents. | Published primer and PD text with the two examples. | Hold. No further comment or push. https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736848159 |
| T005 | C-005 | W3C Global Privacy Control | test submitted; reviewer requested; not reviewed | https://github.com/web-platform-tests/wpt/pull/65548 | Editor closed issue 165 on 2026-11-19 by quoting the existing rule. Review request posted 2026-12-15. | A merge of the navigation-cache test, or a specification edit that changes the cache rule. | Wait. If no reply by 2027-01-05, one Matrix note. https://github.com/web-platform-tests/wpt/pull/65548#issuecomment-7721685907 |
| T006 | — | W3C Screen Wake Lock | pull request open; not reviewed; not merged | https://github.com/w3c/screen-wake-lock/pull/390 | Issue #389 opened by Marcos Cáceres. No review on the pull request yet. | A merge of the queued-task step into the Editor's Draft. | Wait for review. Do not send a reminder. |

## Checks after creation

- AISVS issue #1232 is open, authored by `thomasLiu963`. The `1.02` label was refused because that account cannot add labels.
- Exchange pull request #287 is open, authored by `thomasLiu963`. The diff is one insertion and one deletion in `content/ai_exchange/content/docs/1_general_controls.md`. The commit author and committer are `thomasLiu963`. The commit message also contains `Co-authored-by: Cursor <cursoragent@cursor.com>`, added by the local commit hook. The pull-request body contains the approved AI-assistance disclosure.
- DPV comment `6999347608` is on issue #484 and is authored by `thomasLiu963`.
- GPC issue #165 is open, authored by `thomasLiu963`. Its body starts with the Working Draft paragraph. The local preamble was not posted. No Web Platform Test pull request and no Chromium bug were opened.

## 2026-11-20

Filed by `thominator1011` (user id 125628460). Neither body contains an assistance section.

| Item | Channel | Public URL | What was checked first | Next action |
| --- | --- | --- | --- | --- |
| S1 approval span | GitHub issue | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/issues/291 | Exchange `main` still `bde8cc6f`. Review-interface bullet still line 660. Testing bullet still line 95. No open issue asked for the span. | Wait. No pull request unless a maintainer asks. Do not mention pull request 287. |
| GPC navigation-cache test | Pull request on `web-platform-tests/wpt` | https://github.com/web-platform-tests/wpt/pull/65548 | `master` `edb50e8` had no `navigation-cache` file. The five existing `gpc/` blobs were unchanged. Published section 3.2, 3.3, 3.4, and 8.1 were unchanged. Issue 165 stayed closed. | Wait. Two files only. No Chromium bug. Reviewer request was refused: this account cannot request reviews. |

## 2026-11-21

Read from the GitHub API and from wpt.fyi. Nothing new was posted.

| Item | State | Evidence |
| --- | --- | --- |
| AISVS issue 1232 | Closed 2026-11-21T13:34:53Z by `ottosulin` | https://github.com/OWASP/AISVS/issues/1232 |
| AISVS pull request 1236 | Merged 2026-11-21T13:34:51Z by Jim Manico. Commit `cd93e2e5c08f37188b6c8032d5335153828c2976`. Adds C9.5.8 and the Appendix B row. | https://github.com/OWASP/AISVS/pull/1236 |
| Exchange pull request 287 | Open, approved, mergeable, not merged. `main` `bde8cc6f` still has the fail-open sentence at the limitations paragraph. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 |
| WPT pull request 65548 | Open. No human reviewer. Chrome 160.0.8171.0, Firefox 163.0a1, and Safari 257 preview each report 0 of 1 passing subtests, harness status OK. | https://github.com/web-platform-tests/wpt/pull/65548 |
| Exchange issue 291 | Open. Zero comments. Oversight bullet still line 660. Testing bullet still line 95. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/issues/291 |
| DPV issue 484 | Open. One comment, ours. Updated 2026-11-19. | https://github.com/w3c-cg/dpv/issues/484 |
| DPV issue 486 | Open. Two comments, both 2026-09-09. Not sent. | https://github.com/w3c-cg/dpv/issues/486 |

## Not sent

T004, the FCC comment, the USAC resolution, the CDT letter, the LAUSD letter, incident-database reports, and D1/D2. The S1 patch was not sent. No reviewer request was posted on pull request 65548.

## 2026-12-14

Read from the GitHub API, the current drafts, and wpt.fyi. Nothing new was posted. Detail is `execution/sprint8/workstream-d/VERIFICATION_LOG.md`.

| Item | State | Evidence | Next action, not yet approved |
| --- | --- | --- | --- |
| AISVS C9.5.8 | Still in `1.02-dev`. Not in a release. Tags remain v1.0 and v1.01. | Row 9.5.8 re-read 2026-12-14 | None. `9.2.12` is now a different row. Do not file the old parameter issue at that number. |
| Exchange pull request 287 | Open, still the one-clause diff, still approved by `RogerS-UI1`. `main` `b9387524` still has the fail-open sentence. DanPazlev asked for a break-glass exception on 2026-11-27 and allowed the approved text to stay. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 | Reply in `execution/sprint8/workstream-d/EXCHANGE_287.md`. No commit. |
| Exchange pull request 305 | Open, other author, head `d2829be` (2026-12-12). Credits issue 291. No approving review. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305 | Optional comment in `execution/sprint8/workstream-d/EXCHANGE_305.md`. Do not edit their branch. |
| DPV issue 484 | Open. Maintainer asked for short examples on 2026-11-25. Templates unchanged on `dev` `5a50dad`. | https://github.com/w3c-cg/dpv/issues/484#issuecomment-7173236197 | Patch `execution/sprint8/workstream-d/0001-dpv-category-membership.patch`, against `dev` only. |
| WPT pull request 65548 | Open. Mergeable, blocked because a review is required. Chrome and Firefox fail `expected false but got true`. Safari does not implement the WebDriver action. | https://github.com/web-platform-tests/wpt/pull/65548 | Comment in `execution/sprint8/workstream-d/WPT_65548.md`. No assertion change. |

## 2026-12-15T02:55Z

Posted as `thominator1011`. Nothing merged.

| Item | What happened | URL |
| --- | --- | --- |
| Exchange 287 | One comment. No commit. Fail-closed wording kept. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287#issuecomment-7721685555 |
| WPT 65548 | Reviewer request to `SebastianZimmeck`. Test unchanged. | https://github.com/web-platform-tests/wpt/pull/65548#issuecomment-7721685907 |
| DPV 484 | Pull request 502 opened on `dev`. Commit `bbe6baec12d3ffc38e83294ed5dbbb3dc72f688b`. Not incorporated. | https://github.com/w3c-cg/dpv/pull/502 |
| Exchange 305 | No comment. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305 |

## 2026-12-15 morning

No reminder on 287, 305, or 65548. `coolharsh55` replied on DPV pull request 502 at 11:34Z and will apply the text himself. Reply: https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736467094. The pull request is not merged. No new pull request was opened.

## 2026-12-15, narrowed DPV 502

Commit `cd13ecad89a0142fe517ae9ff0d71a9b2aa3b809` on the same branch. Net diff against `5a50dad`: `template_primer.jinja2` (+7) and `template_pd.jinja2` (+8). The `owl:subClassOf` table edits are gone. Generated HTML was rendered locally and not committed. Note: https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736704941. This is maintainer feedback plus a revised submission. It is not an approved wording, not a merge, and not published documentation. WPT 65548 was not commented on again. No other W3C issue was opened.

## 2026-12-15, Screen Wake Lock 390

Pull request https://github.com/w3c/screen-wake-lock/pull/390. Commit `962b8db9528898d8b1288c02867695494754393c` on `gh-pages`. One paragraph in the auto-release section. `release()` is not changed. HTML Tidy 5.8.0 reported no warnings. Not reviewed. Not merged. DPV 502 was not touched. WPT 65548 was not commented on.
