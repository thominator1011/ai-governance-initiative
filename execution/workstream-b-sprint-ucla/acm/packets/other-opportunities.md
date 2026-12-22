# Other UCLA ACM opportunities

Survey date: 2026-12-22. External contributions are welcomed: the org profile says "all contributions are welcome." Neither `membership-portal-ui` nor `membership-portal` has `CONTRIBUTING.md` or `AGENTS.md`. The UI PR template is `.github/PULL_REQUEST_TEMPLATE.md`.

## Higher-value follow-ups

1. **membership-portal-ui #435** — e2e for member intern-app submit and officer seeing it. Assigned to `peglycol`. Same testing track as #433. Do not duplicate unless the assignee is inactive.
2. **membership-portal-ui #432** — e2e for new member registration. Assigned to `ivanfang-dev`.
3. **membership-portal-ui #420** — research auto-deploy to staging. Unassigned. Infra/research, not a first patch.
4. **hack.uclaacm.com #629** — homepage HackEvents unreadable on mobile. Unassigned, but a non-member already commented offering to take it (2026-10-04). Meaningful accessibility/student-facing work if still free.
5. **agent-arena-starter** — pushed 2026-12-21. No open issues or PRs. Educational human-AI / RL starter with notebooks, synthetic demos, and ONNX export. A contribution would need a real lesson, docs, or evaluation gap, not a drive-by README edit. Python 3.12 only (`requires-python = ">=3.12,<3.13"`).
6. **website #225** — accessibility tree cleanup. Unassigned, last updated 2022. Student-facing, but stale and epic-sized; needs a fresh audit before any patch.
7. **membership-portal #353** — add committee description for ACM Cyber. Unassigned. Small content change; confirm with officers before writing copy.

## Intentionally skipped

- Assigned testing issues (#431, #432, #435) and assigned backend cleanup.
- Teach LA website issues that are internal board/content updates.
- Cookie-jar issues that are assigned student feature work.
- Cyber CTF / exploit infrastructure. Out of scope for this packet set.
- Trivial lint, lockfile, or typo PRs.

## membership-portal-ui contribution notes

- README points local development at `membership-portal-deployment`, which is not a public repo (`Could not resolve`).
- The public path that worked here is the `feat/testing` throwaway Compose stack on port 8100, with `membership-portal` on `main` as a sibling directory.
- `main` last commit: 2026-12-01. Repo `pushedAt`: 2026-12-04 (branch push for #437).
- Open PRs also include resume upload #428, expired media filter #422, profile revamp #413, CSV export #406, role atom #372, repeated events #328, deploy action #301.
