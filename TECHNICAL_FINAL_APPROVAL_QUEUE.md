# Technical final approval queue

December 20, 2026. PolicyEngine #9176, CQL #415, and CQL #428 were submitted and are not accepted. Those three pull requests stay unchanged pending review. Every other item still needs its own approval.

This is the technical queue. Government correspondence, neighborhood council outreach, the Atlanta Fed email, and the Dioptra comment are held separately for later review.

Holiday dates: GitHub stays open. City and lab offices are generally closed December 24–25 and December 31–January 1. January 5 is the first Monday after New Year's Day.

Upstream rechecked December 20: PolicyEngine `dd43f732`, cql-execution `cf8d3b5`, clinical_quality_language `095c71b`, gce-screener `a9146a0`. No open pull request closes the cleared issues.

## Final approval table

| Item | Status | Approval command |
| --- | --- | --- |
| PolicyEngine #9176 | Submitted, not accepted: https://github.com/PolicyEngine/policyengine-us/pull/12721 | none |
| CQL #415 | Submitted, not accepted: https://github.com/cqframework/cql-execution/pull/435 | none |
| CQL #1986 | Cleared | `Approve submission: CQL #1986` |
| CQL #419 | Hold: maintainer questioned the intended scope of the operator | none |
| CQL #428 | Submitted, not accepted: https://github.com/cqframework/cql-execution/pull/436 | none |
| PolicyEngine #10482 | Hold: SSI-list and PRUCOL modeling remain incomplete | none |
| JustFix Good Cause screener | Cleared | `Approve submission: JustFix Good Cause screener` |
| CQL #2010 | Hold: another contributor asked to work on it | none |
| CQL #2024 | Hold: issue author intends to implement | none |
| PolicyEngine #11791 | Hold: composition unresolved | none |
| CQL #414 | Hold: error vs null unresolved | none |
| CQL #2014 | Hold: rounding mode unspecified | none |
| PolicyEngine #10179 | Hold: statute vs Form 3514 unresolved | none |
| PolicyEngine #12480 | Hold: not reproduced | none |

## Cleared packets

### PolicyEngine #9176

**Title:** Use California's published CalFresh MCE gross standards

**Body:** `execution/workstream-c-technical-final/policyengine-9176/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/policyengine-9176/0001-ca-mce-published-gross-standard.patch`

**Diff summary.** California MCE gross uses twice the rounded monthly poverty guideline from October 2015, the model's California BBCE start. New tests cover 2015-10, 2016-09, 2016-10 ($2,670), 2017-10, 2018-10, 2019-09, 2019-10, 2020-09 ($2,820), and later published years.

**Governing source.** ACIN I-53-14: https://www.cdss.ca.gov/lettersnotices/EntRes/getinfo/acin/2014/I-53_14.pdf. I-75-15 through I-40-26, including I-46-25 Attachment I at https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2025/I-46_25.pdf. I-53-14 already used the same construction in October 2014, before the model start. No earlier on/off date was added.

**Tests.** 90 YAML tests passed on `dd43f732` plus the patch. Unpatched January 2026 two-person limit $3,525. Patched limit $3,526. Issue household gross 3525.29 falls below the published $3,526 limit and is incorrectly rejected on the unpatched tree. After the patch: categorically eligible, SNAP 24. `make format` left 9942 files unchanged; `ruff check` passed.

**Status:** submitted, not accepted. https://github.com/PolicyEngine/policyengine-us/pull/12721. Leave unchanged pending review.

### CQL #415

**Title:** Stop evaluation when Message severity is Error

**Body:** `execution/workstream-c-technical-final/cql/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql/415-message-error-stops-evaluation.patch`

**Diff summary.** `Message` with severity Error notifies the listener, then throws. Warning and a false condition still return the source.

**Governing source.** CQL 1.5.3 Message: Error is the only severity that stops evaluation. https://cql.hl7.org/09-b-cqlreference.html#message. Reference `MessageEvaluator` throws on lowercased `error`. README: CQL 1.4 and 1.5.

**Tests.** 11 message tests passed. `npm test` 5484 passing, 97 pending. Prettier and oxlint clean. Coverage measured with `npx nyc --reporter=lcov npm test`: master lines 94.99%; this patch 95.01%; `src/elm/message.ts` 100%.

