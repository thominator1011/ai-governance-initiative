# Key-based prediction/truth alignment — investigation only

Repository: https://github.com/AI-ModCon/genesis-skills
Base: `70dce5aca946e2804f9b8579da01910cd2861858`
No patch was prepared. No pull request was opened.

`evaluate_metrics_tool.py` contains this comment:

```text
TODO: Add optional key-based alignment for split prediction/truth files; current behavior assumes row-wise alignment.
```

`uq-metrics-evaluator/SKILL.md` tells the agent: "Mixing row-misaligned files | Use same-row datasets or ask for join key workflow". The classification loader has the same row-wise assumption and no TODO.

## Reproduction

Prediction file, in order `b` then `a`:

```text
id,prediction
b,1
a,0
```

Truth file, in order `a` then `b`:

```text
id,label
a,0
b,1
```

The classification CLI, aligning by row, reported accuracy 0.0. After an outer join on `id`, the same values reported accuracy 1.0.

## Interface questions for maintainers

These points are unresolved in the repository. A large feature should not be written until they are answered.

- Is the join optional, and is the flag `--id-col`, two column names, or a required shared header?
- Must keys be unique in both files?
- Are missing keys, duplicate keys, and unmatched records errors, or is an inner join with a reported drop count acceptable?
- Does row order after the join follow the prediction file, the truth file, or sorted keys?
- Should classification and regression share one alignment path?
- Should a successful join still require equal counts after unmatched rows are handled?

Until those answers exist, the current documented contract remains row-wise alignment. Callers can join outside the tool, as Benchmark Builder already instructs.
