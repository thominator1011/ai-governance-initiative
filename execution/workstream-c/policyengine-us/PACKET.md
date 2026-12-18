# PolicyEngine US — California MCE gross screen misses the published dollar

Status: ready for a yes-or-no on opening the pull request. Nothing in this directory has been pushed, opened, or commented.

## What this is, and what it is not

PolicyEngine is an independent nonprofit. The repository is `PolicyEngine/policyengine-us`, AGPL-3.0, homepage https://policyengine.org/us. The org description is "Our free open-source software platform computes the impact of public policy."

Their own user page, https://www.policyengine.org/us/users, read 2026-12-18, lists three government uses they will source: the UK No. 10 data science team, the Bureau of Economic Analysis (tax liabilities in the distribution of personal income, 2021 and later), and the Joint Economic Committee Republicans (an immigration fiscal-impact calculator). A separate page, https://www.policyengine.org/us/research/policyengine-atlanta-fed-mou-prd, describes a 2025 memorandum with the Federal Reserve Bank of Atlanta to compare PolicyEngine with the Policy Rules Database. That is a validation arrangement. It does not make this repository an Atlanta Fed system, and it does not make a merged pull request a change to CDSS, BEA, or the Policy Rules Database.

A merge would change the nonprofit model of California's CalFresh modified categorical eligibility gross test. If BEA or another listed user later runs a build that contains the merge, that is their deployment, not this patch.

## The defect

Issue https://github.com/PolicyEngine/policyengine-us/issues/9176, opened 2026-07-30 by MaxGhenis. No pull request. The issue describes an older ratio comparison. The formula on `main` now compares dollars with `tanf_non_cash_gross_income_limit`, and that limit is still `2 * (annual guideline / 12)` with no monthly rounding. The wrong decision remains.

Code read at `be17e29199a17ec43d924ea28320c93b6a8316a8`.

California's parameter is `2` from 2015-10-01 in `income_limit/gross.yaml`. The federal poverty guidelines on that revision are $15,650 plus $5,500 for 2025, and $15,960 plus $5,680 for 2026. Two-person January 2026, which still uses the 2025 guidelines because California rebases in October:

- unrounded 200% = $3,525
- CDSS table = $3,526 = 2 × ceil((15,650 + 5,500) / 12)

One person: unrounded $2,608.33, published $2,610.

October 2026, 2026 guidelines, two people: unrounded $3,606.67, published $3,608.

Sources for the published dollars:

- CDSS index entry ACIN I-46-25 (September 3, 2025), CalFresh COLAs effective October 1, 2025. https://www.cdss.ca.gov/inforesources/letters-regulations/letters-and-notices/all-county-information-notices/2025-all-county-information-notices
- Los Angeles County DPSS gross-income chart, MCE column, two-person $3,526 and one-person $2,610. https://dpss.lacounty.gov/en/food/calfresh/gross-income.html
- CDSS index entry ACIN I-40-26 (September 10, 2026), CalFresh COLAs effective October 1, 2026. https://www.cdss.ca.gov/inforesources/letters-regulations/letters-and-notices/all-county-information-notices/2026-all-county-information-notices
- Santa Clara County operational chart effective October 1, 2026 through September 30, 2027, MCE column, two-person $3,608. https://stgenssa.sccgov.org/debs/program_handbooks/charts/assets/2CalFresh/CFMonthAllIncomeElig.htm

I did not open the ACIN PDFs. The index pages name the notices. The dollar tables used here are the county charts that cite those notices, and they match 2 × the rounded 100% monthly guideline for every size I checked (1 through 3, and the additional-person increment).

## Reproduction

Unmodified formula, tests already expecting the published boundary, 2026-12-18:

```text
policyengine-core test .../meets_tanf_non_cash_gross_income_test.yaml -n "CA two-person household at the January" -c policyengine_us
meets_tanf_non_cash_gross_income_test@2026-01: [0. 0.] differs from [1. 0.]
```

Both the household at $3,526 and the household at $3,527 were ineligible. Only the second should be.

After the patch, both YAML files in full, not only the new cases:

```text
68 passed
```

Python 3.12.13. Command:

```bash
policyengine-core test \
  policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml \
  policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml \
  -c policyengine_us
```

That run includes the existing Hawaii, Washington, Maine, and Arkansas cases. They still pass.

Local checkout: `/tmp/ws-c/policyengine-us`.

## The patch

`0001-ca-mce-published-gross-standard.patch`

- New parameter `income_limit/ca/round_gross_fpg.yaml`, false from 2015-10-01, true from 2025-10-01.
- `tanf_non_cash_gross_income_limit` applies the state's percentage to `snap_monthly_income_standard(..., 1.0)` for California when that flag is on, which is the Hawaii path already in the file.
- Tests for the January 2026 one-person and two-person standards, the October 2026 two-person standard, the unchanged exact one-person October figure, the pre-switch January 2025 product, and the pass/fail boundaries.
- Changelog fragment `changelog.d/ca-mce-published-gross-standard.fixed.md`, which `CONTRIBUTING.md` requires.

The October tests set `snap_unit_size` directly. A household defined only by age and `state_code` in October 2026 produced a limit of $1,714, which is what a unit size of 0 would compute under the 2026 guidelines. I did not determine why the size dropped. That is not this patch.

## Maintainer pattern

`CONTRIBUTING.md` points at the shared PolicyEngine guide, requires the changelog fragment, and asks for an `axiom:` line because RuleSpec encodings live in `TheAxiomFoundation/rulespec-us`. The draft includes that line. It does not open the follow-up Axiom issue for the FFY 2027 figure.

Merged pull requests on 2026-12-17 and 2026-12-18 are mostly Max Ghenis merging his own, often the same day. `hua7450` is a collaborator. Two from `yezhengli-Mr9` (`CONTRIBUTOR`) were opened and merged on 2026-12-17 within about three hours (#12642, #12641). `buzzedaldrinx86-creator` opened #10774 on 2026-11-10 and it merged on 2026-12-17, 37 days later. A new outside patch can be reviewed quickly. The recent record also includes a five-week wait. February 15, 2027 is a plausible merge window. A merge inside two weeks is possible and not something this history guarantees.

## Sentence, only after a merge to `main`

"I changed PolicyEngine's model of California's CalFresh modified categorical eligibility gross test so a household at the dollar limit CDSS publishes is eligible, where the unrounded poverty-guideline product had rejected them."
