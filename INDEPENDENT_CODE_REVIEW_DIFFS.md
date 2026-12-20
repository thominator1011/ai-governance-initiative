# Independent code-review diffs

December 20, 2026. This file is a pre-submission handoff for independent code review. Nothing in it has been submitted, emailed, posted, commented, or opened.

Each section contains the complete final git diff for that item, including implementation changes and regression tests. The diffs below are the current submission patches. They were checked against the patched worktrees and match those trees.

CQL #419 is on hold because the maintainer has questioned the intended scope of the operator. Its diff is omitted from this review set.

PolicyEngine #10482 and the other previously held items remain on hold and are omitted.

Review the code. Do not treat this file as approval to submit.

---

## 1. PolicyEngine #9176

**Repository:** https://github.com/PolicyEngine/policyengine-us  
**Issue:** https://github.com/PolicyEngine/policyengine-us/issues/9176  
**Base:** `main` at `dd43f732a76162ffe8c015b517321be734abe7d1`  
**Patch file:** `execution/workstream-c-technical-final/policyengine-9176/0001-ca-mce-published-gross-standard.patch`

**Files in this diff**

- `changelog.d/ca-mce-published-gross-standard.fixed.md`
- `policyengine_us/parameters/gov/hhs/tanf/non_cash/income_limit/ca/round_gross_fpg.yaml`
- `policyengine_us/variables/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.py`
- `policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml`
- `policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml`

