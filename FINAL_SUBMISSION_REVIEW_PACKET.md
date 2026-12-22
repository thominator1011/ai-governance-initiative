# Final submission review packet

December 20, 2026. PolicyEngine #9176, CQL #415, and CQL #428 were submitted and are not accepted. Those three pull requests stay unchanged pending review. Every other item still needs individual approval.

PolicyEngine #10482 is included separately on hold. CQL #419 is on hold because the maintainer has questioned the intended scope of the operator. The Dioptra comment and Atlanta Fed email are in a later section and are not pull requests.

Upstream rechecked December 20: PolicyEngine `dd43f732`, cql-execution `cf8d3b5`, clinical_quality_language `095c71b`, gce-screener `a9146a0`. No open pull request closes the cleared issues. No AI-assisted contribution disclosure requirement was found for these repositories. PolicyEngine's shared contribution guide permits an external contributor to write `axiom: needed`.

---

## 1. PolicyEngine #9176

**Target repository:** https://github.com/PolicyEngine/policyengine-us  
**Issue:** https://github.com/PolicyEngine/policyengine-us/issues/9176  
**Base:** `main` at `dd43f732a76162ffe8c015b517321be734abe7d1`  
**Status:** submitted, not accepted. https://github.com/PolicyEngine/policyengine-us/pull/12721. Leave unchanged pending review.

**Diff summary.** Adds a California parameter that applies the MCE gross percentage to the rounded monthly poverty guideline from October 2015. Updates the gross-limit formula, changelog fragment, and YAML tests for 2015-10 through 2026, including I-54-18, I-54-19, the 2016 literal HHS table, and September 2020.

**Final test evidence.** 90 YAML tests passed on `dd43f732` plus the patch. Unpatched January 2026 two-person limit: $3,525. Patched limit: $3,526. Issue household gross 3525.29 falls below the published $3,526 limit and is incorrectly rejected on the unpatched tree. After the patch it becomes categorically eligible, SNAP 24. `make format` left 9942 files unchanged; `ruff check` passed.

**Unresolved limitations.** October household composition can set `snap_unit_size` to 0. That defect is separate. Historical October tests supply `snap_unit_size`. PolicyEngine is a nonprofit model, not a CDSS system. Do not combine with #10482 or #11791.

**Exact title**

Use California's published CalFresh MCE gross standards

**Exact description**

Fixes #9176

California administers the CalFresh MCE gross screen against a published monthly dollar table. Each size is twice the monthly poverty guideline after that guideline is rounded up to the next dollar. For household sizes above eight, the published amount is the eight-person standard plus the separately rounded additional-person increment, as implemented by the existing helper. PolicyEngine multiplies the unrounded guideline, so a two-person household whose January 2026 gross income of $3,525.29 falls below the published $3,526 limit is incorrectly rejected.

The published January 2026 two-person MCE/BBCE standard is in CDSS ACIN I-46-25 Attachment I: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2025/I-46_25.pdf

This change applies that published construction from October 2015, the first month California BBCE is modeled. It does not add an earlier on/off date. ACIN I-53-14 already used the same construction in October 2014, before the model's California start: https://www.cdss.ca.gov/lettersnotices/EntRes/getinfo/acin/2014/I-53_14.pdf

The retrieved COLA tables from I-75-15 through I-40-26 match `2 * ceil(annual / 12)`, including I-54-18 and I-54-19. September 2020 stays on the I-54-19 two-person standard of $2,820. The 2016 two-person standard is $2,670, from the literal 2016 HHS table.

Official CDSS tables:

- I-75-15: https://www.cdss.ca.gov/lettersnotices/EntRes/getinfo/acin/2015/I-75_15.pdf
- I-68-16: https://www.cdss.ca.gov/lettersnotices/entres/getinfo/acin/2016/i-68_16.pdf
- I-63-17: https://www.cdss.ca.gov/Portals/9/ACIN/2017/I-63_17.pdf
- I-54-18: https://www.cdss.ca.gov/portals/9/acin/2018/i-54_18.pdf
- I-54-19: https://www.cdss.ca.gov/Portals/9/ACIN/2019/I_54_19_ES.pdf
- I-65-20: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2020/I-65_20.pdf
- I-78-21: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2021/I-78_21.pdf
- I-60-22: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2022/I-60-22.pdf
- I-48-23: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2023/I-48-23.pdf
- I-45-24: https://cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2024/I-45_24.pdf
- I-46-25: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2025/I-46_25.pdf
- I-40-26: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2026/I-40_26.pdf

axiom: needed

### Issue household on this base

Two-person California household, employment income $42,303.48 in 2026:

| Variable | Unpatched January 2026 | Patched January 2026 |
| --- | --- | --- |
| `snap_gross_income` | 3525.29 | 3525.29 |
| `tanf_non_cash_gross_income_limit` | 3525 | 3526 |
| `meets_tanf_non_cash_gross_income_test` | False | True |
| `is_snap_eligible` | False | True |
| `snap` | 0 | 24 |

### Test plan

- [x] `tanf_non_cash_gross_income_limit.yaml` and `meets_tanf_non_cash_gross_income_test.yaml`: 90 passed on `dd43f732` plus this patch.
- [x] The issue household above.
- [x] `make format` on `dd43f732` plus this patch: 9942 files left unchanged; `ruff check` passed.

### Remaining limitations

October household composition can set `snap_unit_size` to 0. That defect is separate. Historical October tests supply `snap_unit_size` so they check the published table only.

**Status:** submitted, not accepted. Leave unchanged pending review.

---

## 2. CQL #415

**Target repository:** https://github.com/cqframework/cql-execution  
**Issue:** https://github.com/cqframework/cql-execution/issues/415  
**Base:** `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`  
**Status:** submitted, not accepted. https://github.com/cqframework/cql-execution/pull/435. Leave unchanged pending review.

**Diff summary.** `Message` with a true condition and severity Error notifies the listener, then throws. Warning and a false Error condition still return the source. Adds regression tests for Error, lowercase `error`, Warning, false condition, later operators, and a missing listener.

**Final test evidence.** 11 message tests passed. `npm test`: 5484 passing, 97 pending. Prettier and oxlint clean on the touched files. Unpatched `Message(1, true, 'c', 'Error', 'boom') + 1` returned 2; patched evaluation throws. `npx nyc --reporter=lcov npm test` on Node 22.17.0: master lines 94.99% (4742/4992); this patch lines 95.01% (4745/4994); `src/elm/message.ts` lines 100% (23/23).

