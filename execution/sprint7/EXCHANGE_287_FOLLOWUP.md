# Exchange pull request 287 — held follow-up

DRAFT. Do not post on 2026-11-21. Post only after a separate approval, and only if the pull request is still open.

## Why no comment today

`RogerS-UI1` approved https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 on 2026-11-20T11:17:38Z. The diff is still the one intended clause. GitHub reports it mergeable. There are zero check runs, so `mergeable_state: unstable` is not a failing required check and does not call for a new commit.

Recent merges, including pull request 289 on 2026-11-19, were merged by `robvanderveer`. An approval by itself has not been the merge. A comment one day after approval, on a Saturday, is not the next necessary action.

## When a comment would help

If the pull request is still open on Tuesday, 2026-11-24, one comment is enough. Do not push a commit. Do not mention issue 291.

## Comment, if approved

```text
@robvanderveer This is ready to merge when you have a moment. Roger approved it on November 20. It is one clause: when the policy engine is unreachable, deny the action. The existing "Fail closed" sentence stays. The limitations paragraph no longer offers a fail-open choice for the same event.
```

## What success is

A merge commit on `main`, then the sentence at https://owaspai.org/go/leastmodelprivilege. The approval is not that result. The page is community guidance, not a de jure standard.

## Accurate application sentence, only after the merge

"OWASP published a correction I proposed to its AI Exchange: if an agent's policy engine is unreachable, the action is denied, rather than leaving a fail-open choice next to an existing fail-closed rule."