```diff
diff --git a/changelog.d/ca-mce-published-gross-standard.fixed.md b/changelog.d/ca-mce-published-gross-standard.fixed.md
new file mode 100644
index 0000000000..406f28c916
--- /dev/null
+++ b/changelog.d/ca-mce-published-gross-standard.fixed.md
@@ -0,0 +1 @@
+Fixed California's CalFresh MCE gross-income limit, from October 2015, so it uses twice the rounded monthly poverty guideline, which is the standard CDSS publishes.
diff --git a/policyengine_us/parameters/gov/hhs/tanf/non_cash/income_limit/ca/round_gross_fpg.yaml b/policyengine_us/parameters/gov/hhs/tanf/non_cash/income_limit/ca/round_gross_fpg.yaml
new file mode 100644
index 0000000000..16241d34e0
--- /dev/null
+++ b/policyengine_us/parameters/gov/hhs/tanf/non_cash/income_limit/ca/round_gross_fpg.yaml
@@ -0,0 +1,34 @@
+description: Whether California applies its CalFresh MCE gross percentage to the rounded monthly poverty guideline.
+
+values:
+  2015-10-01: true
+
+metadata:
+  unit: bool
+  period: month
+  label: California CalFresh MCE gross limit uses rounded monthly poverty guideline
+  reference:
+    - title: CDSS ACIN I-75-15, CalFresh COLAs effective October 1, 2015
+      href: https://www.cdss.ca.gov/lettersnotices/EntRes/getinfo/acin/2015/I-75_15.pdf
+    - title: CDSS ACIN I-68-16, CalFresh COLAs effective October 1, 2016
+      href: https://www.cdss.ca.gov/lettersnotices/entres/getinfo/acin/2016/i-68_16.pdf
+    - title: CDSS ACIN I-63-17, CalFresh COLAs effective October 1, 2017
+      href: https://www.cdss.ca.gov/Portals/9/ACIN/2017/I-63_17.pdf
+    - title: CDSS ACIN I-54-18, CalFresh COLAs effective October 1, 2018
+      href: https://www.cdss.ca.gov/portals/9/acin/2018/i-54_18.pdf
+    - title: CDSS ACIN I-54-19, CalFresh COLAs effective October 1, 2019
+      href: https://www.cdss.ca.gov/Portals/9/ACIN/2019/I_54_19_ES.pdf
+    - title: CDSS ACIN I-65-20, CalFresh COLAs effective October 1, 2020
+      href: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2020/I-65_20.pdf
+    - title: CDSS ACIN I-78-21, CalFresh COLAs effective October 1, 2021
+      href: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2021/I-78_21.pdf
+    - title: CDSS ACIN I-60-22, CalFresh COLAs effective October 1, 2022
+      href: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2022/I-60-22.pdf
+    - title: CDSS ACIN I-48-23, CalFresh COLAs effective October 1, 2023
+      href: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2023/I-48-23.pdf
+    - title: CDSS ACIN I-45-24, CalFresh COLAs effective October 1, 2024
+      href: https://cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2024/I-45_24.pdf
+    - title: CDSS ACIN I-46-25, CalFresh COLAs effective October 1, 2025
+      href: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2025/I-46_25.pdf
+    - title: CDSS ACIN I-40-26, CalFresh COLAs effective October 1, 2026
+      href: https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2026/I-40_26.pdf
diff --git a/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml b/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml
index 5f8b0f60f3..7dbbf7967f 100644
--- a/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml
+++ b/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/meets_tanf_non_cash_gross_income_test.yaml
@@ -7,7 +7,8 @@
     meets_tanf_non_cash_gross_income_test: true
 
 - name: "California gross income limit is 200% of FPL"
-  # January 2022 uses the 2021 guidelines: 200% x 12,880 / 12 = 2,146.67.
+  # January 2022 uses the 2021 guidelines. ACIN I-78-21 publishes $2,148
+  # for one person, equal to 2 x ceil(12,880 / 12).
   period: 2022-01
   input:
     snap_gross_test_income: 2_200
@@ -392,3 +393,47 @@
       2016: NY
   output:
     meets_tanf_non_cash_gross_income_test: true
+
+- name: CA two-person household at the January 2026 MCE standard passes
+  # ACIN I-46-25 Attachment I publishes $3,526. The unrounded product is
+  # $3,525, so this household was rejected before the published table.
+  period: 2026-01
+  input:
+    state_code:
+      2026: [CA, CA]
+    snap_unit_size: [2, 2]
+    snap_gross_test_income: [3_526, 3_527]
+  output:
+    meets_tanf_non_cash_gross_income_test: [true, false]
+
+- name: CA two-person household at the January 2025 MCE standard passes
+  # ACIN I-45-24 publishes $3,408. The unrounded product is $3,406.67.
+  period: 2025-01
+  input:
+    state_code:
+      2025: [CA, CA]
+    snap_unit_size: [2, 2]
+    snap_gross_test_income: [3_408, 3_409]
+  output:
+    meets_tanf_non_cash_gross_income_test: [true, false]
+
+- name: CA two-person household at the October 2026 MCE standard passes
+  # ACIN I-40-26 publishes $3,608. The unrounded product is $3,606.67.
+  period: 2026-10
+  input:
+    state_code:
+      2026: [CA, CA]
+    snap_unit_size: [2, 2]
+    snap_gross_test_income: [3_608, 3_609]
+  output:
+    meets_tanf_non_cash_gross_income_test: [true, false]
+
+- name: CA one person at the January 2026 MCE standard of $2,610 passes
+  # 2 x ceil(15,650 / 12) = 2,610. $2,611 is one dollar over the table.
+  period: 2026-01
+  input:
+    state_code:
+      2026: [CA, CA]
+    snap_gross_test_income: [2_610, 2_611]
+  output:
+    meets_tanf_non_cash_gross_income_test: [true, false]
diff --git a/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml b/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml
index 545c2b1c78..5c4d0ec12e 100644
--- a/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml
+++ b/policyengine_us/tests/policy/baseline/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.yaml
@@ -464,3 +464,267 @@
     tanf_non_cash_gross_income_limit:
       2026-01: 1_695.42
       2026-10: 1_729
+
+- name: CA one person in January 2026 uses the published MCE standard
+  # ACIN I-46-25 Attachment I: one-person MCE gross is $2,610, equal to
+  # 2 x ceil(15,650 / 12). The unrounded product is $2,608.33.
+  period: 2026-01
+  input:
+    age: 30
+    state_code: CA
+  output:
+    tanf_non_cash_gross_income_limit: 2_610
+
+- name: CA two-person household in January 2026 uses the published MCE standard
+  # ACIN I-46-25 Attachment I: two-person MCE gross is $3,526, equal to
+  # 2 x ceil((15,650 + 5,500) / 12). The unrounded product is $3,525.
+  period: 2026-01
+  input:
+    people:
+      person1:
+        age: 40
+      person2:
+        age: 38
+    spm_units:
+      spm_unit:
+        members: [person1, person2]
+    households:
+      household:
+        members: [person1, person2]
+        state_code: CA
+  output:
+    tanf_non_cash_gross_income_limit: 3_526
+
+- name: CA two-person household in October 2026 uses the new published MCE standard
+  # ACIN I-40-26: two-person MCE gross is $3,608, equal to
+  # 2 x ceil((15,960 + 5,680) / 12). The unrounded product is $3,606.67.
+  # snap_unit_size is an input so the standard does not depend on who the
+  # October composition rules count in the unit.
+  period: 2026-10
+  input:
+    state_code:
+      2026: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [3_608]
+
+- name: CA one person in October 2026 stays on the exact published standard
+  # 15,960 / 12 is already a whole dollar, so 200% is $2,660 either way.
+  period: 2026-10
+  input:
+    state_code:
+      2026: [CA]
+    snap_unit_size: [1]
+  output:
+    tanf_non_cash_gross_income_limit: [2_660]
+
+- name: CA two-person household in January 2025 uses the FFY 2025 published standard
+  # ACIN I-45-24, effective October 1, 2024: two-person MCE gross is $3,408,
+  # equal to 2 x ceil((15,060 + 5,380) / 12). The unrounded product is $3,406.67.
+  period: 2025-01
+  input:
+    people:
+      person1:
+        age: 40
+      person2:
+        age: 38
+    spm_units:
+      spm_unit:
+        members: [person1, person2]
+    households:
+      household:
+        members: [person1, person2]
+        state_code: CA
+  output:
+    tanf_non_cash_gross_income_limit: 3_408
+
+- name: CA October 2015 two-person household uses the published MCE standard
+  # ACIN I-75-15, effective October 1, 2015, is the first COLA table in the
+  # model's California BBCE period. Two-person MCE gross is $2,656.
+  period: 2015-10
+  input:
+    state_code:
+      2015: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_656]
+
+- name: CA September 2016 stays on the FFY 2016 published MCE standard
+  # I-75-15 remains in effect through September 30, 2016. Two-person MCE
+  # gross is $2,656, not the unrounded $2,655.
+  period: 2016-09
+  input:
+    state_code:
+      2016: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_656]
+
+- name: CA October 2016 two-person household uses the 2016 HHS table
+  # ACIN I-68-16 publishes $2,670. The 2016 guidelines are not a uniform
+  # increment: the literal two-person amount is $16,020, so
+  # 2 x ceil(16,020 / 12) = 2,670. The linear product is $2,673.33.
+  period: 2016-10
+  input:
+    state_code:
+      2016: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_670]
+
+- name: CA October 2017 two-person household uses the published MCE standard
+  # ACIN I-63-17: two-person MCE gross is $2,708.
+  period: 2017-10
+  input:
+    state_code:
+      2017: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_708]
+
+- name: CA October 2018 two-person household uses the published MCE standard
+  # ACIN I-54-18: two-person MCE gross is $2,744, equal to
+  # 2 x ceil((12,140 + 4,320) / 12). The unrounded product is $2,743.33.
+  period: 2018-10
+  input:
+    state_code:
+      2018: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_744]
+
+- name: CA September 2019 stays on the FFY 2019 published MCE standard
+  # I-54-18 remains in effect through September 30, 2019.
+  period: 2019-09
+  input:
+    state_code:
+      2019: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_744]
+
+- name: CA October 2019 two-person household uses the published MCE standard
+  # ACIN I-54-19: two-person MCE gross is $2,820, equal to
+  # 2 x ceil((12,490 + 4,420) / 12). The unrounded product is $2,818.33.
+  period: 2019-10
+  input:
+    state_code:
+      2019: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_820]
+
+- name: CA September 2020 stays on the FFY 2020 published MCE standard
+  # I-54-19 remains in effect through September 30, 2020. Two-person MCE
+  # gross is $2,820, not the unrounded $2,818.33.
+  period: 2020-09
+  input:
+    state_code:
+      2020: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_820]
+
+- name: CA October 2020 two-person household uses the published MCE standard
+  # ACIN I-65-20: two-person MCE gross is $2,874, equal to
+  # 2 x ceil((12,760 + 4,480) / 12). The unrounded product is $2,873.33.
+  period: 2020-10
+  input:
+    state_code:
+      2020: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_874]
+
+- name: CA October 2021 two-person household uses the published MCE standard
+  # ACIN I-78-21: two-person MCE gross is $2,904, equal to
+  # 2 x ceil((12,880 + 4,540) / 12). The unrounded product is $2,903.33.
+  period: 2021-10
+  input:
+    state_code:
+      2021: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_904]
+
+- name: CA September 2022 uses the FFY 2022 published MCE standard
+  # ACIN I-78-21 remains in effect through September 30, 2022.
+  # Two-person MCE gross is $2,904, not the unrounded $2,903.33.
+  period: 2022-09
+  input:
+    state_code:
+      2022: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [2_904]
+
+- name: CA October 2022 two-person household uses the published MCE standard
+  # ACIN I-60-22: two-person MCE gross is $3,052.
+  period: 2022-10
+  input:
+    state_code:
+      2022: [CA]
+    snap_unit_size: [2]
+  output:
+    tanf_non_cash_gross_income_limit: [3_052]
+
+- name: CA published MCE standards for sizes 1, 8, and 9 in October 2015
+  # ACIN I-75-15 sizes 1 and 8 are $1,962 and $6,816. Size 9 adds $694.
+  period: 2015-10
+  input:
+    state_code:
+      2015: [CA, CA, CA]
+    snap_unit_size: [1, 8, 9]
+  output:
+    tanf_non_cash_gross_income_limit: [1_962, 6_816, 7_510]
+
+- name: CA published MCE standards for sizes 1, 8, and 9 in October 2019
+  # ACIN I-54-19 sizes 1 and 8 are $2,082 and $7,240. Size 9 adds $738.
+  period: 2019-10
+  input:
+    state_code:
+      2019: [CA, CA, CA]
+    snap_unit_size: [1, 8, 9]
+  output:
+    tanf_non_cash_gross_income_limit: [2_082, 7_240, 7_978]
+
+- name: CA published MCE standards for sizes 1, 8, and 9 in October 2020
+  # ACIN I-65-20 sizes 1 and 8 are $2,128 and $7,354. Size 9 adds $748.
+  period: 2020-10
+  input:
+    state_code:
+      2020: [CA, CA, CA]
+    snap_unit_size: [1, 8, 9]
+  output:
+    tanf_non_cash_gross_income_limit: [2_128, 7_354, 8_102]
+
+- name: CA published MCE standards for sizes 1, 8, and 9 in October 2021
+  # ACIN I-78-21 sizes 1 and 8 are $2,148 and $7,444. Size 9 adds $758.
+  period: 2021-10
+  input:
+    state_code:
+      2021: [CA, CA, CA]
+    snap_unit_size: [1, 8, 9]
+  output:
+    tanf_non_cash_gross_income_limit: [2_148, 7_444, 8_202]
+
+- name: CA published MCE standards for sizes 3, 8, and 9 in January 2026
+  # ACIN I-46-25 sizes 3 and 8 are $4,442 and $9,026. Size 9 is the size-8
+  # standard plus the published additional-person amount of $918.
+  period: 2026-01
+  input:
+    state_code:
+      2026: [CA, CA, CA]
+    snap_unit_size: [3, 8, 9]
+  output:
+    tanf_non_cash_gross_income_limit: [4_442, 9_026, 9_944]
+
+- name: CA published MCE standards for sizes 3, 8, and 9 in October 2024
+  # ACIN I-45-24 sizes 3 and 8 are $4,304 and $8,788. Size 9 adds $898.
+  period: 2024-10
+  input:
+    state_code:
+      2024: [CA, CA, CA]
+    snap_unit_size: [3, 8, 9]
+  output:
+    tanf_non_cash_gross_income_limit: [4_304, 8_788, 9_686]
diff --git a/policyengine_us/variables/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.py b/policyengine_us/variables/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.py
index 476989be22..046f2d3184 100644
--- a/policyengine_us/variables/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.py
+++ b/policyengine_us/variables/gov/hhs/tanf/non_cash/tanf_non_cash_gross_income_limit.py
@@ -13,13 +13,22 @@ class tanf_non_cash_gross_income_limit(Variable):
     documentation = (
         "Monthly gross income limit for the TANF non-cash benefit "
         "conferring SNAP broad-based categorical eligibility. Hawaii's "
-        "schedule effective October 2026 applies its percentage to the "
+        "schedule effective October 2026, and California's published MCE "
+        "tables from October 2015, apply the state's percentage to the "
         "rounded monthly poverty guideline."
     )
     reference = (
         # PDF pages 28-29.
         "https://www.govinfo.gov/content/pkg/CFR-2026-title7-vol4/pdf/CFR-2026-title7-vol4-sec273-2.pdf#page=28",
         "https://humanservices.hawaii.gov/bessd/snap/#:~:text=SNAP%20Gross%20Monthly%20Income%20Eligibility%20Standards",
+        "https://www.cdss.ca.gov/lettersnotices/EntRes/getinfo/acin/2015/I-75_15.pdf",
+        "https://www.cdss.ca.gov/portals/9/acin/2018/i-54_18.pdf",
+        "https://www.cdss.ca.gov/Portals/9/ACIN/2019/I_54_19_ES.pdf",
+        "https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2020/I-65_20.pdf",
+        "https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2021/I-78_21.pdf",
+        "https://cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2024/I-45_24.pdf",
+        "https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2025/I-46_25.pdf",
+        "https://www.cdss.ca.gov/Portals/9/Additional-Resources/Letters-and-Notices/ACINs/2026/I-40_26.pdf",
     )
 
     def formula(spm_unit, period, parameters):
@@ -44,11 +53,16 @@ class tanf_non_cash_gross_income_limit(Variable):
         gross_limit = where(ny, ny_gross_limit, gross_limit)
 
         fpg = spm_unit("tanf_non_cash_fpg", period)
-        if limits.hi.round_gross_fpg:
-            # Hawaii publishes 200% of its rounded 100% monthly standard,
-            # including the per-person increment above eight members.
+        # Some states publish the gross standard as their percentage of the
+        # rounded 100% monthly guideline, including the per-person increment
+        # above eight members. Multiplying the unrounded guideline misses
+        # that table by about a dollar at the sizes that do not divide evenly.
+        if limits.hi.round_gross_fpg or limits.ca.round_gross_fpg:
             rounded_fpg = snap_monthly_income_standard(
                 spm_unit, period, parameters, 1.0
             )
-            fpg = where(state == "HI", rounded_fpg, fpg)
+            if limits.hi.round_gross_fpg:
+                fpg = where(state == "HI", rounded_fpg, fpg)
+            if limits.ca.round_gross_fpg:
+                fpg = where(state == "CA", rounded_fpg, fpg)
         return gross_limit * fpg
```

