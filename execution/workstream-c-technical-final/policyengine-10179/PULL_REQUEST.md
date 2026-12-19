# Draft pull request (not opened; not submission-ready)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `faf6cb79a325f0cd6d29e55f889dce297f0c1eaf`, fetched 2026-12-19.
Revised patch: `0002-apply-form-3514-yctc-rounding-from-2019.patch`
Earlier claimed patch: `0001-apply-form-3514-yctc-rounding.patch`

PolicyEngine is a nonprofit. This would change its model. It does not change an FTB system.

Do not open this until the statute-versus-form question below is decided.

## Title

Apply Form 3514 Young Child Tax Credit truncation and rounding

## Body

### Summary

- Form FTB 3514 Part VII truncates lines 26 and 27 to two decimal places, enters $1 when the remainder is between $0 and $1, and otherwise rounds a remainder over $1 to the nearest whole dollar. The 2019 through 2025 forms use that arithmetic.
- The model currently returns the continuous phase-out amount. On `faf6cb79`, 2025 wages of $27,426, $27,500, and $32,900 return 1188.78, 1172.72, and 0.38.
- The revised patch applies the form arithmetic from 2019 and rounds 50 cents up.

### Unresolved source question

RTC 17052.1(a)(2)(C)(i) says the credit is reduced by $20 "for each one hundred dollars ($100), or fraction thereof" over the threshold. Read as a ceiling, 2019 wages of $25,101 would reduce the credit by $40. Form 3514 reduces it by $20.20 and then rounds line 28 to $980. PolicyEngine's contribution guide follows the statute when a statute and a form conflict. This draft follows the form, which is what the current model already does for the phase-out itself. That choice is not settled.

### Test plan on the revised patch

- [x] Form cases on `faf6cb79`: 2019 $25,101 → 980; 2025 $27,426 → 1189; $27,500 → 1173; $27,934 → 1079; $32,900 → 1.
- [x] 106 YAML tests passed, including `ca_yctc.yaml` and the related CalEITC files.

Fixes #10179 only if maintainers want the form arithmetic.

### Remaining limitations

The Foster Youth Tax Credit uses the same form arithmetic and is unchanged. The 2026 Form 3514 booklet was not retrieved; 2026 uses the same arithmetic on the uprated parameters. Axiom parity was not prepared.
