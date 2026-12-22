# Submission preflight

Date: 2026-12-22  
Publication: authorized items C-012 through C-015 were submitted on 2026-12-22. Public URLs are in `execution/SUBMISSION_LOG.md`. Cal-Adapt #848 remains held.

Nothing may be published without Thomas's explicit approval of that item only. Template self-review and personal-review boxes stay unchecked. This file does not attest that Thomas has reviewed the work.

Cal-Adapt #848 stays held until #845 merges or maintainers indicate otherwise. Cal-Adapt #845 stays unchanged. Institutional outreach stays on 4 January 2027.

## Recheck immediately before this preflight

| Check | Result |
| --- | --- |
| GitHub account | `thominator1011` (id 125628460) |
| ACM `main` | `89dd82984654bb15a87b786cb1f690f0db64d885` |
| ACM `feat/testing` | `f4b75566740a4cc34952f4ad2c5fe38106db8a59` |
| ACM `main` e2e harness | absent (`tests/e2e` 404) |
| ACM #424 / #433 | open, unassigned, 0 comments |
| ACM duplicate PRs | none by this account; no open PR for #424 or #433 |
| ACM overlapping drafts | #423 still draft `feat/testing` → `main`; #437 still draft check-in e2e on `feat/testing` |
| CDL `dmptool-utils` `main` | `2ef3a0d9f3bf71da40e1f539992d94eea2456049` |
| CDL #792 | open, unassigned, 0 comments |
| CDL duplicate PRs | none; open PRs are Renovate only |
| OSPO education `main` | `06587e0286ce68f76f4afccea82065af67535911` |
| OSPO #215 | open, unassigned, 0 comments; live CONTRIBUTING still requires comment and assignment before a PR |
| climakitae #845 | open, not merged, blocked, head `10134a415d19f2998ae17804d2c20b0402f2f553`. Reviews on that head: `neilSchroeder` APPROVED 2026-12-21; `claalmve` APPROVED 2026-12-22. |
| climakitae #848 | open, unassigned, 0 comments; no PR |
| climakitae `main` | `99ff1266e09d7d2ad33d068118bd2b58cfe71090` |
| ACM #424 patch | unchanged, sha1 `dcdcd7b2b91881facff1a76a673959b0c423bbb6` |
| CDL #792 patch | unchanged, sha1 `af42a474ba2a8b723bc72fd7b47082318cbba31d` |

Contribution requirements re-read:

- ACM: PR template only. No CONTRIBUTING.md found.
- CDL `dmptool-utils`: PR template requires an unchecked self-review box. CONTRIBUTING still points issue reporting at `dmptool-types`; the ticket lives in `dmptool-doc`.
- OSPO education: comment and wait for assignment before a PR.
- climakitae: PR template boxes stay unchecked. #848 remains held.

No concrete defect was found in the #433 cleanup incremental diff or the #848 seeded-test incremental diff. No further development was done.

## Ready for individual authorization

### 1. ACM #424

Phrase: `approve ACM 424 PR`  
Repo: `uclaacm/membership-portal-ui`  
Target: `main`  
Patch: unchanged reviewed `acm/424.patch`

Title:

```text
Sort internship application responses by committee question order
```

Description:

```markdown
## Description

Officer and admin application pop-ups now show committee questions in the committee's current configured question order, which is the same order applicants see on the form. Responses were rendered in save order, which follows the order questions were first answered rather than the committee's `order` field. Sorting uses the stable `questionKey`, keeps each stored answer with its stored question text, places unknown or historical keys after current questions, and leaves stored order unchanged when committee questions are missing. This does not reconstruct a historical application exactly as it was originally presented if the committee later changed question order or wording.

Applicant Step 4 review and officer CSV export are unchanged.

## Related Issue

Resolves #424

## Steps to view & test changes:

- Sign in as an officer
- Open an internship application whose answers were saved out of form order
- Confirm the pop-up lists questions in the committee's configured order

## How Has This Been Tested?

- [ ] Manual tests
- [ ] Responsive View
- Unit tests for `sortApplicationResponses`: 7 passed locally on 2026-12-22
- Full `npm test` in this environment: 19 tests passed; `tests/control-panel-delete-permissions.tests.jsx` failed to load `reducers/events`, including on unpatched `main`

## Screenshots (if appropriate)

N/A

## AI assistance

Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). Synthetic question keys and answers only.
```

