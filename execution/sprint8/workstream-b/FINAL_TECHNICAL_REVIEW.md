# Final technical review

20 December 2026. Five GitHub pull requests are open. Genesis issues #31 and #32 remain open. The NERSC merge request is not opened. Thomas confirmed personal review of the five GitHub diffs before those pull requests were opened.

This file is the single review packet for the five contributions that require Thomas's personal review, plus the NERSC merge request, the confidence-threshold proposal, and the key-based alignment question.

Genesis Skills and Benchmark Builder require line-by-line review of AI-assisted code. The ALCF docs pull-request template asks the author to confirm the full diff was reviewed. General approval is not that confirmation.

Do not submit any item without the corresponding approval phrase after the required review.

## 1. Genesis Skills ECE last bin

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
Diff file: `agent-3-institutional-technical/genesis-skills/0001-ece-last-bin.patch`
Approval phrase after personal review: `approve genesis-skills pull request`

Personal review, to be completed by Thomas. These boxes are intentionally unchecked.

- [ ] I reviewed the full diff line by line.
- [ ] I reviewed the title and description intended for external submission.
- [ ] I reviewed the mask helper, both call sites, and the six tests.

### Title

```text
Count probability 1.0 in classification ECE, MCE, and the reliability curve
```

### Description

```text
The classification evaluator bins predicted probabilities with equal-width intervals on [0, 1]. Every bin currently uses an exclusive upper edge, including the last bin. A probability of exactly 1.0 is therefore omitted from ECE, MCE, and the reliability diagram.

For labels [0, 1] and probabilities [1.0, 1.0], the current tool reports ECE 0 and MCE 0 and draws no reliability point. Both predictions are certain and only one label is positive, so the last-bin accuracy is 0.5 and the last-bin confidence is 1.0. ECE and MCE are both 0.5. The reliability curve should contain that bin.

This change closes only the last bin. Earlier bins remain half-open, so a probability equal to an interior edge still belongs to the next bin. Probability 0.0 remains in the first bin. Tests cover those boundaries and the command-line path.

make verify-new-skill exited 0 locally: skill validator 0 errors, repo policy OK, root tests OK, and pre-commit passed. This change does not add a skill, so the new-skill checklist does not apply.

Substantial AI assistance was used to write this change. The numerical cases above were executed against current main and again after the change.
```

### Exact final unified diff

```diff
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
index ad43df6..dc6506a 100644
--- a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
@@ -72,6 +72,25 @@ def load_prediction_truth_frames(
 # Calibration helpers
 # ---------------------------------------------------------------------------
 
+def _equal_width_bin_mask(
+    y_prob: np.ndarray,
+    lo: float,
+    hi: float,
+    *,
+    last_bin: bool,
+) -> np.ndarray:
+    """Mask for one equal-width probability bin on [0, 1].
+
+    Bins are half-open on the right, except the last bin, which is closed so
+    that a probability of exactly 1.0 is counted. Every earlier boundary stays
+    exclusive on the upper edge, so a probability equal to an interior edge
+    belongs to the next bin.
+    """
+    if last_bin:
+        return (y_prob >= lo) & (y_prob <= hi)
+    return (y_prob >= lo) & (y_prob < hi)
+
+
 def _compute_ece_mce(
     y_true_bin: np.ndarray,
     y_prob: np.ndarray,
@@ -82,8 +101,9 @@ def _compute_ece_mce(
     ece = 0.0
     mce = 0.0
     n = len(y_true_bin)
-    for lo, hi in zip(bin_edges[:-1], bin_edges[1:]):
-        mask = (y_prob >= lo) & (y_prob < hi)
+    last_index = n_bins - 1
+    for index, (lo, hi) in enumerate(zip(bin_edges[:-1], bin_edges[1:])):
+        mask = _equal_width_bin_mask(y_prob, lo, hi, last_bin=index == last_index)
         if not mask.any():
             continue
         frac = mask.sum() / n
@@ -103,8 +123,9 @@ def _reliability_curve(
     bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
     mean_probs: list[float] = []
     frac_pos: list[float] = []
-    for lo, hi in zip(bin_edges[:-1], bin_edges[1:]):
-        mask = (y_prob >= lo) & (y_prob < hi)
+    last_index = n_bins - 1
+    for index, (lo, hi) in enumerate(zip(bin_edges[:-1], bin_edges[1:])):
+        mask = _equal_width_bin_mask(y_prob, lo, hi, last_bin=index == last_index)
         if not mask.any():
             continue
         mean_probs.append(float(y_prob[mask].mean()))
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_classification_calibration.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_classification_calibration.py
new file mode 100644
index 0000000..92c80c9
--- /dev/null
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_classification_calibration.py
@@ -0,0 +1,104 @@
+"""Regression tests for equal-width ECE, MCE, and the reliability curve."""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import sys
+import tempfile
+import unittest
+from pathlib import Path
+
+import numpy as np
+
+SCRIPT_DIR = Path(__file__).resolve().parent
+sys.path.insert(0, str(SCRIPT_DIR))
+
+from evaluate_classification_tool import _compute_ece_mce, _reliability_curve
+
+
+class ClassificationCalibrationTests(unittest.TestCase):
+    def test_probability_one_is_counted(self):
+        y_true = np.array([0.0, 1.0])
+        y_prob = np.array([1.0, 1.0])
+        ece, mce = _compute_ece_mce(y_true, y_prob)
+        self.assertAlmostEqual(ece, 0.5)
+        self.assertAlmostEqual(mce, 0.5)
+        mean_probs, frac_pos = _reliability_curve(y_true, y_prob)
+        self.assertEqual(mean_probs, [1.0])
+        self.assertEqual(frac_pos, [0.5])
+
+    def test_probability_zero_stays_in_the_first_bin(self):
+        y_true = np.array([0.0])
+        y_prob = np.array([0.0])
+        ece, mce = _compute_ece_mce(y_true, y_prob)
+        self.assertAlmostEqual(ece, 0.0)
+        self.assertAlmostEqual(mce, 0.0)
+        mean_probs, frac_pos = _reliability_curve(y_true, y_prob)
+        self.assertEqual(mean_probs, [0.0])
+        self.assertEqual(frac_pos, [0.0])
+
+    def test_interior_edge_belongs_to_the_next_bin(self):
+        y_true = np.array([0.0, 1.0])
+        y_prob = np.array([0.05, 0.10])
+        ece, mce = _compute_ece_mce(y_true, y_prob)
+        self.assertAlmostEqual(ece, 0.475)
+        self.assertAlmostEqual(mce, 0.9)
+        mean_probs, frac_pos = _reliability_curve(y_true, y_prob)
+        self.assertEqual(mean_probs, [0.05, 0.10])
+        self.assertEqual(frac_pos, [0.0, 1.0])
+
+    def test_last_bin_includes_values_below_and_equal_to_one(self):
+        y_true = np.array([1.0, 0.0])
+        y_prob = np.array([0.95, 1.0])
+        ece, mce = _compute_ece_mce(y_true, y_prob)
+        self.assertAlmostEqual(ece, 0.475)
+        self.assertAlmostEqual(mce, 0.475)
+        mean_probs, frac_pos = _reliability_curve(y_true, y_prob)
+        self.assertEqual(len(mean_probs), 1)
+        self.assertAlmostEqual(mean_probs[0], 0.975)
+        self.assertAlmostEqual(frac_pos[0], 0.5)
+
+    def test_last_bin_includes_the_lower_boundary(self):
+        y_true = np.array([1.0])
+        y_prob = np.array([0.9])
+        ece, mce = _compute_ece_mce(y_true, y_prob)
+        self.assertAlmostEqual(ece, 0.1)
+        self.assertAlmostEqual(mce, 0.1)
+
+    def test_cli_reports_the_probability_one_case(self):
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            predictions = root / "predictions.csv"
+            truth = root / "truth.csv"
+            predictions.write_text("prediction,prob\n1,1.0\n1,1.0\n", encoding="utf-8")
+            truth.write_text("label,row\n0,1\n1,2\n", encoding="utf-8")
+            completed = subprocess.run(
+                [
+                    sys.executable,
+                    str(SCRIPT_DIR / "evaluate_classification_tool.py"),
+                    str(predictions),
+                    str(truth),
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--prob-col",
+                    "prob",
+                    "--allowed-root",
+                    str(root),
+                ],
+                check=False,
+                capture_output=True,
+                text=True,
+            )
+            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
+            payload = json.loads(completed.stdout)
+            calibration = payload["calibration"]
+            self.assertAlmostEqual(calibration["expected_calibration_error"], 0.5)
+            self.assertAlmostEqual(calibration["max_calibration_error"], 0.5)
+            self.assertTrue((root / "predictions_confusion_matrix_reliability.png").exists())
+
+
+if __name__ == "__main__":
+    unittest.main()
```

## 2. Genesis Skills column-role correction

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
Diff file: `sprint2-doe-technical/genesis-column-roles/0001-column-roles.patch`
Approval phrase after personal review: `approve genesis column-role pull request`

