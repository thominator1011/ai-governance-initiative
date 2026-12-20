# Genesis Skills column-role correction — opened

Public pull request: https://github.com/AI-ModCon/genesis-skills/pull/34
Status: submitted, open, not adopted.

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
Patch: `0001-column-roles.patch`
Do not open until Thomas approves. Line-by-line review is required by CONTRIBUTING.md.

This packet is independent of the ECE last-bin packet and of the row-limit packet. Each patch applies to current `main` on its own. The three patches also apply together.

## Title

```text
Keep prediction, truth, and uncertainty columns distinct when names collide
```

## Description

```text
The classification and regression evaluators build a working table by writing each selected series into a dictionary keyed by the CSV column name. If the prediction file and the truth file both use a column named label, the truth series is overwritten. The classification CLI then scores the prediction column against itself.

On current main, predicted labels [1, 0] and true labels [0, 1], both stored in a column named label, produced accuracy 1.0 and macro F1 1.0. Renaming only the prediction column to prediction, without changing any values, produced accuracy 0.0 and macro F1 0.0. The same overwrite is present in regression accuracy and in regression calibration when the uncertainty column shares the truth column name. A classification probability column named label likewise collides with the truth column.

This change assembles the working table by semantic role: prediction, truth, and uncertainty or probability. Artifact labels keep the original column names when those names are distinct and do not collide with residual, abs_residual, or pct_diff. When two roles share a name, or a source name matches a generated metric label, the residual artifact uses role-prefixed labels. Labels are assigned in a fixed role order, and a numeric suffix is added if a preferred label is already taken, so source labels and generated metric labels remain unique. Residual values remain y_true - y_pred. Existing default column names, including prediction/label for classification and prediction/ground_truth for regression, continue to score as before.

python -m unittest test_column_role_alignment.py reported 10 passing tests. Those tests invoke the classification and regression command-line tools. They cover colliding labels, distinct names, residual artifacts, a truth column named residual, the two cases where a role-prefixed label would otherwise collide with the other source name, binary and multiclass probability columns named label, and a regression uncertainty column named label. The regression tests also confirm that artifact descriptions still name the original prediction file.

Substantial AI assistance was used to write this change. The colliding-column cases above were executed against current main and again after the change.
```
