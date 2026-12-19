# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `274ee88f83` ("Update PolicyEngine US"), checked out 2026-12-18.
Patch: `0001-ca-mce-published-gross-standard.patch`
PolicyEngine is a nonprofit. This changes its model. It does not change a CDSS system.

## Title

Use California's published CalFresh MCE gross standards

## Body

### Summary

- From October 1, 2022, California's CalFresh MCE gross-income limit is twice the rounded monthly poverty guideline, including a separately rounded amount for each person above eight. That is the table CDSS publishes. The unrounded product `2 * annual / 12` misses those dollars.
- The January 2025 two-person standard is $3,408, the figure in ACIN I-45-24. The unrounded product is $3,406.67. An earlier draft of this change kept $3,406.67 for that month. This draft does not.
- ACIN I-78-21 (October 1, 2021) was not opened, so the switch stays off before the earliest table that was checked. September 2022 still expects the unrounded two-person amount, $2,903.33.

### Published tables checked

Each size from 1 through 8, and the additional-person amount, matches `2 * ceil(annual / 12)` for sizes 1–8 and `2 * ceil(additional_annual / 12)` for the increment.

| Effective | Notice | Guidelines | Size 1 | Size 2 | Size 8 | Each added person |
| --- | --- | --- | --- | --- | --- | --- |
| 2022-10-01 | ACIN I-60-22 | 2022, 13590 + 4720 | 2266 | 3052 | 7772 | 788 |
| 2023-10-01 | ACIN I-48-23 | 2023, 14580 + 5140 | 2430 | 3288 | 8428 | 858 |
| 2024-10-01 | ACIN I-45-24 | 2024, 15060 + 5380 | 2510 | 3408 | 8788 | 898 |
| 2025-10-01 | ACIN I-46-25 | 2025, 15650 + 5500 | 2610 | 3526 | 9026 | 918 |
| 2026-10-01 | ACIN I-40-26 | 2026, 15960 + 5680 | 2660 | 3608 | 9288 | 948 |

Size 9 is the published size-8 amount plus the published increment: $9,944 in January 2026 and $9,686 in October 2024.

Notices:

- https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2022/I-60-22.pdf
- https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2023/I-48-23.pdf
- https://cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2024/I-45_24.pdf
- https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2025/I-46_25.pdf
- https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2026/I-40_26.pdf

### What the original household does now

Issue #9176's two-person California household, employment income $42,303.48 in 2026, calculated on this base with the patch:

| Variable | January 2026 |
| --- | --- |
| `snap_gross_income` | 3525.29 |
| `snap_gross_test_income` | 3525.29 |
| `tanf_non_cash_gross_income_limit` | 3526 |
| `meets_tanf_non_cash_gross_income_test` | True |
| `meets_snap_asset_test` | True |
| `is_tanf_non_cash_eligible` | True |
| `meets_snap_gross_income_test` | False |
| `meets_snap_net_income_test` | False |
| `is_snap_eligible` | True |
| `snap` | 24 |
| `snap_gross_income_fpg_ratio` | 2.0001645 |

The federal gross and net tests still fail. Categorical eligibility is what makes the household SNAP-eligible, and the engine then computes a $24 benefit for this situation, which has earnings and no shelter cost. The ratio variable is unchanged and is no longer the screen. The October `snap_unit_size = 0` composition behavior is a separate defect and is not in this patch. October tests still set `snap_unit_size` directly.

### Test plan

- [x] `policyengine-core test` on `tanf_non_cash_gross_income_limit.yaml`, `meets_tanf_non_cash_gross_income_test.yaml`, and the two CalWORKs files that were in the same tree: 76 passed, Python 3.12.13, policyengine-core 3.49.22, on `274ee88f83` plus this patch. The CalWORKs files are a separate pull request.
- [x] The issue's `Simulation` above.

Fixes #9176

axiom: encoded-correct for the FFY 2026 one-person standard of $2,610. The FFY 2025 two-person standard of $3,408 and the FFY 2027 two-person standard of $3,608 still need Axiom cases. No rulespec-us issue is opened with this pull request.