---

## 2. CQL #415

**Repository:** https://github.com/cqframework/cql-execution  
**Issue:** https://github.com/cqframework/cql-execution/issues/415  
**Base:** `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`  
**Patch file:** `execution/workstream-c-technical-final/cql/415-message-error-stops-evaluation.patch`

**Files in this diff**

- `src/elm/message.ts`
- `test/elm/message/message-error-test.ts`
- `test/elm/message/message-test.ts`

```diff
diff --git a/src/elm/message.ts b/src/elm/message.ts
index 6f0f7b7..dafac9c 100644
--- a/src/elm/message.ts
+++ b/src/elm/message.ts
@@ -29,6 +29,11 @@ export class Message extends Expression {
       if (listener && typeof listener.onMessage === 'function') {
         listener.onMessage(source, code, severity, message);
       }
+      // Error is the only severity that stops evaluation. Comparison is
+      // case-insensitive, matching the reference engine.
+      if (typeof severity === 'string' && severity.toLowerCase() === 'error') {
+        throw new Error(code != null ? `${code}: ${message}` : `${message}`);
+      }
     }
     return source;
   }
diff --git a/test/elm/message/message-error-test.ts b/test/elm/message/message-error-test.ts
new file mode 100644
index 0000000..69555c1
--- /dev/null
+++ b/test/elm/message/message-error-test.ts
@@ -0,0 +1,105 @@
+import should from 'should';
+import { Library, PatientContext } from '../../../src/cql';
+import '../../../src/elm/expressions';
+
+const INT = '{urn:hl7-org:elm-types:r1}Integer';
+const BOOL = '{urn:hl7-org:elm-types:r1}Boolean';
+const STR = '{urn:hl7-org:elm-types:r1}String';
+
+function literal(valueType: string, value: string) {
+  return { type: 'Literal', valueType, value };
+}
+
+function message(source: any, condition: boolean, severity: string, text = 'boom') {
+  return {
+    type: 'Message',
+    source,
+    condition: literal(BOOL, condition ? 'true' : 'false'),
+    code: literal(STR, 'c'),
+    severity: literal(STR, severity),
+    message: literal(STR, text)
+  };
+}
+
+function buildLibrary() {
+  const errorMessage = message(literal(INT, '1'), true, 'Error');
+  return new Library({
+    library: {
+      identifier: { id: 'MessageSemantics', version: '1.0.0' },
+      schemaIdentifier: { id: 'urn:hl7-org:elm', version: 'r1' },
+      usings: { def: [{ localIdentifier: 'System', uri: 'urn:hl7-org:elm-types:r1' }] },
+      statements: {
+        def: [
+          { name: 'ErrorTrue', context: 'Patient', expression: errorMessage },
+          {
+            name: 'ErrorUsedLater',
+            context: 'Patient',
+            expression: { type: 'Add', operand: [errorMessage, literal(INT, '1')] }
+          },
+          {
+            name: 'WarningTrue',
+            context: 'Patient',
+            expression: message(literal(INT, '1'), true, 'Warning', 'w')
+          },
+          {
+            name: 'ErrorFalse',
+            context: 'Patient',
+            expression: message(literal(INT, '1'), false, 'Error')
+          },
+          {
+            name: 'ErrorLower',
+            context: 'Patient',
+            expression: message(literal(INT, '1'), true, 'error')
+          }
+        ]
+      }
+    }
+  });
+}
+
+describe('Message severity Error', () => {
+  let lib: Library;
+  let heard: any[];
+  let ctx: PatientContext;
+
+  beforeEach(function () {
+    lib = buildLibrary();
+    heard = [];
+    ctx = new PatientContext(lib, null, undefined, undefined, undefined, {
+      onMessage(source: any, code: string, severity: string, message: string) {
+        heard.push({ source, code, severity, message });
+      }
+    } as any);
+  });
+
+  async function evalName(name: string) {
+    return lib.expressions[name].exec(ctx);
+  }
+
+  it('stops evaluation when the condition is true and severity is Error', async function () {
+    await evalName('ErrorTrue').should.be.rejectedWith(/c: boom/);
+    heard.should.deepEqual([{ source: 1, code: 'c', severity: 'Error', message: 'boom' }]);
+  });
+
+  it('does not use the source in a later operation', async function () {
+    await evalName('ErrorUsedLater').should.be.rejectedWith(/c: boom/);
+  });
+
+  it('treats a lowercase error severity as Error', async function () {
+    await evalName('ErrorLower').should.be.rejectedWith(/c: boom/);
+    heard.should.deepEqual([{ source: 1, code: 'c', severity: 'error', message: 'boom' }]);
+  });
+
+  it('continues for Warning and for an Error whose condition is false', async function () {
+    should(await evalName('WarningTrue')).equal(1);
+    heard.should.deepEqual([{ source: 1, code: 'c', severity: 'Warning', message: 'w' }]);
+    heard.length = 0;
+    should(await evalName('ErrorFalse')).equal(1);
+    heard.should.deepEqual([]);
+  });
+
+  it('stops when no custom listener is installed', async function () {
+    const bare = new PatientContext(lib);
+    await lib.expressions.ErrorTrue.exec(bare).should.be.rejectedWith(/c: boom/);
+  });
+});
diff --git a/test/elm/message/message-test.ts b/test/elm/message/message-test.ts
index c52f485..89ec76e 100644
--- a/test/elm/message/message-test.ts
+++ b/test/elm/message/message-test.ts
@@ -1,4 +1,3 @@
-import should from 'should';
 import setup from '../../setup';
 const data = require('./data');
 import { Repository } from '../../../src/cql';
@@ -12,9 +11,8 @@ describe('Message', () => {
     this.ctx.messageListener = messageCollector;
   });
 
-  it('should always return the first argument as-is', async function () {
+  it('should return the source when the condition is false', async function () {
     (await this.oneOverTwo.exec(this.ctx)).should.equalDecimal(0.5);
-    should(await this.oneOverZero.exec(this.ctx)).be.null();
   });
 
   it('should not log a message when the condition is false', async function () {
@@ -22,8 +20,10 @@ describe('Message', () => {
     messageCollector.messages.length.should.equal(0);
   });
 
-  it('should log a message when the condition is true', async function () {
-    await this.oneOverZero.exec(this.ctx);
+  it('should log a message and stop evaluation when severity is Error', async function () {
+    await this.oneOverZero
+      .exec(this.ctx)
+      .should.be.rejectedWith(/DivideByZero: Cannot divide by zero/);
     messageCollector.messages.length.should.equal(1);
     messageCollector.messages[0].should.equal('Error: [DivideByZero] Cannot divide by zero (null)');
   });
@@ -38,9 +38,8 @@ describe('Retrieve', () => {
     this.ctx.messageListener = messageCollector;
   });
 
-  it('should always return the first argument as-is', async function () {
+  it('should return the source when the condition is false', async function () {
     (await this.oneOverTwo.exec(this.ctx)).should.equalDecimal(0.5);
-    should(await this.oneOverZero.exec(this.ctx)).be.null();
   });
 
   it('should not log a message when the condition is false', async function () {
@@ -48,8 +47,10 @@ describe('Retrieve', () => {
     messageCollector.messages.length.should.equal(0);
   });
 
-  it('should log a message when the condition is true', async function () {
-    await this.oneOverZero.exec(this.ctx);
+  it('should log a message and stop evaluation when severity is Error', async function () {
+    await this.oneOverZero
+      .exec(this.ctx)
+      .should.be.rejectedWith(/DivideByZero: Cannot divide by zero in included/);
     messageCollector.messages.length.should.equal(1);
     messageCollector.messages[0].should.equal(
       'Error: [DivideByZero] Cannot divide by zero in included (null)'
```

