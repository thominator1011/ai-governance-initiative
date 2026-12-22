# Workstream B UCLA sprint — centralized review dashboard

Date: 2026-12-22  
Prepared for: Thomas Liu  
Publication: **none**. No new pull requests, comments, issues, emails, or other public communications were sent in this pass.

Status words stay separate:

- **Verified** — reproduced or checked locally or from public GitHub/HTTP evidence.
- **Submitted** — already public from earlier work.
- **Approved** — a maintainer review approval.
- **Merged** — in the default branch.
- **Deployed** — live in a production or published system.

NERSC remains on hold. Prior submissions in `execution/SUBMISSION_LOG.md` were not changed.

## Immediate priority

1. Keep climakitae PR #845 unchanged. Both maintainers have approved it. Answer Calvin and Neil only after Thomas reviews the drafts below.
2. Hold the separate #848 patch until #845 is through remaining review, unless maintainers ask for it sooner.
3. UCLA / UC OSPO education work waits on an issue comment and assignment. Do not open a catalog PR first.
4. ACM #424 is the strongest student-facing patch in this sprint. #433 is a tested e2e packet that depends on unmerged `feat/testing`. #425 still needs a backend change.
5. CDL #792 has a verified question-join defect. The suggested answer-join change is **not** supported by the schema. #103 could not be inspected.

## Status board

| Item | Verified | Submitted | Approved | Merged | Deployed | Next human step |
| --- | --- | --- | --- | --- | --- | --- |
| climakitae #845 | Yes. Head `10134a41`. Open. | Yes, 2026-12-20 | Yes. Neil 2026-12-21; Calvin 2026-12-22 | No | No | Review draft replies. Do not push. |
| climakitae #848 | Yes. Derived-variable units inherit input attrs. | No | No | No | No | Review unpublished patch. Keep separate from #845. |
| UC OSPO education #215 | Yes. Catalog inventory and URL checks. | No | No | No | No | Comment on #215 and wait for assignment. |
| ACM membership-portal-ui #424 | Yes. Unpatched officer pop-up followed save order; patched officer and admin pop-ups matched form order. | No | No | No | No | Review patch and PR text. |
| ACM #433 | Yes. Officer-create-event Playwright test passed 3/3 repeats and 7/7 full e2e. Depends on draft PR #423. | No | No | No | No | Review packet. Target `feat/testing`. |
| ACM #425 | Yes. Needs backend enum + UI. | No | No | No | No | Hold. |
| CDL dmptool-doc #792 | Yes. Question join defect reproduced. | No | No | No | No | Review vcq-only patch. Do not apply both suggested joins. |
| CDL works-matching #103 | Repo and issue return 404. | No | No | No | No | Stop unless access appears. |
| Discovery follow-ups | Ranked in `discovery/DISCOVERY.md` | No | No | No | No | Optional next sprint. |

## Phase 1 — climakitae PR #845

Public PR: https://github.com/cal-adapt/climakitae/pull/845  
Head: `10134a415d19f2998ae17804d2c20b0402f2f553`  
Recorded base: `ce9a15ed`  
Current `main`: `99ff126` (2026-12-20, “pinning xsdba version”). One commit ahead; PR files remain `metric_calc.py` and `test_metric_one_in_x.py`.  
Mergeable: yes. Merge state: blocked. Review decision: APPROVED.

Reviews:

- `neilSchroeder` APPROVED 2026-12-21
- `claalmve` COMMENTED 2026-12-22, then APPROVED 2026-12-22

Unresolved review thread on `metric_calc.py`:

> How come `units` are not carried over for return values? I know the same `units` attribute persist elsewhere on the data object, but I'm curious why not have it explicitly listed here as well.

Neil’s unanswered question:

> Out of curiosity, what brought you to `climakitae`?

Checks: only `docs-coverage-check` ran, and it failed because the workflow could not comment (`addComment` permission). The log said public modules were covered and the check is report-only. Lint/test workflows did not run on this first-time-contributor head.

### Can input units be copied onto the return-value coordinate?

On the supported single-variable path, yes, if the input DataArray already has `units`. The return-value coordinate is a threshold in the same physical quantity as the input. Missing input units cannot be invented.

It is not reliably safe as a silent copy in every internal path:

- The public validator currently rejects multi-variable `one_in_x`.
- An internal Dataset path still exists. A hypothetical merge after stamping per-variable units kept the first variable’s units (`degC`) even when the second variable used `mm`.
- PR #845 tests currently assert that return-value coordinates omit `units`.

A patch on #845 is not warranted now. Both maintainers approved the current head. A new commit would likely dismiss those approvals. Answer Calvin; do not push.

