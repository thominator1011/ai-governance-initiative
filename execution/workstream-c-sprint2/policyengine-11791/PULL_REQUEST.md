# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `274ee88f83`, the same checkout as the CalFresh patch. Apply this diff on its own branch. Do not combine it with #9176, and do not touch #11038.

Patch: `0001-exclude-capi-recipient-income-from-calworks.patch`
Issue: https://github.com/PolicyEngine/policyengine-us/issues/11791 (open, no comments, updated 2026-12-04).

## Title

Leave a CAPI recipient's income out of the CalWORKs grant

## Body

### Summary

- MPP 44-133.21 excludes a CAPI recipient's aid payment and other income from the assistance unit's income and grant. MPP 82-832.1(d) removes SSI/SSP recipients from the unit and does not list CAPI, so the recipient stays in the unit.
- The change drops earned income, disability-based unearned income, and other unearned income when `ca_capi_person > 0`. It does not change assistance-unit membership. The CAPI payment itself is not in the CalWORKs income lists.
- A zero CAPI payment does not trigger the exclusion. `ca_capi_eligible_person` alone is not the test.

### The rule that was checked

CDSS State Hearings Division, paraphrased CalWORKs unearned-income regulations, item 137-3, downloaded 2026-12-18 from https://www.cdss.ca.gov/shd/res/pdf/paraRegs-CalWORKs-Unearned-Income.pdf:

> In cases in which the AU resides in the same household as a Supplemental Security Income (SSI) or Cash Assistance Program for Immigrants (CAPI) recipient, the aid payment and income of an SSI or CAPI recipient shall not be included in the AU's income and grant computation. (§44-133.21)

The same operational sentence is restated by Los Angeles County DPSS ePolicy 44-133.2 (release date June 17, 2015) and by Santa Clara County's CalWORKs handbook under EAS 44-133.2. The bound CDSS Eligibility and Assistance Standards PDF was not re-opened in this pass. The paraphrase is the hearings division's text, and it cites the section.

### Household

Region 1, 2025. The elder is 70, a lawful permanent resident, with 39 Social Security quarters, so the model finds CAPI and does not find SSI or the state supplement. Social Security retirement is $6,000 a year. The other three people are citizens: a parent age 35 and children age 10 and 6. `is_tanf_enrolled` is true. The elder remains an assistance-unit member. The unit size stays 4.

Before the change, that $6,000 was other unearned income and the grant was $10,992. After the change, other unearned income is 0, countable recipient income is 0, the Region 1 MAP for four is $16,992, and `ca_tanf` is $16,992. The $6,000 difference is the MAP minus the grant that counted the Social Security.

A second case, January 2025, gives the elder $1,200 of annual earnings and the parent $2,400. Monthly earned income is `[0, 200]`: the elder's $100 is excluded and the parent's $200 is counted.

The disability-based unearned path uses the same predicate and has no separate YAML case.

### Test plan

- [x] `policyengine-core test` on `ca_tanf_capi_income_exclusion.yaml` and `ca_tanf_other_unearned_income.yaml`: both passed (3 tests) on `274ee88f83` with this change. Python 3.12.13, policyengine-core 3.49.22.
- [ ] There is no existing `ca_tanf_db_unearned_income.yaml` or `ca_tanf_earned_income_person.yaml`. The earned-income case is inside the new file.

Fixes #11791
