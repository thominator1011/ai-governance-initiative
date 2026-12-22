# Packet: CDLUC3/dmptool-doc issue 792

Status: unpublished investigation packet. Nothing has been posted, opened, or emailed.

Prepared for: Thomas Liu (UCLA undergraduate)
Date: 2026-12-22
Issue: https://github.com/CDLUC3/dmptool-doc/issues/792
Title: `[Bug] dmptool-utils - Custom questions in custom sections are missing from the maDMP narrative: wrong join in SQL_NARRATIVE_CUSTOM_SECTIONS`

## Decision

The issue author's suggested two-line SQL change was **not** applied.

A later local review applied only the question-join change, because that identifier is verified and the answers foreign key stores versioned `versionedCustomSections.id`. The answers join remains `a.versionedCustomSectionId = vcs.id`. This is unpublished. Live answer rows were still not inspected.

The custom-question join defect was reproduced locally with synthetic identifiers that differ. The question-side identifier is verified. The UI `addAnswer` write path still disagrees with the foreign key and was not patched.

## Sources inspected

| Repo | Ref inspected | SHA / date |
| --- | --- | --- |
| CDLUC3/dmptool-utils | `main` | `2ef3a0d9f3bf71da40e1f539992d94eea2456049` (2026-11-16) |
| CDLUC3/dmptool-apollo-server | `main` | `8ab22b3ed216eb938e70b2a81e198542c9ed6a5e` (2026-11-16) |
| CDLUC3/dmptool-apollo-server | `development` | `89447aa433b775a9021154719a31c84b84b31181` (2026-12-21) |
| CDLUC3/dmptool-ui | `main` | `cb42ea5504a7e2150cd94a653205ca28b843c0d9` (2026-11-16) |
| CDLUC3/dmptool-ui | `development` | `dc386aa7dac069b163d2541cbc39800029106a95` (2026-12-21) |
| CDLUC3/dmptool-doc | `main` | `9ac51006ae19dd858a863151b5c0f1d924edfb4a` (2026-09-28) |

Production narrative SQL lives in `dmptool-utils` `src/maDMP.ts`. Downloads go through `dmptool-narrative-generator`, which calls `planToDMPCommonStandard`.

Contribution docs read:

- `dmptool-utils/CONTRIBUTING.md`
- `dmptool-utils/.github/PULL_REQUEST_TEMPLATE.md`
- `dmptool-apollo-server/CONTRIBUTING.md`
- `dmptool-apollo-server/AGENTS.md`
- `dmptool-apollo-server/.github/PULL_REQUEST_TEMPLATE.md`
- `dmptool-ui/AGENTS.md`
- `dmptool-narrative-generator/CONTRIBUTING.md`
- `dmptool-doc` has issue templates and a README; no CONTRIBUTING.md, AGENTS.md, or PR template

`dmptool-utils` has no `AGENTS.md`. Its CONTRIBUTING.md still points issue reporting at `dmptool-types`, which is stale relative to `dmptool-doc`.

## Overlapping work