Personal review, to be completed by Thomas. These boxes are intentionally unchecked.

- [ ] I reviewed the full diff line by line.
- [ ] I reviewed the title and description intended for external submission.
- [ ] I reviewed `evaluation_frames.py`, both evaluators, and the ten tests, including the two prefixed-label counterexamples and the prediction-filename assertions.

### Title

```text
Keep prediction, truth, and uncertainty columns distinct when names collide
```

### Description

```text
The classification and regression evaluators build a working table by writing each selected series into a dictionary keyed by the CSV column name. If the prediction file and the truth file both use a column named label, the truth series is overwritten. The classification CLI then scores the prediction column against itself.

On current main, predicted labels [1, 0] and true labels [0, 1], both stored in a column named label, produced accuracy 1.0 and macro F1 1.0. Renaming only the prediction column to prediction, without changing any values, produced accuracy 0.0 and macro F1 0.0. The same overwrite is present in regression accuracy and in regression calibration when the uncertainty column shares the truth column name. A classification probability column named label likewise collides with the truth column.

This change assembles the working table by semantic role: prediction, truth, and uncertainty or probability. Artifact labels keep the original column names when those names are distinct and do not collide with residual, abs_residual, or pct_diff. When two roles share a name, or a source name matches a generated metric label, the residual artifact uses role-prefixed labels. Labels are assigned in a fixed role order, and a numeric suffix is added if a preferred label is already taken, so source labels and generated metric labels remain unique. Residual values remain y_true - y_pred. Existing default column names, including prediction/label for classification and prediction/ground_truth for regression, continue to score as before.

python -m unittest test_column_role_alignment.py reported 10 passing tests. Those tests invoke the classification and regression command-line tools. They cover colliding labels, distinct names, residual artifacts, a truth column named residual, the two cases where a role-prefixed label would otherwise collide with the other source name, binary and multiclass probability columns named label, and a regression uncertainty column named label. The regression tests also confirm that artifact descriptions still name the original prediction file.

Substantial AI assistance was used to write this change. The colliding-column cases above were executed against current main and again after the change.
```

### Exact final unified diff

