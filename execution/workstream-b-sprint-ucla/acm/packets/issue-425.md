# Unpublished packet: membership-portal-ui #425

Status: hold. Backend schema and API work are required. Do not publish a frontend-only PR.

- Issue: https://github.com/uclaacm/membership-portal-ui/issues/425
- Title: IP: Create Multiple Select feature in Custom Questions Form
- Assignment: unassigned, no comments (verified 2026-12-22)
- Frontend: `uclaacm/membership-portal-ui`
- Backend: `uclaacm/membership-portal` at `0862f79`

## Determination

This is not a frontend-only change.

Current contract:

- Backend `Committee` schema enum: `short_text | long_text | multiple_choice`
- Application answers are stored as `String`
- Draft validation: multiple-choice answers must be one of `question.choices` via `question.choices.includes(r.answer)`
- Submit validation treats `answer` as a trimmed string
- Frontend types, question editor, applicant radios, review, officer drawers, and CSV export all assume a single string answer

Live throwaway-stack check, synthetic payload only:

```http
PUT /app/api/v1/internship/committees/:id/questions
```

```json
{
  "customQuestions": [
    {
      "questionKey": "skills",
      "questionText": "Which skills apply?",
      "questionType": "multi_select",
      "required": true,
      "order": 0,
      "choices": ["Python", "JavaScript"]
    }
  ]
}
```

Result: HTTP 500

```text
Validation failed: customQuestions.0.questionType: `multi_select` is not a valid enum value for path `questionType`.
```

A frontend that added checkboxes would still fail when officers saved questions, and a comma-joined or JSON string answer would fail current multiple-choice validation unless the backend changed with it.

## Coordinated change set (not implemented)

Hold implementation until both repos can land together. A complete feature needs at least:

### Backend (`membership-portal`)

- `app/api/v1/internship/models/Committee.js`: add `multi_select` to the enum
- `app/api/v1/internship/models/InternshipApplication.js`: decide whether `answer` stays a serialized string or becomes `String` or `[String]`
- `app/api/v1/internship/middleware/validation.js`: accept one or more choices; reject unknown choices and duplicates
- `app/api/v1/internship/controllers/applicationController.js`: required multi-select means at least one selection
- Committee question update path currently `$set`s the raw array and relies on Mongoose validators
- Unit and integration tests next to `tests/integration/internship-applications.test.js` and `tests/unit/committee-endpoints.test.js`
- Seed scripts that currently special-case only `multiple_choice`

Answer-storage recommendation for review: keep `answer` as a string for schema stability, store a JSON array or a delimiter the choices themselves cannot contain, and document that in both repos. Changing `answer` to Mixed/`[String]` is cleaner for consumers but is a wider migration.

### Frontend (`membership-portal-ui`)

- `lib/types/Internship.ts`
- `lib/hooks/useCustomQuestionsEditor.js` (`choices` currently kept only for `multiple_choice`)
- `components/Internship/CustomQuestionsEditor.jsx`
- `components/Internship/ApplicationWizard/Step2Questions/QuestionField.jsx`
- Step 2 save/validity (`answer` is currently treated as a string)
- Step 4 review, officer drawer, admin drawer, CSV export

## Why no patch was prepared

A partial frontend would be misleading. A backend-only enum addition would let officers create a type applicants cannot answer. The issue also does not specify storage format, minimum/maximum selections, or CSV rendering. Those need maintainer decisions.

## Remaining human-review requirements

- Choose answer storage format.
- Agree whether existing `multiple_choice` stays single-select.
- Plan coordinated PRs: backend first or behind a compatible API, then frontend.
- Use synthetic committee questions only.

## Tests actually run

- Source inspection of frontend types/editor/applicant field and backend schema/validation.
- Live API rejection of `questionType: "multi_select"` on the throwaway stack, quoted above.
- Backend `make test` was not run for this issue.