- Issue 792 is open, labeled `bug`, author `jupiter007`, created 2026-12-19, **0 comments**.
- No assignee.
- No open `dmptool-utils` PR addresses this SQL. Open PRs are Renovate dependency updates (#30, #35, #36).
- No `dmptool-utils` branch name mentions 792 or the custom-section narrative join.
- Related but distinct prior work: apollo-server PR 891 / branch `bug/561/JS-getPlanSectionsAndQuestions-mixes-up-two-ids-for-custom-section` fixed plan-page lookup of custom sections on `customSectionId`. That change is on apollo `development`, not on the narrative SQL in `dmptool-utils`.

No maintainer or other contributor is currently implementing issue 792 in a public PR.

## Current SQL (dmptool-utils main)

Unpatched `main` `2ef3a0d` joined `vcq.versionedSectionId = vcs.id`. The local unpublished tree now uses `vcs.customSectionId` for that question join and still joins answers on `vcs.id`. See `../792.patch`.

## Verified identifier semantics

### Custom questions: unversioned `customSections.id`

Verified against Apollo production code on both `main` and `development`:

1. `customQuestions.sectionId` is stored from the add-custom-question input. For `sectionType = 'CUSTOM'`, that value is the unversioned custom section id used by `CustomQuestion.findByCustomizationAndSectionId(..., section.id)`.
2. `snapshotCustomizationChildren` copies `versionedSectionId: question.sectionId` into `versionedCustomQuestions`. It does **not** write `versionedCustomSections.id`.
3. Apollo `Plan.fetchCustomSections` already joins `vcq.versionedSectionId = vcs.customSectionId`.
4. `versionedCustomQuestions.versionedSectionId` has **no** foreign key to `versionedCustomSections.id`.

Therefore `AND vcq.versionedSectionId = vcs.id` is the wrong join whenever `versionedCustomSections.id != customSections.id`.

### Answers: not fully verified

The issue author asked to confirm that `answers.versionedCustomSectionId` stores unversioned `customSections.id`. Production code does **not** currently support that as a single verified fact.

Evidence that stored answers should be **versioned** `versionedCustomSections.id`:

- Migration `2026-03-30-alter-answers-table-for-customQuestions.sql` adds  
  `FOREIGN KEY (versionedCustomSectionId) REFERENCES versionedCustomSections(id)`.
- The same FK is still present on apollo `development`.
- GraphQL `Answer.versionedCustomSection` resolves with `VersionedCustomSection.findById(..., parent.versionedCustomSectionId)`, which looks up `versionedCustomSections.id`.

Evidence that the current UI write path sends the **unversioned** id:

- Plan progress sets `customSectionId` from `vcs.customSectionId`.
- `getPlanSectionsAndQuestions` returns `customSectionId: progress.customSectionId`.
- UI `planAuthoringDataSource.answerTarget` sends `versionedCustomSectionId: section.customSectionId`. This is true on UI `main` and UI `development` (`dc386aa7`).
- Apollo `addAnswer` writes the client-supplied `versionedCustomSectionId` with no remapping.

Local synthetic check with foreign keys enabled:

- Inserting `answers.versionedCustomSectionId = 10` (unversioned) failed with `FOREIGN KEY constraint failed`.
- Inserting `answers.versionedCustomSectionId = 90` (versioned) succeeded.

This packet did **not** inspect a real plan row, including the issue's example plan 136799, because production/dev plan data is out of scope.

Until a human confirms what existing answer rows actually store, neither answer-join variant is merge-ready.

## Local reproduction

Script: `execution/workstream-b-sprint-ucla/cdl/repro-792/reproduce_sql_narrative_custom_sections.py`  
Results: `execution/workstream-b-sprint-ucla/cdl/repro-792/results.json`

Synthetic identifiers, deliberately different:

- `customSections.id` = 10
- `versionedCustomSections.id` = 90
- `versionedCustomSections.customSectionId` = 10
- `versionedCustomQuestions.versionedSectionId` = 10
- `versionedCustomQuestions.id` = 300
- `plans.id` / fixture plan id = 136799 (numeric fixture only; not a real plan)

### Actual results

| Scenario | Current SQL | Author both-join change | Question-join-only change |
| --- | --- | --- | --- |
| Differing ids, no answer row | section present, `question` join misses (`versionedCustomQuestionId` null) | question 300 present, no answer | question 300 present, no answer |
| Differing ids, FK on, answer stored as 90 | section present, question missing, answer missing | question present, **answer missing** | question present, **answer present** |
| Differing ids, FK off, answer stored as 10 | section present, question missing, answer missing | question present, **answer present** | question present, **answer missing** |
| Control: ids coincide at 10 | question and answer present | question and answer present | question and answer present |

The reported symptom is reproduced: with differing identifiers, current SQL still returns the custom section and leaves the nested question/answer columns null. `injectCustomSections` then builds `"question": []`.

The coincident-id control matches the issue author's explanation of why a fresh local database can hide the bug.

## Patch status

- Defect reproduced: yes, for the question join.
- Question identifier verified: yes, unversioned `customSections.id`.
- Schema answer identifier: versioned `versionedCustomSections.id`, by foreign key.
- UI write path: still sends unversioned `customSectionId`. Live rows were not inspected.
- Author's suggested correction changes both joins and assumes answers store the unversioned id. Local FK-on fixtures show that assumption is unsafe.

The cloned `dmptool-utils` tree now contains the unpublished question-join-only patch, a CHANGELOG note, and a mocked SQL assertion. `npm test`: 11 suites, 222 passed.

## Candidate diffs

Question-join-only candidate, consistent with verified question identifiers and with FK-compliant versioned answer ids:

See `repro-792/candidate-vcq-join-only.diff`.

```diff
-        AND vcq.versionedSectionId = vcs.id
+        AND vcq.versionedSectionId = vcs.customSectionId
```

Author's suggested both-join change, **not recommended** until answer rows are confirmed:

See `repro-792/candidate-author-both-joins.diff`.

```diff
-        AND vcq.versionedSectionId = vcs.id
+        AND vcq.versionedSectionId = vcs.customSectionId
 ...
-          ON a.versionedCustomSectionId = vcs.id
+          ON a.versionedCustomSectionId = vcs.customSectionId
```

If a later review confirms that live answer rows store the unversioned id despite the FK, the author diff becomes the candidate. If live rows store the versioned id, only the question join should change.

## Tests

The local unpublished patch added a mocked assertion that the custom-section SQL joins questions on `vcs.customSectionId` and still joins answers on `vcs.id`. Existing `maDMP.spec.ts` mocks `queryTable` and never executes the SQL against a database, so the SQLite reproduction remains the executed join test.

```text
npm test
11 suites, 222 passed
```

SQLite command:

```bash
python3 execution/workstream-b-sprint-ucla/cdl/repro-792/reproduce_sql_narrative_custom_sections.py
```

If a maintainer later authorizes a patch, a regression test should execute the SQL against fixtures where `versionedCustomSections.id != customSections.id`, and should cover both possible stored answer identifiers until the write path is reconciled.

## Intended wording (unpublished)

Do not post this text unless a human later approves publication.

### Possible issue comment, only after answer-row verification

> I reproduced the missing custom-section questions locally with synthetic rows where `versionedCustomSections.id` (90) differs from `customSections.id` (10). `snapshotCustomizationChildren` copies `customQuestions.sectionId` into `versionedCustomQuestions.versionedSectionId`, so the current `vcq.versionedSectionId = vcs.id` join misses those questions.
>
> I have not changed `a.versionedCustomSectionId = vcs.id` yet. The answers table foreign key references `versionedCustomSections(id)`, while the current UI `addAnswer` path sends `PlanSection.customSectionId`, which Apollo fills from `vcs.customSectionId`. Those two paths disagree, so the answers join should be confirmed against stored answer identifiers before merge.

### Possible PR description, only after the answers join is confirmed

Use the `dmptool-utils` PR template. Reference `CDLUC3/dmptool-doc#792`. Do not claim the author two-line change unless stored answers are confirmed to use `customSections.id`.

## Remaining human-review requirements

1. On an authorized non-production database, inspect whether `answers.versionedCustomSectionId` for custom-section answers stores `versionedCustomSections.id` or `customSections.id`. Do not use production plan 136799 from this packet.
2. Reconcile the UI write path with the answers foreign key. If the UI sends `customSections.id` and the FK is enforced, custom-section answer inserts should fail whenever the two ids differ.
3. Confirm whether apollo `development` or `main` is the intended comparison branch for write-path review. Narrative SQL was inspected on `dmptool-utils` `main` at `2ef3a0d`.
4. After (1) and (2), choose either the question-join-only diff or the author both-join diff, add a DB-backed regression test, update `CHANGELOG.md`, and only then consider a PR.
5. Do not publish this packet, the candidate diffs, or any GitHub comment without separate approval.