```diff
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
index ad43df6..b21fbc1 100644
--- a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
@@ -48,6 +48,7 @@ from models import (
     validate_output_path,
 )
 from plotting import save_confusion_matrix_plot, save_reliability_diagram_plot
+from evaluation_frames import assemble_role_frame
 
 
 # ---------------------------------------------------------------------------
@@ -156,23 +157,23 @@ def _compute_classification_metrics(
             f"Prediction ({len(pred_df)}) and truth ({len(truth_df)}) row counts differ."
         )
 
-    # --- Build working frame ---
-    cols: dict[str, pd.Series] = {
-        truth_col: truth_df[truth_col],
-        pred_col: pred_df[pred_col],
+    # --- Build working frame keyed by semantic role, not CSV header ---
+    role_series: dict[str, pd.Series] = {
+        "truth": truth_df[truth_col],
+        "prediction": pred_df[pred_col],
     }
     if prob_col:
-        cols[prob_col] = pred_df[prob_col]
+        role_series["probability"] = pred_df[prob_col]
     if prob_cols:
-        for c in prob_cols:
-            cols[c] = pred_df[c]
+        for index, column in enumerate(prob_cols):
+            role_series[f"probability_{index}"] = pred_df[column]
 
-    df = pd.DataFrame(cols).dropna()
+    df = assemble_role_frame(role_series).dropna()
     if df.empty:
         raise ValueError("No valid rows remain after dropping rows with missing values.")
 
-    y_true = df[truth_col].astype(str).to_numpy()
-    y_pred = df[pred_col].astype(str).to_numpy()
+    y_true = df["truth"].astype(str).to_numpy()
+    y_pred = df["prediction"].astype(str).to_numpy()
 
     classes = np.unique(np.concatenate([y_true, y_pred]))
     num_classes = len(classes)
@@ -199,9 +200,9 @@ def _compute_classification_metrics(
     y_prob_matrix: Optional[np.ndarray] = None   # shape (n, k) — multiclass probs
 
     if prob_col:
-        if not pd.api.types.is_numeric_dtype(df[prob_col]):
+        if not pd.api.types.is_numeric_dtype(df["probability"]):
             raise ValueError(f"Probability column '{prob_col}' is not numeric.")
-        y_prob_binary = df[prob_col].to_numpy(dtype=float)
+        y_prob_binary = df["probability"].to_numpy(dtype=float)
         if not is_binary:
             raise ValueError(
                 f"--prob-col is only valid for binary classification ({num_classes} classes found). "
@@ -214,10 +215,11 @@ def _compute_classification_metrics(
                 f"--prob-cols expects one column per class ({num_classes} classes), "
                 f"got {len(prob_cols)} columns."
             )
-        for c in prob_cols:
-            if not pd.api.types.is_numeric_dtype(df[c]):
-                raise ValueError(f"Probability column '{c}' is not numeric.")
-        y_prob_matrix = df[prob_cols].to_numpy(dtype=float)
+        probability_roles = [f"probability_{index}" for index in range(len(prob_cols))]
+        for column, role in zip(prob_cols, probability_roles):
+            if not pd.api.types.is_numeric_dtype(df[role]):
+                raise ValueError(f"Probability column '{column}' is not numeric.")
+        y_prob_matrix = df[probability_roles].to_numpy(dtype=float)
 
     if y_prob_binary is not None or y_prob_matrix is not None:
         # ROC-AUC
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py
index 2d84344..c5ef1d0 100644
--- a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py
@@ -23,6 +23,7 @@ from models import (
 )
 
 from plotting import save_residual_distribution_plot, save_average_calibration_plot
+from evaluation_frames import artifact_column_labels, assemble_role_frame
 
 def load_prediction_truth_frames(
     predictions_path: str,
@@ -60,7 +61,12 @@ def _compute_accuracy_metrics(
             f"Column(s) not found in ground truth CSV: {missing_truth}. Available columns: {truth_df.columns.tolist()}"
         )
 
-    df = pd.DataFrame({truth_col: truth_df[truth_col], pred_col: pred_df[pred_col]}).dropna()
+    df = assemble_role_frame(
+        {
+            "truth": truth_df[truth_col],
+            "prediction": pred_df[pred_col],
+        }
+    ).dropna()
 
     if df.empty:
         raise ValueError("No valid rows remain after dropping rows with missing values.")
@@ -70,12 +76,14 @@ def _compute_accuracy_metrics(
             f"Prediction ({len(pred_df[pred_col])}) and truth ({len(truth_df[truth_col])}) have different lengths."
         )
 
-    for col in (truth_col, pred_col):
-        if not pd.api.types.is_numeric_dtype(df[col]):
-            raise ValueError(f"Column '{col}' is not numeric (dtype: {df[col].dtype}).")
+    for role, source_column_name in (("truth", truth_col), ("prediction", pred_col)):
+        if not pd.api.types.is_numeric_dtype(df[role]):
+            raise ValueError(
+                f"Column '{source_column_name}' is not numeric (dtype: {df[role].dtype})."
+            )
 
-    y_true = df[truth_col].to_numpy(dtype=float)
-    y_pred = df[pred_col].to_numpy(dtype=float)
+    y_true = df["truth"].to_numpy(dtype=float)
+    y_pred = df["prediction"].to_numpy(dtype=float)
 
     residuals = y_true - y_pred
     accuracy_metrics = uct.metrics.get_all_accuracy_metrics(y_pred, y_true, verbose=False)
@@ -90,12 +98,24 @@ def _compute_accuracy_metrics(
         "row_count": len(df),
     }
 
-    artifact_df = df.copy().reset_index(drop=True)
+    labels = artifact_column_labels({"truth": truth_col, "prediction": pred_col})
+    artifact_df = pd.DataFrame(
+        {
+            labels["truth"]: df["truth"].to_numpy(),
+            labels["prediction"]: df["prediction"].to_numpy(),
+        }
+    )
     artifact_df["residual"] = residuals
     artifact_df["abs_residual"] = np.abs(residuals)
     artifact_df["pct_diff"] = (residuals / np.where(y_true == 0, np.nan, y_true)) * 100
 
-    artifact_columns = [truth_col, pred_col, "residual", "abs_residual", "pct_diff"]
+    artifact_columns = [
+        labels["truth"],
+        labels["prediction"],
+        "residual",
+        "abs_residual",
+        "pct_diff",
+    ]
 
     plot_path = artifact_path.with_name(f"{artifact_path.stem}_distribution.png")
 
@@ -105,11 +125,11 @@ def _compute_accuracy_metrics(
 
     description = (
         f"Each row corresponds to one prediction from '{source_name}'. "
-        f"'{truth_col}' is the ground truth, '{pred_col}' is the model prediction. "
+        f"'{labels['truth']}' is the ground truth, '{labels['prediction']}' is the model prediction. "
         f"'residual' is y_true - y_pred. "
         f"'abs_residual' is the absolute residual, useful for sorting by largest errors. "
         f"'pct_diff' is the signed percentage difference relative to y_true (NaN where y_true is 0). "
-        f"Use this file to plot a predicted-vs-actual scatter plot (x={pred_col}, y={truth_col}), "
+        f"Use this file to plot a predicted-vs-actual scatter plot (x={labels['prediction']}, y={labels['truth']}), "
         f"a residual histogram (x=residual), and an abs_residual CDF for error analysis."
     )
 
@@ -157,11 +177,11 @@ def _compute_calibration_metrics(
             f"Available columns: {truth_df.columns.tolist()}"
         )
 
-    df = pd.DataFrame(
+    df = assemble_role_frame(
         {
-            truth_col: truth_df[truth_col],
-            pred_col: pred_df[pred_col],
-            uncertainty_col: pred_df[uncertainty_col],
+            "truth": truth_df[truth_col],
+            "prediction": pred_df[pred_col],
+            "uncertainty": pred_df[uncertainty_col],
         }
     ).dropna()
 
@@ -174,20 +194,26 @@ def _compute_calibration_metrics(
             "have different lengths."
         )
 
-    for col in [truth_col, pred_col, uncertainty_col]:
-        if not pd.api.types.is_numeric_dtype(df[col]):
-            raise ValueError(f"Column '{col}' is not numeric (dtype: {df[col].dtype}).")
+    for role, source_column_name in (
+        ("truth", truth_col),
+        ("prediction", pred_col),
+        ("uncertainty", uncertainty_col),
+    ):
+        if not pd.api.types.is_numeric_dtype(df[role]):
+            raise ValueError(
+                f"Column '{source_column_name}' is not numeric (dtype: {df[role].dtype})."
+            )
 
-    if (df[uncertainty_col] <= 0).any():
-        n_bad = (df[uncertainty_col] <= 0).sum()
+    if (df["uncertainty"] <= 0).any():
+        n_bad = (df["uncertainty"] <= 0).sum()
         raise ValueError(
             f"Column '{uncertainty_col}' contains {n_bad} non-positive value(s). "
             f"Predicted standard deviations must be strictly positive."
         )
 
-    y_true = df[truth_col].to_numpy(dtype=float)
-    y_pred = df[pred_col].to_numpy(dtype=float)
-    y_std = df[uncertainty_col].to_numpy(dtype=float)
+    y_true = df["truth"].to_numpy(dtype=float)
+    y_pred = df["prediction"].to_numpy(dtype=float)
+    y_std = df["uncertainty"].to_numpy(dtype=float)
 
     cal_metrics = uct.metrics.get_all_metrics(y_pred, y_std, y_true, verbose=False)
 
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluation_frames.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluation_frames.py
new file mode 100644
index 0000000..358961b
--- /dev/null
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluation_frames.py
@@ -0,0 +1,71 @@
+"""Assemble evaluation columns by semantic role rather than source name."""
+
+from __future__ import annotations
+
+import pandas as pd
+
+
+def assemble_role_frame(role_series: dict[str, pd.Series]) -> pd.DataFrame:
+    """Return a row-wise frame whose columns are roles, not CSV header names.
+
+    Prediction, truth, and uncertainty/probability series often share a header
+    such as ``label``. Building a DataFrame from a dict keyed by those headers
+    keeps only the last series written for a colliding name. Role keys keep
+    each series intact. Values are taken positionally so the current row-wise
+    alignment contract is preserved.
+    """
+    if not role_series:
+        raise ValueError("No evaluation columns were provided.")
+    lengths = {role: len(series) for role, series in role_series.items()}
+    if len(set(lengths.values())) != 1:
+        detail = ", ".join(f"{role}={n}" for role, n in lengths.items())
+        raise ValueError(f"Evaluation columns have different lengths: {detail}.")
+    return pd.DataFrame(
+        {role: series.to_numpy() for role, series in role_series.items()}
+    )
+
+
+ARTIFACT_METRIC_LABELS = frozenset({"residual", "abs_residual", "pct_diff"})
+ROLE_ORDER = ("truth", "prediction")
+
+
+def _unique_artifact_label(preferred: str, used: set[str]) -> str:
+    """Return ``preferred`` or the first unused ``preferred:n`` suffix."""
+    if preferred not in used:
+        return preferred
+    suffix = 2
+    while f"{preferred}:{suffix}" in used:
+        suffix += 1
+    return f"{preferred}:{suffix}"
+
+
+def artifact_column_labels(role_to_source_name: dict[str, str]) -> dict[str, str]:
+    """Map each role to an artifact column label.
+
+    Distinct source names are preserved when they do not collide with each
+    other or with the generated metric labels ``residual``, ``abs_residual``,
+    and ``pct_diff``. Otherwise a role prefix is applied. Labels are assigned
+    in a fixed role order, and a numeric suffix is added if a preferred label
+    is already taken. The result is unique across source roles and reserved
+    artifact columns.
+    """
+    source_names = list(role_to_source_name.values())
+    sources_collide = len(source_names) != len(set(source_names))
+    reserved_collide = any(name in ARTIFACT_METRIC_LABELS for name in source_names)
+    if not sources_collide and not reserved_collide:
+        return dict(role_to_source_name)
+
+    used = set(ARTIFACT_METRIC_LABELS)
+    labels: dict[str, str] = {}
+    role_order = [role for role in ROLE_ORDER if role in role_to_source_name]
+    role_order.extend(role for role in role_to_source_name if role not in role_order)
+    for role in role_order:
+        source = role_to_source_name[role]
+        if sources_collide or source in ARTIFACT_METRIC_LABELS:
+            preferred = f"{role}:{source}"
+        else:
+            preferred = source
+        label = _unique_artifact_label(preferred, used)
+        used.add(label)
+        labels[role] = label
+    return labels
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_column_role_alignment.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_column_role_alignment.py
new file mode 100644
index 0000000..0f753f2
--- /dev/null
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_column_role_alignment.py
@@ -0,0 +1,571 @@
+"""Production-path tests for colliding prediction, truth, and uncertainty names."""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import sys
+import tempfile
+import unittest
+from pathlib import Path
+
+import pandas as pd
+
+
+SCRIPT_DIR = Path(__file__).resolve().parent
+CLASSIFICATION = SCRIPT_DIR / "evaluate_classification_tool.py"
+REGRESSION = SCRIPT_DIR / "evaluate_metrics_tool.py"
+
+
+def run_tool(script: Path, args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
+    return subprocess.run(
+        [sys.executable, str(script), *args],
+        cwd=cwd,
+        check=False,
+        capture_output=True,
+        text=True,
+    )
+
+
+def accuracy_descriptions_name_prediction_file(
+    test: unittest.TestCase, payload: dict, filename: str
+) -> None:
+    artifacts = payload["artifacts"]
+    test.assertIn(f"'{filename}'", artifacts["accuracy"]["description"])
+    test.assertIn(f"'{filename}'", artifacts["accuracy_plot"]["description"])
+
+
+def calibration_descriptions_name_prediction_file(
+    test: unittest.TestCase, payload: dict, filename: str
+) -> None:
+    artifacts = payload["artifacts"]
+    test.assertIn(f"'{filename}'", artifacts["calibration"]["description"])
+    test.assertIn(f"'{filename}'", artifacts["calibration_plot"]["description"])
+
+
+class ColumnRoleAlignmentTests(unittest.TestCase):
+    def test_classification_cli_colliding_label_columns_match_renamed_predictions(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame({"id": [0, 1], "label": [1, 0]}).to_csv(
+                root / "pred.csv", index=False
+            )
+            pd.DataFrame({"id": [0, 1], "label": [0, 1]}).to_csv(
+                root / "truth.csv", index=False
+            )
+            pd.DataFrame({"id": [0, 1], "prediction": [1, 0]}).to_csv(
+                root / "pred_renamed.csv", index=False
+            )
+
+            colliding = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "label",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm_collide.csv"),
+                ],
+                root,
+            )
+            renamed = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred_renamed.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm_renamed.csv"),
+                ],
+                root,
+            )
+
+            self.assertEqual(colliding.returncode, 0, colliding.stdout + colliding.stderr)
+            self.assertEqual(renamed.returncode, 0, renamed.stdout + renamed.stderr)
+            colliding_metrics = json.loads(colliding.stdout)["metrics"]
+            renamed_metrics = json.loads(renamed.stdout)["metrics"]
+            self.assertEqual(colliding_metrics["accuracy"], 0.0)
+            self.assertEqual(colliding_metrics["f1_macro"], 0.0)
+            self.assertEqual(colliding_metrics["accuracy"], renamed_metrics["accuracy"])
+            self.assertEqual(colliding_metrics["f1_macro"], renamed_metrics["f1_macro"])
+            collide_cm = (root / "cm_collide.csv").read_text()
+            renamed_cm = (root / "cm_renamed.csv").read_text()
+            self.assertEqual(collide_cm, renamed_cm)
+            self.assertIn("0,0,1", collide_cm.replace(" ", ""))
+
+    def test_classification_cli_distinct_names_keep_perfect_accuracy(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame({"id": [0, 1], "prediction": [0, 1], "label": [0, 1]}).to_csv(
+                root / "both.csv", index=False
+            )
+            result = run_tool(
+                CLASSIFICATION,
+                [
+                    "both.csv",
+                    "both.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            metrics = json.loads(result.stdout)["metrics"]
+            self.assertEqual(metrics["accuracy"], 1.0)
+            self.assertEqual(metrics["f1_macro"], 1.0)
+
+    def test_classification_cli_probability_column_named_label(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {"id": [0, 1], "prediction": [1, 0], "label": [0.9, 0.1]}
+            ).to_csv(root / "pred.csv", index=False)
+            pd.DataFrame({"id": [0, 1], "label": [0, 1]}).to_csv(
+                root / "truth.csv", index=False
+            )
+            pd.DataFrame(
+                {"id": [0, 1], "prediction": [1, 0], "prob": [0.9, 0.1]}
+            ).to_csv(root / "pred_prob.csv", index=False)
+
+            colliding = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--prob-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm_collide.csv"),
+                ],
+                root,
+            )
+            control = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred_prob.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--prob-col",
+                    "prob",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm_control.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(colliding.returncode, 0, colliding.stdout + colliding.stderr)
+            self.assertEqual(control.returncode, 0, control.stdout + control.stderr)
+            colliding_payload = json.loads(colliding.stdout)
+            control_payload = json.loads(control.stdout)
+            self.assertEqual(colliding_payload["metrics"]["accuracy"], 0.0)
+            self.assertEqual(
+                colliding_payload["calibration"]["brier_score"],
+                control_payload["calibration"]["brier_score"],
+            )
+
+    def test_regression_cli_colliding_label_columns_match_renamed_predictions(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame({"id": [0, 1], "label": [1.0, 0.0]}).to_csv(
+                root / "pred.csv", index=False
+            )
+            pd.DataFrame({"id": [0, 1], "label": [0.0, 1.0]}).to_csv(
+                root / "truth.csv", index=False
+            )
+            pd.DataFrame({"id": [0, 1], "prediction": [1.0, 0.0]}).to_csv(
+                root / "pred_renamed.csv", index=False
+            )
+
+            colliding = run_tool(
+                REGRESSION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "label",
+                    "--truth-col",
+                    "label",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid_collide.csv"),
+                ],
+                root,
+            )
+            renamed = run_tool(
+                REGRESSION,
+                [
+                    "pred_renamed.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid_renamed.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(colliding.returncode, 0, colliding.stdout + colliding.stderr)
+            self.assertEqual(renamed.returncode, 0, renamed.stdout + renamed.stderr)
+            colliding_payload = json.loads(colliding.stdout)
+            renamed_payload = json.loads(renamed.stdout)
+            colliding_metrics = colliding_payload["metrics"]["accuracy"]
+            renamed_metrics = renamed_payload["metrics"]["accuracy"]
+            self.assertEqual(colliding_metrics["mae"], 1.0)
+            self.assertEqual(colliding_metrics["rmse"], 1.0)
+            self.assertEqual(colliding_metrics["mae"], renamed_metrics["mae"])
+            accuracy_descriptions_name_prediction_file(self, colliding_payload, "pred.csv")
+            accuracy_descriptions_name_prediction_file(
+                self, renamed_payload, "pred_renamed.csv"
+            )
+            artifact = pd.read_csv(root / "resid_collide.csv")
+            renamed_artifact = pd.read_csv(root / "resid_renamed.csv")
+            self.assertEqual(list(artifact.columns[:2]), ["truth:label", "prediction:label"])
+            self.assertEqual(list(renamed_artifact.columns[:2]), ["label", "prediction"])
+            self.assertEqual(artifact["residual"].tolist(), [-1.0, 1.0])
+            self.assertEqual(artifact["residual"].tolist(), renamed_artifact["residual"].tolist())
+            self.assertEqual(artifact["truth:label"].tolist(), [0.0, 1.0])
+            self.assertEqual(artifact["prediction:label"].tolist(), [1.0, 0.0])
+
+    def test_regression_cli_distinct_names_keep_original_artifact_labels(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {"id": [0, 1], "prediction": [1.0, 2.0], "ground_truth": [1.0, 2.0]}
+            ).to_csv(root / "both.csv", index=False)
+            result = run_tool(
+                REGRESSION,
+                [
+                    "both.csv",
+                    "both.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "ground_truth",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            payload = json.loads(result.stdout)
+            metrics = payload["metrics"]["accuracy"]
+            self.assertEqual(metrics["mae"], 0.0)
+            accuracy_descriptions_name_prediction_file(self, payload, "both.csv")
+            artifact = pd.read_csv(root / "resid.csv")
+            self.assertEqual(
+                list(artifact.columns),
+                ["ground_truth", "prediction", "residual", "abs_residual", "pct_diff"],
+            )
+
+    def test_regression_cli_truth_column_named_residual_keeps_original_series(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {"id": [0, 1], "prediction": [1.0, 0.0], "residual": [0.0, 1.0]}
+            ).to_csv(root / "both.csv", index=False)
+            result = run_tool(
+                REGRESSION,
+                [
+                    "both.csv",
+                    "both.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "residual",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            payload = json.loads(result.stdout)
+            metrics = payload["metrics"]["accuracy"]
+            self.assertEqual(metrics["mae"], 1.0)
+            accuracy_descriptions_name_prediction_file(self, payload, "both.csv")
+            artifact = pd.read_csv(root / "resid.csv")
+            self.assertEqual(
+                list(artifact.columns),
+                ["truth:residual", "prediction", "residual", "abs_residual", "pct_diff"],
+            )
+            self.assertEqual(artifact["truth:residual"].tolist(), [0.0, 1.0])
+            self.assertEqual(artifact["prediction"].tolist(), [1.0, 0.0])
+            self.assertEqual(artifact["residual"].tolist(), [-1.0, 1.0])
+
+    def test_regression_cli_prefixed_truth_label_cannot_collide_with_prediction_name(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {"id": [0, 1], "truth:residual": [1.0, 0.0], "residual": [0.0, 1.0]}
+            ).to_csv(root / "both.csv", index=False)
+            result = run_tool(
+                REGRESSION,
+                [
+                    "both.csv",
+                    "both.csv",
+                    "--pred-col",
+                    "truth:residual",
+                    "--truth-col",
+                    "residual",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            payload = json.loads(result.stdout)
+            metrics = payload["metrics"]["accuracy"]
+            self.assertEqual(metrics["mae"], 1.0)
+            accuracy_descriptions_name_prediction_file(self, payload, "both.csv")
+            artifact = pd.read_csv(root / "resid.csv")
+            self.assertEqual(
+                list(artifact.columns),
+                ["truth:residual", "truth:residual:2", "residual", "abs_residual", "pct_diff"],
+            )
+            self.assertEqual(len(artifact.columns), len(set(artifact.columns)))
+            self.assertEqual(artifact["truth:residual"].tolist(), [0.0, 1.0])
+            self.assertEqual(artifact["truth:residual:2"].tolist(), [1.0, 0.0])
+            self.assertEqual(artifact["residual"].tolist(), [-1.0, 1.0])
+
+    def test_regression_cli_prefixed_prediction_label_cannot_collide_with_truth_name(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {
+                    "id": [0, 1],
+                    "prediction:residual": [0.0, 1.0],
+                    "residual": [1.0, 0.0],
+                }
+            ).to_csv(root / "both.csv", index=False)
+            result = run_tool(
+                REGRESSION,
+                [
+                    "both.csv",
+                    "both.csv",
+                    "--pred-col",
+                    "residual",
+                    "--truth-col",
+                    "prediction:residual",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            payload = json.loads(result.stdout)
+            metrics = payload["metrics"]["accuracy"]
+            self.assertEqual(metrics["mae"], 1.0)
+            accuracy_descriptions_name_prediction_file(self, payload, "both.csv")
+            artifact = pd.read_csv(root / "resid.csv")
+            self.assertEqual(
+                list(artifact.columns),
+                [
+                    "prediction:residual",
+                    "prediction:residual:2",
+                    "residual",
+                    "abs_residual",
+                    "pct_diff",
+                ],
+            )
+            self.assertEqual(len(artifact.columns), len(set(artifact.columns)))
+            self.assertEqual(artifact["prediction:residual"].tolist(), [0.0, 1.0])
+            self.assertEqual(artifact["prediction:residual:2"].tolist(), [1.0, 0.0])
+            self.assertEqual(artifact["residual"].tolist(), [-1.0, 1.0])
+
+    def test_regression_calibration_cli_uncertainty_column_named_label(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {"id": [0, 1], "prediction": [1.0, 0.0], "label": [0.2, 0.3]}
+            ).to_csv(root / "pred.csv", index=False)
+            pd.DataFrame({"id": [0, 1], "label": [0.0, 1.0]}).to_csv(
+                root / "truth.csv", index=False
+            )
+            pd.DataFrame(
+                {"id": [0, 1], "prediction": [1.0, 0.0], "sigma": [0.2, 0.3]}
+            ).to_csv(root / "pred_sigma.csv", index=False)
+
+            colliding = run_tool(
+                REGRESSION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--uncertainty-col",
+                    "label",
+                    "--run",
+                    "calibration",
+                    "--allowed-root",
+                    str(root),
+                    "--calibration-output-path",
+                    str(root / "cal_collide.csv"),
+                ],
+                root,
+            )
+            control = run_tool(
+                REGRESSION,
+                [
+                    "pred_sigma.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--uncertainty-col",
+                    "sigma",
+                    "--run",
+                    "calibration",
+                    "--allowed-root",
+                    str(root),
+                    "--calibration-output-path",
+                    str(root / "cal_control.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(colliding.returncode, 0, colliding.stdout + colliding.stderr)
+            self.assertEqual(control.returncode, 0, control.stdout + control.stderr)
+            colliding_payload = json.loads(colliding.stdout)
+            control_payload = json.loads(control.stdout)
+            colliding_metrics = colliding_payload["metrics"]["calibration"]
+            control_metrics = control_payload["metrics"]["calibration"]
+            calibration_descriptions_name_prediction_file(self, colliding_payload, "pred.csv")
+            calibration_descriptions_name_prediction_file(
+                self, control_payload, "pred_sigma.csv"
+            )
+            self.assertEqual(
+                colliding_metrics["mean_calibration_error"],
+                control_metrics["mean_calibration_error"],
+            )
+            self.assertEqual(colliding_metrics["nll"], control_metrics["nll"])
+            self.assertEqual(control_metrics["mean_calibration_error"], 0.49)
+
+    def test_classification_cli_multiclass_probability_column_named_label(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            pd.DataFrame(
+                {
+                    "id": [0, 1, 2],
+                    "prediction": ["a", "b", "c"],
+                    "label": [0.8, 0.1, 0.1],
+                    "p_b": [0.1, 0.8, 0.2],
+                    "p_c": [0.1, 0.1, 0.7],
+                }
+            ).to_csv(root / "pred.csv", index=False)
+            pd.DataFrame({"id": [0, 1, 2], "label": ["a", "b", "c"]}).to_csv(
+                root / "truth.csv", index=False
+            )
+            pd.DataFrame(
+                {
+                    "id": [0, 1, 2],
+                    "prediction": ["a", "b", "c"],
+                    "p_a": [0.8, 0.1, 0.1],
+                    "p_b": [0.1, 0.8, 0.2],
+                    "p_c": [0.1, 0.1, 0.7],
+                }
+            ).to_csv(root / "pred_named.csv", index=False)
+
+            colliding = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--prob-cols",
+                    "label",
+                    "p_b",
+                    "p_c",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm_collide.csv"),
+                ],
+                root,
+            )
+            control = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred_named.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--prob-cols",
+                    "p_a",
+                    "p_b",
+                    "p_c",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm_control.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(colliding.returncode, 0, colliding.stdout + colliding.stderr)
+            self.assertEqual(control.returncode, 0, control.stdout + control.stderr)
+            colliding_payload = json.loads(colliding.stdout)
+            control_payload = json.loads(control.stdout)
+            self.assertEqual(colliding_payload["metrics"]["accuracy"], 1.0)
+            self.assertEqual(
+                colliding_payload["calibration"]["brier_score"],
+                control_payload["calibration"]["brier_score"],
+            )
+
+
+if __name__ == "__main__":
+    unittest.main()
```

