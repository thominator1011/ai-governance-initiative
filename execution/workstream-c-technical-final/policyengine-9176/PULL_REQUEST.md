# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `dd43f732a76162ffe8c015b517321be734abe7d1`, fetched 2026-12-20.
Patch: `0001-ca-mce-published-gross-standard.patch`
Issue: https://github.com/PolicyEngine/policyengine-us/issues/9176

PolicyEngine is a nonprofit. This changes its model. It does not change a CDSS system.

Do not combine this with #10482 or #11791.

## Title

Use California's published CalFresh MCE gross standards

## Body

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