**Status:** submitted, not accepted. https://github.com/cqframework/cql-execution/pull/435. Leave unchanged pending review.

### CQL #1986

**Title:** Return null when Decimal arithmetic is outside the Decimal range

**Body:** `execution/workstream-c-technical-final/cql-1986/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-1986/0001-return-null-on-decimal-overflow.patch`

**Diff summary.** Decimal Add, Subtract, Multiply, and Decimal/Decimal Divide use `DecimalHelper.validateDecimal`. Overflow returns null. Quantity division keeps the existing helper behavior. `1.0 + 1.0` stays `2.0`. `Sum({ maximum Decimal, 1.0 })` is tested.

**Governing source.** CQL Add overflow: https://cql.hl7.org/09-b-cqlreference.html#add. Sum: https://cql.hl7.org/09-b-cqlreference.html#sum. Translator README: CQL 1.5.3.

**Tests.** On clean `main`, `Sum({ maximum Decimal, 1.0 })` returned `100000000000000000000.99999999`. Quantity division of maximum Decimal `'mg'` by `0.5` returned `199999999999999999999.99999998 'mg'`. After the patch, `DecimalOverflowTest` passed, including that Sum case, a later operand after the overflowing addition, and the quantity-division cases. `elm.executing` JVM tests, `:engine:jsNodeTest`, and `spotlessCheck` passed.

**Approval command:** `Approve submission: CQL #1986`

### CQL #419 — hold

**Title:** Implement the ELM ToChars operator

**Body:** `execution/workstream-c-technical-final/cql-execution-419/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-execution-419/0001-implement-tochars.patch`

**Diff summary.** Adds ELM `ToChars`. Null returns null. Empty string returns `[]`. `split('')` follows UTF-16, matching Length.

**Governing source.** ELM ToChars: one string per character, or null. https://cql.hl7.org/04-logicalspecification.html#tochars. Spec does not define code point vs code unit. Reference engine ToChars of `😀` returns two UTF-16 units; Length returns 2.

**Tests.** 5 ToChars tests passed. `npm test` 5484 passing, 97 pending. Prettier and oxlint clean. Coverage measured with `npx nyc --reporter=lcov npm test`: master lines 94.99%; this patch 94.99%; `src/elm/string.ts` 100%.

**Hold.** The maintainer has questioned the intended scope of the operator. Do not submit.

### CQL #428

**Title:** Keep the ELM StringLiteral value unchanged

**Body:** `execution/workstream-c-technical-final/cql-execution-428/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/cql-execution-428/0001-keep-stringliteral-elm-value.patch`

**Diff summary.** `StringLiteral` returns the ELM value unchanged. Current fixtures already store unescaped quotes.

**Governing source.** CQL Developer's Guide Table 3-C. Current translators write the unescaped ELM value. https://cql.hl7.org/03-developersguide.html#literals

**Tests.** 26 literal tests passed. `npm test` 5482 passing, 97 pending. Prettier and oxlint clean. Coverage measured with `npx nyc --reporter=lcov npm test`: master lines 94.99%; this patch 94.99%; `src/elm/literal.ts` 92.68%, the same as master. `StringLiteral.exec` is covered.

**Compatibility.** Current ELM and bundled fixtures do not need the old unescaping. ELM from before the 2017 translator fix of clinical_quality_language #82 may still store escaped quotes.

**Status:** submitted, not accepted. https://github.com/cqframework/cql-execution/pull/436. Leave unchanged pending review.

### PolicyEngine #10482 — hold

**Title:** Exclude undocumented immigrants and TPS holders from California CAPI

**Body:** `execution/workstream-c-technical-final/policyengine-10482/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/policyengine-10482/0001-exclude-undocumented-and-tps-from-capi.patch`

**Diff summary.** CAPI eligibility excludes only `UNDOCUMENTED` and `TPS`. Existing undocumented CAPI test personas move to a permanent resident with 39 quarters.

**Governing source.** WIC 18938(a)(1); MPP 49-020 and 49-005; 8 USC 1254a(f)(1). DACA remains PRUCOL. TPS is not PRUCOL.

