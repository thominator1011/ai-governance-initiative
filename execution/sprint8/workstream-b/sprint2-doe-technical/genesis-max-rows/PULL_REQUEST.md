# Genesis Skills evaluation row-limit correction — opened

Public pull request: https://github.com/AI-ModCon/genesis-skills/pull/35
Status: submitted, open, not adopted.

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
Patch: `0001-max-rows.patch`
Do not open until Thomas approves. Line-by-line review is required by CONTRIBUTING.md.

This packet is independent of the ECE last-bin packet and of the column-role packet. Each patch applies to current `main` on its own. The three patches also apply together.

## Title

```text
Reject evaluation CSVs that exceed the 500000-row limit
```

## Description

```text
Both evaluation loaders read at most 500000 rows with pandas nrows. A file with 500001 rows and a file with 500002 rows were each loaded as 500000 rows. The classification CLI then reported accuracy 1.0 and row_count 500000 for those unequal files. A 500000-row prediction file and a 500001-row truth file were also scored as 500000 matching rows. The reverse case, a 500001-row prediction file and a 500000-row truth file, was likewise truncated. The regression CLI did the same for 500001 versus 500002 identical non-zero rows and reported MAE 0.0.

The 500000-row resource limit is unchanged. Files with exactly 500000 rows remain supported. The loaders now read one extra row from each input independently and refuse to score a file that exceeds the limit, rather than silently scoring a prefix. An overflowing file produces an error that names the file, states the 500000-row limit, and says that a truncated prefix will not be scored. The skill instructions now state that oversized inputs are rejected and that a larger evaluation should use explicitly selected matching subsets of the prediction and truth rows. csv_reader_tool.py already reports the full row count and a sampled flag; this change applies only to the evaluation tools.

python -m unittest test_max_rows_limit.py reported 6 passing tests. Those tests invoke the classification and regression command-line tools. They accept exactly 500000 rows, reject overflow of either input, and check the error text.

Substantial AI assistance was used to write this change. The overflowing files above were executed against current main and again after the change.
```