## 3. Genesis Skills row-limit correction

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
Diff file: `sprint2-doe-technical/genesis-max-rows/0001-max-rows.patch`
Approval phrase after personal review: `approve genesis max-rows pull request`

Personal review, to be completed by Thomas. These boxes are intentionally unchecked.

- [ ] I reviewed the full diff line by line.
- [ ] I reviewed the title and description intended for external submission.
- [ ] I reviewed `evaluation_limits.py`, both loaders, the `SKILL.md` lines, and the six tests.

### Title

```text
Reject evaluation CSVs that exceed the 500000-row limit
```

### Description

```text
Both evaluation loaders read at most 500000 rows with pandas nrows. A file with 500001 rows and a file with 500002 rows were each loaded as 500000 rows. The classification CLI then reported accuracy 1.0 and row_count 500000 for those unequal files. A 500000-row prediction file and a 500001-row truth file were also scored as 500000 matching rows. The reverse case, a 500001-row prediction file and a 500000-row truth file, was likewise truncated. The regression CLI did the same for 500001 versus 500002 identical non-zero rows and reported MAE 0.0.

The 500000-row resource limit is unchanged. Files with exactly 500000 rows remain supported. The loaders now read one extra row from each input independently and refuse to score a file that exceeds the limit, rather than silently scoring a prefix. An overflowing file produces an error that names the file, states the 500000-row limit, and says that a truncated prefix will not be scored. The skill instructions now state that oversized inputs are rejected and that a larger evaluation should use explicitly selected matching subsets of the prediction and truth rows. csv_reader_tool.py already reports the full row count and a sampled flag; this change applies only to the evaluation tools.

python -m unittest test_max_rows_limit.py reported 6 passing tests. Those tests invoke the classification and regression command-line tools. They accept exactly 500000 rows, reject overflow of either input, and check the error text.

Substantial AI assistance was used to write this change. The overflowing files above were executed against current main and again after the change.
```

