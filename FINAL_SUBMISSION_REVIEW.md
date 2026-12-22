# FINAL_SUBMISSION_REVIEW

Date: 2026-12-22  
Prepared for: Thomas Liu  
Publication: ACM #424, ACM #433, CDL #792, and the OSPO #215 assignment comment were submitted on 2026-12-22 after explicit approval. Public URLs are in `execution/SUBMISSION_LOG.md`. Cal-Adapt #848 remains held.

This file is the review packet. It contains the actual unified diffs, proposed public wording, independently rerun test results, contribution rules, affiliation evidence, remaining risks, and approval phrases. Approving a phrase approves that item only.

Do not treat any sentence here as Thomas's personal review. Template self-review boxes stay unchecked until Thomas has actually reviewed the work.

Institutional outreach stays on **4 January 2027** unless a phrase in `execution/sprint8/workstream-b/APPROVAL_QUEUE.md` explicitly authorizes an earlier date. This packet does not change that calendar. NERSC remains on hold.

`ucospo.net` `AGENTS.md` still forbids agents from opening issues, PRs, or comments. No GitHub write was made from this workspace. No other agent or account was used to get around that rule.

---

## Ready contributions

These items are locally prepared and unpublished, except where noted as already public.

| Item | Status | Public action if approved |
| --- | --- | --- |
| climakitae PR #845 | Already public. Head `10134a415d19f2998ae17804d2c20b0402f2f553`. Open, mergeable, blocked, APPROVED. Code unchanged. | None. Do not push. Do not repost replies. |
| climakitae issue #848 | Unpublished patch against `main` `99ff126`. Separate from #845. Held until #845 merges or maintainers indicate otherwise. | None until that hold lifts and Thomas later approves. |
| ACM membership-portal-ui #424 | Unpublished patch against `main` `89dd829`. | Open a PR targeting `main`. |
| ACM membership-portal-ui #433 | Unpublished e2e files against `feat/testing` `f4b7556`. | Open a PR targeting `feat/testing`. Depends on draft PR #423. |
| CDL dmptool-utils for dmptool-doc #792 | Unpublished question-join-only patch against `main` `2ef3a0d`. | Open a PR in `CDLUC3/dmptool-utils` referencing `CDLUC3/dmptool-doc#792`. |
| UC OSPO education #215 | Unpublished assignment-request comment. No catalog PR. | Post the comment only. Wait for assignment before any PR. |

---

## Held investigations

| Item | Why it is held |
| --- | --- |
| climakitae #845 units follow-up | Calvin's question is already answered publicly. A new commit on the approved head would likely dismiss approvals. |
| ACM #425 | Backend `questionType` enum is still `short_text \| long_text \| multiple_choice`. A frontend-only multi-select would not survive save or validation. |
| OSPO catalog PR | CONTRIBUTING.md requires comment and assignment before a PR. Candidate JSON is unpublished and unreviewed. |
| OSPO original AI verification exercise | Separate potential contribution. Not adopted curriculum. Not a catalog record. |
| `ucla-imls-open-sci/carpentries-workbench-checker` | Active UCLA Library IMLS repo, but no bounded patch is ready. See held notes below. |
| `ucla-imls-open-sci/lc-authoring-open-science` | Remaining defects are curriculum placeholders. Writing learner profiles or instructor notes without maintainer input is out of scope. |
| CDL works-matching #103 | Repo and issue previously returned 404. Not reopened here. |
| Institutional outreach emails | Calendar remains 4 January 2027. |

---

## Cal-Adapt / climakitae

### PR #845 — keep unchanged

Public PR: https://github.com/cal-adapt/climakitae/pull/845  
Title: `Add descriptive attributes to the one_in_x coordinate`  
Head: `10134a415d19f2998ae17804d2c20b0402f2f553`  
State on 2026-12-22: open, mergeable, blocked, review decision APPROVED.

Approvals:

- `neilSchroeder` APPROVED 2026-12-21 on `10134a41`
- `claalmve` APPROVED 2026-12-22 on `10134a41`

No code change was made to this PR in this pass.

### Already public replies — do not post again

The requested Calvin and Neil wording is already public from `thominator1011` on 2026-12-22. Neither posted reply includes an AI disclosure line. That is a remaining risk for Thomas. It is not a reason to post a follow-up.

Calvin inline reply, 2026-12-22T06:52:27Z, in reply to comment 5010647936:

```markdown
Good question. In return-value mode, the coordinate represents a threshold in the input variable's physical units, so carrying those units over makes sense when they are available.

I checked the implementation further. Copying the units is straightforward for single-variable inputs, but the internal Dataset merge path could retain one variable's units when combining variables with different units. I'm happy to prepare a focused follow-up if you'd prefer to include threshold units.
```

Neil issue comment, 2026-12-22T06:54:50Z:

```markdown
Thanks for the quick response. I came across Climakitae while exploring open-source projects affiliated with UC. Issue #777 caught my attention because distinguishing return periods from return-value thresholds is important for interpreting the resulting climate risk metrics.
```

The public Neil comment also quotes Neil's earlier message. The body after that quote matches the requested wording.

### Issue #848 — unpublished patch, held

Issue: https://github.com/cal-adapt/climakitae/issues/848  
Title: `[BUG]: Incorrect units on return_values and return_probabilities after using metric_calc processor`  
Open, unassigned, 0 comments.  
Base: `main` `99ff1266e09d7d2ad33d068118bd2b58cfe71090`

Return-values mode writes `return_periods` and `return_probabilities`. Those derived arrays inherit the input variable attributes because `apply_ufunc` keeps input attrs. The patch relabels:

- return periods and period confidence intervals: `units=year`, `long_name=return period`
- return probabilities and probability confidence intervals: `units=1`, `long_name=return probability`
- `p_values`: `units=1`, `long_name=goodness-of-fit p-value`
- drops inherited `standard_name` on those derived arrays

Return-period mode leaves `return_values` and their confidence intervals in the input units.

Confidence intervals exist only when `alpha` is set. The new tests set `bootstrap_runs=8`, `bootstrap_seed=42`, and `alpha=0.05` so the interval variables are present and the bootstrap draws are reproducible. Fixture data uses `np.random.default_rng(42)`.

#### Independent unit assertions, not the pytest count

A standalone script called `_calculate_one_in_x_single` on a synthetic `t2max` array with `units=degC` and printed each attribute. Result: `FAILURES 0`.

Return-value mode variables present: `return_periods`, `conf_int_period_lower_limit`, `conf_int_period_upper_limit`, `return_probabilities`, `conf_int_prob_lower_limit`, `conf_int_prob_upper_limit`, `p_values`.

- period variables: `units=year`, `long_name=return period`, no `standard_name`
- probability variables: `units=1`, `long_name=return probability`, no `standard_name`
- `p_values`: `units=1`, `long_name=goodness-of-fit p-value`, no `standard_name`

Return-period mode variables present: `return_values`, `conf_int_lower_limit`, `conf_int_upper_limit`.

- all three kept `units=degC` and `long_name=Daily maximum temperature`

#### Pytest and format, rerun 2026-12-22

```text
pytest tests/new_core/processors/test_metric_one_in_x.py::TestMetricCalcHelperMethods::test_return_value_mode_relabels_derived_variable_units tests/new_core/processors/test_metric_one_in_x.py::TestMetricCalcHelperMethods::test_return_period_mode_keeps_input_units_on_return_values
2 passed, 4 warnings in 9.25s

pytest tests/new_core/processors/test_metric_one_in_x.py
91 passed, 28 warnings in 40.31s

black --check climakitae/new_core/processors/metric_calc.py tests/new_core/processors/test_metric_one_in_x.py
All done! 2 files would be left unchanged.
```

