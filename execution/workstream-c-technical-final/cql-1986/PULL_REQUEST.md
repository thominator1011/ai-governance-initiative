# Draft pull request (not opened)

Repository: https://github.com/cqframework/clinical_quality_language
Base: `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`, fetched 2026-12-20.
Patch: `0001-return-null-on-decimal-overflow.patch`

`cqframework/clinical_quality_language` is a community CQL translator and engine. It is not a CMS, ONC, or HL7 repository. The translator README says it supports CQL Release 1 (1.5.3).

## Title

Return null when Decimal arithmetic is outside the Decimal range

## Body

### Summary

- On current `main`, `(maximum Decimal) + 1.0` returns `100000000000000000000.99999999`. Subtract, multiply, and divide at the Decimal bounds likewise return values outside the Decimal range. `Sum({ maximum Decimal, 1.0 })` returns `100000000000000000000.99999999`. `Sum({ maximum Decimal, 1.0, 1.0 })` returns `100000000000000000001.99999999`. `(maximum Decimal + 1.0) + 1.0` returns `100000000000000000001.99999999`.
- CQL Add returns null when the result cannot be represented: https://cql.hl7.org/09-b-cqlreference.html#add. Subtract, Multiply, and Divide have the same overflow rule. `ToDecimal` already uses `DecimalHelper.validateDecimal`. The Decimal branches of the four operators currently keep the out-of-range value.
- The Sum operator returns the sum of non-null elements: https://cql.hl7.org/09-b-cqlreference.html#sum. The issue includes `Sum({ maximum Decimal, 1.0 })`.
- The patch uses `validateDecimal` on the Decimal branches of Add, Subtract, and Multiply, and on Decimal/Decimal division. `DivideEvaluator.divideHelper` is also used by Quantity/Quantity and Quantity/Decimal division, so that helper keeps its existing precision behavior. Quantity overflow is unchanged.
- After the patch, `DecimalOverflowTest` observed: maximum Decimal plus `1.0` is null; minimum Decimal minus `1.0` is null; maximum Decimal times `2.0` is null; maximum Decimal divided by `0.5` is null; `1.0 + 1.0` remains `2.0`; `Sum({ maximum Decimal, 1.0 })` is null; `Sum({ 1.0, 2.0 })` remains `3.0`; `Sum({ maximum Decimal, 1.0, 1.0 })` is null; `Add(Add(maximum Decimal, 1.0), 1.0)` is null. `maximum Decimal 'mg' / 0.5` and `maximum Decimal 'mg' / 0.5 '1'` still return `199999999999999999999.99999998 'mg'`, matching clean `main`.

Fixes #1986

### Test plan

- [x] Clean `main`, JDK 17, reproduced the four issue arithmetic results and the Sum and post-overflow results above. After the patch, `DecimalOverflowTest` passed, including `Sum({ maximum Decimal, 1.0 })`, a later operand after that overflowing addition, a non-overflow add of `1.0 + 1.0`, and the two quantity-division cases above.
- [x] `:engine:jvmTest --tests 'org.opencds.cqf.cql.engine.elm.executing.*'` passed
- [x] `:engine:jsNodeTest` passed
- [x] `spotlessCheck` passed
