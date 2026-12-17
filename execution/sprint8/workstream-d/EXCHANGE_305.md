# Exchange pull request 305 — review

Checked 2026-12-14. Nothing in this file was posted. Do not push to this branch. The pull request belongs to `vaibhavrvalakunde2006-gif`. Issue 291, which it cites, belongs to `thominator1011`.

https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/305

## State

| Fact | Record |
| --- | --- |
| Title | docs: clarify untrusted input in human oversight reviews |
| Head | `d2829be4214d1f72e6cc2aa4f03859ef316b1134`, 2026-12-12 |
| Diff | Three files. Four additions, two deletions. |
| Merge gate | `mergeable: MERGEABLE`. `mergeStateStatus: UNSTABLE`. No approving review. |
| Issue 291 | Still open. Zero comments. The discussion is on the pull request, not the issue. |

Commits, all by the pull-request author:

| Date | Message |
| --- | --- |
| 2026-11-24 | docs: clarify untrusted input in human oversight reviews |
| 2026-11-26 | docs: simplify human oversight review guidance |
| 2026-11-28 | docs: clarify sensitive data masking in oversight reviews |
| 2026-12-11 | docs: simplify untrusted input approval guidance |
| 2026-12-12 | docs: clarify sensitive data masking in oversight |

## What the head says

Oversight, after the review-interface bullet:

> On the approval screen, show reviewers what the agent read, not just its summary. If untrusted content from a document, web page, tool result, or agent message shaped the proposal, display it as plain text labelled untrusted. Mask credentials, tokens, personal data, and other information the reviewer is not authorised to see, following #SENSITIVE OUTPUT HANDLING. Label the rationale as model output. If the reviewer cannot see the relevant content, reassign the review or deny the action.

The bullet credits issue 291 in the visible sentence and in an HTML comment. Leave both.

`#MONITOR USE`, RAG retrieval bullet, adds: "Do not copy untrusted spans displayed on approval screens into retained retrieval logs."

Testing, "Human oversight as a social surface," adds the retrieved-text case: the screen shows that span as plain text, masks a secret in it, and labels the rationale as model output.

## Earlier review, against the current head

`harshit1907`, 2026-11-26, commented, not approved:

1. "The span that bears on the action" assumes a cause we usually cannot identify. Showing the untrusted content the agent read is achievable.
2. The retrieval-log sentence fits under `#MONITOR USE`.
3. Credit `@thominator1011`.

The author replied the same day. Credit is present. The log sentence is on the RAG retrieval bullet inside `#MONITOR USE`, which is the log the original proposal was about. Item 1 is only partly done. The lead sentence says show what the agent read. The next sentence still displays content only if it "shaped the proposal." That is the causal filter the review said not to rely on. A model, or a product that trusts the model, can omit the instruction and still match the sentence.

`DanPazlev`, 2026-11-28, asked for a definition of "secret" and a pointer to `#SENSITIVE OUTPUT HANDLING`. The head does both. The control's own description, read on `main` on 2026-12-14, is detection and masking of personal data, confidential identifiers, passwords, and tokens. The pointer matches that list. The control is written for model output, and the screen is showing retrieved content. Dan asked for a shared definition, and the examples line up. That is not a remaining defect.

No review after the 2026-12-12 commit. No one has approved the pull request.

## Remaining point

One technical point is still open: drop "shaped the proposal," and show the untrusted content the agent read during the task. If that sentence changes, the testing bullet should stop saying "that span" and should say the retrieved text is on the screen.

The reassign-or-deny rule is the right fail-closed default. Masking a token inside a passage the reviewer can still read is different from hiding the passage. The current bullet already sends the review away, or denies the action, when the reviewer cannot see the relevant content. That reading holds.

## Recommendation

Post the comment below if approved. Do not edit the branch, do not open a second pull request, and do not ask to remove the credit.

If the preference is to add nothing, monitoring is acceptable. The fail-closed rule, the plain-text requirement, the masking pointer, the test, and the attribution are already there. The causal clause is the only reason to write.

Do not ask `robvanderveer` to merge until that clause is either changed or explicitly left in.

## Comment, if approved

```text
@vaibhavrvalakunde2006-gif The plain-text label, the masking pointer to #SENSITIVE OUTPUT HANDLING, the reassign-or-deny rule, the test, and the credit to #291 are in place. The retrieval-log sentence is under #MONITOR USE, on the RAG retrieval bullet, which is where that prohibition belongs.

One clause still asks for a cause. "If untrusted content ... shaped the proposal" requires the implementation, or the model, to decide which content counted. The review on November 26 said that choice is not reliable, and that showing the untrusted content the agent read is the check that can be done. I would show that content and drop "shaped the proposal." The testing bullet still says "that span"; if the control changes, the test should say the retrieved text is on the screen.
```

## What would count as acceptance

A merge whose oversight bullet requires the untrusted content on the approval screen, rendered as plain text, with secrets masked and with reassign-or-deny when the reviewer cannot see it. An issue reply is not acceptance. The page is community guidance. The implementation was written by someone else. An application sentence can say the proposal was filed as issue 291 and taken up in pull request 305. It cannot say this project wrote the pull request.