The full suite and notebooks were not run. `isort` was not re-run; an earlier check found a pre-existing import-wrap failure on unpatched `main`.

#### Proposed PR title

```text
Fix inherited units on one_in_x return periods and probabilities
```

#### Proposed PR description

Leave every template box unchecked. Thomas must tick boxes himself after review.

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

---

## ACM membership portal

UI `main`: `89dd82984654bb15a87b786cb1f690f0db64d885`  
`feat/testing`: `f4b75566740a4cc34952f4ad2c5fe38106db8a59`  
Issues #424, #433, and #425 remain open, unassigned, and have no comments.

Synthetic data only. No production admin systems and no real student records were used.

No CONTRIBUTING.md or AGENTS.md was found in the UI clone. The PR template asks for Description, Related Issue, steps to view, Manual tests, Responsive View, and Screenshots.

### #424 — sort by stable question identifiers

Issue: https://github.com/uclaacm/membership-portal-ui/issues/424  
Title: `IP: Out-Of-Order Questions`

The patch sorts officer and admin pop-up responses by committee `customQuestions.order`, matching on `questionKey`. It copies response objects, so each stored question text stays with its stored answer even if the current question text later changed. Unknown or historical keys stay after current questions. JavaScript `Array.sort` is stable, so historical keys keep their stored relative order. If `customQuestions` is missing or empty, stored order is kept.

The patch does not change applicant Step 4 review or officer CSV export. Those surfaces were left alone because the issue is about the review pop-ups, and broadening the patch would add unrelated UI paths.

#### Independent sort check, not the Jest count

```text
sorted keys: why_hack, experience, availability, legacy_b, legacy_a
associations:
  why_hack / Why Hack? / I like building tools.
  experience / Project? / A class scheduler.
  availability / Hours? / 8 hours
  legacy_b / Old B / second leftover
  legacy_a / Old A / first leftover
missing customQuestions: stored order preserved
empty customQuestions: stored order preserved
INDEPENDENT_SORT_OK
```

#### Tests rerun 2026-12-22

```text
npx jest --config jest.config.json tests/sort-application-responses.tests.js --verbose
7 passed

npx eslint lib/sortApplicationResponses.js tests/sort-application-responses.tests.js app/internship/components/ApplicationDetailDrawer.jsx app/internship/components/AdminApplicationDetailDrawer.jsx components/Internship/OfficerDashboard.jsx
exit 0

npm test
19 tests passed
FAIL tests/control-panel-delete-permissions.tests.jsx
Cannot find module 'reducers/events'
```

The `reducers/events` load failure is pre-existing on unpatched `main` in this environment. Browser verification of the patched pop-ups was done earlier on 2026-12-22 with synthetic data on `http://localhost:8100`. It was not re-run in this continuation after the extra unit tests were added. The extra tests cover sort semantics only; they do not change the drawer render path.

#### Proposed PR title

```text
Sort internship application responses by committee question order
```

#### Proposed PR description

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

### #433 — officer create-event e2e

Issue: https://github.com/uclaacm/membership-portal-ui/issues/433  
Title: `Frontend: Create e2e test for officer creating an event`

`feat/testing` remains the appropriate target. `main` still has no `tests/e2e` directory. Draft PR #423 still targets `main` from `feat/testing` and adds the Playwright harness plus `tests/e2e/events/rsvp.spec.ts`. It does not include `officer-create-event`. Draft PR #437 targets `feat/testing` for member check-in.

The new test uses `unique()`, which combines `Date.now()` and a random suffix, and starts the event 26 hours ahead so RSVP stays open. Cleanup deletes the created event. This is deterministic enough for local repeats: `--repeat-each=3` passed 3/3 today.

#### Tests rerun 2026-12-22 against the throwaway stack at localhost

```text
npx playwright test tests/e2e/events/officer-create-event.spec.ts --repeat-each=3
3 passed (11.2s)

npm run test:e2e
7 passed (7.8s)

npx eslint tests/e2e/events/officer-create-event.spec.ts
exit 0
```

The stack was torn down with `npm run e2e:down` after the runs. These are local throwaway-stack results, not production.

#### Proposed PR title

```text
Add e2e test for officer creating an event
```

#### Proposed PR description

Target branch: `feat/testing`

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

### #425 — held

Issue: https://github.com/uclaacm/membership-portal-ui/issues/425 remains held. The backend implementation is not clearly bounded in the UI repo alone.

---

## California Digital Library

Ticket: https://github.com/CDLUC3/dmptool-doc/issues/792  
Code repo: `CDLUC3/dmptool-utils` `main` `2ef3a0d9f3bf71da40e1f539992d94eea2456049`  
Open, no comments, no assignees. Open `dmptool-utils` PRs are Renovate only.

### Schema and write-path evidence

- `snapshotCustomizationChildren` writes `versionedSectionId: question.sectionId`. For custom-section questions that is unversioned `customSections.id`.
- Current unpatched SQL joined `vcq.versionedSectionId = vcs.id`. That matches only when the two IDs happen to be equal.
- Migration `2026-03-30-alter-answers-table-for-customQuestions.sql` adds `FOREIGN KEY (versionedCustomSectionId) REFERENCES versionedCustomSections(id)`.
- UI `planAuthoringDataSource.ts` still sends `versionedCustomSectionId: section.customSectionId`. That write path disagrees with the foreign key. It was not patched.

The answers join stays `a.versionedCustomSectionId = vcs.id`. Changing it to `vcs.customSectionId` is not supported by the foreign key. Live production answer rows were not inspected.

### Regression fixture where versioned and unversioned IDs differ

SQLite fixture: `customSections.id=10`, `versionedCustomSections.id=90`.

Rerun 2026-12-22:

- Current SQL: questions missing, answers missing
- Author both-join change, answers stored as versioned IDs: questions present, answers missing
- Question-join-only change, answers stored as versioned IDs: questions present, answers present
- Unversioned answer insert fails when the foreign key is enforced
- Control where IDs coincide: all three SQL variants return question and answer

### Tests rerun 2026-12-22

```text
python3 execution/workstream-b-sprint-ucla/cdl/repro-792/reproduce_sql_narrative_custom_sections.py
fixture rerun; vcq-only SQL recovered questions and answers when answers stored versioned id 90

npm test -- --testPathPatterns=maDMP.spec
19 passed

npm test
11 suites, 222 passed
```

These are local results. No production DMP Tool system, real plan data, or live answer rows were used. Downstream PDF/DOCX rendering was not run.

### Proposed PR title

```text
Fix custom-section question join in SQL_NARRATIVE_CUSTOM_SECTIONS
```

### Proposed PR description

Leave the self-review box unchecked.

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

---

## UC OSPO education

Repo: https://github.com/UC-OSPO-Network/education  
Issue: https://github.com/UC-OSPO-Network/education/issues/215  
Open, unassigned, 0 comments. Clone `06587e0`.

CONTRIBUTING.md: comment on an issue and wait for assignment before a PR. "I want to work on this" is enough.

The first public action, if approved, is the assignment-request comment. Do not open a catalog PR first. Do not submit seven generic resources.

If a maintainer later assigns the issue, the strongest remaining candidates under the current filter are:

