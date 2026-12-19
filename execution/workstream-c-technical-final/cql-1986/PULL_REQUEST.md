# Draft pull request (not opened)

Repository: https://github.com/cqframework/clinical_quality_language
Base: `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`, fetched 2026-12-19.
Patch: `0001-return-null-on-decimal-overflow.patch`

`cqframework/clinical_quality_language` is a community CQL translator and engine. It is not a CMS, ONC, or HL7 repository.

## Title

Return null when Decimal arithmetic is outside the Decimal range

## Body

### Summary

- On current `main`, `(maximum Decimal) + 1.0` returns `100000000000000000000.99999999`. Subtract, multiply, and divide at the Decimal bounds likewise return values outside the Decimal range.
- CQL Add, Subtract, Multiply, and Divide return null when the result cannot be represented. `ToDecimal` already uses `DecimalHelper.validateDecimal`. The Decimal branches of the four operators currently keep the out-of-range value.
- The patch uses `validateDecimal` on those Decimal branches. `Sum` adds with `AddEvaluator`, so it follows. Quantity overflow is unchanged.

Fixes #1986

### Test plan

- [x] Clean `main`, JDK 17, reproduced the four issue results. After the patch, `DecimalOverflowTest` passed, including a non-overflow add of `1.0 + 1.0`.
- [x] `:engine:jvmTest --tests 'org.opencds.cqf.cql.engine.elm.executing.*'` passed
- [x] `:engine:jsNodeTest` passed
- [x] `spotlessCheck` passed
