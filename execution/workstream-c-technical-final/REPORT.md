# Workstream C technical contributions — 2026-12-19

No pull request, issue, comment, email, or form was opened.

Existing work already covers PolicyEngine #9176 and #11791, cql-execution #415, JustFix, Atlanta Fed SNAP age 60, and Dioptra #1497. Those items were not redone.

Upstream checked on 2026-12-19:

- `cqframework/cql-execution` `origin/master` `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`
- `cqframework/clinical_quality_language` `origin/main` `095c71b0c0b953015d2c790a57f1b7179087d4e3`
- `PolicyEngine/policyengine-us` investigation worktree started from `db03f11e0d`; later the same day `origin/main` was `3289689cba`. The YCTC files in this patch are unchanged between those two commits, and the patch applies to `3289689cba`.

## Verified new contributions

### 1. cql-execution #428 — StringLiteral drops a backslash before a quote

Patch: `cql-execution-428/0001-keep-stringliteral-elm-value.patch`

Issue still open, no claiming pull request. Reproduced on clean master: ELM value `a\'b` evaluated to `a'b`.

CQL Developer's Guide Table 3-C defines the source escapes. Current translators write the already-unescaped ELM value. `src/elm/literal.ts` then applied the 2017 workaround for clinical_quality_language #82 and removed a backslash that is part of the value.

After the patch, `npm test`: 5485 passing, 97 pending. New tests: `test/elm/literal/stringliteral-elm-value-test.ts`. Prettier and oxlint clean on the touched files. The repository has a pull-request template, not a separate CONTRIBUTING file.

### 2. cql-execution #419 — ToChars is unimplemented and evaluates as missing

Patch: `cql-execution-419/0001-implement-tochars.patch`

Issue still open, no claiming pull request. Reproduced: ELM `ToChars('abc123')` evaluated to `undefined` because `build` returns null for an unknown type.

ELM logical specification, ToChars: one string for each character; null argument gives null.

The patch implements `ToChars` only. It does not change the builder's treatment of other missing operators.

After the patch, `npm test`: 5485 passing, 97 pending. New tests: `test/elm/string/tochars-test.ts`.

### 3. clinical_quality_language #2010 — Length throws when a String argument is null at run time

Patch: `cql-2010/0001-length-null-string-returns-null.patch`

Issue still open, no claiming pull request. A 2026-12-18 comment asked to work on it; that is not an open pull request.

Reproduced on engine main `095c71b`, JDK 17: `Length(Substring('abc', 5))` threw `Expected Length(List<T>) or Length(String), Found Length(null)`.

CQL Length: if the String argument is null, the result is null. List Length of null is 0.

The patch uses the ELM signature, an `As` cast, or the operand result type when present, and keeps the old runtime dispatch when the ELM does not say.

Tests: `LengthNullFromSubstringTest`, plus `:engine:jvmTest` for `elm.executing.*` and `:engine:jsNodeTest`, and `spotlessCheck`. CHANGE_MANAGEMENT.md asks for pull requests that stay aligned with the specification.

### 4. clinical_quality_language #1986 — Decimal arithmetic outside the Decimal range returns a value

Patch: `cql-1986/0001-return-null-on-decimal-overflow.patch`

Issue still open, no claiming pull request. Reproduced on the same engine:

| Expression | Before |
| --- | --- |
| `(maximum Decimal) + 1.0` | `100000000000000000000.99999999` |
| `(minimum Decimal) - 1.0` | `-100000000000000000000.99999999` |
| `(maximum Decimal) * 2.0` | `199999999999999999999.99999998` |
| `(maximum Decimal) / 0.5` | `199999999999999999999.99999998` |

CQL Add, Subtract, Multiply, and Divide: if the result cannot be represented, the result is null. `ToDecimal` already uses `DecimalHelper.validateDecimal`. The patch uses that check on the Decimal branches. Sum uses Add, so it follows. Quantity overflow was not part of this patch.

`DecimalOverflowTest` passed. Same engine test commands as #2010.

### 5. clinical_quality_language #2024 — uncertainty compared with an Integer at the boundary returns null

Patch: `cql-2024/0001-compare-uncertainty-at-integer-boundary.patch`

Issue still open, no claiming pull request. Reproduced: `weeks between Date(2015, 1, 1) and Date(2015, 1)` is `Interval[0, 4]`, and `< 0`, `4 < Weeks`, `<= 4`, `> 4`, and `>= 0` all returned null.

Language Semantics, Uncertainty, gives the closed-interval cases. For `Weeks < 0` the specification result is false; for `Weeks <= 4` it is true. A width-zero uncertainty is the point value.

The patch applies those cases to Integer comparisons. `UncertaintyBoundaryComparisonTest` passed.

### 6. PolicyEngine #10179 — California YCTC skips Form 3514 truncation and rounding

Patch: `policyengine-10179/0001-apply-form-3514-yctc-rounding.patch`

Issue still open, no claiming pull request. Reproduced on the clean worktree, 2025, one child age 3:

| Wages | Before | FTB 3514 line 28 |
| --- | ---: | ---: |
| $27,426 | 1188.78 | 1189 |
| $27,500 | 1172.72 | 1173 |
| $32,900 | 0.38 | 1 |

