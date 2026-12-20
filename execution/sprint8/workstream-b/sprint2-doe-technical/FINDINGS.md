# DOE Technical Contributions Sprint 2 — findings

19 December 2026. Nothing in this sprint was submitted. The existing six-contribution queue was left unchanged: OATutor `#155` and ALCF skills `#8` remain open; Genesis ECE, Benchmark Builder, and ALCF docs remain held for line-by-line review; the NERSC merge request remains blocked on GitLab credentials.

Genesis Skills `main` is still `70dce5aca946e2804f9b8579da01910cd2861858`.

## Priority 1 — column-name collision

Independently reproduced on the current classification CLI. Two files both used a column named `label`. Predicted labels `[1, 0]`, true labels `[0, 1]`.

| Run | accuracy | macro F1 | confusion matrix |
| --- | --- | --- | --- |
| `--pred-col label --truth-col label` | 1.0 | 1.0 | identity |
| same values, prediction column renamed to `prediction` | 0.0 | 0.0 | off-diagonal |

The working frame is built as a dict keyed by the supplied column names. When those names collide, the truth series is overwritten.

The same pattern is present in the regression evaluator:

- Accuracy, colliding `label` columns: the residual artifact was written with zero residuals, then the CLI exited 1 with `cannot convert float NaN to integer`. After renaming the prediction column, MAE and RMSE were both 1.0.
- Calibration, `--uncertainty-col label` with `--truth-col label`: `mean_calibration_error` 0.335 and `nll` 3.762. The same numbers in a column named `sigma` gave 0.49 and 8.54.
- Classification calibration, `--prob-col label` with `--truth-col label`: CLI error `4 classes found`. The renamed probability column scored accuracy 0.0 and Brier 0.81.

A coherent correction is prepared in `genesis-column-roles/`. After the patch, the colliding classification CLI returned accuracy 0.0 and the off-diagonal matrix; the colliding regression CLI returned MAE 1.0 with residual artifacts `truth:label` / `prediction:label` and residuals `[-1.0, 1.0]`; the colliding calibration CLI returned 0.49 and 8.54; the colliding probability CLI returned Brier 0.81. Distinct names kept the original residual labels. Default CLI names still scored. Ten production-path tests passed.

This packet touches `evaluate_classification_tool.py`, which the existing ECE packet also touches. The two patches edit different functions. The row-limit packet edits the loaders. All three patches apply independently to current `main` and also apply together.

## Priority 2 — evaluation data integrity

`pd.read_csv(..., nrows=MAX_ROWS)` with `MAX_ROWS=500000` was reproduced on both loaders.

- Files with 500001 and 500002 data rows each loaded as 500000 rows.
- Classification of those files reported accuracy 1.0 and `row_count` 500000, with no warning.
- Classification of a 500000-row prediction file and a 500001-row truth file also reported accuracy 1.0 and `row_count` 500000.
- Regression of 500001 versus 500002 identical non-zero rows reported MAE 0.0, R² 1.0, and `row_count` 500000.

`csv_reader_tool.py` already counts the full file and sets `sampled` when it inspects only 50,000 rows. The evaluation loaders do not.

Benchmark Builder `references/metrics-and-uq.md` documents the silent 500,000-row read.

A rejection patch is prepared in `genesis-max-rows/`. After the patch, overflowing CLI calls exited with an error that names the file and the 500000-row limit, and wrote no confusion matrix. Prediction-file overflow and truth-file overflow are each rejected when the other file is at the limit. Files with exactly 500000 rows still evaluate. Six production-path tests passed.

Key-based alignment was investigated and not implemented. See `genesis-key-alignment/INVESTIGATION.md` and `genesis-key-alignment/PROPOSAL.md`. The maintainer-preferred interface is not recorded in the repository.

The final review packet, including complete diffs and exact pull-request wording, is `REVIEW_PACKET.md`.

## Priority 3 — confidence-based decision evaluation

`uncertainty-quantification/SKILL.md` recommends abstention policies and risk-coverage curves. That skill is an analysis guide. `uq-metrics-evaluator` currently returns accuracy, F1, ROC-AUC, ECE, and related artifacts. No repository script computes coverage, residual error among accepted predictions, or review share.

This is a possible extension, not a demonstrated omission. The current `uq-metrics-evaluator` guidance does not require this implementation. A tested proposal, proposed interface, and synthetic example are in `genesis-selective-decision/`. It is not a pull-request packet.

## Priority 4 — LLNL/AMS

`develop` is `de4d06091d308ab0a0f7070dd3f3cc79c060086e` (18 December 2026, merge of `#215`). Contribution instructions say to open pull requests against `develop`. Recent merges include `#202`, `#211`, and `#215`.

No production Livermore system was accessed. Torch is not installed here, and the C++ Catch2 suite was not built. AMS Python tests need the `ams` package or a built C++ codec; they did not run to completion.

Code inspection of the current uncertainty gate found `predicate = uncertainty < threshold`. Equality therefore falls back to physics. `#202` already reduces per-output uncertainty by a max. No new local synthetic failure was reproduced, so no AMS packet was prepared. See `ams/INVESTIGATION.md`.

## Priority 5 — broader discovery

See `discovery/SCREENED.md`. No additional submission packet was prepared.

## Disclosure and review

Genesis Skills `CONTRIBUTING.md` requires line-by-line review of AI-assisted code and disclosure in the pull request. The prepared Genesis descriptions include that disclosure. Do not open either Genesis packet until that review is confirmed.
