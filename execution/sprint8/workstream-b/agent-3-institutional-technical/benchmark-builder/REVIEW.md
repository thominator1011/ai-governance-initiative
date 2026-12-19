# Line-by-line review notes for Thomas

CONTRIBUTING.md requires the author to review AI-assisted code line by line. These notes do not replace that review.

Patch: `0001-ece-empty-input.patch`

1. `scripts/metrics.py`: confirm the two `ValueError` checks run after `np.asarray` and before binning. Confirm the last-bin logic below those checks is unchanged.
2. Confirm the docstring addition states the new input contract and does not change the ECE formula.
3. `scripts/test_expected_calibration_error.py`: confirm empty input, mismatched lengths, and equally sized arrays with different shapes raise; probability 1.0 still returns 0.5; and the ordinary 0.9 case still returns about 0.1.
4. `CHANGELOG.md`: confirm the Unreleased note matches the code.
5. Confirm no vendored Codabench file changed. Those copies do not contain this function.

Approval phrase after that review: `approve benchmark-builder pull request`
