# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base: `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`, fetched 2026-12-20.
Patch: `415-message-error-stops-evaluation.patch`

`cqframework/cql-execution` is a community CQL engine. It is not a CMS, ONC, or HL7 repository. The README says the library supports CQL 1.4 and 1.5.

## Title

Stop evaluation when Message severity is Error

## Body

### Summary

- `Message` with a true condition and severity `Error` notifies the message listener and then raises a run-time error, so later operators in the same expression do not run. CQL 1.5.3 says Error is the only severity that stops evaluation: https://cql.hl7.org/09-b-cqlreference.html#message. `MessageEvaluator` in `cqframework/clinical_quality_language` throws when the lowercased severity is `error`.
- The severity check is case-insensitive (`Error` and `error`). The reference engine folds case. The spec text does not say whether the comparison is case-sensitive; that open question is `clinical_quality_language` #1985.
- `Warning`, `Trace`, `Message`, and a false condition still return the source. The listener is still called before the error.
- The thrown error carries the code and message (`code: message`). It does not include the source value.

Fixes #415

### Test plan

- [x] `npx cross-env TSX_TSCONFIG_PATH=./test/tsconfig.json mocha --reporter spec test/elm/message/message-test.ts test/elm/message/message-error-test.ts` — 11 passing
- [x] `npm test` — 5484 passing, 97 pending
- [x] `Message(1, true, 'c', 'Error', 'boom')` and the same expression plus 1 throw after the patch. Before the patch they returned `1` and `2`. `Warning` and a false Error condition still return `1`.
- [x] `oxlint` and Prettier on the touched files reported no findings.
- [x] `npx nyc --reporter=lcov npm test` on Node 22.17.0. Master lines 94.99% (4742/4992). This patch lines 95.01% (4745/4994). `src/elm/message.ts` lines 100% (23/23).

### Contribution checklist

Pull requests into cql-execution require the following.
Submitter and reviewer should ✔ when done.
For items that are not-applicable, mark "N/A" and ✔.

**Submitter:**

- [x] This pull request describes why these changes were made
- [x] Code diff has been done and been reviewed (it does not contain: additional white space, not applicable code changes, debug statements, etc.)
- [x] Tests are included and test edge cases
- [x] Tests have been run locally and pass
- [x] Code coverage has not gone down and all code touched or added is covered.
- [x] Code passes lint and prettier (hint: use `npm run check` to run tests, lint, and prettier)
- [x] All dependent libraries are appropriately updated or have a corresponding PR related to this change — N/A

**Reviewer:**

Name:

- [ ] Code is maintainable and reusable, reuses existing code and infrastructure where appropriate, and accomplishes the task’s purpose
- [ ] The tests appropriately test the new code, including edge cases
- [ ] You have tried to break the code

### Notes for reviewers

`test/spec-tests/spec-test.ts` only compares `expression` to `output`. `TestMessageError` is marked `invalid: true` and has no `output`, so that spec case passes without executing the assertion. The new unit test is the regression check.

This changes runtime behavior for libraries that used severity `Error` as a signal and then kept going.