1. GitHub Skills: Introduction to Secret Scanning — research software reliability / exposed credentials. MIT. Complements existing `github-skills-secure-repository-supply-chain` (`keepCandidate`).
2. GitHub Skills: Introduction to CodeQL — alert triage. MIT.
3. GitHub Skills: Introduction to Repository Management — decision rights and collaboration rules. MIT. Partial fit for governance; not handover or archive.
4. Digital.gov usability test — evaluation / human judgment. License field still empty. Hold until a curator confirms the license.

Choose a License, W3C Easy Checks, and Section508 PDFs are weaker fits or have unresolved license fields. They are not in the first set.

The original exercise `Check the result before you trust it` remains a separate potential contribution. It is not adopted curriculum and must not be cataloged.

### Proposed #215 comment — do not post without approval

```markdown
I'd like to help with the hands-on resource gaps identified here, particularly repository governance and maintainer security response. I've identified a few candidate exercises covering code ownership, repository rules, and security-alert triage. Would it be useful for me to prepare these as candidate catalog entries?

Please assign this issue to me if that work is wanted. I will not open a catalog pull request until this issue is assigned.

This comment was drafted with assistance from an AI coding agent (Grok 4.7 / Cursor).
```

---

## Additional direct UCLA contributions

### `ucla-imls-open-sci/carpentries-workbench-checker`

- Affiliation: CONTRIBUTING.md says the tool is maintained within the UCLA Library IMLS Open Science program, part of the UC OSPO Network. `pixi.toml` author: Tim Dennis `<tdennis@library.ucla.edu>`.
- Policy: bug reports and fixes welcome; PRs to `main`; tests via `pixi run test`; AGENTS.md points to CONTEXT.md. No written ban on AI help.
- Human activity: last merge 2026-12-09, Tim Dennis, PR #77. CI Tests succeeded on that push. No open PRs.
- Open issues include #59, #64, #66 and others. Local checks: #59 unknown `--episode` behavior and #66 `num_ctx` appear already addressed on current `main`.
- Local suite in a uv venv, not pixi: 611 passed, 1 failed: `tests/test_help.py::test_tui_detail_shows_the_same_explanation`. In this environment, `rich.console.Console(width=400)` still reports width 80, so the helper wraps URLs. GitHub CI on `main` passed on 2026-12-09. A TUI patch was tried and then reverted. No bounded contribution is ready.
- Timebox: stop unless a defect reproduces in the project's pixi environment.

### `ucla-imls-open-sci/lc-authoring-open-science`

- Policy: standard Carpentries CONTRIBUTING.md. No Generative AI policy file found.
- Human activity: last merge 2026-12-19, Tim Dennis, PR #20. GitHub `pushed_at` 2026-12-22; local `main` is still `5d2ef84`.
- Open issues 12–16 remain open on GitHub. Local `main` now has the scholarly-publishing images present, an open-source definition, and no missing local image files.
- Remaining local wbcheck findings: WB004 contact placeholder, WB113 instructor-notes placeholder, WB113 learner-profiles placeholder, WB105 long episode, WB205 challenge/solution mismatch.
- Writing real learner profiles or instructor notes is curriculum content. No patch is proposed.
- Timebox: hold until a maintainer asks for a specific content fix.

---

## Contribution policy and AI disclosure

| Project | Policy | AI rule found |
| --- | --- | --- |
| climakitae | `docs-mkdocs/contributing.md`; PR template with unchecked boxes | No written AI ban. Neil asked on #845 whether the PR used AI. Thomas already disclosed AI use on that PR. |
| ACM membership-portal-ui | PR template only; no CONTRIBUTING.md found | No written AI ban. Issue #433 asks to use the repo's AI Playwright skills. The packet still adds a real locally run test. |
| CDL dmptool-utils | CONTRIBUTING.md and PR template; CONTRIBUTING still points issues at `dmptool-types` | No written AI ban in the utils clone. |
| UC OSPO education | Comment and wait for assignment before a PR | No AGENTS.md and no written AI ban. |
| ucospo.net | Agents must not open issues, PRs, or comments | Followed. No website contribution was attempted. |
| carpentries-workbench-checker | Lightweight CONTRIBUTING; PRs to `main` | No written AI ban. The tool itself has an optional AI review path. |
| lc-authoring-open-science | Carpentries CONTRIBUTING | No separate Generative AI policy file found. |

Proposed public texts disclose substantial AI assistance in one place. They do not claim that Thomas has reviewed the work.

---

## Evidence of UCLA or UC institutional affiliation

- Cal-Adapt homepage: developed by Eagle Rock Analytics and the Geospatial Innovation Facility at the University of California, Berkeley, with support from Lawrence Berkeley National Lab. climakitae is the Cal-Adapt Analytics Engine Python toolkit.
- ACM at UCLA: https://www.uclaacm.com/ describes the ACM Student Chapter at UCLA.
- California Digital Library: https://cdlib.org/ is a University of California library. DMP Tool pages carry "The Regents of the University of California".
- UC OSPO Los Angeles: https://ucospo.net/los-angeles/ says the UCLA OSPO is based at the UCLA Library Data Science Center and that UCLA leads the network's education and workforce development activities. The DSC location URL previously 404'd. UCLA Library news, 15 May 2024, names Tim Dennis as Director of the UCLA Library Data Science Center.
- UCLA IMLS: https://ucla-imls-open-sci.info/ is the Open Science for Librarians curriculum hub. GitHub org `ucla-imls-open-sci` lists `datascience+imls@ucla.edu`. Checker CONTRIBUTING names the UCLA Library IMLS Open Science program.

Thomas's UCLA undergraduate status was given in the assignment and was not independently verified here. Do not invent a Cal-Adapt, CDL, OSPO, or IMLS appointment.

---

## Remaining risks

1. #845 replies are already public and omit an AI disclosure line. Do not post a second copy.
2. #845 merge is still blocked. Do not ping maintainers.
3. #848 should stay off the approved #845 head.
4. #848 full suite and notebooks were not run.
5. #424 Step 4 review and CSV export still follow stored order.
6. #424 browser check was not repeated after the extra unit tests.
7. #424 full `npm test` still has the pre-existing `reducers/events` load failure.
8. #433 cannot merge to `main` until the e2e harness lands. It should wait for or stack on draft PR #423.
9. #792 production answer rows were not inspected. If live rows store unversioned IDs despite the foreign key, the answers join would need a different fix. The UI write path still sends the unversioned ID.
10. OSPO catalog records remain unreviewed `keepCandidate` drafts. Digital.gov license is unconfirmed.
11. Public UCLA Data Science Center wording needs a human check before any bio line.
12. IMLS checker TUI failure reproduced only in this local Rich width environment. It is not a ready patch.
13. Nothing here is a substitute for Thomas reading the diffs and rewriting public wording.

---

## Approval phrases

Approving a phrase approves that item only. None of these phrases authorize institutional outreach before 4 January 2027.

Ready for individual authorization now:

- `approve ACM 424 PR`
- `approve ACM 433 PR`
- `approve CDL 792 PR`
- `approve OSPO 215 assignment comment`

Held until #845 merges or maintainers indicate otherwise:

- `approve climakitae 848 PR`

Do not use any phrase to push #845, repost the Calvin or Neil replies, open an OSPO catalog PR, catalog the original exercise, or submit IMLS work.

---

## Exact unified diffs — ready code contributions

### climakitae #848

