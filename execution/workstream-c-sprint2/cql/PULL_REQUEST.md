# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base commit reproduced and patched: `cf8d3b50e32ab6d0714a055c9c673451cf8184f7` (`master` as of 2026-12-18)
Patch: `415-message-error-stops-evaluation.patch`
Do not open this pull request from the research notes. It is a draft only.

## Title

Stop evaluation when Message severity is Error

## Body

### Summary

- `Message` with a true condition and severity `Error` notifies the message listener and then raises a run-time error, so later operators in the same expression do not run. This matches the CQL `Message` operator ("Error – The operation produces a run-time error ... This is the only severity that stops evaluation") and `MessageEvaluator` in `cqframework/clinical_quality_language`, which throws when the lowercased severity is `error`.
- The severity check is case-insensitive (`Error` and `error`). The reference engine folds case. The spec text does not say whether the comparison is case-sensitive; that open question is `clinical_quality_language` #1985.
- `Warning`, `Trace`, `Message`, and a false condition still return the source. The listener is still called before the error, so `ConsoleMessageListener` still logs Error messages to stderr as described in `OVERVIEW.md`.
- The thrown error carries the code and message (`code: message`). It does not include the source value.

Fixes #415

### Test plan

- [ ] `npx cross-env TSX_TSCONFIG_PATH=./test/tsconfig.json mocha --reporter spec test/elm/message/message-test.ts test/elm/message/message-error-test.ts`
- [ ] `npm test`
- [ ] Evaluate `Message(1, true, 'c', 'Error', 'boom')` and `Message(1, true, 'c', 'Error', 'boom') + 1` and confirm both throw, while `Message(1, true, 'c', 'Warning', 'w')` and `Message(1, false, 'c', 'Error', 'boom')` still return `1`.
- [ ] Confirm a published library that ends a `case` with `Message(<placeholder>, true, ..., 'Error', ...)` now fails closed instead of returning the placeholder.

### Notes for reviewers

`test/spec-tests/spec-test.ts` only compares `expression` to `output`. `TestMessageError` is marked `invalid: true` and has no `output`, so that spec case passes without executing the assertion. The new unit test is the regression check.

This changes runtime behavior for libraries that used severity `Error` as a signal and then kept going. That continuation is what #415 reports, including WHO SMART HIV and CDC Opioid CDS duration helpers returning the placeholder `1000` for an unsupported unit.
