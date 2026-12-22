# Unpublished packet: membership-portal-ui #424

Status: ready for human review. Do not publish from this workspace.

- Issue: https://github.com/uclaacm/membership-portal-ui/issues/424
- Title: IP: Out-Of-Order Questions
- Assignment: unassigned, no comments (verified 2026-12-22)
- Base: `main` at `89dd829` (`fix: disable RSVP button once an event has started (#430)`)
- Local branch: `packet/issue-424-question-order`
- Worktree: `execution/workstream-b-sprint-ucla/acm/worktrees/issue-424`
- Diff: `packets/issue-424.diff`

## Why this matters

Officers review student internship applications in a pop-up. The applicant form sorts committee questions by `order`. Answers are stored in the order the applicant first filled them in. The officer and admin drawers currently render that stored array as-is, so the review window can show questions in a different order from the form.

## Reproduction (synthetic data only)

Throwaway stack: `http://localhost:8100`, seeded users from `tests/e2e/stack/users.json`. No production data.

1. Set Hack committee questions, in this display order:
   - Why do you want to join Hack?
   - Describe a project you built.
   - How many hours can you commit?
2. Create and submit a synthetic application as `e2e-member@g.ucla.edu` (`Erin Member`), saving answers last-to-first.
3. Open `/internship` as the Hack officer and open the application pop-up.

Observed before the patch:

```json
{
  "displayedToApplicant": [
    "Why do you want to join Hack?",
    "Describe a project you built.",
    "How many hours can you commit?"
  ],
  "storedResponseOrder": [
    "How many hours can you commit?",
    "Why do you want to join Hack?",
    "Describe a project you built."
  ],
  "officerPopupOrder": [
    "How many hours can you commit?",
    "Why do you want to join Hack?",
    "Describe a project you built."
  ],
  "popupMatchesApplicantForm": false
}
```

Observed after applying the same patch to the running UI and restarting the UI container:

```json
{
  "officerPopupOrderAfterPatch": [
    "Why do you want to join Hack?",
    "Describe a project you built.",
    "How many hours can you commit?"
  ],
  "popupMatchesApplicantForm": true
}
```

Root cause in code:

- Applicant form: `components/Internship/ApplicationWizard/Step2Questions/QuestionForm.jsx` sorts by `order`.
- Save path: `Step2Questions/index.jsx` appends a response the first time a question is answered.
- Officer pop-up: `app/internship/components/ApplicationDetailDrawer.jsx` maps `application.myResponses` with no sort.
- Admin pop-up has the same pattern.

## Patch summary

Frontend-only. Sort officer and admin pop-up responses by the committee's `customQuestions.order`. Unknown keys stay after known questions.

Files:

- `lib/sortApplicationResponses.js` (new)
- `tests/sort-application-responses.tests.js` (new)
- `app/internship/components/ApplicationDetailDrawer.jsx`
- `app/internship/components/AdminApplicationDetailDrawer.jsx`
- `components/Internship/OfficerDashboard.jsx`

Out of scope for this packet: applicant Step 4 review and officer CSV export still follow stored/first-seen order.

## Tests actually run

Working directory: `acm/worktrees/issue-424`

```bash
npm ci --legacy-peer-deps
npm install --no-save @babel/runtime   # local Jest needed this; not part of the patch
npx jest --config jest.config.json tests/sort-application-responses.tests.js tests/event-timing.tests.js tests/rsvp-button.tests.jsx tests/test.tests.jsx
npx eslint lib/sortApplicationResponses.js tests/sort-application-responses.tests.js app/internship/components/ApplicationDetailDrawer.jsx app/internship/components/AdminApplicationDetailDrawer.jsx components/Internship/OfficerDashboard.jsx
npm test
```

Results:

- Targeted Jest: 4 suites passed, 16 tests passed.
- ESLint on changed files: exit 0.
- Full `npm test`: 16 tests passed; 1 suite failed before running: `tests/control-panel-delete-permissions.tests.jsx` cannot find `reducers/events`. That failure is pre-existing on `main` and is also noted in open PR #426.

`@babel/runtime` was missing after `npm ci --legacy-peer-deps` in this environment. Existing `main` tests that use ESM imports failed the same way until that package was installed locally.

## Intended PR wording

```markdown
## Description

Officer and admin application pop-ups now show committee questions in the same order applicants see on the form. Responses were rendered in save order, which follows the order questions were first answered rather than the committee's `order` field.

## Related Issue

Resolves #424

## Steps to view & test changes:

- Sign in as an officer
- Open an internship application whose answers were saved out of form order
- Confirm the pop-up lists questions in the committee's configured order

## How Has This Been Tested?

- [ ] Manual tests
- [ ] Responsive View
- Unit tests for `sortApplicationResponses`

## Screenshots (if appropriate)

N/A
```

## Remaining human-review requirements

- Confirm the officer pop-up and admin pop-up against a local stack with synthetic applications.
- Decide whether Step 4 review and CSV export should use the same sort in a follow-up.
- Do not include real applicant records in screenshots or review notes.
- This packet is unpublished. A human should open the PR if they want to submit it.
