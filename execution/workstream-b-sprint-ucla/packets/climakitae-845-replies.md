# climakitae PR #845 — replies already public

Do not post again. Do not push a units patch onto this approved head.

PR: https://github.com/cal-adapt/climakitae/pull/845  
Head: `10134a415d19f2998ae17804d2c20b0402f2f553`  
State on 2026-12-22: open, mergeable, blocked, review decision APPROVED.

The requested Calvin and Neil wording is already public from `thominator1011` on 2026-12-22. Neither posted reply includes an AI disclosure line.

## Calvin Chen — already posted 2026-12-22T06:52:27Z

```markdown
Good question. In return-value mode, the coordinate represents a threshold in the input variable's physical units, so carrying those units over makes sense when they are available.

I checked the implementation further. Copying the units is straightforward for single-variable inputs, but the internal Dataset merge path could retain one variable's units when combining variables with different units. I'm happy to prepare a focused follow-up if you'd prefer to include threshold units.
```

## Neil Schroeder — already posted 2026-12-22T06:54:50Z

```markdown
Thanks for the quick response. I came across Climakitae while exploring open-source projects affiliated with UC. Issue #777 caught my attention because distinguishing return periods from return-value thresholds is important for interpreting the resulting climate risk metrics.
```