```diff
diff --git a/climakitae/new_core/processors/metric_calc.py b/climakitae/new_core/processors/metric_calc.py
index a70ecd4f..2408e191 100644
--- a/climakitae/new_core/processors/metric_calc.py
+++ b/climakitae/new_core/processors/metric_calc.py
@@ -2140,6 +2140,33 @@ class MetricCalc(DataProcessor):
         if p_vals is not None:
             result["p_values"] = p_vals
 
+        # apply_ufunc keeps the input variable attributes, so derived outputs
+        # otherwise inherit the source units and long_name.
+        if self.return_values is not UNSET:
+            period_attrs = {"units": "year", "long_name": "return period"}
+            probability_attrs = {"units": "1", "long_name": "return probability"}
+            for name in (
+                "return_periods",
+                "conf_int_period_lower_limit",
+                "conf_int_period_upper_limit",
+            ):
+                if name in result:
+                    result[name].attrs.update(period_attrs)
+                    result[name].attrs.pop("standard_name", None)
+            for name in (
+                "return_probabilities",
+                "conf_int_prob_lower_limit",
+                "conf_int_prob_upper_limit",
+            ):
+                if name in result:
+                    result[name].attrs.update(probability_attrs)
+                    result[name].attrs.pop("standard_name", None)
+        if "p_values" in result:
+            result["p_values"].attrs.update(
+                {"units": "1", "long_name": "goodness-of-fit p-value"}
+            )
+            result["p_values"].attrs.pop("standard_name", None)
+
         # Add attributes
         result.attrs.update(
             {
diff --git a/tests/new_core/processors/test_metric_one_in_x.py b/tests/new_core/processors/test_metric_one_in_x.py
index a877a050..b763aba3 100644
--- a/tests/new_core/processors/test_metric_one_in_x.py
+++ b/tests/new_core/processors/test_metric_one_in_x.py
@@ -1022,6 +1022,100 @@ class TestMetricCalcHelperMethods:
         assert np.isinf(result.conf_int_prob_upper_limit.sel(one_in_x=10))
         assert np.isnan(result.conf_int_prob_lower_limit.sel(one_in_x=50))
 
+    def test_return_value_mode_relabels_derived_variable_units(self):
+        """Return periods and probabilities must not keep the input variable units."""
+        config = {
+            "one_in_x": {
+                "return_values": [20.0, 30.0],
+                "distribution": "gev",
+                "goodness_of_fit_test": True,
+                "bootstrap_runs": 8,
+                "bootstrap_seed": 42,
+                "alpha": 0.05,
+            }
+        }
+        rng = np.random.default_rng(42)
+        data = xr.DataArray(
+            rng.gumbel(loc=20, scale=3, size=(365 * 12, 1)),
+            dims=["time", "sim"],
+            coords={
+                "time": pd.date_range("1990-01-01", periods=365 * 12, freq="D"),
+                "sim": ["sim_0"],
+            },
+            name="t2max",
+            attrs={
+                "units": "degC",
+                "long_name": "Daily maximum temperature",
+                "standard_name": "air_temperature",
+                "frequency": "day",
+            },
+        )
+
+        result = MetricCalc(config)._calculate_one_in_x_single(data)
+        repeat = MetricCalc(config)._calculate_one_in_x_single(data)
+
+        for name in (
+            "return_periods",
+            "conf_int_period_lower_limit",
+            "conf_int_period_upper_limit",
+        ):
+            assert result[name].attrs["units"] == "year"
+            assert result[name].attrs["long_name"] == "return period"
+            assert "standard_name" not in result[name].attrs
+            np.testing.assert_array_equal(result[name].values, repeat[name].values)
+        for name in (
+            "return_probabilities",
+            "conf_int_prob_lower_limit",
+            "conf_int_prob_upper_limit",
+        ):
+            assert result[name].attrs["units"] == "1"
+            assert result[name].attrs["long_name"] == "return probability"
+            assert "standard_name" not in result[name].attrs
+            np.testing.assert_array_equal(result[name].values, repeat[name].values)
+        assert result.p_values.attrs["units"] == "1"
+        assert result.p_values.attrs["long_name"] == "goodness-of-fit p-value"
+        assert "standard_name" not in result.p_values.attrs
+
+    def test_return_period_mode_keeps_input_units_on_return_values(self):
+        """Return values and their confidence intervals remain in the input units."""
+        config = {
+            "one_in_x": {
+                "return_periods": [10, 50],
+                "distribution": "gev",
+                "goodness_of_fit_test": False,
+                "bootstrap_runs": 8,
+                "bootstrap_seed": 42,
+                "alpha": 0.05,
+            }
+        }
+        rng = np.random.default_rng(42)
+        data = xr.DataArray(
+            rng.gumbel(loc=20, scale=3, size=(365 * 12, 1)),
+            dims=["time", "sim"],
+            coords={
+                "time": pd.date_range("1990-01-01", periods=365 * 12, freq="D"),
+                "sim": ["sim_0"],
+            },
+            name="t2max",
+            attrs={
+                "units": "degC",
+                "long_name": "Daily maximum temperature",
+                "frequency": "day",
+            },
+        )
+
+        result = MetricCalc(config)._calculate_one_in_x_single(data)
+        repeat = MetricCalc(config)._calculate_one_in_x_single(data)
+
+        for name in (
+            "return_values",
+            "conf_int_lower_limit",
+            "conf_int_upper_limit",
+        ):
+            assert result[name].attrs["units"] == "degC"
+            assert result[name].attrs["long_name"] == "Daily maximum temperature"
+            np.testing.assert_array_equal(result[name].values, repeat[name].values)
+
     def test_add_dummy_time_with_time_delta(self):
         """Test add_dummy_time_to_wl with time_delta dimension."""
         # Create data with time_delta dimension (warming level data)
```

### ACM #424

