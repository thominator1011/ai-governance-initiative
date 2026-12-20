"""Synthetic examples for the confidence-threshold evaluation prototype."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from selective_decision_eval import (
    binary_predicted_class_confidence,
    evaluate_from_csv,
    evaluate_risk_coverage,
    positive_class_confidence,
)


def write_synthetic_csvs(directory: Path) -> tuple[Path, Path]:
    """Six binary rows with mixed confidence and two errors.

    Rows 0-2 are confident and correct. Row 3 is a confident error. Rows 4-5
    are low-confidence errors. Overall error is 3/6. Threshold 0.8 keeps the
    four high-confidence rows, of which one is wrong.
    """
    pred = pd.DataFrame(
        {
            "id": [0, 1, 2, 3, 4, 5],
            "prediction": [1, 0, 1, 1, 0, 1],
            "prob": [0.95, 0.10, 0.88, 0.91, 0.45, 0.55],
        }
    )
    truth = pd.DataFrame({"id": [0, 1, 2, 3, 4, 5], "label": [1, 0, 1, 0, 1, 0]})
    pred_path = directory / "pred.csv"
    truth_path = directory / "truth.csv"
    pred.to_csv(pred_path, index=False)
    truth.to_csv(truth_path, index=False)
    return pred_path, truth_path


def main() -> None:
    directory = Path(__file__).resolve().parent / "synthetic"
    directory.mkdir(exist_ok=True)
    pred_path, truth_path = write_synthetic_csvs(directory)
    pred = pd.read_csv(pred_path)
    truth = pd.read_csv(truth_path)
    predicted = pred["prediction"].to_numpy()
    positive = pred["prob"].to_numpy(dtype=float)
    class_confidence = binary_predicted_class_confidence(predicted, positive, positive_label=1)
    payload = {
        "positive_class_probability": positive.tolist(),
        "predicted_class_confidence": class_confidence.tolist(),
        "positive_class_as_confidence": positive_class_confidence(positive).tolist(),
        "evaluation": evaluate_from_csv(
            pred_path,
            truth_path,
            pred_col="prediction",
            truth_col="label",
            thresholds=[0.0, 0.5, 0.8, 0.9, 1.0],
            prob_col="prob",
            positive_label="1",
        ),
        "curve_from_predicted_class_confidence": evaluate_risk_coverage(
            truth["label"].astype(str).to_numpy(),
            pred["prediction"].astype(str).to_numpy(),
            class_confidence,
            [0.0, 0.8],
        ),
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
