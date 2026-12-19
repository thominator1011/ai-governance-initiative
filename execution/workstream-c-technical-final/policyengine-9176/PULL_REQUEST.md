# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `db03f11e0d` ("Update PolicyEngine US"), fetched 2026-12-19.
Patch: `0001-ca-mce-published-gross-standard.patch`
PolicyEngine is a nonprofit. This changes its model. It does not change a CDSS system.

## Title

Use California's published CalFresh MCE gross standards

## Body

### Summary

- From October 1, 2020, California's CalFresh MCE gross-income limit is twice the rounded monthly poverty guideline, including a separately rounded amount for each person above eight. That is the table CDSS publishes. The unrounded product `2 * annual / 12` misses those dollars.
- The January 2025 two-person standard is $3,408, the figure in ACIN I-45-24. The unrounded product is $3,406.67.
- ACIN I-78-21, effective October 1, 2021, publishes the same construction: two people, $2,904. ACIN I-65-20, effective October 1, 2020, publishes $2,874. ACIN I-54-19 was not retrieved, so the switch stays off before October 1, 2020. September 2020 still expects the unrounded two-person amount, $2,818.33.

### Published tables checked

Each size from 1 through 8, and the additional-person amount, matches `2 * ceil(annual / 12)` for sizes 1–8 and `2 * ceil(additional_annual / 12)` for the increment.

| Effective | Notice | Size 1 | Size 2 | Size 8 | Each added person |
| --- | --- | --- | --- | --- | --- |
| 2020-10-01 | ACIN I-65-20 | 2128 | 2874 | 7354 | 748 |
| 2021-10-01 | ACIN I-78-21 | 2148 | 2904 | 7444 | 758 |
| 2022-10-01 | ACIN I-60-22 | 2266 | 3052 | 7772 | 788 |
| 2023-10-01 | ACIN I-48-23 | 2430 | 3288 | 8428 | 858 |
| 2024-10-01 | ACIN I-45-24 | 2510 | 3408 | 8788 | 898 |
| 2025-10-01 | ACIN I-46-25 | 2610 | 3526 | 9026 | 918 |
| 2026-10-01 | ACIN I-40-26 | 2660 | 3608 | 9288 | 948 |

Notices:

- https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2020/I-65_20.pdf
- https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2021/I-78_21.pdf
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
| `tanf_non_cash_gross_income_limit` | 3526 |
| `meets_tanf_non_cash_gross_income_test` | True |
| `is_tanf_non_cash_eligible` | True |
| `meets_snap_gross_income_test` | False |
| `meets_snap_net_income_test` | False |
| `is_snap_eligible` | True |
| `snap` | 24 |
| `snap_gross_income_fpg_ratio` | 2.0001645 |

The federal gross and net tests still fail. Categorical eligibility is what makes the household SNAP-eligible. The model computes a $24 benefit for this situation, which has earnings and no shelter cost.

### Test plan

- [x] `policyengine-core test` on `tanf_non_cash_gross_income_limit.yaml` and `meets_tanf_non_cash_gross_income_test.yaml`: 78 passed on `db03f11e0d` plus this patch. Python 3.12.13.
- [x] The issue household above.

Fixes #9176