### 2. ACM #433

Phrase: `approve ACM 433 PR`  
Repo: `uclaacm/membership-portal-ui`  
Target: `feat/testing`  
Depends on draft PR #423.

Title:

```text
Add e2e test for officer creating an event
```

Description:

```markdown
## Description

Adds an e2e test for a Hack officer creating an event from the `/events` form, then a member seeing that event and RSVPing. The event uses a unique title, the Hack committee, and a future date. The test checks the event-list response before parsing, verifies that cleanup deletion succeeded, and disposes the API request context even if cleanup fails.

This depends on the Playwright stack from draft PR #423. It does not duplicate the existing member RSVP spec.

## Related Issue

Resolves #433

## Steps to view & test changes:

- Check out `feat/testing`, with `membership-portal` next to it on `main`
- `npm ci`, then `npx playwright install chromium`
- `npm run e2e:up`
- `npx playwright test tests/e2e/events/officer-create-event.spec.ts`

## How Has This Been Tested?

- [ ] `npx playwright test tests/e2e/events/officer-create-event.spec.ts --repeat-each=3` passes (3/3)
- [ ] `npm run test:e2e` passes (7/7)
- [ ] Manual tests
- [ ] Responsive View

Local throwaway-stack results on 2026-12-22: `--repeat-each=3` 3 passed; `npm run test:e2e` 7 passed.

## Screenshots (if appropriate)

N/A

## AI assistance

Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). The test uses synthetic local users and a throwaway stack only.
```

Incremental diff from the previously reviewed #433 spec:

```diff
--- tests/e2e/events/officer-create-event.spec.ts.reviewed
+++ tests/e2e/events/officer-create-event.spec.ts
@@ -1,5 +1,7 @@
 // spec: tests/e2e/specs/officer-create-event.plan.md
 // seed: tests/e2e/officer.seed.spec.ts
+import type { APIRequestContext } from "@playwright/test";
+
 import { test, expect, unique } from "../support/fixtures";
 import { tokenFor } from "../support/auth";
 
@@ -12,12 +14,13 @@
 }
 
 async function findEventByTitle(
-  api: { get: Function },
+  api: APIRequestContext,
   title: string,
 ): Promise<{ uuid: string; title: string } | undefined> {
   const listed = await api.get("/app/api/v1/event?limit=200", {
     headers: { Authorization: `Bearer ${tokenFor("admin")}` },
   });
+  expect(listed.ok(), `event list failed (${listed.status()})`).toBe(true);
   const body = await listed.json();
   return (body.events ?? []).find((event: { title: string; uuid: string }) => event.title === title);
 }
@@ -99,16 +102,20 @@
         await expect(goingButton).toBeVisible();
       });
     } finally {
-      if (!createdUuid) {
-        const created = await findEventByTitle(api, title).catch(() => undefined);
-        createdUuid = created?.uuid;
+      try {
+        if (!createdUuid) {
+          const created = await findEventByTitle(api, title).catch(() => undefined);
+          createdUuid = created?.uuid;
+        }
+        if (createdUuid) {
+          const deleted = await api.delete(`/app/api/v1/event/${createdUuid}`, {
+            headers: { Authorization: `Bearer ${tokenFor("admin")}` },
+          });
+          expect(deleted.ok(), `event delete failed (${deleted.status()})`).toBe(true);
+        }
+      } finally {
+        await api.dispose();
       }
-      if (createdUuid) {
-        await api.delete(`/app/api/v1/event/${createdUuid}`, {
-          headers: { Authorization: `Bearer ${tokenFor("admin")}` },
-        });
-      }
-      await api.dispose();
     }
   });
 });
```

The plan file is unchanged from the previously reviewed version.

### 3. CDL #792

