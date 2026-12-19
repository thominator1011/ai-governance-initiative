# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base: `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`, fetched 2026-12-19.
Patch: `415-message-error-stops-evaluation.patch`

## Title

Stop evaluation when Message severity is Error

## Body

### Summary

- `Message` with a true condition and severity `Error` notifies the message listener and then raises a run-time error, so later operators in the same expression do not run. This matches the CQL `Message` operator ("Error – The operation produces a run-time error ... This is the only severity that stops evaluation") and `MessageEvaluator` in `cqframework/clinical_quality_language`, which throws when the lowercased severity is `error`.
- The severity check is case-insensitive (`Error` and `error`). The reference engine folds case. The spec text does not say whether the comparison is case-sensitive; that open question is `clinical_quality_language` #1985.
- `Warning`, `Trace`, `Message`, and a false condition still return the source. The listener is still called before the error.
- The thrown error carries the code and message (`code: message`). It does not include the source value.

Fixes #415

### Test plan

- [x] `npx cross-env TSX_TSCONFIG_PATH=./test/tsconfig.json mocha --reporter spec test/elm/message/message-test.ts test/elm/message/message-error-test.ts` — 11 passing
- [x] `npm test` — 5484 passing, 97 pending
- [x] `Message(1, true, 'c', 'Error', 'boom')` and the same expression plus 1 throw after the patch. Before the patch they returned `1` and `2`. `Warning` and a false Error condition still return `1`.
- [x] `oxlint` and Prettier on the three touched files reported no findings.

### Contribution checklist

- [x] This pull request describes why these changes were made
- [x] Code diff has been reviewed
- [x] Tests are included and test edge cases
- [x] Tests have been run locally and pass
- [ ] Code coverage has not gone down and all code touched or added is covered
- [x] Code passes lint and prettier
- [x] All dependent libraries are appropriately updated or have a corresponding PR related to this change — N/A

Coverage was not measured in this pass. The new tests exercise the Error, Warning, false-condition, lowercase, and no-listener paths.

### Notes for reviewers

`test/spec-tests/spec-test.ts` only compares `expression` to `output`. `TestMessageError` is marked `invalid: true` and has no `output`, so that spec case passes without executing the assertion. The new unit test is the regression check.

This changes runtime behavior for libraries that used severity `Error` as a signal and then kept going.