**Unresolved limitations.** Case-insensitive matching follows the reference engine; the spec does not say whether comparison is case-sensitive (`clinical_quality_language` #1985). The bundled `TestMessageError` spec case still passes without asserting the error. The repository is `cqframework`, not CMS, ONC, or HL7.

**Exact title**

Stop evaluation when Message severity is Error

**Exact description**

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

**Status:** submitted, not accepted. Leave unchanged pending review.

---

## 3. CQL #1986

**Target repository:** https://github.com/cqframework/clinical_quality_language  
**Issue:** https://github.com/cqframework/clinical_quality_language/issues/1986  
**Base:** `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`  
**Status:** ready for item-specific approval

**Diff summary.** Decimal Add, Subtract, Multiply, and Decimal/Decimal Divide call `DecimalHelper.validateDecimal`. Out-of-range Decimal results return null. Quantity division keeps the existing `divideHelper` behavior. Adds `DecimalOverflowTest` for overflow, a non-overflow add, `Sum({ maximum Decimal, 1.0 })`, additional operands after an overflowing intermediate addition, and quantity-division cases that match clean `main`.

**Final test evidence.** JDK 17. On clean `main`, `Sum({ maximum Decimal, 1.0 })` returned `100000000000000000000.99999999`; `Sum({ maximum Decimal, 1.0, 1.0 })` returned `100000000000000000001.99999999`; `(maximum Decimal + 1.0) + 1.0` returned `100000000000000000001.99999999`. Quantity division of maximum Decimal `'mg'` by `0.5` returned `199999999999999999999.99999998 'mg'`. After the patch, `DecimalOverflowTest` passed, including those Sum, post-overflow, and quantity-division cases. `:engine:jvmTest --tests 'org.opencds.cqf.cql.engine.elm.executing.*'` passed. `:engine:jsNodeTest` passed. `spotlessCheck` passed.

**Unresolved limitations.** Quantity overflow is unchanged. The repository is `cqframework`, not CMS, ONC, or HL7.

**Exact title**

Return null when Decimal arithmetic is outside the Decimal range

**Exact description**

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

**Approval command:** `Approve submission: CQL #1986`

---

## 4. CQL #419

**Target repository:** https://github.com/cqframework/cql-execution  
**Issue:** https://github.com/cqframework/cql-execution/issues/419  
**Base:** `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`  
**Status:** hold. The maintainer has questioned the intended scope of the operator. Do not submit.

**Diff summary.** Adds ELM `ToChars`. Null returns null. Empty string returns `[]`. Implementation uses `String(arg).split('')`, the same UTF-16 unit as Length. Adds tests for ASCII, empty, null, BMP `é`, and supplementary `😀`.

**Final test evidence.** 5 ToChars tests passed. `npm test`: 5484 passing, 97 pending. Prettier and oxlint clean. Reference engine ToChars of `😀` returns two UTF-16 units; Length returns 2. `npx nyc --reporter=lcov npm test` on Node 22.17.0: master lines 94.99% (4742/4992); this patch lines 94.99% (4748/4998); `src/elm/string.ts` lines 100% (112/112).

**Unresolved limitations.** The spec does not define code point versus code unit. Other unimplemented ELM operators still evaluate as missing. Do not combine with #428 unless both are approved.

**Exact title**

Implement the ELM ToChars operator

**Exact description**

### Summary

- The translator compiles `ToChars` to an ELM `ToChars` expression. `cql-execution` has no `ToChars` class, so `build` returns null and the expression evaluates as missing.
- The ELM logical specification says `ToChars` returns one string for each character, and null when the argument is null: https://cql.hl7.org/04-logicalspecification.html#tochars. It does not say whether a character is a Unicode code point or a UTF-16 code unit.
- Length in this library uses JavaScript `.length`. Length and ToChars in the reference engine use UTF-16 (`operand.length` and `toCharArray()`). On `😀`, the reference engine returns two strings and Length 2.
- The patch implements `ToChars` with `String(arg).split('')`, which uses that same UTF-16 unit. Other unimplemented operators still evaluate as missing.

Fixes #419

### Test plan

- [x] Clean master: translated `ToChars('abc123')`, `ToChars('')`, and `ToChars(null as String)` all evaluated as missing. After the patch they returned `['a','b','c','1','2','3']`, `[]`, and `null`.
- [x] `é` stays one string. `😀` splits into the two UTF-16 units that Length counts.
- [x] `npx mocha --recursive test/elm/string/tochars-test.ts` — 5 passing
- [x] `npm test` — 5484 passing, 97 pending
- [x] `oxlint` and Prettier on the touched files reported no findings
- [x] `npx nyc --reporter=lcov npm test` on Node 22.17.0. Master lines 94.99% (4742/4992). This patch lines 94.99% (4748/4998). `src/elm/string.ts` lines 100% (112/112).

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

Issue #419 also notes that `build` returns null for any unknown ELM type. This change does not alter that general behavior.

**Hold.** Do not submit while the intended scope of `ToChars` remains unsettled.

---

## 5. CQL #428

**Target repository:** https://github.com/cqframework/cql-execution  
**Issue:** https://github.com/cqframework/cql-execution/issues/428  
**Base:** `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`  
**Status:** submitted, not accepted. https://github.com/cqframework/cql-execution/pull/436. Leave unchanged pending review.

**Diff summary.** `StringLiteral.exec` returns the ELM value unchanged and no longer strips a backslash before a quote. Adds tests for `\'`, `\"`, and an already unescaped quote.

**Final test evidence.** 26 literal tests passed. `npm test`: 5482 passing, 97 pending. Prettier and oxlint clean. Bundled fixtures already store `'` for CQL `'\''`. `npx nyc --reporter=lcov npm test` on Node 22.17.0: master lines 94.99% (4742/4992); this patch lines 94.99% (4742/4992); `src/elm/literal.ts` lines 92.68% (38/41), the same as master. The uncovered lines are the pre-existing default `Literal` fallback, `Literal.exec`, and the `LongLiteral` getter. `StringLiteral.exec` is covered.

**Unresolved limitations.** ELM from a translator older than the 2017 fix of `clinical_quality_language` #82 may still store escaped quotes. Do not combine with #419 unless both are approved.

**Exact title**

Keep the ELM StringLiteral value unchanged

**Exact description**

### Summary

- `StringLiteral.exec` currently removes a backslash that precedes a quote. The current translator writes the already-unescaped ELM value, so that replacement now changes a value that really contains a backslash before a quote.
- CQL source `'a\\\'b'` is the four characters `a\'b` (Developer's Guide, Table 3-C): https://cql.hl7.org/03-developersguide.html#literals. Current ELM stores that unescaped value. Clean `cql-execution` master then evaluates it as `a'b`, length 3.
- The bundled literal fixtures already store `'` for CQL `'\''`. Removing the legacy replacement matches current ELM and those fixtures.
- The patch returns `this.value` unchanged. The TODO for `clinical_quality_language` #82 is no longer applied.

Fixes #428

### Test plan

- [x] After the patch, an ELM value `a\'b` evaluates to `"a\\'b"`, length 4. An already unescaped `'` stays `"'"`.
- [x] `npx mocha --recursive test/elm/literal/stringliteral-elm-value-test.ts test/elm/literal/literal-test.ts` — 26 passing
- [x] `npm test` — 5482 passing, 97 pending
- [x] `oxlint` and Prettier on the touched files reported no findings
- [x] `npx nyc --reporter=lcov npm test` on Node 22.17.0. Master lines 94.99% (4742/4992). This patch lines 94.99% (4742/4992). `src/elm/literal.ts` lines 92.68% (38/41), the same as master. The uncovered lines are the pre-existing default `Literal` fallback, `Literal.exec`, and the `LongLiteral` getter. `StringLiteral.exec` is covered.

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

ELM produced by a translator from before the 2017 fix of `clinical_quality_language` #82 may still store escaped quotes. This change assumes current ELM, which stores the unescaped value. No supported current translator path was found that still writes the old escaped form.

**Status:** submitted, not accepted. Leave unchanged pending review.

---

## 6. JustFix Good Cause screener

**Target repository:** https://github.com/JustFixNYC/gce-screener  
**Issue:** none. No GitHub issue was filed for these two coverage checks.  
**Base:** `main` at `a9146a0c387464d1855428b1b33809dec6011655`  
**Status:** ready for item-specific approval

**Diff summary.** Certificate coverage compares the calendar date with January 1, 2009, and formats that calendar date. Studio high-rent cutoff becomes $6,196, and the high-rent exemption is removed at equality. Adds a Node 20-compatible test runner. Updates English and Spanish strings from "less than" to "must not be more than."

**Final test evidence.** Node 20.19.6 passed in America/New_York, UTC, and Pacific/Kiritimati. Node 22.17.0 passed. `engines.node` is `20.x`. CI is only the monthly dead-link workflow. Production build, lint, and translation extraction were requested on December 20, but `yarn install --frozen-lockfile` failed with 401 from `npm.fontawesome.com` because `FONT_AWESOME_TOKEN` is unset.

**Unresolved limitations.** The 30-year return to coverage is not modeled. The repository has no CONTRIBUTING file. A merge would change goodcausenyc.org, not an HPD or DHCR system. JustFix is a nonprofit.

**Exact title**

Fix Good Cause certificate date and high-rent threshold

**Exact description**

Two coverage checks disagree with New York Real Property Law §214, the current HPD page, and the current DHCR chart.

The certificate cutoff is `new Date(2009, 1, 1)`, which is February 1, 2009 local time. The building API sends a date-only string, and `new Date("YYYY-MM-DD")` is UTC midnight. In America/New_York, a certificate dated 2009-01-15 is treated as covered and displayed as January 14, 2009. A certificate dated 2009-02-01 is also treated as covered, because the UTC parse falls on January 31 at 7:00 p.m. Eastern. Real Property Law §214(8) exempts a housing accommodation for which a temporary or permanent certificate of occupancy was issued on or after January 1, 2009, for thirty years: https://www.nysenate.gov/legislation/laws/RPP/214. HPD says homes built on or after January 1, 2009 are not covered: https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page

The patch compares the `YYYY-MM-DD` calendar date with January 1, 2009, and formats that calendar date. A missing certificate currently stays covered on this individual certificate check. That is the existing behavior of that check. It is not a determination of overall legal coverage. The 30-year return to coverage is not in this patch. No certificate issued on or after January 1, 2009 has reached that anniversary.

The studio high-rent cutoff is $6,193, and rent equal to the cutoff is not covered (`rent < cutoff`). Real Property Law §214(15) exempts a unit where the monthly rent is greater than 245 percent of fair market rent: https://www.nysenate.gov/legislation/laws/RPP/214. DHCR's August 2026 notice, which restates the May 4, 2026 chart, sets the New York City efficiency amount at 245% of fair market rent at $6,196, and the one- through four-bedroom amounts at $6,505, $7,130, $8,928, and $9,700:

https://hcr.ny.gov/system/files/documents/2026/08/gce-fact-sheet-august-2026.pdf

Those four bedroom amounts already match the code. HPD's wording is "greater than 245%." DHCR's wording is "more than 245%." The patch removes the high-rent exemption when rent equals the published amount. Rent equal to $6,196 stays covered on this high-rent check. That change does not determine overall legal coverage. The original reminder that these DHCR thresholds need to be updated annually is retained.

Tests: `TZ=America/New_York npm test` on Node 20.19.6 — all assertions passed. The same tests passed in UTC and Pacific/Kiritimati, and on Node 22.17.0. Node 20 cannot run `--experimental-strip-types`, so the test runner transpiles the TypeScript helpers with the repository's TypeScript dependency.

**Approval command:** `Approve submission: JustFix Good Cause screener`

---

## 7. PolicyEngine #10482 — separate hold

**Target repository:** https://github.com/PolicyEngine/policyengine-us  
**Issue:** https://github.com/PolicyEngine/policyengine-us/issues/10482  
**Base:** `main` at `01c38f1f698491ee037f653eccea1290773c29fd`  
**Status:** hold. The patch is narrowly scoped and tested, but SSI-list and PRUCOL modeling remain incomplete. Do not submit unless that remaining uncertainty is accepted.

**Diff summary.** CAPI eligibility excludes only `UNDOCUMENTED` and `TPS`. Existing undocumented CAPI and state-supplement test personas move to a permanent resident with 39 quarters. Adds undocumented, TPS, DACA, refugee, and COFA eligibility cases.

**Final test evidence.** 132 YAML tests passed. Unpatched 2025 undocumented and TPS CAPI: $14,483.28. Patched: $0. DACA and permanent residents with 0 or 39 quarters stay at $14,483.28. Refugee stays at $0.

**Unresolved limitations.** Sponsor deeming and the post-1996 basic versus extended CAPI entry-date rules are not in this change. PolicyEngine's SSI qualified-status list does not include COFA residents, T status, or qualified battered noncitizens, so those statuses remain CAPI-eligible. A person coded undocumented cannot also carry a separate PRUCOL flag. Other PRUCOL categories are not modeled as separate statuses. Do not combine with #9176 or #11791. Current `main` is `dd43f732`; the CAPI files this patch touches were unchanged between `01c38f1f` and `dd43f732`. The hold remains.

**Exact title**

Exclude undocumented immigrants and TPS holders from California CAPI

**Exact description**

Fixes #10482

California CAPI requires an immigration status that met the SSI/SSP rules in effect on August 21, 1996, or a listed PRUCOL category. WIC 18938(a)(1); MPP 49-020.11–.12 and 49-005.

The model currently treats every aged, blind, or disabled noncitizen who is not an SSI qualified noncitizen as CAPI-eligible. That includes undocumented immigrants and TPS holders. 8 USC 1254a(f)(1) says a person granted TPS shall not be considered permanently residing under color of law. TPS is not on the MPP 49-005 PRUCOL list.

This change excludes only undocumented status and TPS. DACA remains eligible because MPP 49-005 lists deferred action as PRUCOL. A permanent resident without 40 SSI quarters remains eligible. A refugee remains outside CAPI because SSI treats that status as qualified.

axiom: needed

### Reproduction on `01c38f1f`

A 70-year-old disabled California resident with no other income, 2025:

| Status | Unpatched CAPI | Patched CAPI |
| --- | --- | --- |
| Undocumented | 14,483.28 | 0 |
| TPS | 14,483.28 | 0 |
| DACA | 14,483.28 | 14,483.28 |
| Permanent resident, 0 quarters | 14,483.28 | 14,483.28 |
| Permanent resident, 39 quarters | 14,483.28 | 14,483.28 |
| Refugee | 0 | 0 |

### Test plan

- [x] All 10 CAPI YAML files plus `ca_state_supplement_person.yaml`: 132 passed after the change.
- [x] DACA, permanent-resident, refugee, and COFA cases confirm the undocumented and TPS exclusions do not remove those other statuses.

### Remaining limitations

Sponsor deeming and the post-1996 basic versus extended CAPI entry-date rules are not in this change. PolicyEngine's SSI qualified-status list does not include COFA residents, T status, or qualified battered noncitizens, so those statuses remain CAPI-eligible in the model. A person coded undocumented cannot also carry a separate PRUCOL flag. Other PRUCOL categories are not modeled as separate statuses.

**Approval command, only if the remaining uncertainty is accepted:** `Approve submission: PolicyEngine #10482`

---

## Separate section: Dioptra design comment and Atlanta Fed email

These are not pull requests. Do not post or send them without item-specific approval.

### Dioptra #1497

**Target repository:** https://github.com/usnistgov/dioptra  
**Issue:** https://github.com/usnistgov/dioptra/issues/1497  
**Base:** `dev` at `9bcf45f031d42aaf9d5d808709c4d86c4b0461c4`  
**Channel:** issue comment only. No pull request.

**Diff summary.** No code is proposed for submission. The held local patch makes the 20-versus-30 case write 30 and keeps `isinstance` when only `tasks.py` changed. A helper that differs only in the artifact snapshot still comes from the task package.

**Final test evidence.** On unmodified `dev`, the dual-role plugin wrote `20` rather than `30`. On the patched tree, 5 unit tests passed. The helper-hole check wrote `box:30:task`.

**Unresolved limitations.** `CONTRIBUTING.md` requires the GitHub account in `CONTRIBUTORS.md` before a later pull request. The sibling-module provenance hole remains. Several outside pull requests were still waiting without review comments on December 18.

**Exact proposed comment**

Thanks for writing the three options down before a pull request. I reproduced the failure on current `dev` and want to check one design point before sending code.

On unmodified `dev`, a dual-role plugin whose task snapshot returns 30 and whose artifact snapshot returns 20 runs the artifact copy. The task result is `20` rather than `30`. A fix cannot just import the two snapshots as two packages. `DatasetArtifactTask.serialize` in `dioptra_optic` keeps the dataset only when `isinstance(contents, Dataset)` succeeds. Two class objects with the same source fail that check and the dataset is dropped.

I tried a fourth arrangement, short of the three you listed:

1. `import_temp` puts `sys.modules` and the pyplugs registry back the way it found them.
2. Files with no artifact task are skipped.
3. If the artifact file's bytes match the task tree, the import uses the task tree, so `isinstance` still sees one class.
4. If the artifact file differs, that file is executed for its class, its registrations are dropped, and the task snapshot is imported for the function tasks.

That makes the 20-versus-30 case write `30`, and it keeps `isinstance` when only `tasks.py` changed. It does not execute a helper that differs only in the artifact snapshot while the artifact file itself is unchanged. In that case the helper method still comes from the task package.

I do not think that hole can be closed and `isinstance` preserved at the same time. If the helper's class is the artifact snapshot's class, it is not the task snapshot's class, and the optic check fails. The remaining choices are the ones you already named, or a narrower variant: fail or warn when a sibling module differs, instead of silently running the task copy.

Would a pull request along that fourth arrangement be useful, with the sibling-module case documented as a remaining hole, or would you rather the patch fail when a sibling differs? I will not send a large competing implementation until you say which of those you want. If a pull request is welcome, I will add the GitHub account to `CONTRIBUTORS.md` in that pull request, as `CONTRIBUTING.md` requires.

**Approval command:** `Approve submission: Dioptra #1497 design comment`

### Atlanta Fed Policy Rules Database — SNAP age 60

**Target repository:** https://github.com/Research-Division/policy-rules-database  
**Issue:** none. The proposed channel is email, not a pull request.  
**Base:** `main` at `4768cca`  
**Channel:** email to `cliff@atl.frb.org`

**Diff summary.** In `function.snapBenefit`, SNAP elderly comparisons change from `> 60` to `>= 60`. Section 8 comparisons stay `> 60`.

**Final test evidence.** Clean `main` `4768cca`: age 60 matched age 59 on both stub paths. After the patch, age 60 matched age 61. eCFR 7 CFR 271.2 was re-read December 19, 2026.

**Unresolved limitations.** The hosted CLIFF application was not shown to be built from this repository. The regression uses stub SNAP parameters, not the production parameter file. Outside code pull requests have been closed unmerged. The linked Atlanta Fed page previously returned 404.

**Exact proposed email**

To: cliff@atl.frb.org  
Subject: SNAP age-60 elderly threshold in policy-rules-database

Hello,

On current main of Research-Division/policy-rules-database (4768cca), function.snapBenefit in functions/benefits_functions.R counts a household member as elderly only when agePerson > 60. 7 CFR 271.2 defines an elderly member as a person who is 60 years of age or older. A person who is exactly 60 is left out of the excess medical deduction (7 CFR 273.9(d)(3)) and out of the elderly shelter and eligibility branches (7 CFR 273.9(d)(6)(ii) and 7 CFR 273.9(a)).

A minimal change from > 60 to >= 60, limited to that SNAP function, is in the attached patch, with a small R script that calls function.snapBenefit. Before the change, age 60 produced the same allotment as age 59. After the change, age 60 matched age 61 on both the shelter-cap path and the medical-deduction path.

The same > 60 comparison appears in function.section8Benefit. That function is not SNAP. 24 CFR 5.100 defines an elderly person as someone who is at least 62, so the patch does not change those lines.

There is no CONTRIBUTING file, and no pull request from an author with association NONE has been merged, so this note comes to the address published in the repository README rather than as a pull request. The change is only in the Policy Rules Database R code. The hosted CLIFF application was not verified as built from this repository.

Thank you

**Approval command:** `Approve submission: Atlanta Fed SNAP age-60 email`
