# Line-by-line review notes for Thomas

CONTRIBUTING.md requires the author to review AI-assisted code line by line. These notes do not replace that review.

Patch: `0001-ece-last-bin.patch`

1. `_equal_width_bin_mask` is new. Confirm the last-bin branch uses `<= hi` and every other branch uses `< hi`. Confirm `>= lo` is unchanged, so 0.0 stays in the first bin.
2. `_compute_ece_mce` now enumerates bins and marks only `index == n_bins - 1` as the last bin. Confirm the ECE and MCE arithmetic below the mask is unchanged.
3. `_reliability_curve` uses the same mask helper. Confirm it still skips empty bins and still returns mean probability and fraction of positives.
4. The new test file is the only other change. Confirm the six cases: `[0, 1]` with `[1.0, 1.0]`; a single 0.0; the interior edge 0.10; a last bin containing 0.95 and 1.0; the last-bin lower boundary 0.9; and the CLI path.
5. Confirm no other file changed. SKILL.md is unchanged. Empty-helper behavior is unchanged.

Approval phrase after that review: `approve genesis-skills pull request`
