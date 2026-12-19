# Policy Rules Database: SNAP elderly age

## Result

Confirmed. On current `main` (`4768cca5247ec3136c5ea6605e7c9fef938034ee`), `function.snapBenefit` implements SNAP and treats a person as elderly only when `agePerson > 60`. 7 CFR 271.2 defines an elderly household member as a person who is 60 years of age or older. A person whose recorded age is exactly 60 is left out of the elderly medical, shelter, income, and asset branches.

## Where

- Repository: https://github.com/Research-Division/policy-rules-database
- License: GPL-3.0
- Branch: `main` (clone of the tip; GitHub `pushed_at` 2026-12-14)
- Commit: `4768cca5247ec3136c5ea6605e7c9fef938034ee`
- File: `functions/benefits_functions.R`
- Function: `function.snapBenefit`, line 593
- Program: Supplemental Nutrition Assistance Program (SNAP)

The comparison on that commit, lines 603–605:

```r
    # Determine if anyone in the household is elderly (above 60) or has a disability
    data$disabled_count<-rowSums(cbind(data$disability1, data$disability2, data$disability3, data$disability4, data$disability5, data$disability6, data$disability7, data$disability8, data$disability9, data$disability10, data$disability11, data$disability12)==1, na.rm=TRUE)
    data$elderly_count<-rowSums(cbind(data$agePerson1, data$agePerson2, data$agePerson3, data$agePerson4, data$agePerson5, data$agePerson6, data$agePerson7, data$agePerson8, data$agePerson9, data$agePerson10, data$agePerson11, data$agePerson12)>60, na.rm=TRUE)
```

The same `>60` operator is repeated for each person at lines 621–644. Line 621:

```r
    data$MedicalDeduction.person1<-case_when( (data$value.ssiAdlt1>0 | data$ssdiPIA1>0 | data$agePerson1 >60) ~ data$oop.add_for_elderlyordisabled
```

`elderly_count` then selects the elderly-or-disabled shelter deduction (lines 657–659), the gross-income branch (lines 685–686), the net-income test (lines 692–693), and the asset test (lines 696–698). The per-person checks at lines 621–644 select the excess medical deduction.

The project records age in whole years. `projects/TEST.yml` sets `agePerson1: [25]`. Elsewhere in the same file, the Social Security spouse rule “at least 62” is written `agePerson1>=62` (line 129).

## Rule

7 CFR 271.2, Code of Federal Regulations text dated 2026-01-01 (govinfo), and the same sentence in the Cornell text of 7 CFR 271.2:

> Elderly or disabled member means a member of a household who: (1) Is 60 years of age or older;

That definition is the one the SNAP deductions cite:

- 7 CFR 273.9(d)(3): the excess medical deduction is the portion of medical expenses in excess of $35 per month incurred by any household member who is elderly or disabled as defined in § 271.2.
- 7 CFR 273.9(d)(6)(ii): if the household does not contain an elderly or disabled member as defined in § 271.2, the shelter deduction cannot exceed the maximum shelter deduction.
- 7 CFR 273.9(a): a household which contains an elderly or disabled member meets the net income eligibility standard. A household which does not contain an elderly or disabled member meets both the net and the gross income eligibility standards.

`> 60` implements “older than 60.” The regulation is “60 years of age or older,” which is `>= 60` when age is stored in completed years.

## What was not changed

`function.section8Benefit` (Section 8 Housing Choice Voucher), lines 779–801, still uses `agePerson > 60` inside a disability-work-expense term. That function is not SNAP. 24 CFR 5.100 says: “Elderly Person means an individual who is at least 62 years of age.” Changing those comparisons to `>= 60` would apply the SNAP age rule to a HUD function. They were left unchanged.

Two `>60` expressions in `functions/TANF.R` (lines 1059 and 5796) are inside comments and do not run.

This patch does not change the hosted CLIFF application. The README describes a local R calculator (`applyBenefitsCalculator.R`) and a separate dashboard. This review did not show that CLIFF is built from this repository.

## Test

Script added by the patch: `tests/test_snap_elderly_age.R`.

Run from the repository root with R 4.6.2, dplyr, and matrixStats:

```text
Rscript tests/test_snap_elderly_age.R
```

The script calls the real `function.snapBenefit` with stub SNAP parameters, not the production parameter file. The dollar amounts are those stub allotments. The stub is built so a non-elderly household and an elderly household get different positive allotments on two paths: the shelter cap, with medical expenses at zero, and the excess medical deduction, with shelter costs at zero.

Before the change, exit 1:

```text
SNAP annual allotments under stub rules:
shelter_age59 shelter_age60 shelter_age61 medical_age59 medical_age60
         2100          2100          3600          3120          3120
medical_age61
         3714
Error: Age 60 was not treated as elderly. Shelter check passed: FALSE Medical check passed: FALSE
Execution halted
```

Age 60 matched age 59. Age 61 was higher on both paths.

After the change, exit 0:

```text
SNAP annual allotments under stub rules:
shelter_age59 shelter_age60 shelter_age61 medical_age59 medical_age60
         2100          3600          3600          3120          3714
medical_age61
         3714
PASS: age 60 matches age 61 and exceeds age 59 for shelter and medical paths
```

`.github/workflows/test.yml` sources `tests/BenefitsCalculator_Unittest.R` and `tests/run_tests.R`. Those files are not on `main`. The script above was run directly.

## Patch

`0001-Count-age-60-as-elderly-in-the-SNAP-calculation.patch`

It changes `>60` to `>=60` only inside `function.snapBenefit`, updates the adjacent comment from “above 60” to “age 60 or older,” and adds the regression script. The patch was not pushed. No pull request was opened. No email was sent.

## Channel

There is no `CONTRIBUTING` file. The contents API returns 404.

Pull requests with `author_association` NONE were all closed unmerged:

- #2, “WIC test case” (schpet)
- #4, “State Income Taxes” (EdgarRys)
- #69, “Fix parameters” (yeojinkimoi)

One pull request with association CONTRIBUTOR was merged: #1, “Update README.md” (dtasconbuchelly). That was a README edit. It is not a merged code fix from an author with association NONE.

Recommended channel: the draft in `EMAIL.txt`. Do not open a pull request on this record.

Address: `cliff@atl.frb.org`, from README.md on this commit: “If you are interested in alternative licensing arrangements, please contact cliff@atl.frb.org”. It is the only email address in the repository. The README’s Atlanta Fed Policy Rules Database link returned HTTP 404 on 2026-12-18, so the address was taken from the repository README, not from a live Atlanta Fed page.
