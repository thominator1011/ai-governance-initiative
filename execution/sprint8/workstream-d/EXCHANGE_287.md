# Exchange pull request 287 — recommendation

Checked 2026-12-14 from the GitHub API and from `main` at `b938752401cdd9e8c49b20813e91b24c1401c691`. Nothing in this file was posted. Do not push a commit.

The November 21 note in `execution/sprint7/EXCHANGE_287_FOLLOWUP.md` is out of date. It told us to ping for a merge and not to change the diff. DanPazlev's comment on 2026-11-27 has to be answered first. A merge ping that ignores it is the wrong next message.

## What is on the pull request

https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287

| Fact | Record |
| --- | --- |
| State | Open. Not merged. |
| Diff | Still one insertion and one deletion in `content/ai_exchange/content/docs/1_general_controls.md`. Head `38276bc55ac61dac954e03eb4f286e1dd050e65b`. |
| Approved wording | "if the policy engine is unreachable, deny the action." |
| Review | `RogerS-UI1` approved 2026-11-20T11:17:38Z. No later review. |
| Merge gate | `mergeable: MERGEABLE`. `mergeStateStatus: UNSTABLE`. No check runs. That is not a failing required check. |
| `main` | `b9387524`, 2026-12-14. Line 748 still says "Fail closed if the policy engine is unreachable." Line 761 still says "policy engine outage requires an explicit fail-closed vs fail-open choice." |
| Who merges | `robvanderveer` merged pull requests 289 (2026-11-19), 320 (2026-11-29), and 332–336 (2026-12-10). |

## What the control already requires

Read at the pull-request head, `#LEAST MODEL PRIVILEGE`, agentic authorisation block:

- Deny-by-default. Agents hold no permissions unless explicitly granted.
- The policy decision point stays outside the agent. The agent receives permit or deny, not the policy.
- Synchronous gate: no action proceeds until a permit or deny returns.
- Runtime policy validation: fail closed if the policy engine is unreachable.
- An unresolved policy conflict defaults to deny.
- The agent does not assess its own risk, and it does not escalate its own permissions.

The limitations sentence is the only place that still offers a fail-open choice for the same outage. The approved clause removes that choice. It does not add a control.

## Break-glass

DanPazlev, 2026-11-27T14:40:32Z, asked for this wording, and said he is happy to see the pull request merge with it or as it is:

> If the policy engine is unreachable, deny the action by default; any fail-open path must be a documented break-glass exception with logging and a time limit.

That exception is not consistent with the requirements above.

A logged, time-limited allow while the engine is unreachable is an allow with no decision. Logging records the bypass. It does not authorize the action, and it does not keep the decision outside the agent. The sentence also names the path "fail-open," which is the choice this pull request exists to remove. Putting it in the limitations paragraph would again give two instructions for one event.

An availability-critical action can still run during an outage when a permit for that action already exists and the enforcement point can evaluate it locally. That permit is issued by a human principal while the engine is reachable, with a scope and an expiry. The agent cannot create it. That is a prior permit, not a fail-open path. It is a different control. This pull request does not specify it, and the limitations sentence is the wrong place to start it.

AISVS C9.5.8, merged into the 1.02 development draft on 2026-11-21, blocks the action when the policy decision point returns no decision. It has no break-glass clause. That row does not bind the Exchange. It is the same failure mode, already written without an outage exception.

## Recommendation

Keep the approved wording. Do not add a commit. A new commit would dismiss the only approval and expand a one-clause correction into a second authorization regime.

The technically stronger text and the text most likely to merge are the same text. Dan already accepted a merge as-is. Roger already approved it.

## Reply, if approved

Post once, on the pull request. Do not open an issue. Do not mention issue 291 or pull request 305.

```text
@DanPazlev A break-glass allow while the policy engine is down would put the contradiction back.

The same control already says deny-by-default, that no action proceeds until a permit or deny returns, and that the runtime fails closed if the policy engine is unreachable. A logged, time-limited allow during that outage is still an allow with no decision. The log records the bypass. It does not authorize it, and it does not keep the decision outside the agent.

An availability-critical action, such as a safety shutdown or containment, can still run during an outage when a permit for that action already exists and the enforcement point can evaluate it locally. That permit has to be issued by a human principal while the engine is reachable, with a scope and an expiry. The agent cannot create it. That is a prior permit, not a fail-open path, and it belongs in its own control.

This pull request only removes the fail-open choice from the limitations sentence. I am leaving the wording Roger approved on November 20.

@robvanderveer This is ready to merge when you have a moment. The diff is still that one clause.
```

## What success is

A merge commit on `main`, then the sentence at https://owaspai.org/go/leastmodelprivilege. The approval is not that result. The page is community guidance, not a de jure standard.

## Accurate application sentence, only after the merge

"OWASP published a correction I proposed to its AI Exchange: if an agent's policy engine is unreachable, the action is denied, rather than leaving a fail-open choice next to an existing fail-closed rule."
