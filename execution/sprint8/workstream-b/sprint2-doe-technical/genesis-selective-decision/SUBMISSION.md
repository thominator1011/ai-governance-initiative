# Confidence-threshold proposal — submitted

Repository: https://github.com/AI-ModCon/genesis-skills
Public issue: https://github.com/AI-ModCon/genesis-skills/issues/31
Status: submitted, open, not adopted. Author `thominator1011`. Created 20 December 2026. No comments.
Do not open a duplicate issue.

The prepared packet text below was not the body posted on issue #31. The public issue is the submitted record.

## Title

```text
Optional confidence-threshold evaluation for classification CSVs
```

## Body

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

Substantial AI assistance was used to prepare this proposal. The six-row example and the prototype tests were executed locally. No Genesis interface is included.
```
