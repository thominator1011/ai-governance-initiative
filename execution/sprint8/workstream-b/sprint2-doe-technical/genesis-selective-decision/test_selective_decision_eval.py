"""Tests for the selective-decision evaluation proposal."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from selective_decision_eval import (
    binary_predicted_class_confidence,
    evaluate_from_csv,
    evaluate_risk_coverage,
    evaluate_threshold_decisions,
    positive_class_confidence,
    predicted_class_confidence,
)
from synthetic_example import write_synthetic_csvs


SCRIPT = Path(__file__).resolve().parent / "selective_decision_eval.py"


class SelectiveDecisionEvalTests(unittest.TestCase):
    def test_predicted_class_confidence_differs_from_positive_class_probability(self) -> None:
        positive = np.array([0.1, 0.8])
        predicted = np.array([0, 1])
        class_confidence = binary_predicted_class_confidence(predicted, positive, positive_label=1)
        np.testing.assert_allclose(class_confidence, [0.9, 0.8])
        np.testing.assert_allclose(positive_class_confidence(positive), [0.1, 0.8])
        matrix = np.array([[0.9, 0.1], [0.2, 0.8]])
        np.testing.assert_allclose(predicted_class_confidence(matrix), [0.9, 0.8])

    def test_threshold_ties_are_accepted_together(self) -> None:
        result = evaluate_threshold_decisions(
            y_true=np.array([0, 1, 1]),
            y_pred=np.array([0, 0, 1]),
            confidence=np.array([0.7, 0.7, 0.4]),
            threshold=0.7,
        )
        self.assertEqual(result["n_accepted"], 2)
        self.assertAlmostEqual(result["coverage"], 2 / 3)
        self.assertEqual(result["residual_error"], 0.5)
        self.assertAlmostEqual(result["review_share"], 1 / 3)

    def test_empty_accepted_set_has_undefined_residual_error(self) -> None:
        result = evaluate_threshold_decisions(
            y_true=np.array([0, 1]),
            y_pred=np.array([0, 1]),
            confidence=np.array([0.2, 0.3]),
            threshold=0.9,
        )
        self.assertEqual(result["coverage"], 0.0)
        self.assertIsNone(result["residual_error"])
        self.assertEqual(result["review_share"], 1.0)

    def test_threshold_endpoints(self) -> None:
        truth = np.array([0, 1, 1])
        pred = np.array([0, 1, 0])
        confidence = np.array([0.0, 1.0, 0.6])
        at_zero = evaluate_threshold_decisions(truth, pred, confidence, 0.0)
        at_one = evaluate_threshold_decisions(truth, pred, confidence, 1.0)
        self.assertEqual(at_zero["coverage"], 1.0)
        self.assertAlmostEqual(at_zero["residual_error"], 1 / 3)
        self.assertEqual(at_zero["review_share"], 0.0)
        self.assertEqual(at_one["n_accepted"], 1)
        self.assertEqual(at_one["residual_error"], 0.0)
        self.assertAlmostEqual(at_one["review_share"], 2 / 3)

    def test_rejects_threshold_outside_unit_interval(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_threshold_decisions(
                y_true=np.array([0]),
                y_pred=np.array([0]),
                confidence=np.array([0.5]),
                threshold=1.1,
            )

    def test_risk_coverage_curve_reports_each_threshold(self) -> None:
        curve = evaluate_risk_coverage(
            y_true=np.array([1, 0, 1, 0, 1, 0]),
            y_pred=np.array([1, 0, 1, 1, 0, 1]),
            confidence=np.array([0.95, 0.90, 0.88, 0.91, 0.55, 0.45]),
            thresholds=[0.0, 0.8, 1.0],
        )
        self.assertEqual([row["threshold"] for row in curve], [0.0, 0.8, 1.0])
        self.assertAlmostEqual(curve[0]["coverage"], 1.0)
        self.assertAlmostEqual(curve[0]["residual_error"], 0.5)
        self.assertAlmostEqual(curve[1]["coverage"], 4 / 6)
        self.assertAlmostEqual(curve[1]["residual_error"], 0.25)
        self.assertEqual(curve[2]["n_accepted"], 0)
        self.assertIsNone(curve[2]["residual_error"])

    def test_csv_cli_converts_positive_class_probability(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pred_path, truth_path = write_synthetic_csvs(root)
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(pred_path),
                    str(truth_path),
                    "--pred-col",
                    "prediction",
                    "--truth-col",
                    "label",
                    "--prob-col",
                    "prob",
                    "--positive-label",
                    "1",
                    "--threshold",
                    "0.8",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["status"], "ok")
            self.assertAlmostEqual(payload["overall_error"], 0.5)
            point = payload["curve"][0]
            self.assertAlmostEqual(point["coverage"], 4 / 6)
            self.assertAlmostEqual(point["residual_error"], 0.25)
            self.assertAlmostEqual(point["review_share"], 2 / 6)

    def test_csv_path_rejects_two_confidence_sources(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pred_path, truth_path = write_synthetic_csvs(root)
            with self.assertRaises(ValueError):
                evaluate_from_csv(
                    pred_path,
                    truth_path,
                    pred_col="prediction",
                    truth_col="label",
                    thresholds=[0.8],
                    confidence_col="prob",
                    prob_col="prob",
                )


if __name__ == "__main__":
    unittest.main()
