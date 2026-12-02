# Submission log

Submitted on 2026-11-18 by GitHub account `thomasLiu963`, later renamed `thominator1011` (user id 125628460). Status words stay separate: drafted, reviewed, approved, submitted, merged, published, numbered release.

C-001 is merged into the AISVS 1.02 development draft. It is not in a numbered release. C-002 is review-approved and not merged. C-003 and C-005 are submitted and not accepted.

The SSH key on this Mac still authenticates as `thomasRespan`. It was not used. Issues, the comment, the fork, the branch, and the pull request were created with the `thomasLiu963` login over HTTPS.

## Results

| ID | Register | Institution | State | Public URL | External feedback | Acceptance criterion | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T001 | C-001 | OWASP AISVS | merged into the 1.02 development draft; not a numbered release | https://github.com/OWASP/AISVS/pull/1236 | Maintainer agreed 2026-11-19 and authored the pull request | Met for the development draft on 2026-11-21. | None. Do not file a duplicate. |
| T002 | C-002 | OWASP AI Exchange | submitted; review approved; not merged | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 | Approved by `RogerS-UI1` on 2026-11-20 | A merge that removes the fail-open choice and denies the action when the policy engine is unreachable. | Do not comment before 2026-11-24. Draft is `execution/sprint7/EXCHANGE_287_FOLLOWUP.md`. |
| T003 | C-003 | W3C Data Privacy Vocabulary | submitted | https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608 | none | Published primer text that states the membership relation for each serialisation, with the Blood Type example. | Wait. No second comment and no pull request. |
| T005 | C-005 | W3C Global Privacy Control | submitted | https://github.com/w3c/gpc/issues/165 | none | An editor comment that keeps or replaces the caching rule for an already loaded document. | Wait. The local test stays unsent. |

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