Sources opened: 2024 FTB 3514 booklet Part VII lines 26–28, and 2025 FTB 3514 booklet Part VII lines 26–28. Both say divide by 100 and multiply, two decimal places, do not round; if the credit is between $0 and $1 enter $1; if over $1 round to the nearest whole dollar. The 2026 booklet URL returned 404. The 2026 model parameters are the CPI-uprated 2025 amounts, and the same form arithmetic is applied from 2024.

After the patch: 1189, 1173, and 1. 2021 at $25,100 remains 980. 2024 full credit remains 1154. 2026 mid-phase-out at $30,000 is 871. YAML: `ca_yctc.yaml` 43 passed; with the two partner files, 48 passed. CONTRIBUTING.md was followed for the changelog fragment and YAML tests.

## Investigated, not contributed

### A. Assigned CQL items

**cql-execution #414** — invalid Date/DateTime components. Still open, unclaimed. Reproduced: `Date(2023, 2, 29)`, month 13, and day 32 return non-dates; plus one day prints `0NaN-NaN-NaN`. Current CQL 2.0 and 1.5.3 Date/DateTime text still states only the missing-component rule. The issue itself says the specification does not choose error or null. No patch.

**clinical_quality_language #2014** — decimal FLOOR. Still open, unclaimed. Reproduced on the Java engine: `Log(1000, 10)` is `2.99999999`, `Ln(1000)` is `6.90775527`, `2.0/3.0` is `0.66666666`, `-2.0/3.0` is `-0.66666667`. Spec examples `Log(16, 2)` and `Log(100.0, 10.0)` already return 4 and 2. The specification requires at least 8 decimal places and does not name a rounding mode. Changing FLOOR to a nearest-step rule would invent that policy. No patch.

### B. Other listed CQL issues

| Issue | Result |
| --- | --- |
| cql-execution #433 | Reproduced: `@T10:00 + 1 year` returns a DateTime; day and month return null. README says the library implements CQL 1.4 and 1.5. CQL 1.5.3 lists allowed Time units and does not say error or null. CQL 2.0 Add says an error is thrown. No patch. Open PR #432 closes #408, not #433. |
| cql-execution #429 | Reproduced: `Date(2012, null, 1)` returns `@2012`. The specification labels that example invalid and does not choose error or null. No patch. |
| cql-execution #416 | Reproduced: `Describe(null as Decimal)` returns `'integer'` even though the FunctionRef carries a Decimal signature. Specified by the ELM signature rule, but not patched in this pass. |
| clinical_quality_language #2017 | Translator range check. The issue lists three ELM shapes, including a grammar change. Not executed as a translator run here. No patch. |
| clinical_quality_language #1987 | Issue described wraparound on engine 5.8.0. On current main, `milliseconds between @2026-01-01T00:00:00.000Z and @2026-02-01T00:00:00.000Z` returned null. `DurationBetweenEvaluator.toCqlIntegerOrNull` already returns null outside the Integer range. The reported wrap does not reproduce. |

Claimed and skipped: cql-execution #430 (PR #431), #425 (PR #426), #424 (PR #427); clinical_quality_language #2026 (PR #2029), #2011 (PR #2012), #1999 (PR #2015).

### C. Other California PolicyEngine issues

Worktree: `/tmp/ws-c/worktrees/policyengine-us-main`, started from `db03f11e0d`. Did not duplicate #9176, #11791, or #11038.

| Issue | Result |
| --- | --- |
| #10218 FTB 3526 | Reproduced: $20,000 investment interest, $1,000 taxable interest, deduction 20,000. 2025 FTB 3526 line 8 is the smaller of line 3 and line 6, and line 6 uses investment income. A complete form also needs lines 2, 4b–4e, and passive-activity income the model does not fully identify. No patch. |
| #12552 SUAS / ACL 25-68 | Issue text says Pennsylvania and 7 CFR 271.2 conflict and asks for a maintainer decision. Not patched. |
| #11072 infant supplement $200 | Needs placement and plan inputs the model does not have. Not a reproducible calculation on current inputs. |
| #10074 dependent deduction | Already fixed on the worktree: standard deduction 1350, exemptions 0. |
| #10505 AMT child exemption | Already uses California `p.child.amount` 9,750 for 2025. |
| #10915, #11192, #11037, #11209 | Open claiming pull requests #11297, #12474, #11038, #12459. |
| #10216 mortgage interest, #10859 ABD premiums, #10482 CAPI immigration | Real-looking, not patched in this pass. |

### D. Other government-connected projects

No additional project met all of: government-owned or government-connected computational decision system, outside contribution accepted within about three weeks, and a genuine unclaimed reproducible defect.

- `projecttacoma/fqm-execution` #381 (observation 0 dropped) is open and unclaimed, but recent merges are the MITRE delivery authors. Not counted as outside acceptance.
- `DSACMS/MedicareClaimsPricerSource` open issues are README and upload process, not a reproduced pricing defect.
- `HHSIDEAlab/medicaid_eligibility` last push 2024-01-16.
- `navapbc/oscer` remains staff-merged, as in the earlier tracker.
- CQL repositories remain the fast outside-review path already used above. They are CMS/ONC-sponsored standard implementations, not government-owned repositories.

The bar was not lowered to add a seventh contribution.
