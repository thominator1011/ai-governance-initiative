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

## 2026-12-20, Workstream C technical pull requests

Opened as `thominator1011`. Recorded as submitted, not accepted. Left unchanged pending review. Rechecked December 20, 2026: all three remain open, with no reviews, no comments, and no merge.

| Item | State | Public URL |
| --- | --- | --- |
| PolicyEngine #9176 | submitted, not accepted | https://github.com/PolicyEngine/policyengine-us/pull/12721 |
| CQL #415 | submitted, not accepted | https://github.com/cqframework/cql-execution/pull/435 |
| CQL #428 | submitted, not accepted | https://github.com/cqframework/cql-execution/pull/436 |

## 2026-12-20, Workstream A technical submissions

Opened or posted as `thominator1011`. Recorded as submitted, not accepted. Held items were not submitted.

| Item | State | Public URL |
| --- | --- | --- |
| Benefits Recommender language metadata | submitted, not accepted | https://github.com/cagov/benefits-recommender/pull/33 |
| climakitae #777 | submitted, not accepted | https://github.com/cal-adapt/climakitae/pull/845 |
| climakitae #777 review tag | comment posted after review-request refusal | https://github.com/cal-adapt/climakitae/pull/845#issuecomment-7882299213 |
| Engaged California demographic counts | issue opened | https://github.com/cagov/caldata-engaged-california/issues/259 |
| DWR #92 | comment posted | https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool/issues/92#issuecomment-7882271312 |
| GTFS Validator #1637 | comment posted | https://github.com/MobilityData/gtfs-validator/issues/1637#issuecomment-7882271594 |
| OpenDSM #662 | comment posted | https://github.com/opendsm/opendsm/issues/662#issuecomment-7882271905 |
| GTFS Validator #1775 | submitted, not accepted | https://github.com/MobilityData/gtfs-validator/pull/2332 |
| OpenDSM #661 | submitted, not accepted | https://github.com/opendsm/opendsm/pull/676 |
| OpenDSM #665 | submitted, not accepted | https://github.com/opendsm/opendsm/pull/677 |

OpenDSM #676 and #677 were committed with `Signed-off-by: appofanGithub <125628460+appofanGithub@users.noreply.github.com>` after the contributor authorized that sign-off. DCO checks passed. The Test workflows are `action_required`.

GTFS #2332 was opened without Slack contact. CLAassistant reports that the Contributor License Agreement is not signed. The pull-request workflows are `action_required`.

Not submitted: GTFS #1960, OpenDSM #663, Cal-ITP #4395, DWR code patches, Engaged California population/vocabulary/parser patches.

## 2026-12-22, UCLA technical sprint

Opened or posted as `thominator1011`. Recorded as submitted, not accepted. Personal-review boxes were left unchecked. Cal-Adapt #848 was not opened. Cal-Adapt #845 was not modified, and no new reply was posted.

| Item | State | Public URL | CI / remaining blocker |
| --- | --- | --- | --- |
| ACM #424 | submitted, not accepted | https://github.com/uclaacm/membership-portal-ui/pull/438 | First-time workflow `ESLint` is `action_required`: https://github.com/uclaacm/membership-portal-ui/actions/runs/51005568513 |
| ACM #433 | submitted, not accepted | https://github.com/uclaacm/membership-portal-ui/pull/439 | First-time workflow `CI` is `action_required`: https://github.com/uclaacm/membership-portal-ui/actions/runs/51005577362. Depends on draft PR #423. |
| CDL #792 | submitted, not accepted | https://github.com/CDLUC3/dmptool-utils/pull/38 | No GitHub Actions workflows in the repository. |
| UC OSPO #215 | comment posted; waiting for assignment | https://github.com/UC-OSPO-Network/education/issues/215#issuecomment-7942341465 | Issue remains unassigned. No catalog PR. |

The three pull-request commits also contain `Co-authored-by: Grok Build <cursoragent@cursor.com>`, added by the local commit hook.

## 2026-12-22, UCLA research infrastructure

Opened or posted as `thominator1011`. Recorded as submitted, not accepted. table-synthesizers #49 was not submitted. Existing C-012 through C-015 submissions, Cal-Adapt #845/#848, and the outreach calendar were not modified.

| Item | State | Public URL | CI / remaining blocker |
| --- | --- | --- | --- |
| OpenVLHarness VERBOSE | submitted, not accepted | https://github.com/uclanlp/OpenVLHarness/pull/15 | First-time workflow `tests` is `action_required`: https://github.com/uclanlp/OpenVLHarness/actions/runs/51125100366 |
| CaLab #146 | submitted, not accepted | https://github.com/miniscope/CaLab/pull/863 | First-time workflow `CI` is `action_required`: https://github.com/miniscope/CaLab/actions/runs/51125111751 |
| CaLab #510 | submitted, not accepted | https://github.com/miniscope/CaLab/pull/864 | First-time workflow `CI` is `action_required`: https://github.com/miniscope/CaLab/actions/runs/51125114970 |
| table-synthesizers #96 | comment posted; waiting for contract choice | https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96#issuecomment-7961101946 | No patch. Issue remains open. |

The three pull-request commits also contain `Co-authored-by: Grok Build <cursoragent@cursor.com>`, added by the local commit hook.

## 2026-12-23

Verified and, where approved, published as `thominator1011`. Cal-Adapt #848 was not opened.

| Item | State | Public URL | Notes |
| --- | --- | --- | --- |
| climakitae #845 | submitted; up to date with `main`; not merged | https://github.com/cal-adapt/climakitae/pull/845 | Head `2f81cac517054c7d8e2156bf68325ca32d6595bf` merges upstream `main` `99ff1266`. Approved comment: https://github.com/cal-adapt/climakitae/pull/845#issuecomment-8009062235. Workflows on the new head are `action_required`. Docs coverage is expected to fail for an outside contributor. |
| climakitae #848 | held; unpublished | https://github.com/cal-adapt/climakitae/issues/848 | Issue remains open. No pull request from this account. |
| ALCF skills #8 | merged | https://github.com/argonne-lcf/alcf-agent-skillset/pull/8 | Merged 2026-12-23T20:42:01Z by `jtchilders`. Merge commit `697b84722d3583aa8e62cfab0264ce6476cfd899`. `main` now has the Aurora, Crux, and Polaris queue-limit corrections. |
| ALCF Build Registry | failed after merge; no new change | https://github.com/argonne-lcf/alcf-agent-skillset/actions/runs/50508085064 | Attempt 1 on 2026-12-19 was `action_required`. Attempt 2 on 2026-12-23 failed because `scripts/build_registry.py` rewrote `INDEX.md` from `Last built: 2026-12-19` to `2026-12-23`. The workflow ignores only `generated:` lines, which covers `skills.yaml` and not the `INDEX.md` date. The same date-only diff failed the post-merge `main` run https://github.com/argonne-lcf/alcf-agent-skillset/actions/runs/51433506971. Skill count stayed 18. No follow-up commit was made. |
| ARIA Practices #3516 | comment already posted; no new follow-up | https://github.com/w3c/aria-practices/issues/3516 | Latest comment is from `eshaanjain26` on 2026-12-22, association `NONE`. No editor reply. The example still uses `aria-modal="true"` without `inert`. Wait for a maintainer choice. Do not post or open a pull request without approval. |
