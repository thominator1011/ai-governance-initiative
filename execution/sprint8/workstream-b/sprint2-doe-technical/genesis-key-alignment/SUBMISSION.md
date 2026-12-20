# Key-based alignment question — submitted

Repository: https://github.com/AI-ModCon/genesis-skills
Public issue: https://github.com/AI-ModCon/genesis-skills/issues/32
Status: submitted, open, not adopted. Author `thominator1011`. Created 20 December 2026. No comments.
Do not open a duplicate issue.

The prepared packet text below was not the body posted on issue #32. The public issue is the submitted record.

## Title

```text
Optional key-based alignment for split prediction and truth files
```

## Body

```text
evaluate_metrics_tool.py notes that split prediction and truth files are aligned by row, and that optional key-based alignment is unimplemented. On a two-row example whose id order differed, the current classification CLI reported accuracy 0.0; joining on id first reported accuracy 1.0.

Would you want an optional, backwards-compatible --id-col that leaves the default row-wise, requires unique keys in both files, errors on missing or unmatched keys, and keeps prediction-file order after the join? If a different join rule is preferred, I will wait for that before writing any interface.

Substantial AI assistance was used to prepare this question. The two-row example was executed against current main. No interface is included.
```
