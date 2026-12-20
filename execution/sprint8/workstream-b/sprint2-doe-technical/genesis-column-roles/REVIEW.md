# Line-by-line review notes for Thomas

CONTRIBUTING.md requires the author to review AI-assisted code line by line. These notes do not replace that review.

Patch: `0001-column-roles.patch`

1. `evaluation_frames.py` is new. Confirm `assemble_role_frame` keys columns by role and copies values with `to_numpy()`, so row order is preserved. Confirm `artifact_column_labels` keeps original names when they are unique and not reserved, prefixes roles when needed, assigns labels in truth-then-prediction order, and adds a numeric suffix if a preferred label is already taken. Confirm the resulting labels are unique across source roles and `residual`, `abs_residual`, and `pct_diff`.
2. `evaluate_classification_tool.py` now builds `truth`, `prediction`, and probability roles. Confirm hard-label metrics still read truth and prediction, and that `--prob-col` / `--prob-cols` still read the probability series after a name collision with `label`. Confirm `_compute_ece_mce` is unchanged.
3. `evaluate_metrics_tool.py` accuracy and calibration paths use the same role frame. Confirm the numeric-check loops use `source_column_name`, so they do not overwrite the `source_name` parameter that identifies the prediction CSV. Confirm numeric checks still name the original CSV column in the error text. Confirm residual artifacts keep `ground_truth` and `prediction` when those names differ, and that residuals remain `y_true - y_pred`. Confirm a truth column named `residual` is written as `truth:residual` and that the generated `residual` column remains `y_true - y_pred`. Confirm artifact descriptions still name the original prediction filename.
4. The new test file invokes both CLIs. Confirm the colliding classification case expects accuracy 0.0, the colliding regression case expects MAE 1.0 and residuals `[-1.0, 1.0]`, the residual-named truth case keeps both original series, the two prefixed-label counterexamples keep unique artifact columns and both original series, the distinct-name cases keep the previous artifact labels, and the regression tests assert that artifact descriptions still name the original prediction file.
5. Confirm this patch does not change the CSV loaders or `MAX_ROWS`. Those belong to the separate row-limit packet.

Approval phrase after that review: `approve genesis column-role pull request`
