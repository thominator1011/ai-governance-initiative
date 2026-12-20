# Key-based prediction/truth alignment — maintainer question

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `main` at `70dce5aca946e2804f9b8579da01910cd2861858`
No patch was prepared. No pull request was opened. No new interface was implemented.

`evaluate_metrics_tool.py` already notes: optional key-based alignment for split prediction/truth files is unimplemented; current behavior assumes row-wise alignment. On a two-row example whose `id` order differed, the classification CLI reported accuracy 0.0. Joining on `id` first reported accuracy 1.0.

## Suggested backwards-compatible interface

Keep the default row-wise. Add optional `--id-col`, used only when the caller supplies it and both files contain that column. Require unique keys in both files. Treat missing keys, duplicate keys, and unmatched records as errors. After a successful join, keep prediction-file order. Use one helper for classification and regression.

These choices are suggestions. The TODO does not establish them.

## Maintainer question

```text
evaluate_metrics_tool.py notes that split prediction and truth files are aligned by row, and that optional key-based alignment is unimplemented. On a two-row example whose id order differed, the current classification CLI reported accuracy 0.0; joining on id first reported accuracy 1.0.

Would you want an optional, backwards-compatible --id-col that leaves the default row-wise, requires unique keys in both files, errors on missing or unmatched keys, and keeps prediction-file order after the join? If a different join rule is preferred, I will wait for that before writing any interface.
```

Submitted as https://github.com/AI-ModCon/genesis-skills/issues/32. Open. Not adopted. Do not open a duplicate issue.