### Draft reply to Calvin — DO NOT POST

```markdown
The return-value coordinate is a threshold in the same physical quantity as the input variable, so its units would be the input units, not `year`.

I left `units` off that coordinate in this pull request for two reasons. First, the public `one_in_x` path is currently single-variable, but the processor still has an internal Dataset merge path. If two variables were ever combined after stamping per-variable units, xarray can keep the first variable’s units and silently mislabel the second. Second, some inputs have no `units` attribute, and I did not want to invent one.

On the supported single-variable path, copying `data.attrs["units"]` onto the return-value coordinate is feasible when that attribute is present. The current tests assert that the return-value coordinate omits `units`. I did not change this approved pull request. If you want the coordinate to carry input units, I can prepare a small follow-up that copies units only on the single-variable path and leaves the coordinate unlabeled when the input has no units.

Assisted-by: Grok 4.7 / Cursor
```

### Draft reply to Neil — DO NOT POST

```markdown
I found Climakitae while looking through open-source UC-affiliated projects and opportunities to improve the reliability and interpretability of scientific decision-support systems. I had not used the package before this contribution.

Assisted-by: Grok 4.7 / Cursor
```

Do not invent a prior usage history, a Cal-Adapt role, or a UCLA appointment.

## Phase 1 — climakitae issue #848

Issue: https://github.com/cal-adapt/climakitae/issues/848  
Author: Calvin Chen, 2026-12-22. Unassigned. No comments. No overlapping PR.

The title says `return_values` / `return_probabilities`. The body and snippet are return-values mode, which produces `return_periods` and `return_probabilities`.

This is output-variable metadata, not the `one_in_x` coordinate metadata in #845.

Unpatched `main` `99ff126`: `return_periods` and `return_probabilities` inherit `units=degC` and `long_name=Daily maximum temperature`. `p_values` inherit those attrs too.

Local patch, unpublished, against `99ff126`:

- File: `execution/workstream-b-sprint-ucla/climakitae/848.patch`
- Return-values mode relabels period variables to `units=year`, `long_name=return period`
- Probability variables to `units=1`, `long_name=return probability`
- `p_values` to `units=1`, `long_name=goodness-of-fit p-value`
- Return-period mode still keeps input units on `return_values`

Tests run on the patched tree:

```text
pytest tests/new_core/processors/test_metric_one_in_x.py
91 passed, 26 warnings in 45.51s
black --check climakitae/new_core/processors/metric_calc.py tests/new_core/processors/test_metric_one_in_x.py
All done
```

`isort` was not re-run in this continuation. An earlier check found a pre-existing import-wrap failure on unpatched `main`; do not “fix” unrelated imports in this patch.

Keep #848 separate from #845.

### Draft PR text for #848 — DO NOT PUBLISH

```markdown
## Summary of changes and related issue
Fixes #848. In return-values mode, `apply_ufunc` keeps the input variable attributes, so `return_periods` and `return_probabilities` inherited the source units and long name. This change labels return periods in years and return probabilities as dimensionless. Goodness-of-fit p-values are labeled the same way. Return-period mode still leaves `return_values` in the input units.

## Testing
- [ ] Unit tests written for new/modified code
`pytest tests/new_core/processors/test_metric_one_in_x.py` — 91 passed locally on 2026-12-22.

The full suite and notebook checks were not run.

## AI assistance
This change was prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). I reviewed the reproduction, the patch, and the targeted tests.

Assisted-by: Grok 4.7 / Cursor
```

Thomas must tick the template boxes himself.

## Phase 2 — UC OSPO education

Repo: https://github.com/UC-OSPO-Network/education  
Issue: https://github.com/UC-OSPO-Network/education/issues/215  
Clone: `06587e0`, 2026-12-13, Tim Dennis. No open PRs.

Affiliation: https://ucospo.net/los-angeles/ says the UCLA OSPO is based at the UCLA Library Data Science Center and that UCLA leads the network’s education and workforce development activities. The DSC location URL on that page returned 404 on 2026-12-22. Public affiliation wording needs a human check before any bio line.

CONTRIBUTING.md: comment on an issue and wait for assignment before a PR.

Catalog: 81 JSON records; 41 `keep`; 17 `keepCandidate`; 58 active. Live site reports 58 curated resources. `keepCandidate` is not an adopted module.

Issue #215 lists seven practice gaps and says they are gaps in what was reviewed, not proof that no resource exists. Item 4 is partly stale because `research-software-citable-discoverable` is already `keep`.

Independent `validate-lessons` run on 2026-12-22: 7 scoped candidates, 0 blocking errors, 0 warnings. Full Astro CI was not run.

