# OATutor pull request — opened

Repository: https://github.com/CAHLR/OATutor
Base: `66a4ed6d493ab374e39b75e28138802725642055`, still HEAD on 19 December 2026.
Patch: `oatutor-answer-reveal.patch`
Opened 19 December 2026: https://github.com/CAHLR/OATutor/pull/155. Not reviewed, merged, or adopted.

The repository has no CONTRIBUTING.md and no stated AI-assistance policy. The description discloses coding assistance.

## Checks on 19 December 2026

Fresh clone of that commit. The patch applied. `node --test aws/aiAgentGeneration/answerRevealJudgment.test.mjs`: 6 passed. Node warned that `src/util/answerRevealJudgment.js` has no package `"type"`. The focused Jest file `AgentChatbox.answerReveal.test.js` ran 4 tests, OK. The existing `AgentHelper.test.js` ran 6 tests, OK. The full Jest suite was not run.

## Title

```text
Treat a string "false" answer-reveal judgment as a completed negative decision
```

## Description

```text
When chat penalty mode is AnswerReveal, the tutor asks a model whether an assistant message gave away the step answer. The previous code recorded Boolean(parsed.answerRevealed). In JavaScript, Boolean("false") is true, so a judge that returns the string "false" is stored as a reveal. A missing or unparsed judgment was returned as answerRevealed: false, which looks the same as a completed finding that the answer was withheld.

This change interprets the model text. Real booleans and the strings "true" and "false" are decisions. Invalid JSON, a missing field, and the numbers 0 and 1 are not decisions. The chat UI penalizes only when answerRevealed is the boolean true. If the result was not judged, it warns and skips the penalty. The existing policy of not penalizing a student when the judge throws is unchanged.

From a checkout of 66a4ed6, node --test aws/aiAgentGeneration/answerRevealJudgment.test.mjs reported 6 passing tests. A focused Jest test of the AgentChatbox penalty branch reported 4 passing tests. The full Jest suite was not run.

Prepared with coding assistance.
```
