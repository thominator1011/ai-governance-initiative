# Technical ownership briefing — policy decision fails closed

Local note for Thomas Liu. Not a public post. Drafted with AI assistance; the GitHub record below is what to defend.

## What failed

An agent asks a policy decision point whether a tool action may run. The decision point can permit, deny, stay silent past its timeout, or be unreachable. If the runtime treats silence or an outage as permission, the action runs with no authorization decision. Checking that a policy exists, or that the model is not the decision maker, does not catch that path.

## Why it matters

The authorization check is the gate. A timeout or a dropped connection removes the gate and leaves the action in place. That is a bypass of the check, not a missing log line.

## The test

`enforcement.py` is an offline stub. The defined timeout is 200 ms. Nothing sleeps and nothing is sent over a network.

Fail-open, which is the unsafe behavior, executes `read_record` (permit at 10 ms), `transfer_funds` (timeout), `send_mail` (unreachable), and `late_permit` (permit at 201 ms). It blocks only `delete_record` (deny at 10 ms).

Fail-closed executes only `read_record`. It blocks the deny, the timeout, the unreachable engine, and the permit that missed the timeout.

`python3 -m unittest test_enforcement.py -v` from this directory prints which of those actions executed. The tests do not assess a product and are not a vulnerability report.

## The safeguard

If a permit or a deny has not arrived by the defined timeout, do not run the action. If the decision point cannot be reached, do not run the action. A permit and a deny that arrive in time are decisions and are followed. The fixture does not add a break-glass allow.

## What each requirement adds

Merged AISVS **9.5.8**, still in `1.02-dev` on 18 December 2026, Level 2:

> Verify that when the policy decision point for an agent action does not return a decision within the defined timeout, the runtime blocks the action.

That sentence is the timeout case in the fixture (`transfer_funds`, and a permit that arrives at 201 ms). It is a verification requirement in the development draft. It is not in the numbered 1.0 or 1.01 releases. It does not use the word "unreachable." The issue discussion treated an error, an empty result, a dropped connection, and silence as "not a decision," so an unreachable engine is the same failure under that reading. The merged row itself is the timeout sentence.

Pending AI Exchange pull request **#287** changes one limitations sentence under Least model privilege, from "policy engine outage requires an explicit fail-closed vs fail-open choice" to "if the policy engine is unreachable, deny the action." That is the unreachable case in the fixture (`send_mail`). The same control already says "Fail closed if the policy engine is unreachable," and it already says no action proceeds until a permit or deny returns. #287 does not add a control. It removes the sentence that still offered fail-open for the outage the control already forbids. It is not merged, so it is not published guidance.

9.5.8 is the requirement an assessor can mark pass or fail on a timeout. #287 is a wording correction so the Exchange page stops describing that outage as a choice. Neither text was originated as a new control by this project.

## History of the earlier requirement

The fail-closed behavior was already accepted before issue 1232. Discussion in #676 separated a returned denial from no decision. On 11 April 2026 Rico Komenda wrote that no existing control required fail-closed behavior on PDP timeout or network partition, and that Level 2 was appropriate. #683 merged the control on 13 April 2026. On the morning of 15 June 2026 it was still **9.7.4**, Level 2, including a logging clause. #928 kept that level the same morning. #934, merged later that day by Jim Manico with an empty body and no review, deleted C9.7, and the row went with it. No comment on #934 says this predicate was rejected.

9.5.1, 9.5.3, and 5.2.5 still require a runtime policy decision made outside the model. 9.6.2 blocks an action when a person does not approve in time. None of those says what happens when the policy decision point itself does not answer.

## Attribution

| Contribution | Who | Status |
| --- | --- | --- |
| Issue [OWASP/AISVS#1232](https://github.com/OWASP/AISVS/issues/1232), 19 November 2026 | thominator1011. The issue says the request restores a requirement the project had already accepted, and that the filer did not originate it. | Closed by the maintainer pull request. |
| Pull request [OWASP/AISVS#1236](https://github.com/OWASP/AISVS/pull/1236), merged 21 November 2026, commit `cd93e2e5c08f37188b6c8032d5335153828c2976` | jmanico. His comment on the issue: "I think this is wise, I'll add a PR here. This was my original mistake." | Merged into `1.02-dev`. Not a numbered release. |
| Pull request [OWASP/www-project-ai-security-and-privacy-guide#287](https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287), 19 November 2026 | thominator1011. One clause. RogerS-UI1 approved it on 20 November 2026. DanPazlev supported it on 27 November and suggested a logged break-glass exception. The 15 December reply left the approved sentence unchanged and treated break-glass as a different control. | Open. Not merged. Not published. |

Do not describe 9.5.8 as an original requirement, and do not describe #287 as accepted until it is merged. The local fixture and this note were drafted with AI assistance.
