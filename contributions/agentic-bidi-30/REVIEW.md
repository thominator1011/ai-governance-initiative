# Issue 30 — local review draft

Not submitted. No GitHub comment and no pull request. The repository asks substantive contributors to join the W3C Community Group and accept the Community License Agreement. That step needs Thomas's own approval.

## Question

[Issue 30](https://github.com/WICG/agentic-webdriver-bidi/issues/30) asks which error a restricted session returns when the access-control list does not allow a command, the origin is blocked, the session is paused, the command is outside the restricted set, or an in-flight command is aborted. The issue was opened on 20 November 2026 against an earlier ACL. The only comment is from OrKoN on 25 November 2026: new codes for new situations.

## Current requirement

The explainers say the command fails. They do not name an error code. Both `explainers/acl.md` on `main` and the same file in open pull request 72 point at issue 30 for that choice.

Since the issue was filed, the design changed:

- Pull request 53 removed a session-wide pause flag. A user pause now suspends grants (`active: false`) and sends `session.changed`.
- Pull request 72, updated 18 December 2026 and not merged, replaces per-navigable command lists with levels `read`, `act`, and `mutate`. It also splits allowed access from acquired access. An origin rule can block one command while the grant stays active.
- Pull request 64, not merged, adds grants for a whole user context.

`index.bs` is still a stub. The proposal says names and data shapes can change.

The disclosure rule already in the restricted-session explainer: the protocol must not publish the user agent's blocklist. An error applies only to an item the agent requested. A denial reason is chosen by the user agent and may be omitted.

## Draft mapping

Use one new code, `access denied`, for every access failure on a navigable the agent has already been shown. Use the existing code `no such frame` when the navigable id was never shown to this session. Use the existing code `unknown command` when the command is outside the restricted set. Use `invalid argument` for a malformed `session.requestAccess` call, which the explainer already treats as an error.

Do not add `session paused` or `origin blocked`.

Pause and revocation return the same error. The agent tells them apart from `session.changed`: a suspended grant stays in the list with `active: false`; a revoked grant disappears. On a pause, the agent waits. It does not send `session.requestAccess` while the user has the tab. On a revocation, it may request access again if the task still needs it.

An origin denial and a missing grant return the same error. A distinct origin error would tell the agent that a policy, rather than the user, blocked the site.

An in-flight command aborted by suspension or revocation returns `access denied`. The agent reads `session.changed` before it retries.

This disagrees with the one editor comment, which asked for separate codes so an agent can choose whether to request access, wait, or retry. The draft puts that choice on `session.changed`, which the agent already receives, so the error does not have to carry the cause.

## What this draft does not settle

- Whether editors will accept a new `access denied` code in the WebDriver BiDi error union. That union is owned by the BiDi specification, not only by this incubation repository.
- In-flight commands: issue 35 still asks whether a pause aborts them or lets some finish. Issue 8 asks whether a navigation that needs a new origin should pause instead of abort. This draft only names the error if the command is aborted.
- User-context grants in pull request 64. If that pull request merges, a pause of one tab suspends the whole user-context grant. The same denial code can apply, but the matrix has to be rewritten against the merged text.

## Readiness

A pull request is not ready. The ACL text is being rewritten in pull request 72, the error union needs an editor decision, and a substantive contribution needs Community Group membership and the license agreement. The local tests check the draft mapping only.
