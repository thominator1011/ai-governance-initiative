# ACM contribution packets (unpublished)

Prepared for Thomas Liu. Nothing in this directory was published: no PRs, comments, issues, or email.

## Contribution policy

- Org profile: all contributions are welcome, including from people outside the officer team.
- `membership-portal-ui` and `membership-portal`: no `CONTRIBUTING.md`, no `AGENTS.md`.
- UI PRs are expected to follow `.github/PULL_REQUEST_TEMPLATE.md`.
- Testing docs for e2e live on draft branch `feat/testing` (`tests/e2e/README.md`, `.github/skills/e2e/SKILL.md`).

## Issue 424 — officer application question order (highest priority)

Unassigned, no comments. Reproduced on the throwaway stack with synthetic Hack questions and the seeded member `Erin Member`. The officer pop-up listed answers in save order, not form order. Patch sorts officer and admin pop-ups by committee question `order`. After the patch, the same pop-up matched the applicant form. Details: `packets/issue-424.md`.

## Issue 433 — e2e for officer creating an event

Unassigned, no comments. No overlapping PR covers this flow. Depends on draft testing PR #423. A real Playwright test was written and run locally: 3/3 repeats and 7/7 full e2e suite. Details: `packets/issue-433.md`.

## Issue 425 — multi-select custom questions

Unassigned, no comments. Hold. Backend enum, answer storage, and validation must change with the UI. Live API rejected `multi_select`. Details: `packets/issue-425.md`.

## Other opportunities

See `packets/other-opportunities.md`. Strongest remaining items: wait on assigned e2e issues, consider Hack #629 only if still unclaimed, and treat `agent-arena-starter` as a new educational repo with no filed issues yet.

## Files written

- `packets/REPORT.md`
- `packets/issue-424.md`
- `packets/issue-424.diff`
- `packets/issue-433.md`
- `packets/issue-433.diff`
- `packets/issue-425.md`
- `packets/other-opportunities.md`
- Clone: `acm/membership-portal-ui` (on `packet/issue-433-e2e`)
- Clone: `acm/membership-portal`
- Clone: `acm/agent-arena-starter`
- Worktree: `acm/worktrees/issue-424`