Phrase: `approve CDL 792 PR`  
Repo: `CDLUC3/dmptool-utils`  
Target: `main`  
Ticket: `CDLUC3/dmptool-doc#792`  
Patch: unchanged reviewed `cdl/792.patch`

Title:

```text
Fix custom-section question join in SQL_NARRATIVE_CUSTOM_SECTIONS
```

Description:

```markdown
## Description

Fixes the custom-section question join in `SQL_NARRATIVE_CUSTOM_SECTIONS`. Apollo stores the unversioned `customSections.id` in `versionedCustomQuestions.versionedSectionId`, so joining on `versionedCustomSections.id` drops custom questions after republish when those IDs differ. The answers join still uses `versionedCustomSections.id`, matching the `answers.versionedCustomSectionId` foreign key.

Related ticket: CDLUC3/dmptool-doc#792

## Type of change

- [ ] Bug fix (non-breaking change which fixes an issue)

## How Has This Been Tested?

Local synthetic SQLite fixture, with foreign keys enabled:

- `customSections.id` = 10
- `versionedCustomSections.id` = 90
- `versionedCustomSections.customSectionId` = 10
- `versionedCustomQuestions.versionedSectionId` = 10
- `versionedCustomQuestions.id` = 300
- answers stored `versionedCustomSectionId` = 90

Unpatched SQL missed the custom question and answer. The question-join-only change recovered both when the answer stored the versioned section id. Changing the answers join to `vcs.customSectionId` dropped the answer in that fixture. `npm test`: 11 suites, 222 passed on 2026-12-22.

These are local results. Production answer rows were not inspected. The current plan-authoring UI still sends the unversioned `customSectionId` in the `versionedCustomSectionId` field; that write-path inconsistency is not fixed here.

## Checklist:

- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I updated the CHANGELOG.md and added documentation if necessary
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
- [ ] Any dependent changes have been merged and published in downstream modules

## AI assistance

Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor).
```

### 4. UC OSPO #215 assignment comment

Phrase: `approve OSPO 215 assignment comment`  
Issue: https://github.com/UC-OSPO-Network/education/issues/215  
Do not open a catalog PR until assigned.

```markdown
I'd like to help with the hands-on resource gaps identified here, particularly repository governance and maintainer security response. I've identified a few candidate exercises covering code ownership, repository rules, and security-alert triage. Would it be useful for me to prepare these as candidate catalog entries?

Please assign this issue to me if that work is wanted. I will not open a catalog pull request until this issue is assigned.

This comment was drafted with assistance from an AI coding agent (Grok 4.7 / Cursor).
```

## Held

### Cal-Adapt #848

Held until #845 merges or maintainers indicate otherwise. Phrase if later authorized: `approve climakitae 848 PR`.

Incremental diff from the previously reviewed #848 tests. The `metric_calc.py` hunk is unchanged.

