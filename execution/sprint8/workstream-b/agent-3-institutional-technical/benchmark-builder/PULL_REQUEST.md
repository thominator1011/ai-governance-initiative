# benchmark-builder empty ECE input — opened

Public pull request: https://github.com/AI-ModCon/benchmark-builder/pull/9
Status: submitted, open, not adopted.

Repository: https://github.com/AI-ModCon/benchmark-builder
Base: `main` at `770747d39c0c67d3fd939a10e85cb6c16f020a12` (2026-11-23, "Merge pull request #8 from AI-ModCon/release-readiness-fixes").
File: `scripts/metrics.py`, function `expected_calibration_error`
Patch: `0001-ece-empty-input.patch`
Do not open until Thomas approves. Line-by-line review is required by CONTRIBUTING.md.

## Reproduction on current upstream

On 2026-12-19, current `main` returned `{"ece": 0.0, "mce": 0.0}` for `expected_calibration_error([], [])`.

The same function already counts probability 1.0: labels `[0, 1]` and probabilities `[1.0, 1.0]` returned ECE 0.5 and MCE 0.5. That part of the earlier genesis-skills defect is already corrected here, and the docstring records the genesis-skills discrepancy.

`brier_score([], [])` returned `nan`. `classification_report` returns `nan` accuracy when there are no rows. ECE returning 0.0 is the inconsistent case: it reports perfect calibration when there is no evaluation evidence.

## Callers and input contract

No file in this repository calls `expected_calibration_error` except the function definition. The vendored Codabench `metrics.py` copies do not include this function. `SKILL.md` and `references/metrics-and-uq.md` tell a benchmark author to implement calibration from `scripts/metrics.py` when calibration belongs in the benchmark. The benchmark-card template asks how empty predictions are handled.

The defect is consequential if an author copies the function into `score.py` and a scoring path can receive no paired predictions. It is not currently exercised by an in-repository caller.

The docstring did not define empty input. CONTRIBUTING.md says a script should exit non-zero with a message naming the problem when something is wrong. The correction raises `ValueError` for empty arrays and for arrays of different shapes. Ordinary ECE values, including probability 1.0, are unchanged.

No open issue discusses this function. The only issue, #7, is closed.

## Checks run locally on 19 December 2026

- Unfixed: empty arrays returned ECE 0 and MCE 0.
- After the patch: `python -m unittest scripts/test_expected_calibration_error.py` — 5 tests, OK.
- `python -m py_compile scripts/*.py assets/repo/*.py assets/codabench/*.py`: exit 0.
- `bash -n` on tracked shell, sbatch, and pbs files: exit 0.
- Both Codabench bundles validated at tiers 1–3 with 0 errors and 0 warnings, using a host Python that has numpy.
- Genesis skill validator: 0 errors, 0 warnings, 1 info already expected for `SKILL.md` length.

## Title

```text
Reject empty input in expected_calibration_error
```

## Description

```text
expected_calibration_error currently returns ECE 0 and MCE 0 when y_true and y_prob are empty. There is then no evaluation evidence, and 0 is the score of a perfectly calibrated set of predictions. brier_score returns nan on the same empty input, and classification_report returns nan accuracy when there are no rows.

This change raises ValueError when either array is empty or the two arrays have different shapes. The docstring states that a missing evaluation is not a calibration error of zero. Existing behavior is unchanged for non-empty paired arrays, including a probability of exactly 1.0, which this function already counts in the closed last bin.

The repository checks in CONTRIBUTING.md were run locally, including both Codabench bundles and the Genesis skill validator. Five regression tests cover empty input, mismatched lengths, equally sized arrays with different shapes, the probability-1.0 case, and an ordinary one-sample case.

Substantial AI assistance was used to write this change. The empty-input result was executed against current main and again after the change.
```
