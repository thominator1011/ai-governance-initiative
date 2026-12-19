# Technical final approval queue

December 19, 2026. Nothing in this queue has been submitted, emailed, posted, or opened as a pull request. Each item needs its own approval.

This is the technical queue. Correspondence for neighborhood councils, GovAI, HPU, and ACCESS NYC remains in the Sprint 2 handoff and is not repeated here.

Holiday dates: GitHub stays open. City and lab offices are generally closed December 24–25 and December 31–January 1. January 5 is the first Monday after New Year's Day.

## Fully verified and ready

### 1. PolicyEngine #9176 — California CalFresh MCE gross standards

**Problem and correction.** California publishes the CalFresh MCE gross-income limit as twice the rounded monthly poverty guideline. PolicyEngine multiplies the unrounded guideline, so a two-person household at the published January 2026 limit of $3,526 is rejected. The patch uses the published construction from October 1, 2020, the earliest official table retrieved in this pass.

**Title:** Use California's published CalFresh MCE gross standards

**Description:** `execution/workstream-c-technical-final/policyengine-9176/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/policyengine-9176/0001-ca-mce-published-gross-standard.patch`

**Tests and sources.** Base `db03f11e0d`. 78 YAML tests passed. Issue household: gross 3525.29, limit 3526, categorically eligible, SNAP benefit 24. Official tables: ACIN I-65-20, I-78-21, I-60-22, I-48-23, I-45-24, I-46-25, I-40-26. I-78-21 two-person standard is $2,904. Unpatched January 2026 two-person limit on current main was $3,525.

**Earliest date:** December 21 or 22.

**Likely review window:** a few days to two weeks. Outside substantive PolicyEngine changes have merged within days this month. Holiday review may be slower.

**Limitations:** ACIN I-54-19 was not retrieved, so September 2020 stays on the unrounded product. PolicyEngine is a nonprofit model, not a CDSS system. The October `snap_unit_size = 0` composition defect is separate.

**Approval command:** `Approve submission: PolicyEngine #9176`

### 2. CQL #415 — Message severity Error does not stop evaluation

**Problem and correction.** On current `cql-execution` master, `Message(..., 'Error', ...)` notifies the listener and returns the source, so `Message(1, true, 'c', 'Error', 'boom') + 1` yields `2`. The CQL specification says Error is the only severity that stops evaluation. The patch raises after the listener call.

**Title:** Stop evaluation when Message severity is Error

**Description:** `execution/workstream-c-technical-final/cql/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql/415-message-error-stops-evaluation.patch`

**Tests and sources.** Clean master `cf8d3b5` reproduced the bug. After the patch: 11 message tests passed; `npm test` 5484 passing, 97 pending; oxlint and Prettier clean. Spec: https://cql.hl7.org/09-b-cqlreference.html. Reference engine throws on lowercased `error`. Issue #415 is open and unclaimed. The repository is `cqframework`, not CMS, ONC, or HL7.

**Earliest date:** December 21 or 22, or January 5.

**Likely review window:** about 1 to 14 days, based on recent non-member logic fixes on this repository.