### Exact final unified diff

```diff
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/SKILL.md b/skills/basesafe-skills/uq-metrics-evaluator/SKILL.md
index 2895336..5bcdc8e 100644
--- a/skills/basesafe-skills/uq-metrics-evaluator/SKILL.md
+++ b/skills/basesafe-skills/uq-metrics-evaluator/SKILL.md
@@ -139,6 +139,8 @@ Branching (classification):
 Before finalizing analysis, verify:
 - Selected columns exist in the inspected schema.
 - Prediction/truth lengths are compatible.
+- Each evaluation CSV has at most 500,000 rows. A file with exactly 500,000 rows is accepted. A longer file is rejected.
+- If either file exceeds that limit, evaluate explicitly selected matching subsets of the prediction and truth rows, keep those subsets aligned, and say that a subset was scored.
 - Non-null rows remain after filtering.
 - For regression: prediction and truth columns are numeric.
 - For regression calibration: uncertainty values are strictly positive.
@@ -166,4 +168,5 @@ If checks fail, explain what failed, propose 2–3 alternative columns, and ask
 | Using `--prob-col` for multiclass | Use `--prob-cols` with one column per class |
 | Requesting calibration without probability column | Run hard-label metrics only; report calibration skipped |
 | Mixing row-misaligned files | Use same-row datasets or ask for join key workflow |
+| Scoring a file longer than 500,000 rows | The evaluator rejects oversized inputs. Evaluate explicitly selected matching subsets and say so |
 | Guessing columns without inspection | Always run csv_reader_tool first |
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
index ad43df6..23442fc 100644
--- a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_classification_tool.py
@@ -26,6 +26,7 @@ from typing import Optional
 
 import numpy as np
 import pandas as pd
+from evaluation_limits import read_evaluation_csv
 from sklearn.metrics import (
     accuracy_score,
     confusion_matrix,
@@ -63,8 +64,12 @@ def load_prediction_truth_frames(
     pred_resolved = validate_input_path(predictions_path, allowed_root=allowed_root)
     truth_resolved = validate_input_path(ground_truth_path, allowed_root=allowed_root)
 
-    pred_df = pd.read_csv(pred_resolved, nrows=MAX_ROWS)
-    truth_df = pred_df if pred_resolved == truth_resolved else pd.read_csv(truth_resolved, nrows=MAX_ROWS)
+    pred_df = read_evaluation_csv(pred_resolved, max_rows=MAX_ROWS)
+    truth_df = (
+        pred_df
+        if pred_resolved == truth_resolved
+        else read_evaluation_csv(truth_resolved, max_rows=MAX_ROWS)
+    )
     return pred_resolved, truth_resolved, pred_df, truth_df
 
 
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py
index 2d84344..a92fc49 100644
--- a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluate_metrics_tool.py
@@ -7,6 +7,7 @@ import numpy as np
 import json
 
 import pandas as pd
+from evaluation_limits import read_evaluation_csv
 import uncertainty_toolbox as uct
 from models import (
     AccuracyMetrics,
@@ -34,8 +35,12 @@ def load_prediction_truth_frames(
     pred_resolved = validate_input_path(predictions_path, allowed_root=allowed_root)
     truth_resolved = validate_input_path(ground_truth_path, allowed_root=allowed_root)
 
-    pred_df = pd.read_csv(pred_resolved, nrows=MAX_ROWS)
-    truth_df = pred_df if pred_resolved == truth_resolved else pd.read_csv(truth_resolved, nrows=MAX_ROWS)
+    pred_df = read_evaluation_csv(pred_resolved, max_rows=MAX_ROWS)
+    truth_df = (
+        pred_df
+        if pred_resolved == truth_resolved
+        else read_evaluation_csv(truth_resolved, max_rows=MAX_ROWS)
+    )
 
     return pred_resolved, truth_resolved, pred_df, truth_df
 
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluation_limits.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluation_limits.py
new file mode 100644
index 0000000..a2954dc
--- /dev/null
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/evaluation_limits.py
@@ -0,0 +1,26 @@
+"""Enforce the evaluation row limit without scoring a silent prefix."""
+
+from __future__ import annotations
+
+from pathlib import Path
+
+import pandas as pd
+
+from models import MAX_ROWS
+
+
+def read_evaluation_csv(path: Path, max_rows: int = MAX_ROWS) -> pd.DataFrame:
+    """Read an evaluation CSV, rejecting files longer than the resource limit.
+
+    ``nrows=max_rows`` hides any extra rows, so two files of unequal original
+    length can appear equal after loading. Reading one extra row detects that
+    overflow and keeps the intended memory bound.
+    """
+    frame = pd.read_csv(path, nrows=max_rows + 1)
+    if len(frame) > max_rows:
+        raise ValueError(
+            f"CSV '{path.name}' exceeds the evaluation limit of {max_rows} rows. "
+            "Reduce the file to at most that many rows, or evaluate a subset. "
+            "The evaluator will not score a truncated prefix."
+        )
+    return frame
diff --git a/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_max_rows_limit.py b/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_max_rows_limit.py
new file mode 100644
index 0000000..67f67e0
--- /dev/null
+++ b/skills/basesafe-skills/uq-metrics-evaluator/scripts/test_max_rows_limit.py
@@ -0,0 +1,217 @@
+"""Production-path tests for the evaluation row limit."""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import sys
+import tempfile
+import unittest
+from pathlib import Path
+
+import pandas as pd
+
+from models import MAX_ROWS
+
+
+SCRIPT_DIR = Path(__file__).resolve().parent
+CLASSIFICATION = SCRIPT_DIR / "evaluate_classification_tool.py"
+REGRESSION = SCRIPT_DIR / "evaluate_metrics_tool.py"
+
+
+def write_classification_csv(path: Path, n_rows: int, column: str) -> None:
+    pd.DataFrame(
+        {
+            "id": range(n_rows),
+            column: [i % 2 for i in range(n_rows)],
+        }
+    ).to_csv(path, index=False)
+
+
+def write_regression_csv(path: Path, n_rows: int, column: str) -> None:
+    pd.DataFrame(
+        {
+            "id": range(n_rows),
+            column: [float(i + 1) for i in range(n_rows)],
+        }
+    ).to_csv(path, index=False)
+
+
+def run_tool(script: Path, args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
+    return subprocess.run(
+        [sys.executable, str(script), *args],
+        cwd=cwd,
+        check=False,
+        capture_output=True,
+        text=True,
+    )
+
+
+class MaxRowsLimitTests(unittest.TestCase):
+    def test_classification_cli_rejects_unequal_files_above_limit(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            write_classification_csv(root / "pred.csv", MAX_ROWS + 1, "prediction")
+            write_classification_csv(root / "truth.csv", MAX_ROWS + 2, "label")
+            result = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm.csv"),
+                ],
+                root,
+            )
+            self.assertNotEqual(result.returncode, 0, result.stdout)
+            payload = json.loads(result.stdout)
+            self.assertEqual(payload["status"], "error")
+            self.assertIn("exceeds the evaluation limit", payload["error"])
+            self.assertIn("pred.csv", payload["error"])
+            self.assertIn("500000", payload["error"])
+            self.assertIn("will not score a truncated prefix", payload["error"])
+            self.assertFalse((root / "cm.csv").exists())
+
+    def test_classification_cli_rejects_truth_file_one_row_over_limit(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            write_classification_csv(root / "pred.csv", MAX_ROWS, "prediction")
+            write_classification_csv(root / "truth.csv", MAX_ROWS + 1, "label")
+            result = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm.csv"),
+                ],
+                root,
+            )
+            self.assertNotEqual(result.returncode, 0, result.stdout)
+            payload = json.loads(result.stdout)
+            self.assertIn("exceeds the evaluation limit", payload["error"])
+            self.assertIn("truth.csv", payload["error"])
+
+    def test_classification_cli_rejects_prediction_file_one_row_over_limit(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            write_classification_csv(root / "pred.csv", MAX_ROWS + 1, "prediction")
+            write_classification_csv(root / "truth.csv", MAX_ROWS, "label")
+            result = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm.csv"),
+                ],
+                root,
+            )
+            self.assertNotEqual(result.returncode, 0, result.stdout)
+            payload = json.loads(result.stdout)
+            self.assertIn("pred.csv", payload["error"])
+            self.assertIn("exceeds the evaluation limit", payload["error"])
+
+    def test_regression_cli_rejects_unequal_files_above_limit(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            write_regression_csv(root / "pred.csv", MAX_ROWS + 1, "prediction")
+            write_regression_csv(root / "truth.csv", MAX_ROWS + 2, "ground_truth")
+            result = run_tool(
+                REGRESSION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "ground_truth",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid.csv"),
+                ],
+                root,
+            )
+            self.assertNotEqual(result.returncode, 0, result.stdout)
+            payload = json.loads(result.stdout)
+            self.assertEqual(payload["status"], "error")
+            self.assertIn("exceeds the evaluation limit", payload["error"])
+
+    def test_classification_cli_accepts_exactly_max_rows(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            write_classification_csv(root / "pred.csv", MAX_ROWS, "prediction")
+            write_classification_csv(root / "truth.csv", MAX_ROWS, "label")
+            result = run_tool(
+                CLASSIFICATION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "label",
+                    "--allowed-root",
+                    str(root),
+                    "--classification-output-path",
+                    str(root / "cm.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            metrics = json.loads(result.stdout)["metrics"]
+            self.assertEqual(metrics["row_count"], MAX_ROWS)
+            self.assertEqual(metrics["accuracy"], 1.0)
+
+    def test_regression_cli_accepts_exactly_max_rows(self) -> None:
+        with tempfile.TemporaryDirectory() as tmp:
+            root = Path(tmp)
+            write_regression_csv(root / "pred.csv", MAX_ROWS, "prediction")
+            write_regression_csv(root / "truth.csv", MAX_ROWS, "ground_truth")
+            result = run_tool(
+                REGRESSION,
+                [
+                    "pred.csv",
+                    "truth.csv",
+                    "--pred-col",
+                    "prediction",
+                    "--truth-col",
+                    "ground_truth",
+                    "--run",
+                    "accuracy",
+                    "--allowed-root",
+                    str(root),
+                    "--accuracy-output-path",
+                    str(root / "resid.csv"),
+                ],
+                root,
+            )
+            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
+            metrics = json.loads(result.stdout)["metrics"]["accuracy"]
+            self.assertEqual(metrics["row_count"], MAX_ROWS)
+            self.assertEqual(metrics["mae"], 0.0)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

## 4. Benchmark Builder empty ECE

Repository: https://github.com/AI-ModCon/benchmark-builder
Base: `main` at `770747d39c0c67d3fd939a10e85cb6c16f020a12`
Diff file: `agent-3-institutional-technical/benchmark-builder/0001-ece-empty-input.patch`
Approval phrase after personal review: `approve benchmark-builder pull request`

Personal review, to be completed by Thomas. These boxes are intentionally unchecked.

- [ ] I reviewed the full diff line by line.
- [ ] I reviewed the title and description intended for external submission.
- [ ] I reviewed `scripts/metrics.py`, the five tests, and the CHANGELOG note.

### Title

```text
Reject empty input in expected_calibration_error
```

### Description

```text
expected_calibration_error currently returns ECE 0 and MCE 0 when y_true and y_prob are empty. There is then no evaluation evidence, and 0 is the score of a perfectly calibrated set of predictions. brier_score returns nan on the same empty input, and classification_report returns nan accuracy when there are no rows.

