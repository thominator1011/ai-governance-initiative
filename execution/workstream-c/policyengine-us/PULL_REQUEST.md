# Pull request draft

Do not open this until Thomas approves.

Base: `main` at `be17e29199a17ec43d924ea28320c93b6a8316a8` (2026-12-18, `Update PolicyEngine US`).
Patch: `0001-ca-mce-published-gross-standard.patch`
Suggested branch: `ca-mce-published-gross-standard`

## Title

Use California's published CalFresh MCE gross standards

## Body

Fixes #9176.

California's MCE gross screen is the monthly dollar table in the CDSS COLA notice, not 200% times the unrounded monthly poverty guideline.

On current `main`, a two-person household in January 2026 has a limit of $3,525. CDSS ACIN I-46-25 Attachment I, effective October 1, 2025 through September 30, 2026, publishes $3,526. The test household at $3,526 was ineligible. The same gap is $2,610 versus $2,608.33 for one person. From October 1, 2026, ACIN I-40-26 publishes $3,608 for two people. The unrounded product is $3,606.67.

The published figure is twice the rounded 100% monthly guideline, including the rounded per-person increment above eight members. That is the same construction Hawaii's October 2026 schedule already uses. `round_gross_fpg` for California turns on for October 2025. It stays off before that, because earlier notices were not checked. January 2025 still expects the unrounded $3,406.67.

The one-person January 2026 standard of $2,610 is already the output `calfresh_mce_gross_income_limit` in `us-ca/policies/cdss/snap/modified-categorical-eligibility.test.yaml` on TheAxiomFoundation/rulespec-us, and `household_at_exactly_200_percent_fpl_has_mce_status_conferred` treats $2,610 as the boundary. The October 2026 two-person figure of $3,608 is not in that module.

axiom: encoded-correct for the FFY 2026 one-person standard of $2,610. The FFY 2027 two-person standard still needs an Axiom case. No rulespec-us issue was opened with this pull request.

This is not a source conflict. The unrounded product is the model's arithmetic. The operative screen is the table CDSS publishes.
