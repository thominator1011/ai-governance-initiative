# Line-by-line review notes for Thomas

CONTRIBUTING.md requires the author to review AI-assisted code line by line. These notes do not replace that review.

Patch: `0001-max-rows.patch`

1. `evaluation_limits.py` is new. Confirm it reads `MAX_ROWS + 1` rows and raises when the frame is longer than `MAX_ROWS`. Confirm a file of exactly `MAX_ROWS` rows is accepted. Confirm the error names the file, states the limit, and says a truncated prefix will not be scored.
2. Both `load_prediction_truth_frames` functions now call `read_evaluation_csv(..., max_rows=MAX_ROWS)`. Confirm same-file evaluation still reads the file once, and that prediction and truth files are otherwise checked independently.
3. Confirm `csv_reader_tool.py` is unchanged. Confirm `MAX_ROWS` remains imported in both evaluators.
4. Confirm `SKILL.md` states that files longer than 500,000 rows are rejected, that exactly 500,000 rows remain accepted, and that a larger evaluation should use explicitly selected matching subsets.
5. The new tests invoke both CLIs. Confirm overflowing files fail without writing a confusion matrix, that a 500000-row classification pair and a 500000-row regression pair still score, and that a prediction-file overflow is rejected when the truth file is at the limit.
6. Confirm this patch does not add key-based alignment and does not change column-role assembly.

Approval phrase after that review: `approve genesis max-rows pull request`
