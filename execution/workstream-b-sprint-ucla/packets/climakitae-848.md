# climakitae issue #848 — unpublished packet

Issue: https://github.com/cal-adapt/climakitae/issues/848  
Base: `main` `99ff1266e09d7d2ad33d068118bd2b58cfe71090`  
Patch: `../climakitae/848.patch`  
Status: locally reproduced and tested. Not submitted.

## Defect

Return-values mode writes `return_periods` and `return_probabilities`. Those derived arrays inherit the input variable’s `units` and `long_name` because `apply_ufunc` keeps input attributes. This is output-variable metadata. It is separate from the `one_in_x` coordinate labels in PR #845.

The issue title names `return_values` / `return_probabilities`. The body and snippet are return-values mode.

## Tests

```text
pytest tests/new_core/processors/test_metric_one_in_x.py
91 passed, 26 warnings in 45.51s
black --check: clean
```

Full suite and notebooks were not run.

## Draft PR

See `REVIEW_DASHBOARD.md`. Do not publish until Thomas approves, and preferably after #845 finishes remaining review.