This change raises ValueError when either array is empty or the two arrays have different shapes. The docstring states that a missing evaluation is not a calibration error of zero. Existing behavior is unchanged for non-empty paired arrays, including a probability of exactly 1.0, which this function already counts in the closed last bin.

The repository checks in CONTRIBUTING.md were run locally, including both Codabench bundles and the Genesis skill validator. Five regression tests cover empty input, mismatched lengths, equally sized arrays with different shapes, the probability-1.0 case, and an ordinary one-sample case.

Substantial AI assistance was used to write this change. The empty-input result was executed against current main and again after the change.
```

### Exact final unified diff

```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 0f717ce..84e99c1 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,13 @@
 
 All changes since the first version, newest first.
 
+### Calibration input check
+
+- `scripts/metrics.py`: `expected_calibration_error` raises `ValueError` when
+  `y_true` or `y_prob` is empty, or when the two arrays have different shapes.
+  Empty input previously returned ECE 0 and MCE 0. A probability of exactly 1.0
+  is still counted in the last bin.
+
 ### Public-release fixes (2026-10-29)
 
 From the review in issue #7 (AI-ModCon/benchmark-builder):
diff --git a/scripts/metrics.py b/scripts/metrics.py
index 3e9790e..9b33a96 100644
--- a/scripts/metrics.py
+++ b/scripts/metrics.py
@@ -263,9 +263,19 @@ def expected_calibration_error(y_true, y_prob, n_bins=10):
     everywhere, which drops p == 1.0 from every bin; the two agree whenever no probability
     is exactly 1.0.) This is the calibration of the positive-class probability, not the
     "top-label confidence" ECE used for multi-class models; say which one the benchmark
