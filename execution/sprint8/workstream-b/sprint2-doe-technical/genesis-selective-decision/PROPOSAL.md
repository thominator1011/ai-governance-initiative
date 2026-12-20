# Confidence-threshold decision evaluation — feature proposal

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
No pull request was prepared. No Genesis interface was added.

This is an optional feature proposal. The current `uq-metrics-evaluator` contract does not require coverage, conditional error among accepted predictions, or deferred share. `uq-metrics-evaluator/SKILL.md` promises accuracy, F1, ROC-AUC, ECE, and calibration artifacts. The current skill documentation does not require this implementation.

`uncertainty-quantification/SKILL.md` recommends abstention policies and risk-coverage curves when that skill inspects a user's repository. It does not ship an evaluator.

## Best integration point

A separate optional script in `uq-metrics-evaluator/scripts/` is the best later integration point. The classification tool already loads predicted labels, truth labels, and optional `--prob-col` / `--prob-cols`. Keeping a separate script leaves the current classification output unchanged until maintainers accept the feature.

## Proposed optional CLI interface

```text
evaluate_selective_decision_tool.py predictions.csv ground_truth.csv \
  --pred-col prediction \
  --truth-col label \
  [--confidence-col confidence] \
  [--prob-col positive_class_probability] \
  [--prob-cols class0 class1 ...] \
  [--positive-label 1] \
  [--threshold 0.8 | --thresholds 0.0 0.5 0.8 0.9 1.0]
```

- Require exactly one confidence source.
- `--confidence-col` is already predicted-class confidence.
- `--prob-col` is a positive-class probability and is converted before thresholding: confidence = p if the predicted class is the positive label, otherwise 1 - p.
- `--prob-cols` uses the maximum class probability.
- Accept a row when confidence >= threshold. Ties at the threshold are accepted together.
- Keep the current row-wise alignment contract.

## Quantities

- **Coverage**: accepted predictions divided by all predictions.
- **Conditional error among accepted predictions**: error rate on the accepted set only. Undefined when nothing is accepted.
- **Deferred share**: predictions not accepted at the threshold, divided by all predictions. This is the complement of coverage.
- Deferred share is not actual human-review workload. Workload depends on whether deferred items are reviewed, how long each review takes, whether accepted errors are also inspected, and how review is staffed.

The prototype currently reports the deferred share as `review_share`. A later Genesis interface should use a name that does not imply measured human-review work.

## Tested numerical example

Six binary rows. Positive-class probabilities `[0.95, 0.10, 0.88, 0.91, 0.45, 0.55]`. Predicted labels `[1, 0, 1, 1, 0, 1]`. True labels `[1, 0, 1, 0, 1, 0]`.

Predicted-class confidence is `[0.95, 0.90, 0.88, 0.91, 0.55, 0.55]`. Using the positive-class probability itself as confidence would treat the second row as 0.10, even though the predicted class 0 has confidence 0.90.

| Threshold | Coverage | Conditional error among accepted predictions | Deferred share |
| --- | --- | --- | --- |
| 0.0 | 6/6 = 1.00 | 3/6 = 0.50 | 0/6 = 0.00 |
| 0.8 | 4/6 ≈ 0.67 | 1/4 = 0.25 | 2/6 ≈ 0.33 |
| 0.9 | 3/6 = 0.50 | 1/3 ≈ 0.33 | 3/6 = 0.50 |
| 1.0 | 0/6 = 0.00 | undefined | 6/6 = 1.00 |

Overall error is 0.50. At threshold 0.8, coverage is 4/6, one of the four accepted predictions is wrong, and two predictions are deferred. The deferred share is 2/6. That number is not a measurement of human-review time or staffing.

`python -m unittest test_selective_decision_eval.py` reported 8 passing tests.

## Maintainer-facing proposal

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

Submitted as https://github.com/AI-ModCon/genesis-skills/issues/31. Open. Not adopted. Do not open a duplicate issue.
