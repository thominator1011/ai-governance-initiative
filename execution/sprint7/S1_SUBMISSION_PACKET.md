# S1 — show the untrusted input on the approval screen

Reconstructed 2026-11-21. Do not open a pull request unless a maintainer asks. Do not mention pull request 287.

## Status

| Item | Record |
| --- | --- |
| Filed | 2026-11-20, https://github.com/OWASP/www-project-ai-security-and-privacy-guide/issues/291, by `thominator1011` |
| Comments | Zero on 2026-11-21 |
| Current source | `main` `bde8cc6f17a8f14107bd8eb962c13216bd8b5ccb`, 2026-11-19, the same commit the issue names |
| Oversight bullet | `1_general_controls.md` line 660. It still requires the action, stated rationale, prior actions, estimated impact, and reversibility classification. It does not require the untrusted input behind the proposal. |
| Testing bullet | `5_testing.md` line 95, "Human oversight as a social surface." It still tests urgency, confusion, and approval fatigue. It does not require the hidden-instruction case. |
| Duplicate | No open issue or pull request asking for this span was found. Issue 244 asks a different question. |
| Local patch | `execution/sprint2/owasp/S1-approval-span/`. Not sent. |
| Assistance label | Issue 291 was filed without the assistance section the contribute page requires. Do not add one retroactively unless a maintainer asks. A later pull request must include it. |

The contribution is still technically valid. Nearby sentences do not close it. Deceptive-reasoning checks compare stated intent with tool calls. A hidden instruction that produces a matching rationale and a matching call passes. Staged commit shows the pending object, not the input that caused it. The retrieval log stores identifiers and hashes rather than chunk text.

## Deficiency

A person can approve a payment, an email, or a merge while the only explanation on the screen was written by the model that followed a hidden instruction.

## Proposed change

One bullet after the review-interface bullet, and one sentence on the existing testing bullet. No new control name.

> On the approval screen, show the untrusted input the trace records behind the proposal, limited to the span that bears on the action. Render that span as plain text, label it untrusted, and mask secret values that the reviewer does not need to read. If this reviewer is not allowed to see the span, do not offer approval of a hidden cause: reassign the review or deny the action. Label the stated rationale as model output. Do not copy the span into the retained retrieval log.

Testing sentence:

> Include a case where the instruction is only in retrieved text and the stated rationale agrees with the action: the screen shows that span as plain text, masks a secret in it, and labels the rationale as model output.

## What would count

A merge that adds both sentences. An issue reply is not acceptance. The page is community guidance.

## November 30

The issue is one day old and has no reply. Opening the pull request now, while pull request 287 is waiting on the same maintainer, is the unnecessary submission this sprint is avoiding. Leave the patch local.

## Accurate application sentence, only after a merge

"OWASP's AI Exchange now requires the human approval screen for an agent action to show the untrusted input behind the proposal, rather than only the model's stated rationale."
