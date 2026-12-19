# CQL engine correctness packet

Checked live on GitHub on 2026-12-18. No pull requests, issues, comments, or emails were opened. The local clone used for reproduction is `/tmp/ws-c/cql-execution` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7` and is not inside this project repository.

## Institutional affiliation

These repositories are in the `cqframework` GitHub organization. Neither README identifies the repository as owned by CMS, ONC, or HL7.

`clinical_quality_language` README, Background:

- Clinical Quality Language is a Health Level Seven (HL7) standard for expressing clinical knowledge.
- CQL was developed as part of the Clinical Quality Framework (CQF) initiative, a public-private partnership sponsored by the Centers for Medicare & Medicaid Services (CMS) and the U.S. Office of the National Coordinator for Health Information Technology (ONC).
- The CQL specification is maintained by the HL7 Clinical Decision Support Work Group, co-sponsored by the HL7 Clinical Quality Information Work Group.
- License section: Apache License 2.0. Compiler, translator, grammar, and tooling copyright 2014 The MITRE Corporation. ELM runtime copyright 2016 University of Utah.

`cql-execution` README:

- Describes a TypeScript/JavaScript library that executes CQL artifacts expressed as JSON ELM.
- Points implementers who want QDM eCQMs at `projecttacoma/cqm-execution`, FHIR execution at `cql-exec-fhir`, and NLM VSAC terminology at `cql-exec-vsac`.
- Does not mention CMS or ONC. The string `hl7` appears in sample ELM identifiers such as `urn:hl7-org:elm`, not as an ownership statement.
- `package.json` (not the README) lists keywords `CQL`, `HL7`, `MITRE`, `CQM`, license `Apache-2.0`, and contributors with `mitre.org` email addresses. The GitHub license API reports Apache-2.0.

CMS and ONC sponsored the CQF partnership that developed the standard. That sponsorship is not ownership of these repositories.

## Claim status

`closedByPullRequestsReferences` was empty for #415, #414, and #2014 on 2026-12-18. No open or merged pull request uses a closing reference for them. Searches for a pull request whose body claims `#415` or `#414` returned none. A search for `verifyPrecision` / `RoundingMode.FLOOR` on `clinical_quality_language` returned none. Issue #430 mentions `#415` only as one number in a list of already-filed splits; that is not a fix.

| Issue | State on 2026-12-18 | Pull request claiming it | Reproduced here | Patch |
| --- | --- | --- | --- | --- |
| cql-execution #415, Message Error does not stop evaluation | Open since 2026-12-01 | None | Yes | Yes |
| cql-execution #414, invalid Date/DateTime components | Open since 2026-11-29 | None | Yes | No |
| clinical_quality_language #2014, decimal FLOOR makes Log(1000, 10) 2.99999999 | Open since 2026-12-10 | None | Algorithm confirmed; JVM engine not executed | No |

A pull request should be opened for #415 only. The draft is `PULL_REQUEST.md` and the diff is `415-message-error-stops-evaluation.patch`. #414 and #2014 are real and unclaimed, and this packet does not include patches for them.

## #415 exact defect

`src/elm/message.ts` `Message.exec` evaluates the source, and when the condition is true it notifies `ctx.getMessageListener()` and then returns the source. Severity is not inspected. `Message(1, true, 'c', 'Error', 'boom') + 1` therefore evaluates the addition and yields `2`.

The CQL reference text for `Message` says severity Error produces a run-time error and is the only severity that stops evaluation. ELM's Message clause, quoted in `clinical_quality_language` #1985, says the same: if the severity is Error, the operator is expected to raise a run-time error. The reference engine (`MessageEvaluator.kt` on `clinical_quality_language` main) lowercases the severity and throws `CqlException` for `error`. `OVERVIEW.md` says `ConsoleMessageListener` logs Error to stderr. It does not say evaluation continues. The listener is still invoked before the throw in the patch, so that logging sentence remains accurate.

`cql-tests` `TestMessageError` is marked `invalid: true`. In this repository, `test/spec-tests/spec-test.ts` only asserts when a case has both `expression` and `output`. `TestMessageError` has no `output`, so the bundled spec case passes without checking the error. A green `TestMessageError` does not show that the bug is absent. The new unit test is the check that fails on unpatched master.

### Before

Same minimal ELM library, Node v22.17.0, compiled master `cf8d3b5` (after the commit the issue cited, `e87e3fa`). Each expression was executed on its own. The listener recorded the call.