Unreviewed candidate records are in `ospo/packets/proposed-json/`. First batch, if a maintainer wants catalog candidates:

1. GitHub Skills: Introduction to Secret Scanning
2. GitHub Skills: Introduction to CodeQL
3. GitHub Skills: Introduction to Repository Management

Second batch, after license/fit review: Choose a License, W3C Easy Checks, Digital.gov usability test, Section508.gov PDFs. The last two still have empty license fields.

The original exercise on checking AI-generated research software is in `ospo/packets/drafts/`. Do not catalog it. The education repo is a pointer catalog and requires a reachable lesson URL.

Do not add unsolicited material to `oss-license-workshop` or `research-software-citable-discoverable`.

### Draft #215 comment — DO NOT POST

Use the draft in `ospo/packets/drafts/draft-pr-education-catalog-candidates.md`. Thomas must rewrite it.

## Phase 3 — ACM membership portal

UI `main`: `89dd829` (2026-12-01). Last push 2026-12-04.  
Issues #424, #433, and #425 are open, unassigned, and have no comments.

README: develop through Docker; do not `npm install` locally. Tests: `npm test`.

Synthetic data only. No production admin systems and no real student records were used.

### #424 — out-of-order questions

Verified cause: the applicant form displays questions sorted by `order`, but `handleAnswerChange` appends answers in fill order. Officer and admin drawers render the stored array as saved.

Reproduction with synthetic fill order:

```text
displayed_form_order ['why_hack', 'experience', 'availability']
stored_officer_order_unpatched ['availability', 'why_hack', 'experience']
```

Unpublished patch: `acm/424.patch`  
Worktree: `acm/worktrees/issue-424` on `origin/main` `89dd829`

Tests:

- Targeted Jest on the 424 worktree: 4 suites, 16 tests passed.
- ESLint on changed files: exit 0.
- Full `npm test`: 16 tests passed; `tests/control-panel-delete-permissions.tests.jsx` failed to load `reducers/events`. That failure also occurs on unpatched `origin/main` in this environment.

Throwaway stack browser check on 2026-12-22, synthetic data only, `http://localhost:8100`:

- Applicant form order: Why Hack, project, hours
- Stored responses: hours, Why Hack, project
- Unpatched officer pop-up: hours, Why Hack, project
- Patched officer pop-up: Why Hack, project, hours
- Patched admin pop-up: Why Hack, project, hours

### Draft PR text for #424 — DO NOT PUBLISH

```markdown
## Description
Officer and admin application pop-ups showed committee answers in the order they were saved. Applicants see questions sorted by the committee `order` field, and answers are appended as each question is filled in, so the review pop-up often did not match the form. This change sorts stored responses to the committee question order in both drawers.

## Related Issue
Resolves #424

## How Has This Been Tested?
- [ ] Manual tests
- [ ] Responsive View

Local Jest: targeted suites 16 passed. Full `npm test` in this environment: 16 tests passed; `tests/control-panel-delete-permissions.tests.jsx` failed to load `reducers/events`, including on unpatched `main`. Throwaway-stack browser check with synthetic data: unpatched officer pop-up followed save order; patched officer and admin pop-ups matched the applicant form.

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). Synthetic question keys and answers only.

Assisted-by: Grok 4.7 / Cursor
```

Thomas must tick the template boxes himself.

### #433 — officer create-event e2e

Unpublished packet on `packet/issue-433-e2e` at `f4b7556` (`feat/testing`). Draft PR #423 provides the Playwright stack and a member RSVP test. It does not cover officer event creation. Draft PR #437 covers member check-in. PR #426 adds a unit/component workflow.

Independent re-run on 2026-12-22 against the throwaway stack:

```text
npx playwright test tests/e2e/events/officer-create-event.spec.ts --repeat-each=3
3 passed

npm run test:e2e
7 passed
```

`main` does not contain the e2e harness. Any PR should target `feat/testing`. Packet: `acm/packets/issue-433.md`.

### #425 — multi-select custom questions

Hold. Backend `CustomQuestionSchema.questionType` enum is `short_text | long_text | multiple_choice`. A frontend-only multi-select would not survive committee save or application validation. This needs a coordinated UI and backend change.

## Phase 4 — California Digital Library

### #103

https://github.com/CDLUC3/dmptool-works-matching/issues/103  
`gh api` repo and issue: 404. Clone: repository not found. Issue text was not invented. No matching or ranking measurements were run. A historical public copy at `jdddog/dmptool-works-matching` is not current CDLUC3 source.

### #792

Issue: https://github.com/CDLUC3/dmptool-doc/issues/792  
Author: jupiter007, 2026-12-19. Open. No comments. No assignees. No overlapping dmptool-utils PR except Renovate.

