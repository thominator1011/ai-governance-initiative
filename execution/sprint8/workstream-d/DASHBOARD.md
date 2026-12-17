# Acceptance dashboard — 2026-12-14

Workstream D only. Evidence is the public URL. "Accepted" means a maintainer commit that contains the change. An approval, a comment, or a prepared draft is recorded under its own column.

| ID | Item | Proposed | Submitted | Approved | Merged | Formally released | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-001 | AISVS C9.5.8 fail-closed when the policy decision does not arrive | Local issue, then maintainer wording | 2026-11-18, issue 1232 | Maintainer agreed 2026-11-19 and wrote the pull request | 2026-11-21, into `1.02-dev`, commit `cd93e2e5` | No. Tags stop at v1.01 (2026-10-16). Re-read 2026-12-14: the row is still in the draft. | https://github.com/OWASP/AISVS/pull/1236 |
| C-002 | Exchange: deny the action when the policy engine is unreachable | One-clause patch | 2026-11-18, pull request 287 | `RogerS-UI1` approved 2026-11-20. DanPazlev commented 2026-11-27 and allowed the text to stay. | No. `main` `b9387524` still has the fail-open choice. | No. Community guidance, and the page has not changed. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 |
| S1 | Approval screen shows the untrusted content | Issue text | 2026-11-20, issue 291 | No | No. Pull request 305, by another contributor, is open and credits 291. Head `d2829be`, 2026-12-12. | No | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305 |
| C-003 | DPV: which relation tests category membership | Primer parent-path example and PD special-category test | 2026-11-18, comment on issue 484. Pull request 502, narrowed 2026-12-15, head `cd13ecad` | Maintainer feedback 2026-12-15. Not an approval of the wording. | No | No. DPV 2.3 unchanged. | https://github.com/w3c-cg/dpv/pull/502#issuecomment-7733462945 |
| C-005 | GPC: loaded document keeps the preference until the next top-level navigation | Test and spec question | Issue 165 on 2026-11-18. Test pull request 65548 on 2026-11-20. | No. Editor closed 165 on 2026-11-19 by quoting the existing rule. No test review. | No. GitHub reports the pull request mergeable and blocked on a required review. | No. GPC is the 24 September 2026 Working Draft. | https://github.com/web-platform-tests/wpt/pull/65548 |

## Exact next action

None of these is approved to post, push, or open.

| Item | Next action | Do not |
| --- | --- | --- |
| Pull request 287 | Posted 2026-12-15T02:55:09Z. Wait for Rob to merge. No commit. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287#issuecomment-7721685555 |
| Pull request 305 | No comment. Watch for a review or a merge. | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305 |
| DPV 502 | He said at 13:38Z not to update the pull request. No further comment or push. Local patch is held. Not merged. | https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736848159 |
| WPT 65548 | Reviewer request posted 2026-12-15T02:55:10Z. If there is no reply by 2027-01-05, one Matrix note. No assertion change. | https://github.com/web-platform-tests/wpt/pull/65548#issuecomment-7721685907 |
| Screen Wake Lock 390 | Submitted 2026-12-15. Wait for Marcos or Reilly. Not merged. | https://github.com/w3c/screen-wake-lock/pull/390 |
| Further AISVS rows | Still waiting on issue 1257. No new issue filed. | `ADDITIONAL.md` |

Packets from this pass live in `execution/sprint8/workstream-d/`. The status table with dates is `VERIFICATION_LOG.md`.