```diff
diff --git a/app/internship/components/AdminApplicationDetailDrawer.jsx b/app/internship/components/AdminApplicationDetailDrawer.jsx
index 9424cc3..bc08513 100644
--- a/app/internship/components/AdminApplicationDetailDrawer.jsx
+++ b/app/internship/components/AdminApplicationDetailDrawer.jsx
@@ -1,6 +1,7 @@
 "use client";
 
 import StatusUpdateDropdown from "./StatusUpdateDropdown";
+import sortApplicationResponses from "@/lib/sortApplicationResponses";
 import "@/components/Internship/OfficerDashboard.scss";
 
 const CHOICE_FIELDS = [
@@ -31,7 +32,7 @@ const CHOICE_FIELDS = [
 export default function AdminApplicationDetailDrawer({ application, committees, onClose, onApplicationChanged }) {
   if (!application) return null;
 
-  const committeeLookup = new Map(committees.map((c) => [c.id ?? c._id, c.displayName ?? c.name]));
+  const committeeLookup = new Map(committees.map((c) => [c.id ?? c._id, c]));
 
   const choices = CHOICE_FIELDS
     .map((choice) => ({ ...choice, committeeId: application[choice.committeeField] }))
@@ -99,10 +100,14 @@ export default function AdminApplicationDetailDrawer({ application, committees,
         </section>
 
         {choices.map((choice) => {
-          const responses = Array.isArray(application[choice.responsesField])
-            ? application[choice.responsesField]
-            : [];
-          const committeeName = committeeLookup.get(choice.committeeId) ?? choice.committeeId;
+          const committee = committeeLookup.get(choice.committeeId);
+          const responses = sortApplicationResponses(
+            Array.isArray(application[choice.responsesField])
+              ? application[choice.responsesField]
+              : [],
+            committee?.customQuestions,
+          );
+          const committeeName = committee?.displayName ?? committee?.name ?? choice.committeeId;
 
           return (
             <section key={choice.rank} className="application-detail-drawer__section">
diff --git a/app/internship/components/ApplicationDetailDrawer.jsx b/app/internship/components/ApplicationDetailDrawer.jsx
index 6808b62..a32595f 100644
--- a/app/internship/components/ApplicationDetailDrawer.jsx
+++ b/app/internship/components/ApplicationDetailDrawer.jsx
@@ -1,12 +1,20 @@
 "use client";
 
 import StatusUpdateDropdown from "./StatusUpdateDropdown";
+import sortApplicationResponses from "@/lib/sortApplicationResponses";
 
 const CHOICE_RANK_LABELS = { 1: "1st Choice", 2: "2nd Choice", 3: "3rd Choice" };
 
-export default function ApplicationDetailDrawer({ application, onClose, onApplicationChanged }) {
+export default function ApplicationDetailDrawer({
+  application,
+  customQuestions,
+  onClose,
+  onApplicationChanged,
+}) {
   if (!application) return null;
 
+  const orderedResponses = sortApplicationResponses(application.myResponses, customQuestions);
+
   return (
     <div className="application-detail-drawer__overlay" onClick={onClose}>
       <div
@@ -82,11 +90,11 @@ export default function ApplicationDetailDrawer({ application, onClose, onApplic
 
         <section className="application-detail-drawer__section">
           <h4>Committee Responses</h4>
-          {application.myResponses.length === 0 ? (
+          {orderedResponses.length === 0 ? (
             <p className="application-detail-drawer__empty">No responses submitted.</p>
           ) : (
             <dl className="application-detail-drawer__responses">
-              {application.myResponses.map((response) => (
+              {orderedResponses.map((response) => (
                 <div key={response.questionKey}>
                   <dt>{response.question}</dt>
                   <dd>{response.answer}</dd>
diff --git a/components/Internship/OfficerDashboard.jsx b/components/Internship/OfficerDashboard.jsx
index be87904..2fa8a90 100644
--- a/components/Internship/OfficerDashboard.jsx
+++ b/components/Internship/OfficerDashboard.jsx
@@ -507,6 +507,7 @@ export default function OfficerDashboard() {
 
       <ApplicationDetailDrawer
         application={selectedApplication}
+        customQuestions={myCommittee?.customQuestions}
         onClose={() => setSelectedApplicationId(null)}
         onApplicationChanged={handleApplicationChanged}
       />
diff --git a/lib/sortApplicationResponses.js b/lib/sortApplicationResponses.js
new file mode 100644
index 0000000..040a648
--- /dev/null
+++ b/lib/sortApplicationResponses.js
@@ -0,0 +1,20 @@
+// Officer and admin application pop-ups render stored responses in save order.
+// Applicants see committee questions sorted by `order`, and answers are appended
+// as each question is filled in, so save order often does not match the form.
+export default function sortApplicationResponses(responses, customQuestions) {
+  if (!Array.isArray(responses) || responses.length === 0) return [];
+
+  const questions = Array.isArray(customQuestions) ? [...customQuestions] : [];
+  questions.sort((a, b) => (a.order ?? 0) - (b.order ?? 0));
+  const indexByKey = new Map(questions.map((question, index) => [question.questionKey, index]));
+
+  return [...responses].sort((left, right) => {
+    const leftIndex = indexByKey.has(left.questionKey)
+      ? indexByKey.get(left.questionKey)
+      : Number.POSITIVE_INFINITY;
+    const rightIndex = indexByKey.has(right.questionKey)
+      ? indexByKey.get(right.questionKey)
+      : Number.POSITIVE_INFINITY;
+    return leftIndex - rightIndex;
+  });
+}
diff --git a/tests/sort-application-responses.tests.js b/tests/sort-application-responses.tests.js
new file mode 100644
index 0000000..ba0485f
--- /dev/null
+++ b/tests/sort-application-responses.tests.js
@@ -0,0 +1,105 @@
+import sortApplicationResponses from "@/lib/sortApplicationResponses";
+
+const QUESTIONS = [
+  { questionKey: "why_hack", questionText: "Why do you want to join Hack?", order: 0 },
+  { questionKey: "experience", questionText: "Describe a project you built.", order: 1 },
+  { questionKey: "availability", questionText: "How many hours can you commit?", order: 2 },
+];
+
+describe("sortApplicationResponses", () => {
+  test("orders stored answers to match the committee question order", () => {
+    const storedOutOfOrder = [
+      { questionKey: "availability", question: "How many hours can you commit?", answer: "8 hours" },
+      { questionKey: "why_hack", question: "Why do you want to join Hack?", answer: "I like building tools." },
+      { questionKey: "experience", question: "Describe a project you built.", answer: "A class scheduler." },
+    ];
+
+    expect(sortApplicationResponses(storedOutOfOrder, QUESTIONS).map((response) => response.questionKey)).toEqual([
+      "why_hack",
+      "experience",
+      "availability",
+    ]);
+  });
+
+  test("uses the question order field rather than array position", () => {
+    const questionsOutOfArrayOrder = [
+      { questionKey: "availability", questionText: "How many hours can you commit?", order: 2 },
+      { questionKey: "why_hack", questionText: "Why do you want to join Hack?", order: 0 },
+      { questionKey: "experience", questionText: "Describe a project you built.", order: 1 },
+    ];
+    const stored = [
+      { questionKey: "experience", question: "Describe a project you built.", answer: "A class scheduler." },
+      { questionKey: "availability", question: "How many hours can you commit?", answer: "8 hours" },
+      { questionKey: "why_hack", question: "Why do you want to join Hack?", answer: "I like building tools." },
+    ];
+
+    expect(sortApplicationResponses(stored, questionsOutOfArrayOrder).map((response) => response.questionKey)).toEqual([
+      "why_hack",
+      "experience",
+      "availability",
+    ]);
+  });
+
+  test("keeps unknown question keys after known committee questions", () => {
+    const stored = [
+      { questionKey: "legacy", question: "Old question", answer: "kept" },
+      { questionKey: "why_hack", question: "Why do you want to join Hack?", answer: "I like building tools." },
+    ];
+
+    expect(sortApplicationResponses(stored, QUESTIONS).map((response) => response.questionKey)).toEqual([
+      "why_hack",
+      "legacy",
+    ]);
+  });
+
+  test("returns an empty list when there are no responses", () => {
+    expect(sortApplicationResponses([], QUESTIONS)).toEqual([]);
+    expect(sortApplicationResponses(null, QUESTIONS)).toEqual([]);
+  });
+
+  test("matches by questionKey and keeps each answer with its question", () => {
+    const stored = [
+      { questionKey: "availability", question: "Hours?", answer: "8 hours" },
+      { questionKey: "why_hack", question: "Why Hack?", answer: "I like building tools." },
+      { questionKey: "experience", question: "Project?", answer: "A class scheduler." },
+    ];
+
+    expect(sortApplicationResponses(stored, QUESTIONS)).toEqual([
+      { questionKey: "why_hack", question: "Why Hack?", answer: "I like building tools." },
+      { questionKey: "experience", question: "Project?", answer: "A class scheduler." },
+      { questionKey: "availability", question: "Hours?", answer: "8 hours" },
+    ]);
+  });
+
+  test("keeps stored order when committee questions are missing", () => {
+    const stored = [
+      { questionKey: "availability", question: "How many hours can you commit?", answer: "8 hours" },
+      { questionKey: "why_hack", question: "Why do you want to join Hack?", answer: "I like building tools." },
+    ];
+
+    expect(sortApplicationResponses(stored, undefined).map((response) => response.questionKey)).toEqual([
+      "availability",
+      "why_hack",
+    ]);
+    expect(sortApplicationResponses(stored, []).map((response) => response.questionKey)).toEqual([
+      "availability",
+      "why_hack",
+    ]);
+  });
+
+  test("keeps historical questions after current ones and preserves their stored order", () => {
+    const stored = [
+      { questionKey: "legacy_b", question: "Old question B", answer: "second leftover" },
+      { questionKey: "availability", question: "How many hours can you commit?", answer: "8 hours" },
+      { questionKey: "legacy_a", question: "Old question A", answer: "first leftover" },
+      { questionKey: "why_hack", question: "Why do you want to join Hack?", answer: "I like building tools." },
+    ];
+
+    expect(sortApplicationResponses(stored, QUESTIONS).map((response) => response.questionKey)).toEqual([
+      "why_hack",
+      "availability",
+      "legacy_b",
+      "legacy_a",
+    ]);
+  });
+});
```

