# Prompt vocabulary alignment

Not applied. Not submitted.

`int_govocal_ai_response_label.sql` on main `eb569988` tells the model three different names for the same three classes.

| Where | Strings |
| --- | --- |
| Instruction headings | `POS`, `NEG`, `MIX` |
| JSON schema in the same prompt | `pro`, `anti`, `neutral` |
| Human-checked exemplar seed | `pos`, `neg`, `mix` |
| Column description | `pos`, `neg`, `mix` |

The exemplar seed is the vocabulary the column description already documents. The schema line and the headings should use that vocabulary too.

Replace the heading words `POS`, `NEG`, and `MIX` with `pos`, `neg`, and `mix`.

Replace:

```text
{"label": "pro|anti|neutral", "rationale": "one sentence"}
```

with:

```text
{"label": "pos|neg|mix", "rationale": "one sentence"}
```

The model is incremental on `survey_respondent_id`. A prompt edit does not relabel rows that already have a label. Rows already stored as `pro`, `anti`, or `neutral` are handled by the sortition mapper. Rows stored as `POS`, `NEG`, or `MIX` are not, until that mapper case-folds.

The JSON extractor is `REGEXP_SUBSTR(..., '\\{[^}]+\\}')`. A rationale that contains `}` ends the match, `TRY_PARSE_JSON` returns null, and the current sortition filter then drops the respondent. Parse the Cortex message with `TRY_PARSE_JSON` on the message text itself, after removing a markdown fence if one is present, and keep the regex only as a fallback. A failed parse should remain null so the sortition model can record `Non-response` rather than delete the row.
