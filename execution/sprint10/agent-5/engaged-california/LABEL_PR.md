# Candidate pull request draft

This pull request has not been opened. It does not change the sortition candidate filter.

**Title:** Align AI label vocabulary and parse JSON that contains braces

**Base:** `cagov/caldata-engaged-california` main `40fb7b759f0a56c21c1ce8a924c74a2377838a11`

## Body

### Summary

- Use `pos`, `neg`, and `mix` in the classification prompt headings and JSON schema, matching the exemplar seed and the column description.
- Parse the Cortex message with `TRY_PARSE_JSON`, and fall back to the first JSON object in the message. A rationale may contain `}`.
- Leave `int_govocal_sortition_candidates.sql` unchanged.

### Why this can be reviewed separately

The candidate filter already maps `pro`, `anti`, and `neutral`, and already drops any other value, including null. This change does not decide whether an unlabeled respondent belongs in the candidate table.

The label model is incremental. A prompt edit does not relabel a respondent who already has a label. A null label is retried on the next run. If a previously failed parse then succeeds, the existing candidate filter will keep that respondent. That is a consequence of recovering a label, not a new population rule.

### Tests

```
python3 tests/test_label_contract.py
```

7 tests passed locally. They read the SQL and use a Python stand-in for the parse order. They do not run Snowflake, Cortex, or dbt. The repository CI builds dbt models and does not run this Python file.

### Limitations

The new extractor was not executed in Snowflake. Existing stored labels are unchanged until a row is classified again.
