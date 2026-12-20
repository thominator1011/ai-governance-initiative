"""Coverage, residual error, and review share at a confidence threshold.

Predicted-class confidence is the score of the chosen class. Positive-class
probability is a binary score for one designated class. These are not
interchangeable: a binary prediction of class 0 with positive-class probability
0.1 has predicted-class confidence 0.9.

This module is a proposal prototype. It is not part of the Genesis Skills
repository and is not required by the current uq-metrics-evaluator contract.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd


def predicted_class_confidence(
    class_probabilities: np.ndarray,
) -> np.ndarray:
    """Return the probability of the predicted class for each row."""
    probs = np.asarray(class_probabilities, dtype=float)
    if probs.ndim != 2:
        raise ValueError("class_probabilities must have shape (n_samples, n_classes).")
    if probs.shape[0] == 0:
        return np.asarray([], dtype=float)
    return probs.max(axis=1)


def positive_class_confidence(positive_class_probability: np.ndarray) -> np.ndarray:
    """Treat a positive-class probability as a confidence only for that class.

    This helper exists to keep the two scores distinct. Callers who threshold
    predicted-class confidence for binary decisions should convert first:
    confidence = p if predicted class is positive else 1 - p.
    """
    scores = np.asarray(positive_class_probability, dtype=float)
    if scores.ndim != 1:
        raise ValueError("positive_class_probability must be one-dimensional.")
    return scores


def binary_predicted_class_confidence(
    predicted_labels: np.ndarray,
    positive_class_probability: np.ndarray,
    positive_label: object = 1,
) -> np.ndarray:
    """Convert positive-class probability into predicted-class confidence."""
    labels = np.asarray(predicted_labels)
    probs = np.asarray(positive_class_probability, dtype=float)
    if labels.shape != probs.shape:
        raise ValueError("predicted_labels and positive_class_probability must have the same shape.")
    return np.where(labels == positive_label, probs, 1.0 - probs)


def evaluate_threshold_decisions(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    confidence: np.ndarray,
    threshold: float,
) -> dict[str, Optional[float]]:
    """Score coverage, residual error, and review share at one threshold.

    A prediction is accepted when confidence >= threshold. Tied scores at the
    threshold are accepted together. Threshold 0 accepts every finite
    confidence in [0, 1]. Threshold 1 accepts only confidence >= 1.

    Residual error is undefined when the accepted set is empty and is returned
    as None. Review share is the complement of coverage.
    """
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must be in [0, 1].")

    truth = np.asarray(y_true)
    pred = np.asarray(y_pred)
    scores = np.asarray(confidence, dtype=float)
    if not (len(truth) == len(pred) == len(scores)):
        raise ValueError("y_true, y_pred, and confidence must have the same length.")
    if len(truth) == 0:
        raise ValueError("No predictions were provided.")
    if np.any(~np.isfinite(scores)):
        raise ValueError("confidence contains non-finite values.")

    accepted = scores >= threshold
    n = len(truth)
    n_accepted = int(accepted.sum())
    coverage = n_accepted / n
    review_share = 1.0 - coverage
    if n_accepted == 0:
        residual_error = None
    else:
        residual_error = float(np.mean(truth[accepted] != pred[accepted]))
    return {
        "threshold": float(threshold),
        "coverage": float(coverage),
        "residual_error": residual_error,
        "review_share": float(review_share),
        "n_accepted": n_accepted,
        "n_reviewed": n - n_accepted,
        "n_total": n,
    }


def evaluate_risk_coverage(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    confidence: np.ndarray,
    thresholds: list[float],
) -> list[dict[str, Optional[float]]]:
    """Evaluate coverage and residual error at each requested threshold."""
    if not thresholds:
        raise ValueError("At least one threshold is required.")
    return [
        evaluate_threshold_decisions(y_true, y_pred, confidence, threshold)
        for threshold in thresholds
    ]


def _confidence_from_frame(
    pred_df: pd.DataFrame,
    pred_col: str,
    confidence_col: Optional[str],
    prob_col: Optional[str],
    prob_cols: Optional[list[str]],
    positive_label: str,
) -> np.ndarray:
    provided = [name for name, value in (
        ("--confidence-col", confidence_col),
        ("--prob-col", prob_col),
        ("--prob-cols", prob_cols),
    ) if value]
    if len(provided) != 1:
        raise ValueError(
            "Provide exactly one of --confidence-col, --prob-col, or --prob-cols."
        )
    if confidence_col:
        if confidence_col not in pred_df.columns:
            raise ValueError(
                f"Confidence column '{confidence_col}' not found. "
                f"Available: {pred_df.columns.tolist()}"
            )
        return pred_df[confidence_col].to_numpy(dtype=float)
    if prob_col:
        if prob_col not in pred_df.columns:
            raise ValueError(
                f"Probability column '{prob_col}' not found. "
                f"Available: {pred_df.columns.tolist()}"
            )
        return binary_predicted_class_confidence(
            pred_df[pred_col].astype(str).to_numpy(),
            pred_df[prob_col].to_numpy(dtype=float),
            positive_label=positive_label,
        )
    missing = [column for column in prob_cols or [] if column not in pred_df.columns]
    if missing:
        raise ValueError(
            f"Probability column(s) {missing} not found. "
            f"Available: {pred_df.columns.tolist()}"
        )
    return predicted_class_confidence(pred_df[prob_cols].to_numpy(dtype=float))


def evaluate_from_csv(
    predictions_path: Path,
    ground_truth_path: Path,
    pred_col: str,
    truth_col: str,
    thresholds: list[float],
    confidence_col: Optional[str] = None,
    prob_col: Optional[str] = None,
    prob_cols: Optional[list[str]] = None,
    positive_label: str = "1",
) -> dict[str, object]:
    """Load two CSVs row-wise and score the requested thresholds."""
    pred_df = pd.read_csv(predictions_path)
    truth_df = pred_df if predictions_path == ground_truth_path else pd.read_csv(ground_truth_path)
    if pred_col not in pred_df.columns:
        raise ValueError(
            f"Prediction column '{pred_col}' not found. Available: {pred_df.columns.tolist()}"
        )
    if truth_col not in truth_df.columns:
        raise ValueError(
            f"Truth column '{truth_col}' not found. Available: {truth_df.columns.tolist()}"
        )
    if len(pred_df) != len(truth_df):
        raise ValueError(
            f"Prediction ({len(pred_df)}) and truth ({len(truth_df)}) row counts differ."
        )
    confidence = _confidence_from_frame(
        pred_df, pred_col, confidence_col, prob_col, prob_cols, positive_label
    )
    y_true = truth_df[truth_col].astype(str).to_numpy()
    y_pred = pred_df[pred_col].astype(str).to_numpy()
    curve = evaluate_risk_coverage(y_true, y_pred, confidence, thresholds)
    overall_error = float(np.mean(y_true != y_pred))
    return {
        "status": "ok",
        "overall_error": overall_error,
        "n_total": int(len(y_true)),
        "curve": curve,
    }


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Evaluate coverage, residual error, and review share at one or more "
            "confidence thresholds. Predicted-class confidence is required; "
            "a positive-class probability is converted before thresholding."
        )
    )
    parser.add_argument("predictions_path")
    parser.add_argument("ground_truth_path")
    parser.add_argument("--pred-col", default="prediction")
    parser.add_argument("--truth-col", default="label")
    parser.add_argument("--confidence-col", default=None)
    parser.add_argument("--prob-col", default=None)
    parser.add_argument("--prob-cols", nargs="+", default=None)
    parser.add_argument("--positive-label", default="1")
    parser.add_argument("--threshold", type=float, default=None)
    parser.add_argument("--thresholds", nargs="+", type=float, default=None)
    args = parser.parse_args(argv)

    if args.threshold is not None and args.thresholds is not None:
        print(json.dumps({"status": "error", "error": "Use --threshold or --thresholds, not both."}))
        return 1
    if args.threshold is None and args.thresholds is None:
        thresholds = [0.0, 0.5, 0.7, 0.8, 0.9, 1.0]
    elif args.threshold is not None:
        thresholds = [args.threshold]
    else:
        thresholds = list(args.thresholds)

    try:
        payload = evaluate_from_csv(
            Path(args.predictions_path),
            Path(args.ground_truth_path),
            pred_col=args.pred_col,
            truth_col=args.truth_col,
            thresholds=thresholds,
            confidence_col=args.confidence_col,
            prob_col=args.prob_col,
            prob_cols=args.prob_cols,
            positive_label=args.positive_label,
        )
    except Exception as exc:  # prototype CLI: surface the failure as JSON
        print(json.dumps({"status": "error", "error": str(exc)}))
        return 1
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
