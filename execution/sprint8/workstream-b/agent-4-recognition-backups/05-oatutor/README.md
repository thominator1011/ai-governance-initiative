# OATutor — tested local patch, not submitted

Base: https://github.com/CAHLR/OATutor commit `66a4ed6d493ab374e39b75e28138802725642055`, December 2, 2026, "Updated content submodule." Cloned December 18, 2026. No pull request was opened.

## What the platform is

OATutor is the open-source adaptive tutor from the Computational Approaches to Human Learning Research Lab at UC Berkeley's School of Education, led by Zachary Pardos. The lab site says it is used with classroom material, including UC Berkeley Math 1B and Data 8 worksheets, and with courses outside Berkeley. The CHI 2023 paper is the citation the README requests. It is a research-lab system with course deployments. It is a supplementary technical contribution, not a flagship institutional EC, even though it comes from Berkeley.

License: MIT, stated in the README. No CONTRIBUTING.md was on the default branch (HTTP 404). No AI-assistance policy was found in the README. Record that gap before a pull request. External pull requests have been merged: MoAlhait, October 14 to October 21, 2026; aniketggg, September 16 to September 24; ahaim5357, September 2 to September 8. Several December 2026 pull requests from collaborators were closed or still open and are not on this commit. Review of small external changes has taken about a week when it happened. That is not a promise.

## The defect

When chat penalty mode is AnswerReveal, the tutor asks a model whether an assistant message gave away the step answer. The grader is told to return JSON with a boolean `answerRevealed`. In `aws/aiAgentGeneration/agent-logic.mjs` the previous code did `Boolean(parsed.answerRevealed)`.

In JavaScript, `Boolean("false")` is `true`. A judge that returns the boolean as the string `"false"` is recorded as a reveal. The client in `AgentHelper.js` applied the same cast. A missing or unparsed judgment was returned as `answerRevealed: false`, which is indistinguishable from a real decision that the tutor withheld the answer.

The product still does not penalize a student when the judge throws. That policy is unchanged. The patch stops a string `"false"` from counting as a reveal, and it stops a missing decision from looking like a completed finding that the answer was withheld.

## What changed

- `aws/aiAgentGeneration/answerRevealJudgment.mjs` interprets the model text. Real booleans and the strings `true` and `false` are decisions. Invalid JSON, a missing field, and the numbers 0 and 1 are `judged: false` with `answerRevealed: null`.
- `judgeAnswerReveal` returns that result. A live call with a fake client, content `{"answerRevealed":"false","reason":"given"}`, returned `{judged: true, answerRevealed: false, reason: "given"}`.
- `index.mjs` logs and streams `judged` along with `answerRevealed`.
- `src/util/answerRevealJudgment.js` applies the same stream rule in the browser. A string flag is not a decision. An old server that already sends a real boolean still works.
- `AgentChatbox.js` warns and skips the penalty when the result was not judged. It penalizes only when `answerRevealed === true`.

The patch file is `oatutor-answer-reveal.patch`. The new source files are beside it.

## Test

From a checkout of that commit, after applying the patch:

```sh
node --test aws/aiAgentGeneration/answerRevealJudgment.test.mjs
```

Run December 18, 2026, on Node v22.17.0: 6 tests, 6 passed. Rerun December 19, 2026, against a fresh checkout of the same commit, which was still HEAD: the patch applied, and `node --test aws/aiAgentGeneration/answerRevealJudgment.test.mjs` reported 6 passed. A second fresh clone later on December 19, 2026, still at `66a4ed6`, again applied the patch and reported 6 passed. Node again warned that `src/util/answerRevealJudgment.js` has no package `"type"`. The earlier packet-directory run failed because those modules were not beside the test file. The checkout run is the one that counts. The first test documents the old cast: `Boolean("false") === true`. One test calls `judgeAnswerReveal` with a stubbed completion and checks the string `"false"` path. Node printed a warning that `src/util/answerRevealJudgment.js` has no package `"type"` and was reparsed as a module. The tests still passed. Do not add `"type": "module"` to OATutor's package.json in this patch. Create React App does not need that change.

The Jest suite in the repository was not run. It needs the project's install, and this patch does not change those tests' fixtures.

## What to approve later

Approve a pull request only as a separate step. The PR text should say the patch was prepared with coding assistance, because the repository does not state an AI policy and the author should disclose that. Do not claim the lab adopted the change until the pull request is merged.

A truthful line after a merge, and only then: "Corrected UC Berkeley OATutor's answer-reveal check so that a judge's string 'false,' or a missing judgment, is not treated as a completed finding about whether the tutor revealed the answer."

Until a merge, the accurate line is: "Prepared and tested a local correction to OATutor. It has not been submitted."