---

## 3. CQL #1986

**Repository:** https://github.com/cqframework/clinical_quality_language  
**Issue:** https://github.com/cqframework/clinical_quality_language/issues/1986  
**Base:** `main` at `095c71b0c0b953015d2c790a57f1b7179087d4e3`  
**Patch file:** `execution/workstream-c-technical-final/cql-1986/0001-return-null-on-decimal-overflow.patch`

**Files in this diff**

- `engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt`
- `engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt`
- `engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt`
- `engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt`
- `engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt`

```diff
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt
index b249320..f96c4f1 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/AddEvaluator.kt
@@ -36,7 +36,7 @@ object AddEvaluator {
         } else if (left is Long && right is Long) {
             return CheckedArithmetic.add(left.value, right.value)?.toCqlLong()
         } else if (left is Decimal && right is Decimal) {
-            return DecimalHelper.verifyPrecision(left.value.add(right.value), null).toCqlDecimal()
+            return DecimalHelper.validateDecimal(left.value.add(right.value), null)?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             return computeWithConvertedUnits(
                 left,
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt
index a086279..7770e61 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/DivideEvaluator.kt
@@ -35,9 +35,13 @@ object DivideEvaluator {
         }
 
         return try {
-            DecimalHelper.verifyPrecision(left.value.divide(right!!.value), null).toCqlDecimal()
+            DecimalHelper.validateDecimal(left.value.divide(right!!.value), null)?.toCqlDecimal()
         } catch (e: ArithmeticException) {
-            left.value.divide(right!!.value, 8, RoundingMode.FLOOR).toCqlDecimal()
+            DecimalHelper.validateDecimal(
+                    left.value.divide(right!!.value, 8, RoundingMode.FLOOR),
+                    null,
+                )
+                ?.toCqlDecimal()
         }
     }
 
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt
index 63d0e9c..a50456d 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/MultiplyEvaluator.kt
@@ -47,8 +47,8 @@ object MultiplyEvaluator {
         } else if (left is Long && right is Long) {
             return CheckedArithmetic.multiply(left.value, right.value)?.toCqlLong()
         } else if (left is Decimal && right is Decimal) {
-            return DecimalHelper.verifyPrecision(left.value.multiply(right.value), null)
-                .toCqlDecimal()
+            return DecimalHelper.validateDecimal(left.value.multiply(right.value), null)
+                ?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             val leftValue = left.value!!
             val leftUnit = left.unit!!
diff --git a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt
index bd57ecf..7b09f11 100644
--- a/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt
+++ b/engine/src/commonMain/kotlin/org/opencds/cqf/cql/engine/elm/executing/SubtractEvaluator.kt
@@ -7,6 +7,7 @@ import org.opencds.cqf.cql.engine.runtime.BaseTemporal
 import org.opencds.cqf.cql.engine.runtime.Date
 import org.opencds.cqf.cql.engine.runtime.DateTime
 import org.opencds.cqf.cql.engine.runtime.Decimal
+import org.opencds.cqf.cql.engine.runtime.DecimalHelper
 import org.opencds.cqf.cql.engine.runtime.Integer
 import org.opencds.cqf.cql.engine.runtime.Interval
 import org.opencds.cqf.cql.engine.runtime.Long
@@ -80,7 +81,8 @@ object SubtractEvaluator {
         } else if (left is Long && right is Long) {
             return CheckedArithmetic.subtract(left.value, right.value)?.toCqlLong()
         } else if (left is Decimal && right is Decimal) {
-            return left.value.subtract(right.value).toCqlDecimal()
+            return DecimalHelper.validateDecimal(left.value.subtract(right.value), null)
+                ?.toCqlDecimal()
         } else if (left is Quantity && right is Quantity) {
             return computeWithConvertedUnits(
                 left,
diff --git a/engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt b/engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt
new file mode 100644
index 0000000..1dc762b
--- /dev/null
+++ b/engine/src/commonTest/kotlin/org/opencds/cqf/cql/engine/elm/executing/DecimalOverflowTest.kt
@@ -0,0 +1,64 @@
+package org.opencds.cqf.cql.engine.elm.executing
+
+import kotlin.test.Test
+import kotlin.test.assertEquals
+import kotlin.test.assertNull
+import org.cqframework.cql.shared.BigDecimal
+import org.opencds.cqf.cql.engine.runtime.toCqlDecimal
+import org.opencds.cqf.cql.engine.runtime.toCqlList
+
+class DecimalOverflowTest {
+    private val max = BigDecimal("99999999999999999999.99999999").toCqlDecimal()
+    private val min = BigDecimal("-99999999999999999999.99999999").toCqlDecimal()
+
+    @Test
+    fun addOverflowIsNull() {
+        assertNull(AddEvaluator.add(max, BigDecimal("1.0").toCqlDecimal(), null))
+        assertEquals(
+            BigDecimal("2.0").toCqlDecimal(),
+            AddEvaluator.add(
+                BigDecimal("1.0").toCqlDecimal(),
+                BigDecimal("1.0").toCqlDecimal(),
+                null,
+            ),
+        )
+    }
+
+    @Test
+    fun subtractOverflowIsNull() {
+        assertNull(SubtractEvaluator.subtract(min, BigDecimal("1.0").toCqlDecimal(), null))
+    }
+
+    @Test
+    fun multiplyOverflowIsNull() {
+        assertNull(MultiplyEvaluator.multiply(max, BigDecimal("2.0").toCqlDecimal(), null))
+    }
+
+    @Test
+    fun divideOverflowIsNull() {
+        assertNull(DivideEvaluator.divide(max, BigDecimal("0.5").toCqlDecimal(), null))
+    }
+
+    @Test
+    fun sumOverflowIsNull() {
+        val one = BigDecimal("1.0").toCqlDecimal()
+        assertNull(SumEvaluator.sum(listOf(max, one).toCqlList(), null))
+        assertEquals(
+            BigDecimal("3.0").toCqlDecimal(),
+            SumEvaluator.sum(
+                listOf(BigDecimal("1.0").toCqlDecimal(), BigDecimal("2.0").toCqlDecimal())
+                    .toCqlList(),
+                null,
+            ),
+        )
+    }
+
+    @Test
+    fun operandsAfterOverflowStayNull() {
+        val one = BigDecimal("1.0").toCqlDecimal()
+        assertNull(SumEvaluator.sum(listOf(max, one, one).toCqlList(), null))
+        val overflowed = AddEvaluator.add(max, one, null)
+        assertNull(overflowed)
+        assertNull(AddEvaluator.add(overflowed, one, null))
+    }
+}
```