### ACM #433

```diff
diff --git a/tests/e2e/specs/officer-create-event.plan.md b/tests/e2e/specs/officer-create-event.plan.md
new file mode 100644
index 0000000..6fe2d88
--- /dev/null
+++ b/tests/e2e/specs/officer-create-event.plan.md
@@ -0,0 +1,38 @@
+# Officer Creates an Event Test Plan
+
+## Application Overview
+
+A Hack officer can create an event from the `/events` page using the Create Event form. After the event is saved, a member can open `/events`, see that event, and RSVP.
+
+This plan covers the officer-create path. It does not use `testData.createEvent()`, because the point of the test is the UI form.
+
+## Test Scenarios
+
+### 1. Officer creates an event a member can RSVP to
+
+**Seed:** `tests/e2e/officer.seed.spec.ts`
+
+Use a unique event title, the Hack committee, and a start/end time in the future so the event is upcoming and RSVP is open. Fill the other required form fields (location, check-in code, points, description) with synthetic values.
+
+The officer and member sessions must not share cookies. After the officer creates the event, log in as the member in the same page by replacing the `token` cookie.
+
+The steps form one journey, so they are one test. Each numbered step is a `test.step`.
+
+#### 1.1. officer-creates-event-member-rsvps
+
+**File:** `tests/e2e/events/officer-create-event.spec.ts`
+
+**Steps:**
+  1. Log in as the Hack officer and open `/events`.
+    - expect: The Add event button is visible.
+  2. Open the Create Event form, fill a unique title, Hack committee, a future date, and the other required fields, then submit.
+    - expect: The form closes.
+    - expect: The new event title is visible on `/events`.
+  3. Log in as the member and open `/events`.
+    - expect: The created event is visible.
+    - expect: The created event has an RSVP button.
+  4. Click RSVP on the created event.
+    - expect: Its button changes to Going.
+    - expect: The server accepts the RSVP.
+  5. Reload the page.
+    - expect: The created event's button still says Going.
diff --git a/tests/e2e/events/officer-create-event.spec.ts b/tests/e2e/events/officer-create-event.spec.ts
new file mode 100644
index 0000000..68f08fc
--- /dev/null
+++ b/tests/e2e/events/officer-create-event.spec.ts
@@ -0,0 +1,121 @@
+// spec: tests/e2e/specs/officer-create-event.plan.md
+// seed: tests/e2e/officer.seed.spec.ts
+import type { APIRequestContext } from "@playwright/test";
+
+import { test, expect, unique } from "../support/fixtures";
+import { tokenFor } from "../support/auth";
+
+function pad(value: number) {
+  return String(value).padStart(2, "0");
+}
+
+function formatDateInput(date: Date) {
+  return `${pad(date.getMonth() + 1)}/${pad(date.getDate())}/${date.getFullYear()}`;
+}
+
+async function findEventByTitle(
+  api: APIRequestContext,
+  title: string,
+): Promise<{ uuid: string; title: string } | undefined> {
+  const listed = await api.get("/app/api/v1/event?limit=200", {
+    headers: { Authorization: `Bearer ${tokenFor("admin")}` },
+  });
+  expect(listed.ok(), `event list failed (${listed.status()})`).toBe(true);
+  const body = await listed.json();
+  return (body.events ?? []).find((event: { title: string; uuid: string }) => event.title === title);
+}
+
+test.describe("Officer creates an event", () => {
+  test("officer-creates-event-member-rsvps", async ({ page, loginAs, playwright, baseURL }) => {
+    const title = unique("Officer create");
+    const start = new Date(Date.now() + 26 * 60 * 60 * 1000);
+    start.setMinutes(0, 0, 0);
+    const end = new Date(start.getTime() + 60 * 60 * 1000);
+    const attendanceCode = unique("code").replace(/\s/g, "-");
+    let createdUuid: string | undefined;
+
+    const api = await playwright.request.newContext({ baseURL });
+
+    try {
+      await test.step("officer opens the events page", async () => {
+        await loginAs("officer");
+        await page.goto("/events");
+        await expect(page.getByRole("button", { name: "+ Add event" })).toBeVisible();
+      });
+
+      await test.step("officer creates a future Hack event through the form", async () => {
+        await page.getByRole("button", { name: "+ Add event" }).click();
+        await expect(page.getByRole("heading", { name: "Create Event" })).toBeVisible();
+
+        await page.locator('input[name="title"]').fill(title);
+        await page.locator('select[name="committee"]').selectOption("Hack");
+
+        const dateInputs = page.locator("input.date-picker");
+        await dateInputs.nth(0).click();
+        await dateInputs.nth(0).fill(formatDateInput(start));
+        await dateInputs.nth(0).press("Enter");
+        await page.locator('input[name="startTime"]').fill(`${pad(start.getHours())}:${pad(start.getMinutes())}`);
+
+        await dateInputs.nth(1).click();
+        await dateInputs.nth(1).fill(formatDateInput(end));
+        await dateInputs.nth(1).press("Enter");
+        await page.locator('input[name="endTime"]').fill(`${pad(end.getHours())}:${pad(end.getMinutes())}`);
+
+        await page.locator('input[name="location"]').fill("Boelter 3400");
+        await page.locator('input[name="attendanceCode"]').fill(attendanceCode);
+        await page.locator('input[name="attendancePoints"]').fill("10");
+        await page.locator('textarea[name="description"]').fill("Synthetic e2e event created by a Hack officer.");
+
+        await page.getByRole("button", { name: "Create Event", exact: true }).click();
+        await expect(page.getByRole("heading", { name: "Create Event" })).toHaveCount(0);
+        await expect(page.getByRole("heading", { name: title, exact: true })).toBeVisible();
+
+        const created = await findEventByTitle(api, title);
+        createdUuid = created?.uuid;
+        expect(createdUuid).toBeTruthy();
+      });
+
+      await test.step("member sees the event and RSVPs", async () => {
+        await page.context().clearCookies();
+        await loginAs("member");
+        await page.goto("/events");
+
+        const card = page.getByRole("article").filter({
+          has: page.getByRole("heading", { name: title, exact: true }),
+        });
+        const rsvpButton = card.getByRole("button", { name: "RSVP", exact: true });
+        const goingButton = card.getByRole("button", { name: "Going", exact: true });
+
+        await expect(card).toBeVisible();
+        await expect(rsvpButton).toBeVisible();
+
+        const saved = page.waitForResponse(
+          (response) =>
+            response.request().method() === "POST"
+            && (response.request().postData() ?? "").includes(createdUuid as string),
+        );
+        await rsvpButton.click();
+        await expect(goingButton).toBeVisible();
+        expect((await saved).ok()).toBe(true);
+
+        await page.reload();
+        await expect(goingButton).toBeVisible();
+      });
+    } finally {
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
+      }
+    }
+  });
+});
```