-    reports."""
+    reports. Raises ValueError if either array is empty or the two arrays have
+    different shapes: ECE is undefined when there are no paired predictions,
+    and a missing evaluation is not a calibration error of zero."""
     y_true = np.asarray(y_true, dtype=float)
     y_prob = np.asarray(y_prob, dtype=float)
+    if y_true.size == 0 or y_prob.size == 0:
+        raise ValueError(
+            "expected_calibration_error: y_true and y_prob must be non-empty"
+        )
+    if y_true.shape != y_prob.shape:
+        raise ValueError(
+            "expected_calibration_error: y_true and y_prob must have the same shape"
+        )
     edges = np.linspace(0.0, 1.0, n_bins + 1)
     idx = np.clip(np.searchsorted(edges, y_prob, side="right") - 1, 0, n_bins - 1)
     ece, mce, n = 0.0, 0.0, len(y_true)
diff --git a/scripts/test_expected_calibration_error.py b/scripts/test_expected_calibration_error.py
new file mode 100644
index 0000000..7a589b4
--- /dev/null
+++ b/scripts/test_expected_calibration_error.py
@@ -0,0 +1,44 @@
+"""Regression tests for expected_calibration_error."""
+
+from __future__ import annotations
+
+import sys
+import unittest
+from pathlib import Path
+
+import numpy as np
+
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+from metrics import expected_calibration_error
+
+
+class ExpectedCalibrationErrorTests(unittest.TestCase):
+    def test_empty_arrays_are_rejected(self):
+        with self.assertRaises(ValueError):
+            expected_calibration_error([], [])
+
+    def test_mismatched_lengths_are_rejected(self):
+        with self.assertRaises(ValueError):
+            expected_calibration_error([0, 1], [0.2])
+
+    def test_same_size_different_shapes_are_rejected(self):
+        with self.assertRaises(ValueError):
+            expected_calibration_error(
+                np.array([0.0, 1.0]),
+                np.array([[0.2], [0.8]]),
+            )
+
+    def test_probability_one_is_counted(self):
+        result = expected_calibration_error([0, 1], [1.0, 1.0])
+        self.assertAlmostEqual(result["ece"], 0.5)
+        self.assertAlmostEqual(result["mce"], 0.5)
+
+    def test_ordinary_case_is_unchanged(self):
+        result = expected_calibration_error([1], [0.9])
+        self.assertAlmostEqual(result["ece"], 0.1)
+        self.assertAlmostEqual(result["mce"], 0.1)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

## 5. ALCF coding-agent verification guidance

Repository: https://github.com/argonne-lcf/user-guides
Base: `main` at `edacc0d8b9d1c4d479e0bd62b21307a18c06c2d4`
Diff file: `agent-3-institutional-technical/alcf-docs/0001-independent-check.patch`
Approval phrase after personal review: `approve ALCF docs pull request`

Personal review, to be completed by Thomas. These boxes are intentionally unchecked.

- [ ] I reviewed the full diff line by line.
- [ ] I reviewed the title and description intended for external submission.
- [ ] I reviewed the eight added lines and confirm the full diff.

### Title

```text
Add a result check to the AI coding agents page
```

### Description

```text
The AI coding agents page covers where an agent may run, which IRI limits to enforce, and which login-node commands to review. It does not cover how to check a scientific result after a job finishes.

This adds a short section. A submitted job, a finished PBS run, and a zero exit code do not show that a numerical result is correct. Before a generated analysis is used at scale, the result should be compared with a reference established outside that session. A reference stored on home or a project file system is not protected unless the agent is effectively blocked from writing it. If the agent can overwrite the expected value, the integrity of the independent check is not protected.

No new links. Vale reported no issues on the changed page. The command executed locally was `mkdocs build --strict`, which exited 0. The inbound-link check reported no invalid URLs.

AI tools were used to draft this section. The ALCF facts in the section were checked against the current page: IRI limits, login-node review, allocation charge, and writable home and project file systems.
```

### Exact final unified diff

```diff
diff --git a/docs/dev-environment/ai-coding-agents.md b/docs/dev-environment/ai-coding-agents.md
index d8c0df18..43a81e82 100644
--- a/docs/dev-environment/ai-coding-agents.md
+++ b/docs/dev-environment/ai-coding-agents.md
@@ -160,6 +160,14 @@ claude --model <model>
 Ollama listens on `localhost` by default. Do not expose it on a network interface: anyone who can reach the port can use it. Also note that Ollama "cloud" models (names ending in `:cloud`) run on Ollama's servers, not on your node, so your prompts and code leave ALCF.
 ///
 
+## Check a finished job against a reference the agent did not write
+
+The checks above cover where an agent may run, which account and node limits an IRI tool should enforce, and which commands on a login node need review. A job that submits, a PBS run that finishes, and a command that exits zero do not show that a numerical or scientific result is correct. A test written in the same session can repeat the same mistake. A statement from the model that the output looks right is not that check.
+
+Jobs the agent submits are charged to your project. Before a generated analysis is used at scale, compare the claim with a reference established outside that session. A reference stored on home or a project file system is not protected unless the agent is effectively blocked from writing it. Keep the reference where the agent cannot change it. A directory limit helps only when the permission mode and the approval settings actually block the write. If the agent can overwrite the expected value, the integrity of the independent check is not protected.
+
+Record the quantity, the input, the tolerance, how many cases were checked, and what was not checked.
+
 ## Related pages
 
 - [AI Guidance](ai-guidance.md): ALCF's best practices for AI agents
```

## 6. Confidence-threshold feature proposal

Status: submitted, open, not adopted at https://github.com/AI-ModCon/genesis-skills/issues/31. No Genesis interface implemented. Do not open a duplicate issue.
The public issue body differs from the prepared text below. The public issue is the submitted record.

```text
Optional feature: confidence-threshold evaluation for classification CSVs

uq-metrics-evaluator currently reports hard-label metrics and, when probabilities are present, ROC-AUC, log loss, ECE, MCE, and Brier score. It does not report coverage, conditional error among accepted predictions, or deferred share at a confidence threshold.

A small optional evaluator could take the same prediction and truth CSVs, plus either a predicted-class confidence column or class probabilities, and report those three quantities at one or more thresholds. Positive-class probability would be converted to predicted-class confidence before thresholding, because those two scores are not interchangeable.

On a tested six-row example, overall error is 0.50. At threshold 0.8, coverage is 4/6, conditional error among the accepted predictions is 1/4, and deferred share is 2/6. Deferred share is the fraction of predictions not accepted. It is not actual human-review workload.

Proposed optional CLI:

evaluate_selective_decision_tool.py predictions.csv ground_truth.csv \
  --pred-col prediction --truth-col label \
  [--confidence-col confidence] \
  [--prob-col positive_class_probability] \
  [--prob-cols class0 class1 ...] \
  [--positive-label 1] \
  [--threshold 0.8 | --thresholds 0.0 0.5 0.8 0.9 1.0]

This is a proposed addition. The current skill documentation does not require it. If it is useful, a separate script in the classification scripts directory would leave the existing classification output unchanged.
```

## 7. Key-based alignment question

Status: submitted, open, not adopted at https://github.com/AI-ModCon/genesis-skills/issues/32. No interface implemented. Do not open a duplicate issue.
The public issue body differs from the prepared text below. The public issue is the submitted record.

```text
evaluate_metrics_tool.py notes that split prediction and truth files are aligned by row, and that optional key-based alignment is unimplemented. On a two-row example whose id order differed, the current classification CLI reported accuracy 0.0; joining on id first reported accuracy 1.0.

Would you want an optional, backwards-compatible --id-col that leaves the default row-wise, requires unique keys in both files, errors on missing or unmatched keys, and keeps prediction-file order after the join? If a different join rule is preferred, I will wait for that before writing any interface.
```

## 8. NERSC independent-reference guidance

