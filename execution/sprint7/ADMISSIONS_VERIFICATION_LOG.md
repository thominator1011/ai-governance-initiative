# Admissions verification log

Checked 2026-11-21 from the GitHub API, the current AISVS files at the merge commit, https://www.w3.org/TR/gpc/, and wpt.fyi. Nothing in this file was posted.

Statuses are not collapsed. A review approval is not a merge. A merge into a development draft is not a numbered release. A filed comment is not an adopted rule.

## C-001 — AISVS C9.5.8

| Status | Date | Public evidence | What it is |
| --- | --- | --- | --- |
| Issue submitted | 2026-11-18 | https://github.com/OWASP/AISVS/issues/1232 | Filed by `thominator1011`, the renamed `thomasLiu963` account, user id 125628460. The issue reported that no current requirement said what happens when the policy decision point for an agent action returns no decision. |
| Maintainer agreed | 2026-11-19 | Comment on that issue by `jmanico` | "I think this is wise, I'll add a PR here. This was my original mistake. We need this, IMO." |
| Pull request opened | 2026-11-21 | https://github.com/OWASP/AISVS/pull/1236 | Authored and committed by Jim Manico. Not authored by this project. |
| Pull request merged | 2026-11-21T13:34:51Z | Merge commit `cd93e2e5c08f37188b6c8032d5335153828c2976` | Issue closed by `ottosulin` at 13:34:53Z. |
| Development standard updated | 2026-11-21 | `1.02-dev/en/0x10-C09-Orchestration-and-Agentic-Action.md` and `1.02-dev/en/0x91-Appendix-B_AI_Security_Controls_Inventory.md` at that commit | C9.5.8, Level 2: "Verify that when the policy decision point for an agent action does not return a decision within the defined timeout, the runtime blocks the action." Appendix B: "Runtime blocks an agent action when its policy decision point does not return a decision within the defined timeout." |
| Official standard released | Not happened | Locked v1.0 and v1.01 do not contain this row | A numbered 1.02 release would be a later event. |

Personal contribution: identified the regression and reported it. The safeguard had existed earlier as 9.7.4, added in pull request 683 and dropped when pull request 934 removed C9.7. This project did not invent the original requirement and did not write the corrective pull request.

Accurate application sentence: "In November 2026 I reported that the OWASP AI Security Verification Standard's development draft no longer required an agent action to be blocked when its policy decision point returned no decision. Maintainer Jim Manico agreed, and on November 21, 2026 he merged that requirement back in as C9.5.8 of the 1.02 development draft. I did not write the corrective edit, and the requirement is not yet in a numbered release."

## C-002 — AI Exchange unreachable policy engine

| Status | Date | Public evidence |
| --- | --- | --- |
| Pull request submitted | 2026-11-18 | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 |
| Review approved | 2026-11-20 | Review by `RogerS-UI1`, state `APPROVED` |
| Pull request merged | Not happened | Open on 2026-11-21. `main` `bde8cc6f` still says a policy-engine outage "requires an explicit fail-closed vs fail-open choice." |
| Published page updated | Not happened | https://owaspai.org/go/leastmodelprivilege is the check after a merge, and it was not re-fetched after a merge because there is no merge. |

Do not describe the approval as acceptance.

## C-005 — GPC navigation-cache test

| Status | Date | Public evidence |
| --- | --- | --- |
| Specification question submitted | 2026-11-18 | https://github.com/w3c/gpc/issues/165 |
| Editor replied and closed the question | 2026-11-19 | `SebastianZimmeck` quoted the existing cache rule. He did not edit the specification. |
| Test submitted | 2026-11-20 | https://github.com/web-platform-tests/wpt/pull/65548 |
| Reviewer assigned or approved | Not happened | `wpt-pr-bot` reported that no reviewers were assigned. |
| Test merged | Not happened | Open on 2026-11-21. |
| Specification amended | Not happened | https://www.w3.org/TR/gpc/ still states the cache rule. The document is a Working Draft, not a Recommendation. |
| California law amended | Not happened | This test does not enter the California Code of Regulations. |

## C-003 — DPV membership comment

Submitted 2026-11-18 at https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608. On 2026-11-21 the issue was still open, with that one comment. No primer change was found. Not accepted.

## S1 — approval-screen span

Submitted 2026-11-20 at https://github.com/OWASP/www-project-ai-security-and-privacy-guide/issues/291. On 2026-11-21 it had zero comments. Not accepted. The local patch was not sent.

## California filings

No California letter in this workspace has been sent. None is an agency recommendation, accepted wording, or adopted policy.