### CDL #792

```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index ed0c1ed..93c59ac 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -1,5 +1,8 @@
 # dmptool-utils CHANGELOG
 
+## Unreleased
+- Fixed `SQL_NARRATIVE_CUSTOM_SECTIONS` so custom questions in custom sections join on `versionedCustomSections.customSectionId`. Apollo stores the unversioned `customSections.id` in `versionedCustomQuestions.versionedSectionId`. The answers join still uses `versionedCustomSections.id`, matching the `answers.versionedCustomSectionId` foreign key.
+
 ## v2.3.0
 - Added `loadTemplateNarrative(rdsConnectionParams, versionedTemplateId)` to load a blank published Template (no Plan or answers) with its owner, sections and questions. Questions include their `requirementText`, `guidanceText`, `sampleText`, `useSampleTextAsDefault`, `required` and question `json` (e.g. the options for option based questions). Used by the dmptool-narrative-generator to download funder templates from the Funder Requirements page
 - Added the `TemplateNarrative`, `TemplateNarrativeSection`, `TemplateNarrativeQuestion` and `TemplateNarrativeOwner` interfaces
diff --git a/src/__tests__/maDMP.spec.ts b/src/__tests__/maDMP.spec.ts
index fc63ca5..66e1404 100644
--- a/src/__tests__/maDMP.spec.ts
+++ b/src/__tests__/maDMP.spec.ts
@@ -730,6 +730,14 @@ describe('planToDMPCommonStandard', () => {
       expect(customCalls).toHaveLength(2);
       customCalls.forEach(c => expect(c[2]).toEqual(['123', '7']));
 
+      const customSectionSql = customCalls
+        .map(c => String(c[1]))
+        .find(sql => sql.includes('versionedCustomSections vcs'));
+      expect(customSectionSql).toBeDefined();
+      expect(customSectionSql).toContain('vcq.versionedSectionId = vcs.customSectionId');
+      expect(customSectionSql).not.toContain('vcq.versionedSectionId = vcs.id');
+      expect(customSectionSql).toContain('a.versionedCustomSectionId = vcs.id');
+
       const firstSection = result?.dmp?.narrative?.template?.section[0];
       const customQuestion = firstSection?.question.find((q: { type: string }) => {
         return q.type === 'CUSTOM'
diff --git a/src/maDMP.ts b/src/maDMP.ts
index 3759795..ac1a1e5 100644
--- a/src/maDMP.ts
+++ b/src/maDMP.ts
@@ -590,7 +590,7 @@ const SQL_NARRATIVE_CUSTOM_SECTIONS = `
       LEFT JOIN versionedCustomQuestions vcq
         ON vcq.versionedTemplateCustomizationId = vtc.id
         AND vcq.versionedSectionType = 'CUSTOM'
-        AND vcq.versionedSectionId = vcs.id
+        AND vcq.versionedSectionId = vcs.customSectionId
         LEFT JOIN answers a
           ON a.versionedCustomSectionId = vcs.id
           AND a.versionedCustomQuestionId = vcq.id