```diff
--- tests/new_core/processors/test_metric_one_in_x.py.reviewed
+++ tests/new_core/processors/test_metric_one_in_x.py
@@ -1,18 +1,18 @@
     def test_return_value_mode_relabels_derived_variable_units(self):
         """Return periods and probabilities must not keep the input variable units."""
-        processor = MetricCalc(
-            {
-                "one_in_x": {
-                    "return_values": [20.0, 30.0],
-                    "distribution": "gev",
-                    "goodness_of_fit_test": True,
-                    "bootstrap_runs": 8,
-                    "alpha": 0.05,
-                }
+        config = {
+            "one_in_x": {
+                "return_values": [20.0, 30.0],
+                "distribution": "gev",
+                "goodness_of_fit_test": True,
+                "bootstrap_runs": 8,
+                "bootstrap_seed": 42,
+                "alpha": 0.05,
             }
-        )
+        }
+        rng = np.random.default_rng(42)
         data = xr.DataArray(
-            np.random.gumbel(loc=20, scale=3, size=(365 * 12, 1)),
+            rng.gumbel(loc=20, scale=3, size=(365 * 12, 1)),
             dims=["time", "sim"],
             coords={
                 "time": pd.date_range("1990-01-01", periods=365 * 12, freq="D"),
@@ -27,7 +27,8 @@
             },
         )
 
-        result = processor._calculate_one_in_x_single(data)
+        result = MetricCalc(config)._calculate_one_in_x_single(data)
+        repeat = MetricCalc(config)._calculate_one_in_x_single(data)
 
         for name in (
             "return_periods",
@@ -37,6 +38,7 @@
             assert result[name].attrs["units"] == "year"
             assert result[name].attrs["long_name"] == "return period"
             assert "standard_name" not in result[name].attrs
+            np.testing.assert_array_equal(result[name].values, repeat[name].values)
         for name in (
             "return_probabilities",
             "conf_int_prob_lower_limit",
@@ -45,25 +47,26 @@
             assert result[name].attrs["units"] == "1"
             assert result[name].attrs["long_name"] == "return probability"
             assert "standard_name" not in result[name].attrs
+            np.testing.assert_array_equal(result[name].values, repeat[name].values)
         assert result.p_values.attrs["units"] == "1"
         assert result.p_values.attrs["long_name"] == "goodness-of-fit p-value"
         assert "standard_name" not in result.p_values.attrs
 
     def test_return_period_mode_keeps_input_units_on_return_values(self):
         """Return values and their confidence intervals remain in the input units."""
-        processor = MetricCalc(
-            {
-                "one_in_x": {
-                    "return_periods": [10, 50],
-                    "distribution": "gev",
-                    "goodness_of_fit_test": False,
-                    "bootstrap_runs": 8,
-                    "alpha": 0.05,
-                }
+        config = {
+            "one_in_x": {
+                "return_periods": [10, 50],
+                "distribution": "gev",
+                "goodness_of_fit_test": False,
+                "bootstrap_runs": 8,
+                "bootstrap_seed": 42,
+                "alpha": 0.05,
             }
-        )
+        }
+        rng = np.random.default_rng(42)
         data = xr.DataArray(
-            np.random.gumbel(loc=20, scale=3, size=(365 * 12, 1)),
+            rng.gumbel(loc=20, scale=3, size=(365 * 12, 1)),
             dims=["time", "sim"],
             coords={
                 "time": pd.date_range("1990-01-01", periods=365 * 12, freq="D"),
@@ -77,7 +80,8 @@
             },
         )
 
-        result = processor._calculate_one_in_x_single(data)
+        result = MetricCalc(config)._calculate_one_in_x_single(data)
+        repeat = MetricCalc(config)._calculate_one_in_x_single(data)
 
         for name in (
             "return_values",
@@ -86,4 +90,5 @@
         ):
             assert result[name].attrs["units"] == "degC"
             assert result[name].attrs["long_name"] == "Daily maximum temperature"
+            np.testing.assert_array_equal(result[name].values, repeat[name].values)
 
```

Held description, if later authorized:

```markdown
## Summary of changes and related issue
Fixes #848. In return-values mode, `apply_ufunc` keeps the input variable attributes, so `return_periods` and `return_probabilities` inherited the source units and long name. This change labels return periods in years and return probabilities as dimensionless. Period and probability confidence intervals receive the same labels when `alpha` is set. Goodness-of-fit p-values are labeled as dimensionless. Return-period mode still leaves `return_values` and their confidence intervals in the input units.

This pull request is separate from #845.

## Testing
- [ ] Unit tests written for new/modified code
`pytest tests/new_core/processors/test_metric_one_in_x.py` — 91 passed locally on 2026-12-22.

Independent attribute checks, separate from the pytest count: return-value mode labeled return periods as `year`, return probabilities and p-values as `1`, including confidence intervals when `alpha=0.05`. Return-period mode kept `degC` on `return_values` and both confidence-interval arrays. Repeating each seeded calculation with `bootstrap_seed=42` reproduced the same arrays.

The full suite and notebook checks were not run.

## AI assistance
This change was prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor).
```

Also held: #845 changes, ACM #425, OSPO catalog PR, original AI exercise, both IMLS investigations, outreach before 4 January 2027.

## After authorized publication

Return the public URLs and update `MASTER_TRACKER.md` and `execution/SUBMISSION_LOG.md`. Do not mark anything submitted before that.