Repository: https://gitlab.com/NERSC/nersc.gitlab.io
Base: `main` at `886c6f07c0e8b2b0c7547d70b3a2593b9339ac62`
Diff file: `agent-3-institutional-technical/nersc/0001-independent-reference-check.patch`
Status: not opened. GitLab authentication is still required. Do not self-approve.
Approval phrase after personal review and authentication: `approve NERSC merge request`

Personal review, to be completed by Thomas. These boxes are intentionally unchecked.

- [ ] I reviewed the full NERSC diff line by line.
- [ ] I reviewed the merge-request title and description.
- [ ] I confirmed the overwrite sentence and the two rounded errors.

### Title

```text
Show that a same-session test can pass while repeating a numerical mistake
```

### Description

```text
Thank you for this contribution to docs.nersc.gov!

## Summary

Adds one section to the AI coding tools page, after "Verification Is the Whole Game" and before "Recommendations for Perlmutter."

The existing checks stay: a job that submits, a run that finishes, tests, whether the output makes sense, performance, and whether the explanation matches the log. The new section says those checks do not establish a scientific claim when the test was written in the same session as the code.

The worked example is an illustrative synthetic case, not a recorded agent incident. It is a composite trapezoid rule that applies `h` twice. A second function, written as if it came from the same session, makes the same mistake. Comparing the two functions passes and exits zero. Both are wrong against the integral of sine from 0 to pi, which is 2. At n = 64 the absolute error of either routine is 1.901844944, about 1.901845. The same routine with one factor of `h` has absolute error 0.000401611, about 0.000402. The comparison that catches the extra factor uses that known integral. The integral has to be established outside the generating session, and the generating agent must not be able to edit it.

Workspace-write mode can keep that reference outside the working directory only when the permission mode actually blocks the write. Full-access mode, or an approval setting that still allows the write, does not. The page's existing Perlmutter guidance is unchanged: launch from the working directory, and a change on CFS still needs permission.

No new links or images. This does not duplicate a section on current main. The page at 886c6f0 has no trapezoid example and no independent-reference section.

Drafted with an AI coding assistant. The numerical values were recomputed by executing the example, and the same rounded values were reproduced independently before this revision.

## Checks run locally on 19 December 2026

- `git apply --check` of this patch on a clean copy of 886c6f0: applied.
- `python3 test_independent_check.py`: 3 tests, OK. Absolute errors 1.901844944 and 0.000401611.
- `npx markdownlint-cli@0.45.0 --config .markdownlint.json` on the patched `docs/development/coding-agents/index.md`: exit 0.
- `mkdocs build --strict` after the existing documentation virtualenv: exit 0. A plugin printed a warning that MkDocs maintenance is changing. The built page contains the new section.
- `lychee` was not run. It is not installed in this environment. The patch adds no links.

## Submitters and reviewers please make sure

- [x] internal links are relative and to the .md file
- [x] avoid links named "here"
- [x] alt-text for images is descriptive
- [x] doesn't duplicate existing content
- [ ] spell check (no dedicated spell checker was run)
- [x] renders correctly (`mkdocs build --strict` exited 0)
- [x] does not include any identifiable information (real usernames, project names, etc)
```

### Exact final unified diff

```diff
diff --git a/docs/development/coding-agents/index.md b/docs/development/coding-agents/index.md
index 5b260cb..542bd3a 100644
--- a/docs/development/coding-agents/index.md
+++ b/docs/development/coding-agents/index.md
@@ -334,6 +334,80 @@ it runs to completion, whether tests pass, whether the output makes sense,
 whether performance is still acceptable, and whether the explanation matches
 the observed behavior. Trust should be proportional to evidence.
 
+## Check a scientific claim against a reference the agent did not write
+
+The checks in the previous section catch a job that will not submit, a crash,
+a test failure, and an explanation that does not match the log. They do not,
+by themselves, establish a scientific claim. A test written in the same
+session as the code can repeat the same mistake. A zero exit code does not
+identify that mistake. Neither does a statement from the model that it is
+confident or that the result makes sense.
+
+Before a generated analysis, reduction, or numerical routine is used at
+scale, compare the claim with a reference established independently of that
+session. The generating agent must not be able to modify the reference:
+
+1. Write down the quantity, the input, and the tolerance.
+2. Compute that quantity from a reference the generating session did not
+   write. A reference can be an analytical result, a value taken from a
+   paper or a data release, the residual of a conservation law, or a second
+   implementation you already trust.
+3. Keep that reference where the agent cannot change it, and confirm the
+   boundary before you rely on it. Workspace-write mode, described below,
+   does this when the reference sits outside the working directory and the
+   agent's permission mode blocks writes there. An agent in full-access
+   mode, or one whose approval settings still allow the write, can replace
+   the expected value. Check the effective permissions. If the agent can
+   overwrite the expected value, the integrity of the independent check is
+   not protected.
+4. Record how many cases you checked, how many disagreed, the tolerance,
+   and what you did not check.
+
+### Example: a passing test that repeats the bug
+
+This is an illustrative synthetic example, not a recorded agent incident. The
+composite trapezoid rule below applies the factor of `h` twice. The second
+function is written as if it came from the same session and makes the same
+mistake:
+
+```python
+def trap(f, a, b, n):
+    h = (b - a) / n
+    total = 0.5 * (f(a) + f(b))
+    for i in range(1, n):
+        total += f(a + i * h)
+    return total * h * h
+
+
+def same_session_trap(f, a, b, n):
+    h = (b - a) / n
+    total = 0.5 * (f(a) + f(b))
+    for i in range(1, n):
+        total += f(a + i * h)
+    return total * h * h
+```
+
+A test written beside those functions still passes, and the process exits
+zero:
+
+```python
+import math
+
+
+def f(x):
+    return math.sin(x)
+
+
+assert abs(trap(f, 0, math.pi, 64) - same_session_trap(f, 0, math.pi, 64)) < 1e-12
+```
+
+The two routines agree because both apply `h` twice. They do not agree with
+the integral of sine from 0 to pi, which is 2. At `n = 64`, the absolute
+error of either routine against that integral is about 1.901845. The same
+routine with a single factor of `h` has an absolute error of about 0.000402.
+The comparison that catches the extra factor uses the known integral, which
+the generating session did not write and must not be able to edit.
+
 ## Recommendations for Perlmutter
 
 Coding agents act on your behalf and have the same permissions that you
```

## Tests actually executed

- Genesis ECE: unfixed CLI reproduced ECE 0 and MCE 0. After the patch, 6 calibration tests passed. Root tests 17 + 32 passed. Skill validator 0 errors. `make lint`, `pre-commit run --all-files`, and `make verify-new-skill` exited 0.
- Genesis column-role: 10 production-path tests passed after the `source_column_name` correction, including both prefixed-label counterexamples and the prediction-filename assertions. The patch applies alone and with the ECE and row-limit patches.
- Genesis row-limit: 6 production-path tests passed. Exactly 500,000 rows were accepted. Overflow of either input was rejected. `pre-commit` passed with the existing local lint tools.
- Genesis stacked tree with the current ECE, column-role, and row-limit patches: 22 tests passed, 6 + 10 + 6, after the column-role correction.
- Benchmark Builder: unfixed empty call returned ECE 0 and MCE 0. After the patch, 5 tests passed. `py_compile` and `bash -n` passed. Both Codabench bundles validated at tiers 1–3. Skill validator 0 errors.
- ALCF docs: Vale 0/0/0. After Git 2.56.1, `mkdocs build --strict` exited 0 on the unpatched and patched trees. Inbound-link check: 13 valid, 0 invalid.
- NERSC: patch applies to `886c6f0`. 3 numerical tests passed. markdownlint exit 0. `mkdocs build --strict` exit 0.
- Confidence-threshold prototype: 8 tests passed. Not a Genesis repository change.

## Remaining limitations

- Thomas has not completed the mandatory personal reviews. No review box in this file is checked.
- NERSC remains blocked on GitLab authentication. `lychee` was not run. Spell check was not run.
- Benchmark Builder has no in-repository caller of `expected_calibration_error`.
- Genesis row-limit documentation in Benchmark Builder `references/metrics-and-uq.md` still describes the current unfixed silent 500,000-row read. That sentence is accurate for current Genesis `main`.
- The confidence-threshold prototype reports deferred share as `review_share`. A later Genesis interface should not imply measured human-review work.
- Key-based alignment remains a question. The suggested `--id-col` behavior is not established by the repository TODO.
- OATutor `#155` and ALCF skills `#8` are already open and are outside this personal-review set.
- Genesis issues `#31` and `#32` are open. They are not reviewed, merged, or adopted.

## Approval phrases

- `approve genesis-skills pull request`
- `approve genesis column-role pull request`
- `approve genesis max-rows pull request`
- `approve benchmark-builder pull request`
- `approve ALCF docs pull request`
- `approve NERSC merge request`
- Confidence-threshold proposal already submitted: https://github.com/AI-ModCon/genesis-skills/issues/31
- Key-alignment question already submitted: https://github.com/AI-ModCon/genesis-skills/issues/32