```

---

## Exact unified diffs — held OSPO candidate files

These diffs are not ready to publish. CONTRIBUTING.md requires assignment first. They are included so the candidate records can be reviewed independently.

### GitHub Skills: Introduction to Secret Scanning

```diff
--- /dev/null	2026-12-22 01:20:29
+++ b/src/content/lessons/github-skills-introduction-to-secret-scanning.json	2026-12-22 01:19:17
@@ -0,0 +1,56 @@
+{
+  "name": "GitHub Skills: Introduction to Secret Scanning",
+  "slug": "github-skills-introduction-to-secret-scanning",
+  "keepStatus": "keepCandidate",
+  "description": "A GitHub Skills exercise on finding exposed credentials, enabling secret scanning, and turning on push protection.",
+  "url": "https://github.com/skills/introduction-to-secret-scanning",
+  "repoUrl": "https://github.com/skills/introduction-to-secret-scanning",
+  "domain": "General Open Source",
+  "topic": "Security",
+  "subTopic": "Security",
+  "educationalLevel": "Intermediate",
+  "learningResourceType": "lab",
+  "author": "GitHub",
+  "provider": "GitHub",
+  "license": "https://opensource.org/license/mit",
+  "timeRequired": "",
+  "inLanguage": [
+    "en"
+  ],
+  "keywords": [
+    "secret scanning",
+    "credentials",
+    "push protection",
+    "github",
+    "security"
+  ],
+  "prerequisiteNotes": "A GitHub account is required. GitHub recommends completing Introduction to GitHub first. Use a public exercise repository to avoid private-repository Actions usage.",
+  "learningObjectives": "After this resource, the learner should be able to:\n- Enable secret protection on a repository.\n- Identify secrets stored in a repository.\n- Enable push protection so new secrets are blocked.",
+  "ospoRelevance": "",
+  "abstract": "GitHub Skills exercise, also titled Introduction to secret protection. Learners enable secret protection, find credentials already stored in a repository, turn on push protection, and stop new secrets from being committed. GitHub describes it as taking less than 15 minutes. This is practice for the exposed-credential part of maintainer security response. It does not cover rotating a leaked secret, writing an incident note, or preparing an SBOM.",
+  "dateCreated": "2026-12-22",
+  "creativeWorkStatus": "Active",
+  "audience": "Research Software Engineer / Developer, Researcher, Open Source Maintainer",
+  "roles": [
+    "Maintainer"
+  ],
+  "pathways": [
+    "maintaining"
+  ],
+  "prerequisites": [
+    {
+      "type": "lesson",
+      "value": "github-skills"
+    }
+  ],
+  "competencyRequired": "Git and GitHub basics",
+  "topics": [
+    "Security & Supply Chain"
+  ],
+  "audiences": [
+    "Research Software Engineer / Developer",
+    "Researcher",
+    "Open Source Maintainer"
+  ],
+  "notes": "Unreviewed candidate prepared 2026-12-22. Addresses issue #215 maintainer security response, specifically exposed credentials. Complements github-skills-secure-repository-supply-chain. Do not promote to keep without Education Committee review."
+}
```

### GitHub Skills: Introduction to CodeQL

```diff
--- /dev/null	2026-12-22 01:20:29
+++ b/src/content/lessons/github-skills-introduction-to-codeql.json	2026-12-22 01:19:19
@@ -0,0 +1,56 @@
+{
+  "name": "GitHub Skills: Introduction to CodeQL",
+  "slug": "github-skills-introduction-to-codeql",
+  "keepStatus": "keepCandidate",
+  "description": "A GitHub Skills exercise on enabling code scanning, reviewing alerts, and acting on a typical vulnerability.",
+  "url": "https://github.com/skills/introduction-to-codeql",
+  "repoUrl": "https://github.com/skills/introduction-to-codeql",
+  "domain": "General Open Source",
+  "topic": "Security",
+  "subTopic": "Security",
+  "educationalLevel": "Intermediate",
+  "learningResourceType": "lab",
+  "author": "GitHub",
+  "provider": "GitHub",
+  "license": "https://opensource.org/license/mit",
+  "timeRequired": "",
+  "inLanguage": [
+    "en"
+  ],
+  "keywords": [
+    "code scanning",
+    "codeql",
+    "vulnerabilities",
+    "github",
+    "security"
+  ],
+  "prerequisiteNotes": "A GitHub account is required. GitHub lists Introduction to GitHub as a prerequisite. Use a public exercise repository to avoid private-repository Actions usage.",
+  "learningObjectives": "After this resource, the learner should be able to:\n- Enable code scanning on a repository.\n- Review a code scanning alert.\n- Take action to fix a reported vulnerability.",
+  "ospoRelevance": "",
+  "abstract": "GitHub Skills exercise on enabling CodeQL code scanning, reviewing alerts, and fixing a typical vulnerability such as SQL injection. GitHub describes it as taking less than 30 minutes and names open source maintainers among the audience. This is practice for triaging a security alert. It does not cover dependency advisories, credential rotation, or SBOM preparation.",
+  "dateCreated": "2026-12-22",
+  "creativeWorkStatus": "Active",
+  "audience": "Research Software Engineer / Developer, Open Source Maintainer",
+  "roles": [
+    "Maintainer"
+  ],
+  "pathways": [
+    "maintaining"
+  ],
+  "prerequisites": [
+    {
+      "type": "lesson",
+      "value": "github-skills"
+    }
+  ],
+  "competencyRequired": "Git and GitHub basics",
+  "topics": [
+    "Security & Supply Chain",
+    "Quality, Testing, Review & Automation"
+  ],
+  "audiences": [
+    "Research Software Engineer / Developer",
+    "Open Source Maintainer"
+  ],
+  "notes": "Unreviewed candidate prepared 2026-12-22. Addresses issue #215 maintainer security response, specifically alert triage. Complements openssf-secure-software-labs and github-skills-secure-repository-supply-chain. Do not promote to keep without Education Committee review."
+}
```

### GitHub Skills: Introduction to Repository Management

```diff
--- /dev/null	2026-12-22 01:20:29
+++ b/src/content/lessons/github-skills-introduction-to-repository-management.json	2026-12-22 01:19:21
@@ -0,0 +1,57 @@
+{
+  "name": "GitHub Skills: Introduction to Repository Management",
+  "slug": "github-skills-introduction-to-repository-management",
+  "keepStatus": "keepCandidate",
+  "description": "A GitHub Skills exercise on rulesets, collaborator roles, code owners, and security-update process for a shared repository.",
+  "url": "https://github.com/skills/introduction-to-repository-management",
+  "repoUrl": "https://github.com/skills/introduction-to-repository-management",
+  "domain": "General Open Source",
+  "topic": "Community",
+  "subTopic": "Governance",
+  "educationalLevel": "Intermediate",
+  "learningResourceType": "lab",
+  "author": "GitHub",
+  "provider": "GitHub",
+  "license": "https://opensource.org/license/mit",
+  "timeRequired": "",
+  "inLanguage": [
+    "en"
+  ],
+  "keywords": [
+    "repository management",
+    "rulesets",
+    "code owners",
+    "collaborators",
+    "governance"
+  ],
+  "prerequisiteNotes": "A GitHub account is required. GitHub lists Introduction to GitHub, Communicate using Markdown, and Review pull requests as prerequisites. The exercise takes less than one hour.",
+  "learningObjectives": "After this resource, the learner should be able to:\n- Add a ruleset that restricts repository content.\n- Assign responsibility for parts of the code to named collaborators.\n- Establish ground rules and a process for managing security updates.",
+  "ospoRelevance": "",
+  "abstract": "GitHub Skills exercise in which learners prepare a sample repository so more people can collaborate safely. Steps include rulesets, contributor procedures, code owners, the difference between personal and organization repositories, collaboration ground rules, and a security-update process. GitHub describes it as an overview of many features, not a detailed treatment of any one subject. It gives hands-on practice assigning decision rights. It does not cover maintainer handover or archiving an inactive project.",
+  "dateCreated": "2026-12-22",
+  "creativeWorkStatus": "Active",
+  "audience": "Open Source Maintainer, Project / Program Lead, Research Software Engineer / Developer",
+  "roles": [
+    "Maintainer"
+  ],
+  "pathways": [
+    "maintaining"
+  ],
+  "prerequisites": [
+    {
+      "type": "lesson",
+      "value": "github-skills"
+    }
+  ],
+  "competencyRequired": "GitHub pull requests and Markdown",
+  "topics": [
+    "Community, Governance & Conduct",
+    "Project Planning, Maintenance & Sustainability"
+  ],
+  "audiences": [
+    "Open Source Maintainer",
+    "Project / Program Lead",
+    "Research Software Engineer / Developer"
+  ],
+  "notes": "Unreviewed candidate prepared 2026-12-22. Partial fit for issue #215 governance and stewardship: decision rights and collaboration rules, not handover or archive. Do not promote to keep without Education Committee review."
+}
```

### Digital.gov usability test — held for license confirmation

```diff
--- /dev/null	2026-12-22 01:20:29
+++ b/src/content/lessons/digitalgov-how-to-conduct-a-usability-test.json	2026-12-22 01:19:31
@@ -0,0 +1,53 @@
+{
+  "name": "How to conduct a usability test",
+  "slug": "digitalgov-how-to-conduct-a-usability-test",
+  "keepStatus": "keepCandidate",
+  "description": "A Digital.gov script and question set for watching a participant try tasks, think aloud, and report what failed.",
+  "url": "https://digital.gov/resources/how-conduct-usability-test/",
+  "repoUrl": "",
+  "domain": "General Open Source",
+  "topic": "Documentation",
+  "subTopic": "Usability",
+  "educationalLevel": "Beginner",
+  "learningResourceType": "guide",
+  "author": "Digital.gov",
+  "provider": "U.S. General Services Administration",
+  "license": "",
+  "timeRequired": "PT20M",
+  "inLanguage": [
+    "en"
+  ],
+  "keywords": [
+    "usability testing",
+    "documentation",
+    "user research",
+    "think aloud",
+    "tasks"
+  ],
+  "prerequisiteNotes": "No account required. Pair with a project's install instructions: ask a new user to follow them while thinking aloud, then revise from what fails.",
+  "learningObjectives": "After this resource, the learner should be able to:\n- Run a short usability session with a moderator script.\n- Ask a participant to complete tasks and think aloud.\n- Record what failed and use that evidence to revise instructions.",
+  "ospoRelevance": "",
+  "abstract": "Digital.gov provides a usability-test model with a script and example questions for introductions, warm-up, set-up, task completion, follow-up, and wrap-up. The participant shares a screen and tries tasks while thinking aloud. The page is written for government websites; the same method can be used on install instructions. Duration is a curator estimate for reading the script, not for running a full study. License needs a curator check: this is U.S. government material on Digital.gov, and the catalog license field is empty until that check is done.",
+  "dateCreated": "2026-12-22",
+  "creativeWorkStatus": "Active",
+  "audience": "Librarian / Information Professional, Research Software Engineer / Developer, Researcher",
+  "roles": [
+    "Contributor",
+    "Maintainer"
+  ],
+  "pathways": [
+    "contributing",
+    "maintaining"
+  ],
+  "prerequisites": [],
+  "competencyRequired": "None beyond reading the script",
+  "topics": [
+    "Documentation & Technical Writing"
+  ],
+  "audiences": [
+    "Librarian / Information Professional",
+    "Research Software Engineer / Developer",
+    "Researcher"
+  ],
+  "notes": "Unreviewed candidate prepared 2026-12-22. Addresses issue #215 documentation usability testing. The resource is a method guide, not a software-docs lesson. Confirm license before any PR. Do not promote to keep without Education Committee review."
+}
```
