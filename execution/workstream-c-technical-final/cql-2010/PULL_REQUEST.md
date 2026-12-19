# Draft pull request (not opened)

Repository: https://github.com/cqframework/clinical_quality_language
Base: `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`, fetched 2026-12-19.
Patch: `0001-length-null-string-returns-null.patch`

`cqframework/clinical_quality_language` is a community CQL translator and engine. It is not a CMS, ONC, or HL7 repository.

## Title

Return null from Length when a String argument is null at run time

## Body

### Summary

- `Length(Substring('abc', 5))` throws `Expected Length(List<T>) or Length(String), Found Length(null)` on current `main`. The CQL Length operator returns null when the String argument is null, and 0 when the List argument is null.
- `LengthEvaluator` currently uses an `As` cast when one is present, and otherwise dispatches on the run-time value. A null String produced by `Substring` has no run-time type, so the call throws.
- The patch reads the ELM signature, an `As` cast, or the operand result type when those are present. When the ELM does not say, the previous run-time dispatch remains.

Fixes #2010

### Test plan

- [x] Clean `main`, JDK 17: `Length(Substring('abc', 5))` threw. After the patch, `LengthNullFromSubstringTest` passed: that expression and `Length(null as String)` are null, and `Length(Tail(null as List<Integer>))` is 0.
- [x] `:engine:jvmTest --tests 'org.opencds.cqf.cql.engine.elm.executing.*'` passed
- [x] `:engine:jsNodeTest` passed
- [x] `spotlessCheck` passed

### Notes for reviewers

On 2026-12-18, `priyakushwaha21` asked to work on #2010. The issue is still unassigned and has no closing pull request.

`CHANGE_MANAGEMENT.md` asks that changes stay aligned with the CQL specification. Default translator options may omit signatures; the test uses those default options.
