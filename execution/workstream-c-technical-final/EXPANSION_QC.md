# Independent QC of the six expansion patches

December 19, 2026. Nothing was submitted.

Upstream at QC time:

- `cqframework/cql-execution` `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`
- `cqframework/clinical_quality_language` `095c71b0c0b953015d2c790a57f1b7179087d4e3`
- `PolicyEngine/policyengine-us` `faf6cb79a325f0cd6d29e55f889dce297f0c1eaf`

All six issues were open, unassigned, and had no closing pull request.

## Passed

| Item | Unpatched reproduction | After patch |
| --- | --- | --- |
| cql-execution #428 | Translated `'a\\\'b'` evaluated to `a'b` | `a\'b`; `npm test` 5482 / 97 |
| cql-execution #419 | Translated `ToChars` evaluated to `undefined` | list, empty list, or null; `npm test` 5482 / 97 |
| clinical_quality_language #2010 | `Length(Substring('abc', 5))` threw | null; List null stayed 0 |
| clinical_quality_language #1986 | Decimal overflow returned out-of-range values | null |
| clinical_quality_language #2024 | Boundary comparisons returned null | specification true/false |

## Did not pass

PolicyEngine #10179. The 2025 defect reproduces. The first patch started in 2024 and used half-to-even rounding. A revised patch applies the form arithmetic from 2019 and rounds 50 cents up; 106 YAML tests passed. It is still not ready, because RTC 17052.1 says the credit is reduced for each $100 "or fraction thereof," while Form 3514 uses two-decimal truncation.