**Limitations:** Case-insensitive matching follows the reference engine; the spec does not say whether comparison is case-sensitive (#1985). Coverage was not measured. `TestMessageError` in the bundled spec suite still passes without asserting the error.

**Approval command:** `Approve submission: CQL #415`

### 3. JustFix Good Cause screener — certificate date and high-rent threshold

**Problem and correction.** The live screener treats a certificate of occupancy dated January 1, 2009 as covered, because the cutoff is February 1 local time and date-only strings parse as UTC. It also uses a studio high-rent cutoff of $6,193 and excludes rent equal to the cutoff. HPD says homes built on or after January 1, 2009 are not covered, and homes rented for greater than 245% of fair market rent are not covered. DHCR's May 4, 2026 New York City efficiency amount is $6,196.

**Title:** Fix Good Cause certificate date and high-rent threshold

**Description:** `execution/workstream-c-technical-final/justfix/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/justfix/0001-fix-coverage-date-and-high-rent.patch`

**Tests and sources.** Clean `main` `a9146a0` reproduced both defects. After the patch, 5 tests passed in America/New_York, UTC, and Pacific/Kiritimati. HPD page and DHCR PDF re-read on December 19, 2026. JustFix is a nonprofit. A merge would change goodcausenyc.org, not an HPD or DHCR system.

**Earliest date:** January 5.

**Likely review window:** unknown. No outside human merge in the last year. A holiday send does not buy speed.

**Limitations:** The 30-year return to coverage is not modeled. The repository has no CONTRIBUTING file. Node 20 cannot run the new TypeScript tests; they were run on Node 22.

**Approval command:** `Approve submission: JustFix Good Cause screener`

### 4. PolicyEngine #10482 — undocumented immigrants and TPS holders in California CAPI

**Problem and correction.** PolicyEngine treats every aged, blind, or disabled noncitizen who is not SSI-qualified as CAPI-eligible. On current main, an undocumented or TPS 70-year-old in California is paid about $14,483 a year. WIC 18938 and MPP 49-020 require a 1996 SSI/SSP immigrant status or a listed PRUCOL category. The patch excludes undocumented status and TPS, and leaves DACA and permanent residents without 40 quarters eligible.

**Title:** Exclude undocumented immigrants and TPS holders from California CAPI

**Description:** `execution/workstream-c-technical-final/policyengine-10482/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/policyengine-10482/0001-exclude-undocumented-and-tps-from-capi.patch`

**Tests and sources.** Base `db03f11e0d`. Issue #10482 is open, unassigned, and has no closing pull request. After the patch: 87 CAPI YAML tests passed; a later run of 156 YAML tests covering CAPI, state supplement, SF CAAP, Orange County and San Bernardino General Relief, SNAP cash assistance, and SPM benefits passed. WIC 18938(a)(1), MPP 49-020, the MPP 49-005 PRUCOL list, and 8 USC 1254a(f)(1) were read on December 19. Do not combine with #9176 or #11791.

**Earliest date:** December 21 or 22.

**Likely review window:** a few days to two weeks, the same PolicyEngine window as #9176.

**Limitations:** Sponsor deeming and the post-1996 basic versus extended CAPI entry-date rules are not in this change. Other statuses that are neither SSI-qualified nor clearly on the 1996/PRUCOL lists were not reclassified. PolicyEngine is a nonprofit model, not a CDSS system.

**Approval command:** `Approve submission: PolicyEngine #10482`

### 5. Atlanta Fed Policy Rules Database — SNAP age 60

**Problem and correction.** `function.snapBenefit` treats a person as elderly only when age is greater than 60. 7 CFR 271.2 says 60 years of age or older. A person who is exactly 60 is left out of the elderly medical, shelter, and eligibility branches. The patch changes those SNAP comparisons to `>= 60` and leaves Section 8 unchanged.

**Channel:** email, not a pull request. Draft: `execution/workstream-c-technical-final/atlanta-fed/EMAIL.txt`

**Patch:** `execution/workstream-c-technical-final/atlanta-fed/0001-Count-age-60-as-elderly-in-the-SNAP-calculation.patch`

**Tests and sources.** Clean `main` `4768cca`: age 60 matched age 59 on both stub paths. After the patch, age 60 matched age 61. eCFR 7 CFR 271.2 re-read December 19, 2026. Section 8 still uses `> 60`; HUD elderly is age 62.

**Earliest date:** January 5.

**Likely review window:** unknown. Outside code pull requests have been closed unmerged. The README address is `cliff@atl.frb.org`. The linked Atlanta Fed page previously returned 404.

**Limitations:** The hosted CLIFF application was not shown to be built from this repository. The regression uses stub SNAP parameters, not the production parameter file.

**Approval command:** `Approve submission: Atlanta Fed SNAP age-60 email`

## Ready for review, not a code submission

### 6. Dioptra #1497 — design comment only

**Problem and correction.** On unmodified `dev`, a dual-role plugin runs the artifact snapshot. The held patch makes the 20-versus-30 case write 30 and keeps `isinstance` when only `tasks.py` changed. A helper that differs only in the artifact snapshot still comes from the task package. The comment asks which design the maintainers want. No pull request.

**Comment:** `execution/workstream-c-technical-final/dioptra/DESIGN_COMMENT.md`

**Evidence.** Clean `dev` `9bcf45f`, imported from that tree: result `20` rather than `30`. Patched tree: 5 unit tests passed. Helper-hole check wrote `box:30:task`.

**Earliest date:** January 5.

**Likely review window:** unknown. Several outside pull requests were still waiting without review comments on December 18.

**Limitations:** `CONTRIBUTING.md` requires the GitHub account in `CONTRIBUTORS.md` before a later pull request. Do not open the competing implementation in the same step.

**Approval command:** `Approve submission: Dioptra #1497 design comment`

### 7. CQL #428 — StringLiteral drops a backslash before a quote

**Problem and correction.** Current translators write the already-unescaped ELM string. `cql-execution` still strips a backslash before a quote, so CQL `'a\\\'b'` evaluates to `a'b`. The patch returns the ELM value unchanged.

**Title:** Keep the ELM StringLiteral value unchanged

**Description:** `execution/workstream-c-technical-final/cql-execution-428/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-execution-428/0001-keep-stringliteral-elm-value.patch`

**Tests and sources.** Clean master `cf8d3b5`. Translator from engine `095c71b` wrote ELM value `a\'b`. Unpatched evaluation returned `"a'b"`, length 3. After the patch: `"a\\'b"`, length 4; 26 literal tests passed; `npm test` 5482 passing, 97 pending. Spec: https://cql.hl7.org/03-developersguide.html#literals. Issue #428 is open, unassigned, and has no closing pull request. The repository is `cqframework`, not CMS, ONC, or HL7.

**Earliest date:** December 21 or 22, or January 5.

**Likely review window:** about 1 to 14 days, the same recent window as other non-member logic fixes on this repository.

**Limitations:** ELM from a translator older than the 2017 fix of `clinical_quality_language` #82 may still store escaped quotes. Coverage was not measured.

**Approval command:** `Approve submission: CQL #428`

### 8. CQL #419 — ToChars is unimplemented

**Problem and correction.** The translator emits ELM `ToChars`, and `cql-execution` has no implementation, so `ToChars('abc123')` evaluates as missing. The ELM specification returns one string per character, or null if the argument is null. The patch implements `ToChars` only.

**Title:** Implement the ELM ToChars operator

**Description:** `execution/workstream-c-technical-final/cql-execution-419/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-execution-419/0001-implement-tochars.patch`

**Tests and sources.** Clean master `cf8d3b5`. Unpatched translated expressions returned `undefined`. After the patch: `['a','b','c','1','2','3']`, `[]`, and `null`; 3 new tests passed; `npm test` 5482 passing, 97 pending. Spec: https://cql.hl7.org/04-logicalspecification.html#tochars. Issue #419 is open, unassigned, and has no closing pull request.

**Earliest date:** December 21 or 22, or January 5.

**Likely review window:** about 1 to 14 days, the same recent window as other non-member logic fixes on this repository.

**Limitations:** Other unimplemented ELM operators still evaluate as missing. Coverage was not measured. Do not combine with #428 unless both are approved.

**Approval command:** `Approve submission: CQL #419`

### 9. CQL #2010 — Length throws when a String argument is null at run time

**Problem and correction.** `Length(Substring('abc', 5))` throws because the null result has no run-time type. CQL Length of a null String is null, and Length of a null List is 0. The patch uses the ELM signature, cast, or result type when present.

**Title:** Return null from Length when a String argument is null at run time

**Description:** `execution/workstream-c-technical-final/cql-2010/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-2010/0001-length-null-string-returns-null.patch`

**Tests and sources.** Clean engine `095c71b`, JDK 17, reproduced the throw. After the patch, `LengthNullFromSubstringTest` passed; `elm.executing` JVM tests, `:engine:jsNodeTest`, and `spotlessCheck` passed. Spec: https://cql.hl7.org/09-b-cqlreference.html#length. Issue #2010 is open and unassigned. On December 18 a non-maintainer asked to work on it; there is still no closing pull request.

**Earliest date:** December 21 or 22, or January 5.

**Likely review window:** about 1 to 14 days, based on recent engine fixes. The December 18 comment is a competing interest, not a competing patch.

**Limitations:** If the ELM has no signature, cast, or result type, the old run-time dispatch remains and a null operand can still throw. Do not combine with #1986 or #2024 unless those are also approved.

**Approval command:** `Approve submission: CQL #2010`

### 10. CQL #1986 — Decimal arithmetic outside the Decimal range returns a value

**Problem and correction.** `(maximum Decimal) + 1.0` returns `100000000000000000000.99999999`. CQL returns null when Decimal Add, Subtract, Multiply, or Divide cannot be represented. The patch uses the existing `DecimalHelper.validateDecimal` check.

**Title:** Return null when Decimal arithmetic is outside the Decimal range

**Description:** `execution/workstream-c-technical-final/cql-1986/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-1986/0001-return-null-on-decimal-overflow.patch`

**Tests and sources.** Clean engine `095c71b`, JDK 17, reproduced add, subtract, multiply, and divide overflow. After the patch, `DecimalOverflowTest` passed; `elm.executing` JVM tests, `:engine:jsNodeTest`, and `spotlessCheck` passed. Spec: https://cql.hl7.org/09-b-cqlreference.html. Issue #1986 is open, unassigned, and has no closing pull request.

**Earliest date:** December 21 or 22, or January 5.

**Likely review window:** about 1 to 14 days, based on recent engine fixes.

**Limitations:** Quantity overflow was not part of this patch. `Sum` follows Add because it calls `AddEvaluator`.

**Approval command:** `Approve submission: CQL #1986`

### 11. CQL #2024 — uncertainty compared with an Integer at the boundary returns null

**Problem and correction.** `weeks between Date(2015, 1, 1) and Date(2015, 1)` is `Interval[0, 4]`. Comparisons at the boundary, including `Weeks < 0` and `Weeks <= 4`, return null. The uncertainty rules give false and true. The patch applies those closed-interval comparisons to Integer operands.

**Title:** Compare an Integer uncertainty with an Integer at the uncertainty boundary

**Description:** `execution/workstream-c-technical-final/cql-2024/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-2024/0001-compare-uncertainty-at-integer-boundary.patch`

**Tests and sources.** Clean engine `095c71b`, JDK 17, reproduced the five null results. After the patch, CQL evaluation returned false, false, true, false, and true. `Weeks < 4` stayed null. `UncertaintyBoundaryComparisonTest`, `elm.executing` JVM tests, `:engine:jsNodeTest`, and `spotlessCheck` passed. Spec: https://cql.hl7.org/05-languagesemantics.html#uncertainty. Issue #2024 is open, unassigned, and has no closing pull request. The issue author offered a similar change and has not opened a pull request.

**Earliest date:** December 21 or 22, or January 5.

**Likely review window:** about 1 to 14 days, based on recent engine fixes.

**Limitations:** Comparison of two uncertainties is unchanged. Long, Decimal, and Quantity uncertainties were not rechecked.

**Approval command:** `Approve submission: CQL #2024`

## Not fully verified

### PolicyEngine #11791 — CAPI and CalWORKs

The income defect is real. On current main, a CAPI recipient's $6,000 of Social Security is counted and the grant is $10,992. MPP 44-133.21, read from the official 10EAS manual, excludes that income.

Assistance-unit composition is not settled by the state exclusion list. MPP 82-832.1(d) does not name CAPI. Santa Clara County's handbook says a CAPI recipient is not an AU or Non-AU member. The revised patch follows that county reading: the elder leaves the unit, size becomes 3, and the grant is the three-person MAP of $14,100. The earlier draft kept the elder in the unit and paid $16,992. Issue #11791 asked to keep the recipient in the unit unless another rule removes them.

22 YAML tests passed on the revised patch. Do not open this until the composition question is decided.

Draft and patch: `execution/workstream-c-technical-final/policyengine-11791/`

**Approval command, only after that decision:** `Approve submission: PolicyEngine #11791`

### CQL #414 — invalid Date components

Reproduced on clean master: `Date(2023, 2, 29)` returns `2023-02-29`, and adding one day prints `0NaN-NaN-NaN`. The spec does not say whether an impossible date is an error or null. Notes: `execution/workstream-c-technical-final/cql/414-2014-NOTES.md`. No patch.

### CQL #2014 — Kotlin decimal FLOOR

The JavaScript engine does not show the reported `Log(1000, 10) = 2.99999999` result. On engine `095c71b` with JDK 17, `Log(1000, 10)` returned `2.99999999`. The specification requires at least 8 decimal places and does not name a rounding mode. No patch.

### PolicyEngine #10179 — California YCTC Form 3514 rounding

The 2025 defect is real. On current main `faf6cb79`, wages of $27,426, $27,500, and $32,900 return 1188.78, 1172.72, and 0.38. Form 3514 line 28 is 1189, 1173, and 1.

The first patch started in 2024 and used half-to-even rounding. A revised patch applies the form arithmetic from 2019 and rounds 50 cents up. On that revised tree, 2019 wages of $25,101 return 980, and 2025 wages of $27,934 return 1079. 106 YAML tests passed.

That revised patch is still not submission-ready. RTC 17052.1(a)(2)(C)(i) reduces the credit by $20 for each $100, "or fraction thereof." Read as a ceiling, 2019 wages of $25,101 would reduce the credit by $40. Form 3514 reduces it by $20.20 and then rounds to $980. PolicyEngine follows the statute when a statute and a form conflict. The Foster Youth Tax Credit is unchanged.

Do not open this until that statute-versus-form question is decided.

Draft and patches: `execution/workstream-c-technical-final/policyengine-10179/`

### PolicyEngine #12480 — Marin General Relief

Open, no closing pull request. Not reproduced in this pass.

### Other projects checked

`GSA-TTS/usagov-benefits-eligibility` is archived. No other government-owned decision-system defect was verified to the same standard. PolicyEngine #11037 already has pull request #11038. PolicyEngine #12552 asks for a maintainer decision on a source conflict.

## Evaluations prepared, correspondence not sent

Records are in `execution/workstream-c-technical-final/evaluations/`. Independent QC notes are in `evaluations/INDEPENDENT_QC.md`.

- Pacifica Ask Rose: apartment rent-limit answers cited Title 9, Article 2, the mobile-home space-rent article. Draft not sent. Municode was rechecked; the chat was not re-asked in the later QC pass.
- Seattle CiviForm: Fresh Bucks overview still says eligible participants receive $60 every month and omits the waitlist. Rechecked. No application was started. Draft not sent.
- LA County Housing Resource Center: several figures labeled as HUD income limits differ by $50 from HUD FY2026. Rechecked for household sizes 1–8. Draft not sent.
- DAHLIA: $50,000 matched listings; $200,000 returned no matches. No calculator defect demonstrated.
- Doorway: no public eligibility estimator found.
- Palo Alto and Burlingame: no consequential false city-rule statement established on the questions asked.

**Approval commands for the unsent evaluation notes:**

- `Approve submission: Pacifica Ask Rose note`
- `Approve submission: Seattle CiviForm Fresh Bucks note`
- `Approve submission: LA County Housing Resource Center note`

## Outstanding

- Retrieve ACIN I-54-19 if historical coverage before October 2020 is required.
- Decide CAPI assistance-unit composition before opening #11791.
- Decide whether CQL #414 should throw or return null before writing a patch.
- Decide whether PolicyEngine #10179 should follow Form 3514 or the "fraction thereof" wording in RTC 17052.1.
- Recheck upstream immediately before any approved submission.