---

## 4. CQL #428

**Repository:** https://github.com/cqframework/cql-execution  
**Issue:** https://github.com/cqframework/cql-execution/issues/428  
**Base:** `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`  
**Patch file:** `execution/workstream-c-technical-final/cql-execution-428/0001-keep-stringliteral-elm-value.patch`

**Files in this diff**

- `src/elm/literal.ts`
- `test/elm/literal/stringliteral-elm-value-test.ts`

```diff
diff --git a/src/elm/literal.ts b/src/elm/literal.ts
index 68d0a44..7039214 100644
--- a/src/elm/literal.ts
+++ b/src/elm/literal.ts
@@ -123,7 +123,10 @@ export class StringLiteral extends Literal {
   }
 
   async exec(_ctx: Context) {
-    // TODO: Remove these replacements when CQL-to-ELM fixes bug: https://github.com/cqframework/clinical_quality_language/issues/82
-    return this.value.replace(/\\'/g, "'").replace(/\\"/g, '"');
+    // ELM stores the already-unescaped string. Current translators write the
+    // four-character value a\'b for the CQL literal 'a\\\'b'. Stripping a
+    // backslash before a quote here would change that value. The workaround
+    // for cqframework/clinical_quality_language#82 is no longer needed.
+    return this.value;
   }
 }
diff --git a/test/elm/literal/stringliteral-elm-value-test.ts b/test/elm/literal/stringliteral-elm-value-test.ts
new file mode 100644
index 0000000..07af909
--- /dev/null
+++ b/test/elm/literal/stringliteral-elm-value-test.ts
@@ -0,0 +1,51 @@
+import { Library, PatientContext } from '../../../src/cql';
+import { StringLiteral } from '../../../src/elm/literal';
+
+const STR = '{urn:hl7-org:elm-types:r1}String';
+
+function library(defs: Array<[string, any]>) {
+  return new Library({
+    library: {
+      identifier: { id: 'WsC', version: '1.0.0' },
+      schemaIdentifier: { id: 'urn:hl7-org:elm', version: 'r1' },
+      usings: { def: [{ localIdentifier: 'System', uri: 'urn:hl7-org:elm-types:r1' }] },
+      statements: {
+        def: defs.map(([name, expression]) => ({ name, context: 'Patient', expression }))
+      }
+    }
+  });
+}
+
+describe('StringLiteral ELM value', () => {
+  it('returns a backslash that precedes a quote', async function () {
+    const literal = new StringLiteral({
+      type: 'Literal',
+      valueType: STR,
+      value: "a\\'b"
+    });
+    const ctx = new PatientContext(library([]), null);
+    (await literal.exec(ctx)).should.equal("a\\'b");
+    (await literal.exec(ctx)).should.have.length(4);
+  });
+
+  it('returns a backslash that precedes a double quote', async function () {
+    const literal = new StringLiteral({
+      type: 'Literal',
+      valueType: STR,
+      value: 'a\\"b'
+    });
+    const ctx = new PatientContext(library([]), null);
+    (await literal.exec(ctx)).should.equal('a\\"b');
+    (await literal.exec(ctx)).should.have.length(4);
+  });
+
+  it('leaves an already unescaped quote unchanged', async function () {
+    const literal = new StringLiteral({
+      type: 'Literal',
+      valueType: STR,
+      value: "a'b"
+    });
+    const ctx = new PatientContext(library([]), null);
+    (await literal.exec(ctx)).should.equal("a'b");
+  });
+});
```