| Expression | Result | Listener |
| --- | --- | --- |
| `Message(1, true, 'c', 'Error', 'boom')` | `1` | called |
| `Message(1, true, 'c', 'Error', 'boom') + 1` | `2` | called |
| `Message(1, true, 'c', 'Warning', 'w')` | `1` | called |
| `Message(1, false, 'c', 'Error', 'boom')` | `1` | not called |
| `Message(1, true, 'c', 'error', 'boom')` | `1` | called |

### After

Same script, after rebuilding the patched sources. `Error`, `error`, and the addition throw. The listener is still called first. Warning and a false condition are unchanged. The exception is the engine's `AnnotatedError`. Its first line is `Encountered unexpected error during execution.` and the message body contains `c: boom`.

| Expression | Result | Listener |
| --- | --- | --- |
| `Message(1, true, 'c', 'Error', 'boom')` | throws, body contains `c: boom` | called |
| `Message(1, true, 'c', 'Error', 'boom') + 1` | throws, body contains `c: boom` | called |
| `Message(1, true, 'c', 'Warning', 'w')` | `1` | called |
| `Message(1, false, 'c', 'Error', 'boom')` | `1` | not called |
| `Message(1, true, 'c', 'error', 'boom')` | throws, body contains `c: boom` | called |

The patch throws `Error` with `code: message` when `severity` is a string and `severity.toLowerCase() === 'error'`, after `onMessage`. The source value is not copied into the error text. Case-folding matches the reference engine. #1985 notes that the spec does not say whether severity comparison is case-sensitive; a reviewer can restrict the check to the exact string `Error` if they want only the text that is specified.

### Test command and result

From `/tmp/ws-c/cql-execution`, patched tree, Node v22.17.0:

```bash
npx cross-env TSX_TSCONFIG_PATH=./test/tsconfig.json mocha --reporter spec \
  test/elm/message/message-test.ts test/elm/message/message-error-test.ts
```

11 passing (the six updated message/retrieve cases and five new cases).

```bash
npx cross-env TSX_TSCONFIG_PATH=./test/tsconfig.json mocha --reporter spec \
  test/spec-tests/spec-test.ts --grep CqlErrorsAndMessagingOperatorsTest
```

4 passing, including the vacuous `TestMessageError`.

```bash
npm test
```

5484 passing, 97 pending, about 3 seconds. `oxlint` on the three touched files reported no findings. Prettier left them unchanged.

## #414 invalid date components

Still open, no claiming pull request. Reproduced on the same master build, Node v22.17.0, by executing ELM `Date` selectors and then `add(1, 'day')`.

| Selector | Value returned | Luxon `isValid` | Plus 1 day |
| --- | --- | --- | --- |
| `Date(2023, 2, 29)` | `2023-02-29` | false | `0NaN-NaN-NaN` |
| `Date(2023, 13, 1)` | `2023-13-01` | false | `0NaN-NaN-NaN` |
| `Date(2023, 1, 32)` | `2023-01-32` | false | `0NaN-NaN-NaN` |

`src/elm/datetime.ts` passes the components to `DT.Date` / `DT.DateTime` with no calendar check. The string parser elsewhere uses Luxon `isValid`; these constructors do not. The issue's own text says the spec does not choose between an error and null for an invalid component. A value that is not a date, and that later arithmetic turns into NaN, is the defect. No patch was written.

Side observation from the same script, issue #429 (open 2026-12-09, no closing pull request): `Date(2012, null, 1)` returns `2012`. The spec marks that shape invalid because a component is set below an unspecified precision. Not patched.

## #2014 Log floor

Still open, no claiming pull request. Current `main` source still does what the issue describes:

- `DecimalHelper.verifyPrecision` calls `value.setScale(8, RoundingMode.FLOOR)` when the scale is greater than 8.
- `LogEvaluator.log` computes `ln(argument) / ln(base)` in `double`, then passes `BigDecimal(result)` through `verifyPrecision`.

A local numeric check of that rounding, not a run of the Kotlin engine: `math.log(1000) / math.log(10)` in IEEE-754 is `2.9999999999999996`. Taking the exact binary value of that float and flooring to 8 decimal places yields `2.99999999`. Flooring the exact rationals `2/3` and `-2/3` to 8 places yields `0.66666666` and `-0.66666667`, so negation is not symmetric. That matches the issue's reported results. The JVM artifacts were not executed here, so this is source-plus-arithmetic confirmation, not an engine run. No patch was written.

## Other substantive issues opened by 2026-12-18

Correctness issues opened on or after 2026-12-01, besides the three above. "Claimed" means an open pull request's closing reference or body says it addresses that issue. None of these were patched.

cql-execution:

