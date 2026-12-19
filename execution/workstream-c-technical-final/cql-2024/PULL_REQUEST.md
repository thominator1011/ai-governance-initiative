# Draft pull request (not opened)

Repository: https://github.com/cqframework/clinical_quality_language
Base: `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`, fetched 2026-12-19.
Patch: `0001-compare-uncertainty-at-integer-boundary.patch`

`cqframework/clinical_quality_language` is a community CQL translator and engine. It is not a CMS, ONC, or HL7 repository.

## Title

Compare an Integer uncertainty with an Integer at the uncertainty boundary

## Body

### Summary

- `weeks between Date(2015, 1, 1) and Date(2015, 1)` is the uncertainty `Interval[0, 4]`. On current `main`, `< 0`, `4 < Weeks`, `<= 4`, `> 4`, and `>= 0` all return null.
- Language Semantics, Uncertainty, compares closed intervals. `A < B` is true when `A.high < B.low`, false when `A.low >= B.high`, and otherwise null. A width-zero uncertainty is the point value. For this uncertainty, `Weeks < 0` is false and `Weeks <= 4` is true.
- The patch applies those Integer comparisons. `<=` and `>=` no longer reuse `<` and `>`.

Fixes #2024

### Test plan

- [x] Clean `main`, JDK 17, reproduced the five null results. After the patch, CQL evaluation returned false, false, true, false, true. `Weeks < 4` stayed null. `Weeks < 5` stayed true.
- [x] `UncertaintyBoundaryComparisonTest` passed
- [x] `:engine:jvmTest --tests 'org.opencds.cqf.cql.engine.elm.executing.*'` passed
- [x] `:engine:jsNodeTest` passed
- [x] `spotlessCheck` passed

### Notes for reviewers

The issue author offered a similar change and asked whether a pull request would be welcome. No pull request is open. This patch does not compare two uncertainties with each other; `Weeks < Weeks` is outside this change. Comparisons of Long, Decimal, or Quantity uncertainties were not rechecked.