`dmptool-doc` is the ticket tracker. Code belongs in `dmptool-utils`. Task tickets should be created by internal CDL members; this is already filed as a bug report.

Verified identifier semantics:

- `snapshotCustomizationChildren` stores `versionedSectionId: question.sectionId`. For custom-section questions that is unversioned `customSections.id`.
- Current SQL joins `vcq.versionedSectionId = vcs.id`. That matches only when the two IDs happen to be equal.
- Schema: `answers.versionedCustomSectionId` references `versionedCustomSections(id)`, the versioned ID.
- `answers.versionedCustomQuestionId` references `versionedCustomQuestions(id)`. Plan service exposes `customQuestionId: q.id`, the versioned question PK.
- Current plan-authoring UI sends `versionedCustomSectionId: section.customSectionId`. That write path disagrees with the foreign key. It was not patched here.

SQLite fixture, versioned section id 90 vs unversioned 10:

- Current SQL: questions missing, answers missing
- Author’s both-join change, with answers stored as versioned IDs: questions present, answers missing
- Question-join-only change, with answers stored as versioned IDs: questions present, answers present
- Unversioned answer insert fails when the foreign key is enforced

Therefore the suggested answer-join change to `vcs.customSectionId` is not applied.

Unpublished patch against `dmptool-utils` `2ef3a0d`: `cdl/792.patch`

Tests:

```text
npm test -- --testPathPatterns=maDMP.spec
19 passed

npm test
11 suites, 222 passed
```

No production DMP Tool system or real plan data was used. Downstream PDF/DOCX rendering was not run.

### Draft PR text for #792 — DO NOT PUBLISH

```markdown
## Description
Fixes the custom-section question join in `SQL_NARRATIVE_CUSTOM_SECTIONS`. Apollo stores the unversioned `customSections.id` in `versionedCustomQuestions.versionedSectionId`, so joining on `versionedCustomSections.id` drops custom questions after republish. The answers join still uses `versionedCustomSections.id`, matching the `answers.versionedCustomSectionId` foreign key.

Related ticket: CDLUC3/dmptool-doc#792

## How Has This Been Tested?
Local synthetic SQLite fixture with versioned and unversioned IDs that differ. `npm test`: 11 suites, 222 passed.

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor).

Assisted-by: Grok 4.7 / Cursor
```

Do not check the self-review box for Thomas.

## Phase 5 — additional discovery

Full notes: `discovery/DISCOVERY.md`

Strongest remaining UCLA institutional leads, not patched in this pass:

1. `ucla-imls-open-sci/carpentries-workbench-checker` — UCLA Library IMLS; contribution guide; local tests.
2. `UC-OSPO-Network/ucospo.net` #433 — live `robots.txt` still lists `http://localhost:3000/sitemap.xml`. `AGENTS.md` says agents must not open issues, PRs, or comments.
3. `ucla-imls-open-sci/lc-authoring-open-science` — remaining lesson defects after the 2026-12-18 editorial merge.

Held: rclone-intro, ACM agent-arena-starter (no license or contribution guide), FAIRStation roadmap work, lab paper repos.

## Remaining human-review requirements

1. Read every draft reply and PR body. Rewrite public wording.
2. Do not check personal-review or template attestations until you have actually reviewed the work.
3. Approve any public comment or PR before it is posted.
4. Do not push to #845.
5. Keep #848 off #845.
6. For OSPO, comment and wait for assignment.
7. Recheck OSPO URLs and licenses in a browser.
8. Confirm current UCLA Data Science Center wording before using it publicly.
9. For ACM, review the throwaway-stack screenshots and decide whether Step 4 review and CSV export should use the same sort. Template boxes stay unchecked until you have reviewed the work.
10. For CDL, confirm with maintainers if they have production evidence that answers store unversioned IDs. Until then, keep the answer join on `vcs.id`.

## Anticipated review timeline

- climakitae #845: already approved; merge depends on maintainers. Winter timing is unknown. Do not ping.
- climakitae #848: new issue from an active maintainer. A separate PR after #845 is the safer sequence.
- OSPO education: assignment gate; committee review of candidates is slower than a code bugfix.
- ACM: last UI push 2026-12-04; issues unassigned since November/December. Review may wait until officers return.
- CDL: ticket filed 2026-12-19 with no reply yet. CDL review is internal-paced.

## Exact diffs

- `climakitae/848.patch`
- `acm/424.patch`
- `acm/packets/issue-433.diff`
- `cdl/792.patch`
- OSPO candidate diffs: `ospo/packets/diffs/`
