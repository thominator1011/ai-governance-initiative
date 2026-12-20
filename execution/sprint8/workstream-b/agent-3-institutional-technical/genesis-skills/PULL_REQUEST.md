# genesis-skills ECE last-bin correction — opened

Public pull request: https://github.com/AI-ModCon/genesis-skills/pull/33
Status: submitted, open, not adopted.

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858` (2026-10-29, "Merge pull request #20 from awschmeder/fix/amsc-mag-skill"). Last push 2026-10-30. GitHub API `updated_at` 2026-12-14.
File: `skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py`
Patch: `0001-ece-last-bin.patch`
Do not open until Thomas approves. Line-by-line review is required by CONTRIBUTING.md.

## Reproduction on current upstream

On 2026-12-19, current `main` was imported and executed.

Labels `[0, 1]`, probabilities `[1.0, 1.0]`:

- `_compute_ece_mce` returned `(0.0, 0.0)`
- `_reliability_curve` returned `([], [])`
- the CLI printed `expected_calibration_error: 0.0` and `max_calibration_error: 0.0`

The same inputs, scored with the equal-width definition that includes probability 1.0, are ECE 0.5 and MCE 0.5. scikit-learn `calibration_curve(..., strategy="uniform")` placed both points in one bin with fraction of positives 0.5 and mean predicted probability 1.0. The absolute gap is 0.5.

Both helpers used `mask = (y_prob >= lo) & (y_prob < hi)` for every bin, including the last bin whose upper edge is 1.0. A probability of exactly 1.0 matched no bin.

No open issue or pull request on this repository discusses ECE, MCE, or the reliability curve. Open pull requests #26–#30 add unrelated skills. `AI-ModCon/benchmark-builder` already documents this discrepancy in `scripts/metrics.py` and `references/metrics-and-uq.md`.

## Intended definition

ECE is the sample-weighted average of `|accuracy - confidence|` over equal-width bins that partition `[0, 1]`. MCE is the largest of those gaps. Probability 1.0 belongs in the last bin. Interior edges stay exclusive on the right, so 0.1 belongs to `[0.1, 0.2)`, not `[0.0, 0.1)`. Probability 0.0 belongs to the first bin.

## Change

The last bin is closed. Earlier bins stay half-open. The same mask is used by ECE/MCE and by the reliability curve. Regression tests cover probability 1.0, probability 0.0, an interior edge, a mixed last bin, a value already inside the last bin, and the CLI path.

Empty arrays still return ECE 0 and MCE 0 from the helpers. The CLI rejects a frame with no valid rows before those helpers run. That empty-helper behavior is outside this patch.

## Checks run locally on 19 December 2026

- Unfixed upstream: ECE 0, MCE 0, empty reliability curve, CLI ECE 0 and MCE 0.
- After the patch: `python -m unittest test_classification_calibration.py` — 6 tests, OK. CLI printed ECE 0.5 and MCE 0.5.
- `python3 tools/run_tests.py` in the repository root, using a virtualenv with PyYAML: 17 + 32 tests, OK.
- `python3 tools/validate_repo_policy.py`: OK.
- `python3 tools/validate_skills.py --profile all`: 0 errors. Existing warnings on other skills were not introduced by this change.
- `make lint` exited 0. `pre-commit run --all-files` passed actionlint, shellcheck, and markdownlint.
- `make verify-new-skill` exited 0: skill validator 0 errors, repo policy OK, root tests 17 + 32 OK, lint OK.

## Title

```text
Count probability 1.0 in classification ECE, MCE, and the reliability curve
```

## Description

```text
The classification evaluator bins predicted probabilities with equal-width intervals on [0, 1]. Every bin currently uses an exclusive upper edge, including the last bin. A probability of exactly 1.0 is therefore omitted from ECE, MCE, and the reliability diagram.

For labels [0, 1] and probabilities [1.0, 1.0], the current tool reports ECE 0 and MCE 0 and draws no reliability point. Both predictions are certain and only one label is positive, so the last-bin accuracy is 0.5 and the last-bin confidence is 1.0. ECE and MCE are both 0.5. The reliability curve should contain that bin.

This change closes only the last bin. Earlier bins remain half-open, so a probability equal to an interior edge still belongs to the next bin. Probability 0.0 remains in the first bin. Tests cover those boundaries and the command-line path.

make verify-new-skill exited 0 locally: skill validator 0 errors, repo policy OK, root tests OK, and pre-commit passed. This change does not add a skill, so the new-skill checklist does not apply.

Substantial AI assistance was used to write this change. The numerical cases above were executed against current main and again after the change.
```