| Issue | Opened | Claim |
| --- | --- | --- |
| #433 Time plus days/weeks/months/years returns null, or a DateTime for years | 2026-12-17 | Unclaimed. #432 mentions it as a different bug and closes #408 instead. |
| #430 Median/Mode throw on an all-null list | 2026-12-10 | Claimed by open #431 (`Refs #430`). #431 does not use a GitHub closing keyword. |
| #429 null component before a later date component | 2026-12-09 | Unclaimed. Reproduced: `Date(2012, null, 1)` returns `2012`. |
| #428 StringLiteral drops a backslash before a quote | 2026-12-05 | Unclaimed. Not executed here. |
| #425 Quantity `Equivalent` uses decimal equality | 2026-12-03 | Claimed by open #426. |
| #424 Flatten stops at a null element | 2026-12-03 | Claimed by open #427. |
| #419 ToChars returns null instead of an error | 2026-12-01 | Unclaimed. Not executed here. |
| #416 FunctionRef ignores the translator signature | 2026-12-01 | Unclaimed. Not executed here. |

clinical_quality_language:

| Issue | Opened | Claim |
| --- | --- | --- |
| #2026 Split treats a multi-character separator as a character set | 2026-12-17 | Claimed by open #2029. |
| #2025 fluent calls resolve to the first included library | 2026-12-16 | No closing pull request. The issue says the spec does not say how this should resolve. |
| #2024 uncertainty compared with an Integer at the boundary returns null | 2026-12-14 | No closing pull request. Not executed here. |
| #2017 translator accepts Integer/Long literals outside range | 2026-12-10 | No closing pull request. Not executed here. |
| #2016 FHIR empty-string extension read as null | 2026-12-10 | No closing pull request. Not executed here. |
| #2011 empty string result omits `cqf-isEmptyString` | 2026-12-09 | Claimed by open #2012. |
| #2010 Length throws on a null String | 2026-12-09 | No closing pull request. Related to the spec conflict in #1985. |
| #1999 Expand throws at a midnight wrap or year 9999 | 2026-12-07 | Claimed by open #2015. |
| #1987 duration/difference wrap when the count does not fit in an Integer | 2026-12-05 | No closing pull request. Not executed here. |
| #1986 decimal arithmetic outside the Decimal range returns a value instead of null | 2026-12-05 | No closing pull request. Not executed here. |
| #1985 unspecified results, including Message severity case | 2026-12-02 | Spec clarification. The ELM quote in that issue is the specified half of #415: severity Error raises. Case-sensitivity is the unspecified half. |
| #1982 Composition retrieves in patient context through author | 2026-12-01 | No closing pull request found in the open-PR closing list. Not executed here. |

Set aside as not logic-correctness defects: #1995 (enhancement), #1988 and #2013 (JS/Wasm hashing performance), #1983 (test-suite process).

## Review-time evidence

`author_association` and `merged_by` come from the pull request API. Times are from `created_at` to `merged_at`. Sample is recent logic fixes, not every merge.

`author_association` of `CONTRIBUTOR` means GitHub does not classify the author as `MEMBER` or `COLLABORATOR` on that pull request. It does not mean the author lacks write access. `dehall`, `antvaset`, and `JPercival` are `CONTRIBUTOR` on their own pull requests and merged those pull requests themselves. `c-schuler` is `CONTRIBUTOR` on pull requests they authored and also merges other people's pull requests.

### Outside author, merged by someone else

cql-execution:

| PR | Author | Association | Merged by | Days | Created | Merged |
| --- | --- | --- | --- | --- | --- | --- |
| #423 Is for System types | bryantaustin13 | CONTRIBUTOR | cmoesel | 13.75 | 2026-12-01 | 2026-12-15 |
| #396 fractional timezone offset | bryantaustin13 | CONTRIBUTOR | dehall | 6.84 | 2026-10-26 | 2026-11-02 |
| #387 ToDateTime timezone | cpruijsen | CONTRIBUTOR | cmoesel | 0.99 | 2026-10-08 | 2026-10-09 |
| #336 exec-args race | rdingwell | CONTRIBUTOR | cmoesel | 22.09 | 2025-03-10 | 2025-04-01 |

clinical_quality_language, logic fixes:

| PR | Author | Association | Merged by | Days | Created | Merged |
| --- | --- | --- | --- | --- | --- | --- |
| #1975 comparison precision | bryantaustin13 | CONTRIBUTOR | brynrhodes | 21.06 | 2026-11-27 | 2026-12-18 |
| #1931 invalid interval | bryantaustin13 | CONTRIBUTOR | c-schuler | 21.07 | 2026-11-16 | 2026-12-07 |
| #1933 zero-fill time | bryantaustin13 | CONTRIBUTOR | c-schuler | 21.02 | 2026-11-16 | 2026-12-07 |
| #1944 properly includes | bryantaustin13 | CONTRIBUTOR | c-schuler | 19.11 | 2026-11-18 | 2026-12-07 |
| #1941 quantity div/mod units | bryantaustin13 | CONTRIBUTOR | c-schuler | 19.09 | 2026-11-18 | 2026-12-07 |
| #1969 quantity divide precision | bryantaustin13 | CONTRIBUTOR | c-schuler | 15.82 | 2026-11-25 | 2026-12-11 |
| #1968 seconds and milliseconds | bryantaustin13 | CONTRIBUTOR | brynrhodes | 15.76 | 2026-11-25 | 2026-12-11 |
| #1895 BigDecimalJs exact arithmetic | dhes | CONTRIBUTOR | JPercival | 15.79 | 2026-10-28 | 2026-11-13 |
| #1973 ToDecimal format | chenyangsu | CONTRIBUTOR | brynrhodes | 15.21 | 2026-11-26 | 2026-12-11 |
| #1972 decimal equivalence | chenyangsu | CONTRIBUTOR | brynrhodes | 15.18 | 2026-11-26 | 2026-12-11 |
| #1966 CanConvertQuantity | bryantaustin13 | CONTRIBUTOR | c-schuler | 15.00 | 2026-11-25 | 2026-12-10 |
| #1960 null interval boundaries | bryantaustin13 | CONTRIBUTOR | brynrhodes | 13.80 | 2026-11-25 | 2026-12-09 |
| #1959 imprecise duration | bryantaustin13 | CONTRIBUTOR | c-schuler | 13.15 | 2026-11-25 | 2026-12-08 |
| #1863 Ceiling/Floor/Truncate range | drlalithapranathi | CONTRIBUTOR | JPercival | 10.20 | 2026-10-13 | 2026-10-23 |
| #1804 Exp/Ln/Log null | c-schuler | CONTRIBUTOR | antvaset | 4.01 | 2026-07-08 | 2026-07-12 |
| #1802 Round negative half | c-schuler | CONTRIBUTOR | JPercival | 0.22 | 2026-07-08 | 2026-07-08 |

### Maintainer merges and contributor self-merges

These clocks are not an outside author waiting on a reviewer. `dehall`, `antvaset`, and `JPercival` are `CONTRIBUTOR` on the pull requests they authored and merged those pull requests themselves.

| PR | Repo | Author | Association | Merged by | Self | Days | What |
| --- | --- | --- | --- | --- | --- | --- | --- |
| #366 | cql-execution | cmoesel | MEMBER | cmoesel | yes | 0.03 | overlaps fix |
| #362 | cql-execution | cmoesel | MEMBER | cmoesel | yes | 2.89 | Date toString |
| #373 | cql-execution | cmoesel | MEMBER | cmoesel | yes | 10.11 | interval overhaul |
| #348 | cql-execution | cmoesel | MEMBER | hossenlopp | no | 4.79 | spec tests and fixes |
| #392 | cql-execution | dehall | CONTRIBUTOR | dehall | yes | 12.03 | query sort fix |
| #380 | cql-execution | dehall | CONTRIBUTOR | dehall | yes | 4.96 | DateTime seconds/ms |
| #1994 | clinical_quality_language | brynrhodes | MEMBER | brynrhodes | yes | 11.50 | derived ModelInfo |
| #1774 | clinical_quality_language | antvaset | CONTRIBUTOR | antvaset | yes | 1.03 | leap-year duration |
| #2018 | clinical_quality_language | JPercival | CONTRIBUTOR | JPercival | yes | 1.01 | AST review fixes |

### What this says about a 1–15 day review claim

On `cql-execution`, the recent logic fixes whose author did not merge them landed in about 1 day (#387), 7 days (#396), and 14 days (#423). The older race fix #336 took 22 days.

On `clinical_quality_language`, the November–December 2026 correctness batch from `bryantaustin13` and `chenyangsu` mostly took 13 to 21 days. Several of those are past 15 days (#1975 at 21 days, #1931 at 21 days, #1944 and #1941 at 19 days, #1969 and #1968 at about 16 days). Smaller fixes earlier in 2026 landed inside 15 days, including same-day (#1802) and about 4 days (#1804).

A blanket "outside logic fixes merge in 1–15 days" claim is too strong for `clinical_quality_language` in this window. It is closer to the recent `cql-execution` sample, which is three pull requests. Member self-merges, and self-merges by contributors who have write access, should be kept out of that clock.

## Files

- `execution/workstream-c-sprint2/cql/PACKET.md`
- `execution/workstream-c-sprint2/cql/415-message-error-stops-evaluation.patch`
- `execution/workstream-c-sprint2/cql/PULL_REQUEST.md`