---

## 5. JustFix Good Cause screener

**Repository:** https://github.com/JustFixNYC/gce-screener  
**Issue:** none  
**Base:** `main` at `a9146a0c387464d1855428b1b33809dec6011655`  
**Patch file:** `execution/workstream-c-technical-final/justfix/0001-fix-coverage-date-and-high-rent.patch`

**Files in this diff**

- `package.json`
- `src/coverageRules.ts`
- `src/hooks/useCriteriaResults.tsx`
- `src/locales/en/messages.po`
- `src/locales/es/messages.po`
- `tests/run-coverage-rules.mjs`

```diff
diff --git a/package.json b/package.json
index 4189817..f16b2c2 100644
--- a/package.json
+++ b/package.json
@@ -9,6 +9,7 @@
     "lint": "eslint .",
     "preview": "vite preview",
     "format": "prettier --write --ignore-unknown \"src/**/*\"",
+    "test": "node tests/run-coverage-rules.mjs",
     "extract": "lingui extract"
   },
   "dependencies": {
diff --git a/src/coverageRules.ts b/src/coverageRules.ts
new file mode 100644
index 0000000..2325538
--- /dev/null
+++ b/src/coverageRules.ts
@@ -0,0 +1,100 @@
+// New York City Good Cause coverage boundaries.
+//
+// Certificate of occupancy: HPD says homes built on or after January 1, 2009
+// are exempt until 30 years after the temporary or permanent certificate.
+// https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page
+// No certificate issued on or after that date has reached 30 years, so coverage
+// is still "before January 1, 2009."
+//
+// High rent: DHCR's August 2026 notice, which restates the May 4, 2026
+// New York City 245% rows. A unit is not covered when rent is more than
+// these amounts.
+// https://hcr.ny.gov/system/files/documents/2026/08/gce-fact-sheet-august-2026.pdf
+
+export const RENT_CUTOFFS = {
+  STUDIO: 6196,
+  "1": 6505,
+  "2": 7130,
+  "3": 8928,
+  "4+": 9700,
+} as const;
+
+export type BedroomCount = keyof typeof RENT_CUTOFFS;
+
+export type CalendarDate = {
+  year: number;
+  month: number;
+  day: number;
+};
+
+/** First certificate date that is exempt. Month is 1-based. */
+export const CO_EXEMPT_ON_OR_AFTER: CalendarDate = {
+  year: 2009,
+  month: 1,
+  day: 1,
+};
+
+/** Covered when monthly rent is not more than the published 245% amount. */
+export function isRentCovered(bedrooms: BedroomCount, rent: number): boolean {
+  return rent <= RENT_CUTOFFS[bedrooms];
+}
+
+/**
+ * Calendar date from a YYYY-MM-DD prefix.
+ * Date-only strings are not parsed with Date, which reads them as UTC.
+ */
+export function parseCalendarDate(value: string): CalendarDate | undefined {
+  const match = /^(\d{4})-(\d{2})-(\d{2})/.exec(value.trim());
+  if (!match) return undefined;
+  const year = Number(match[1]);
+  const month = Number(match[2]);
+  const day = Number(match[3]);
+  const utc = new Date(Date.UTC(year, month - 1, day));
+  if (
+    utc.getUTCFullYear() !== year ||
+    utc.getUTCMonth() !== month - 1 ||
+    utc.getUTCDate() !== day
+  ) {
+    return undefined;
+  }
+  return { year, month, day };
+}
+
+export function isBeforeCalendarDate(
+  date: CalendarDate,
+  cutoff: CalendarDate
+): boolean {
+  if (date.year !== cutoff.year) return date.year < cutoff.year;
+  if (date.month !== cutoff.month) return date.month < cutoff.month;
+  return date.day < cutoff.day;
+}
+
+/** True when Good Cause is not barred by the certificate-of-occupancy exemption. */
+export function isCertificateOfOccupancyCovered(
+  coIssued: string | null | undefined
+): boolean {
+  if (coIssued === null) return true;
+  if (typeof coIssued !== "string") return false;
+  const parsed = parseCalendarDate(coIssued);
+  if (!parsed) return false;
+  return isBeforeCalendarDate(parsed, CO_EXEMPT_ON_OR_AFTER);
+}
+
+export function formatCertificateDate(coIssued: string): string {
+  const parsed = parseCalendarDate(coIssued);
+  if (!parsed) {
+    return new Date(coIssued).toLocaleDateString("en-US", {
+      month: "long",
+      day: "numeric",
+      year: "numeric",
+    });
+  }
+  return new Date(
+    Date.UTC(parsed.year, parsed.month - 1, parsed.day)
+  ).toLocaleDateString("en-US", {
+    month: "long",
+    day: "numeric",
+    year: "numeric",
+    timeZone: "UTC",
+  });
+}
diff --git a/src/hooks/useCriteriaResults.tsx b/src/hooks/useCriteriaResults.tsx
index a96a5af..284b1f4 100644
--- a/src/hooks/useCriteriaResults.tsx
+++ b/src/hooks/useCriteriaResults.tsx
@@ -17,17 +17,12 @@ import {
   urlZOLA,
 } from "../helpers";
 import { useLingui } from "@lingui/react";
-
-// These values need to be updated annually. They are published by DHCR on or before August 1 each year. 245% of HUD FMR.
-// Published in https://hcr.ny.gov/system/files/documents/2026/07/gce-fact-sheet-05.04.26-update.pdf
-// Effective as of May 4 2026
-const RENT_CUTOFFS = {
-  STUDIO: 6193,
-  "1": 6505,
-  "2": 7130,
-  "3": 8928,
-  "4+": 9700,
-};
+import {
+  RENT_CUTOFFS,
+  formatCertificateDate,
+  isCertificateOfOccupancyCovered,
+  isRentCovered,
+} from "../coverageRules";
 
 export type Criteria =
   | "portfolioSize"
@@ -264,23 +259,25 @@ function eligibilityRent(criteriaData: CriteriaData): CriterionDetails {
       ) : (
         <Trans>{bedrooms} bedroom</Trans>
       )}
-      , the monthly total rent must be less than{" "}
+      , the monthly total rent must not be more than{" "}
+
       {formatMoney(RENT_CUTOFFS[bedrooms], 0)}
     </Trans>
   );
 
   if (bedrooms === "STUDIO") {
-    determination = rent < RENT_CUTOFFS["STUDIO"] ? "ELIGIBLE" : "INELIGIBLE";
+    determination = isRentCovered("STUDIO", rent) ? "ELIGIBLE" : "INELIGIBLE";
   } else if (bedrooms === "1") {
-    determination = rent < RENT_CUTOFFS["1"] ? "ELIGIBLE" : "INELIGIBLE";
+    determination = isRentCovered("1", rent) ? "ELIGIBLE" : "INELIGIBLE";
   } else if (bedrooms === "2") {
-    determination = rent < RENT_CUTOFFS["2"] ? "ELIGIBLE" : "INELIGIBLE";
+    determination = isRentCovered("2", rent) ? "ELIGIBLE" : "INELIGIBLE";
   } else if (bedrooms === "3") {
-    determination = rent < RENT_CUTOFFS["3"] ? "ELIGIBLE" : "INELIGIBLE";
+    determination = isRentCovered("3", rent) ? "ELIGIBLE" : "INELIGIBLE";
   } else {
-    determination = rent < RENT_CUTOFFS["4+"] ? "ELIGIBLE" : "INELIGIBLE";
+    determination = isRentCovered("4+", rent) ? "ELIGIBLE" : "INELIGIBLE";
   }
 
+
   const userValue = (
     <Trans>You reported that your rent is {formatMoney(rent, 0)}.</Trans>
   );
@@ -472,22 +469,18 @@ function eligibilityCertificateOfOccupancy(
   criteriaData: CriteriaData
 ): CriterionDetails {
   const { co_issued, co_bin, bbl } = criteriaData;
-  const cutoffYear = 2009;
-  const cutoffDate = new Date(cutoffYear, 1, 1);
-  const latestCoDate = new Date(co_issued);
-  const latestCoDateFormatted = latestCoDate.toLocaleDateString("en-US", {
-    month: "long",
-    day: "numeric",
-    year: "numeric",
-  });
+  const latestCoDateFormatted =
+    typeof co_issued === "string" ? formatCertificateDate(co_issued) : "";
   const criteria = "certificateOfOccupancy";
   const requirement = (
     <Trans>
       The building must have received its certificate of occupancy before 2009.
     </Trans>
   );
-  const determination =
-    co_issued === null || latestCoDate < cutoffDate ? "ELIGIBLE" : "INELIGIBLE";
+  const determination = isCertificateOfOccupancyCovered(co_issued)
+    ? "ELIGIBLE"
+    : "INELIGIBLE";
+
   const userValue = (
     <>
       {determination === "ELIGIBLE" ? (
diff --git a/src/locales/en/messages.po b/src/locales/en/messages.po
index 8b6fe47..94a1d19 100644
--- a/src/locales/en/messages.po
+++ b/src/locales/en/messages.po
@@ -1007,8 +1007,8 @@ msgstr "Follow up with your landlord in writing and keep records of all attempts
 #. placeholder {0}: bedrooms === "STUDIO" ? ( <Trans>studio</Trans> ) : ( <Trans>{bedrooms} bedroom</Trans> )
 #. placeholder {1}: formatMoney(RENT_CUTOFFS[bedrooms], 0)
 #: src/hooks/useCriteriaResults.tsx:260
-msgid "For a {0}, the monthly total rent must be less than {1}"
-msgstr "For a {0}, the monthly total rent must be less than {1}"
+msgid "For a {0}, the monthly total rent must not be more than {1}"
+msgstr "For a {0}, the monthly total rent must not be more than {1}"
 
 #: src/Components/Pages/PortfolioSize/PortfolioSize.tsx:235
 msgid "For any of the addresses listed below, you only need to find your building’s owner’s name or signature on one of the documents to know if they own that property."
diff --git a/src/locales/es/messages.po b/src/locales/es/messages.po
index b7ea845..aa8e05c 100644
--- a/src/locales/es/messages.po
+++ b/src/locales/es/messages.po
@@ -1012,8 +1012,8 @@ msgstr "Haga un seguimiento por escrito con su arrendador y guarde constancia de
 #. placeholder {0}: bedrooms === "STUDIO" ? ( <Trans>studio</Trans> ) : ( <Trans>{bedrooms} bedroom</Trans> )
 #. placeholder {1}: formatMoney(RENT_CUTOFFS[bedrooms], 0)
 #: src/hooks/useCriteriaResults.tsx:260
-msgid "For a {0}, the monthly total rent must be less than {1}"
-msgstr "Para un {0}, la renta mensual total debe ser inferior a {1}"
+msgid "For a {0}, the monthly total rent must not be more than {1}"
+msgstr "Para un {0}, la renta mensual total no debe ser superior a {1}"
 
 #: src/Components/Pages/PortfolioSize/PortfolioSize.tsx:235
 msgid "For any of the addresses listed below, you only need to find your building’s owner’s name or signature on one of the documents to know if they own that property."
diff --git a/tests/run-coverage-rules.mjs b/tests/run-coverage-rules.mjs
new file mode 100644
index 0000000..4d4a3c1
--- /dev/null
+++ b/tests/run-coverage-rules.mjs
@@ -0,0 +1,65 @@
+// Node 20 is the version in package.json engines. That runtime cannot load
+// TypeScript directly, so this runner transpiles the coverage helpers first.
+import assert from "node:assert/strict";
+import { mkdtemp, readFile, writeFile } from "node:fs/promises";
+import { tmpdir } from "node:os";
+import { join } from "node:path";
+import { pathToFileURL } from "node:url";
+import ts from "typescript";
+
+const source = await readFile(new URL("../src/coverageRules.ts", import.meta.url), "utf8");
+const { outputText } = ts.transpileModule(source, {
+  compilerOptions: {
+    module: ts.ModuleKind.ESNext,
+    target: ts.ScriptTarget.ES2020,
+  },
+});
+
+const dir = await mkdtemp(join(tmpdir(), "gce-coverage-"));
+const compiled = join(dir, "coverageRules.mjs");
+await writeFile(compiled, outputText);
+const rules = await import(pathToFileURL(compiled).href);
+
+assert.equal(rules.isCertificateOfOccupancyCovered("2008-12-31"), true);
+assert.equal(rules.formatCertificateDate("2008-12-31"), "December 31, 2008");
+assert.equal(rules.isCertificateOfOccupancyCovered("2008-12-31T00:00:00.000Z"), true);
+assert.equal(rules.formatCertificateDate("2008-12-31T00:00:00.000Z"), "December 31, 2008");
+
+for (const issued of [
+  "2009-01-01",
+  "2009-01-15",
+  "2009-01-15T00:00:00.000Z",
+  "2009-02-01",
+  "2014-03-16",
+]) {
+  assert.equal(rules.isCertificateOfOccupancyCovered(issued), false, issued);
+}
+assert.equal(rules.formatCertificateDate("2009-01-01"), "January 1, 2009");
+assert.equal(rules.formatCertificateDate("2009-01-15"), "January 15, 2009");
+assert.equal(rules.formatCertificateDate("2009-02-01"), "February 1, 2009");
+assert.equal(rules.formatCertificateDate("2014-03-16"), "March 16, 2014");
+
+assert.equal(rules.isCertificateOfOccupancyCovered(null), true);
+assert.equal(rules.isCertificateOfOccupancyCovered(undefined), false);
+assert.equal(rules.isCertificateOfOccupancyCovered(""), false);
+assert.equal(rules.isCertificateOfOccupancyCovered("not-a-date"), false);
+assert.equal(rules.isCertificateOfOccupancyCovered("2009-02-31"), false);
+
+assert.equal(rules.RENT_CUTOFFS.STUDIO, 6196);
+assert.equal(rules.RENT_CUTOFFS["1"], 6505);
+assert.equal(rules.RENT_CUTOFFS["2"], 7130);
+assert.equal(rules.RENT_CUTOFFS["3"], 8928);
+assert.equal(rules.RENT_CUTOFFS["4+"], 9700);
+
+assert.equal(rules.isRentCovered("STUDIO", 6193), true);
+assert.equal(rules.isRentCovered("STUDIO", 6196), true);
+assert.equal(rules.isRentCovered("STUDIO", 6196.01), false);
+assert.equal(rules.isRentCovered("1", 6505), true);
+assert.equal(rules.isRentCovered("1", 6506), false);
+assert.equal(rules.isRentCovered("2", 7130), true);
+assert.equal(rules.isRentCovered("2", 7130.01), false);
+assert.equal(rules.isRentCovered("3", 8928), true);
+assert.equal(rules.isRentCovered("4+", 9700), true);
+assert.equal(rules.isRentCovered("4+", 9701), false);
+
+console.log("coverage-rules:  all assertions passed");
```