**Tests.** 132 YAML tests passed. Unpatched 2025 undocumented and TPS CAPI $14,483.28; patched $0. DACA and permanent residents with 0 or 39 quarters stay at $14,483.28. Refugee stays at $0.

**Remaining uncertainty.** The SSI qualified-status list omits COFA residents, T status, and qualified battered noncitizens, so those statuses remain CAPI-eligible. A person coded undocumented cannot also carry a separate PRUCOL flag. Other PRUCOL categories are not modeled separately.

**Hold.** Do not submit unless the remaining SSI-list and PRUCOL uncertainty is accepted.

### JustFix Good Cause screener

**Title:** Fix Good Cause certificate date and high-rent threshold

**Body:** `execution/workstream-c-technical-final/justfix/PULL_REQUEST.md`

**Patch:** `execution/workstream-c-technical-final/justfix/0001-fix-coverage-date-and-high-rent.patch`

**Diff summary.** Certificate coverage uses the calendar date January 1, 2009. Studio high-rent cutoff becomes $6,196, and the high-rent exemption is removed at equality. The original reminder that DHCR thresholds need to be updated annually is retained. Tests run on Node 20.

**Governing source.** Real Property Law §214(8) and §214(15): https://www.nysenate.gov/legislation/laws/RPP/214. HPD: homes built on or after January 1, 2009 are not covered; high rent is greater than 245% of FMR. https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page. DHCR August 2026 notice, restating the May 4, 2026 NYC 245% rows: $6,196 / $6,505 / $7,130 / $8,928 / $9,700. https://hcr.ny.gov/system/files/documents/2026/08/gce-fact-sheet-august-2026.pdf. The rent correction removes the high-rent exemption at equality. A missing certificate stays covered on that individual check. Neither statement is a determination of overall legal coverage.

**Tests.** Node 20.19.6 passed in America/New_York, UTC, and Pacific/Kiritimati. Node 22.17.0 passed. `engines.node` is `20.x`. CI is only the monthly dead-link workflow. Production build, lint, and translation extraction could not run: `FONT_AWESOME_TOKEN` is unset, so `yarn install --frozen-lockfile` cannot fetch `@awesome.me/kit-6863e5a21e`.

**Approval command:** `Approve submission: JustFix Good Cause screener`

## Held

### CQL #419

The maintainer has questioned the intended scope of the operator. Draft and patch remain at `execution/workstream-c-technical-final/cql-execution-419/`. Do not submit.

### CQL #2010

priyakushwaha21 asked to work on this on December 18. bryantaustin13 said go ahead. Still unassigned, no closing pull request. Do not compete.

Draft and patch remain at `execution/workstream-c-technical-final/cql-2010/`.

### CQL #2024

Issue author dhes offered a similar change, asked whether a pull request would be welcome, and has fork branch `uncertainty-comparison-boundaries` at `01b446f`. No pull request yet. Unsent coordination message: `execution/workstream-c-technical-final/cql-2024/COORDINATION_MESSAGE_NOT_SENT.md`.

### PolicyEngine #11791

Assistance-unit composition is still unsettled. Draft and patch: `execution/workstream-c-technical-final/policyengine-11791/`.

### CQL #414

Spec does not say whether an impossible date is an error or null. Notes: `execution/workstream-c-technical-final/cql/414-2014-NOTES.md`.

### CQL #2014

Spec requires at least 8 decimal places and does not name a rounding mode. No patch.

### PolicyEngine #10179

Form 3514 and RTC 17052.1 "fraction thereof" still conflict. Draft and patches: `execution/workstream-c-technical-final/policyengine-10179/`.

### PolicyEngine #12480

Not reproduced.

## Separate later review

These are not in the technical submission table.

- Atlanta Fed SNAP age-60 email: `execution/workstream-c-technical-final/atlanta-fed/`
- Dioptra #1497 design comment: `execution/workstream-c-technical-final/dioptra/DESIGN_COMMENT.md`
- Evaluation notes: `execution/workstream-c-technical-final/evaluations/`
- Neighborhood council and government correspondence: Sprint 2 handoff
