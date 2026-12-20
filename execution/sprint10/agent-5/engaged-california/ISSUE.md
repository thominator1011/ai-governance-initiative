# Confirm the candidate rule when an AI label is missing

This issue has not been posted.

Repository: `cagov/caldata-engaged-california`  
Main: `40fb7b759f0a56c21c1ce8a924c74a2377838a11`

This asks which population the candidate table should use. It does not claim that a published chart or a selection outcome is wrong. No warehouse query was run.

## Source

`transform/models/intermediate/go_vocal/int_govocal_sortition_candidates.sql`

The label join maps only the exact strings `pro`, `anti`, and `neutral`. Then:

```sql
-- add ai lables, with filtering to ensure any unexpected label values are converted to 'mix'
add_ai_labels as (
    select
        g.*,
        coalesce(ai.ai_response_label, 'mix') as ai_response_label
    from group_categorize as g
    left join ai_response_label as ai
        on g.survey_respondent_id = ai.survey_respondent_id
    where ai.ai_response_label in ('pos', 'neg', 'mix')
),
```

`int_govocal_sortition_targets` counts age, gender, race and ethnicity, region, field of work, and `ai_response_label` from those same rows.

## Filter behavior

The left join plus that `where` keeps a respondent only when the mapped label is `pos`, `neg`, or `mix`. A missing label row, a null label, or any other string removes the person from the candidate table. The `coalesce` to `mix` does not run for those rows.

## Synthetic example

Three constructed respondents pass the eligibility predicates:

| id | age | label after the synonym map |
| --- | --- | --- |
| A | 18-24 | `pos` |
| B | 45-64 | null |
| C | 45-64 | `unclear` |

The current filter keeps A only. The age 18-24 count is 1. The age 45-64 count is 0. The missing label and the invalid label also remove B and C from the demographic counts.

## Comment and code

The comment says unexpected label values are converted to `mix`. The `where` removes those rows instead.

## Mixed

The classification prompt defines `mix` as ambivalence, no clear directional stance, or views in both directions, including a positive outlook only if government can oversee AI. A missing or unparsed label is not that definition.

## Question

For a respondent who otherwise meets the candidate predicates, and whose label is missing, null, or outside `pos` / `neg` / `mix` after the synonym map, should that person remain in the candidate table used for the demographic counts?
