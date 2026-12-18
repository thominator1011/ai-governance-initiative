# Confirm which population the sortition denominators use when an AI label is missing

This issue is a local draft. It has not been posted.

Repository: `cagov/caldata-engaged-california`
Snapshot: main `eb56998838b8b5e7f42d5dd267283a76fd39853e`, November 19, 2026.

We have not queried the warehouse. Nothing below is a count from the AI-impact survey, and it is not a claim that a published chart or the discussion group was wrong. The figures are from a 12-person synthetic fixture in `population_fixtures.py`.

## The question

`int_govocal_sortition_candidates` is the people table for the sortition notebook and the source of `int_govocal_sortition_targets`. Those targets are unpivoted across age, gender, race and ethnicity, region, field of work, and `ai_response_label` from the same rows.

A person whose label is missing, blank, or outside `pos` / `neg` / `mix` after the exact synonym map is removed from that table. They then disappear from the age count as well as from the stance count.

Three texts describe three different treatments:

1. The `where` clause removes them.
2. The comment on `add_ai_labels`, and the `coalesce(..., 'mix')` that the `where` prevents from running, convert an unexpected label to `mix`.
3. The published method treats a skipped demographic answer as its own Non-response group and scales the other targets in that category. It does not say that a missing stance label removes the person from the demographic quotas. It also defines Mixed as ambivalence or conditional support, not as a parse failure.

Which of those is the population you want for the demographic quotas, and which is the population you want for the stance quota?

## What the code does

Eligibility, before the label join, keeps a respondent who has an id, is not a draft, is not internal, answered Yes or Maybe to availability, has a region, is not under 18, and has a work status other than retired, blank, or "I don't want to say." `age <> 'Under 18'` also removes a null age, because the comparison is unknown. A null gender is not removed there. The later CASE would have mapped a null age to Non-response, but that CASE never sees it.

The label CTE maps only the exact strings `pro`, `anti`, and `neutral`. `add_ai_labels` then requires the mapped value to be `pos`, `neg`, or `mix`.

`int_ai_engagement_participants.sql` describes the stored labels as "mostly pos/neg/mix, with some neutral/pro/anti" and normalizes those three synonyms without dropping the row. A leadership note in that file, dated 2026-09-18, says the open-text flag does not decide who counts as a Phase 1 participant. That is a different population from the candidate table. We are not asking to change it.

The sortition notebook passes `ai_response_label` into the same feature list as the five demographic columns. The Sortition Foundation library requires each candidate value to exist in the feature table. A null left in the people frame would not satisfy that. The current filter guarantees a value by removing everyone else. The comment would guarantee a value by writing `mix`.

`phase2_speaker_ai_survey.sql` left-joins the candidate mart and only renders Positive, Negative, and Mixed. Any other value, including a null from a failed join, becomes "None specified."

## Synthetic fixture

Twelve constructed rows pass the eligibility predicates. Labels: `pos`, `neg`, `mix`, `pro`, `anti`, `neutral`, `POS`, `unclear`, a null label on a label row, and no label row. One age is "I don't want to say." One gender is null. Six other constructed rows fail eligibility, including a null age with an otherwise valid `pos` label. That null age is out under every policy below.

| Policy | People remaining | Age 18–24 | Age 45–64 | Stance counts |
| --- | ---: | ---: | ---: | --- |
| Current `where` | 8 | 3 | 0 | pos 3, neg 3, mix 2 |
| Comment: coerce to `mix` | 12 | 4 | 2 | pos 3, neg 3, mix 6 |
| Case-fold synonyms, else Non-response | 12 | 4 | 2 | pos 4, neg 3, mix 2, Non-response 3 |

`pro`, `anti`, and `neutral` are kept as `pos`, `neg`, and `mix` under all three readings. The four rows the current filter removes are `POS`, `unclear`, the null label, and the missing label row. Coerce-to-mix turns all four into `mix`, so mix goes from 2 to 6. The Non-response reading case-folds `POS` to `pos` and leaves the other three as Non-response.

Using the target formula already in `int_govocal_sortition_targets.sql`, a stance `target_pct` of `t` is unchanged when there is no Non-response group. With 3 Non-response rows out of 12, the same formula sets the Non-response share to 0.25 and multiplies every other stance target by 0.75. The 0.25/0.25/0.50 numbers used to check that arithmetic are an assumption. The method page says the sentiment target was a 25/25/50 split and the extracted text does not say which label receives 50.

The progress flag in `govocal_sortition_target_progress.sql` compares `candidate_count` with `round(adjusted_target_pct * num_participants)`. The model sets `num_participants` to 120. On this fixture, with an illustrative panel size of 10 and an illustrative 45–64 target of 0.20, the current count of 0 is below the rounded target and the flag is the impossible state. The count of 2 is not below that target. That contrast is a property of the formula on these invented counts. It is not a statement about a real age group.

An archived status is not a draft, so the candidate predicate keeps it. The label model requires `published`, so that row has no label row in this fixture. The current filter then removes it. The respondent mart uses `publication_status <> 'draft'`, which is the candidate predicate, not the label-model predicate. Issue 180 asks both label copies to reference that mart. Those predicates are not the same, and substituting the mart would not decide the question in this issue.

## What we are not asking you to merge

`proposed_sortition_labels.sql` is a local candidate for the Non-response reading. `proposed_coerce_to_mix.sql` is the comment's reading. Neither is proposed for merge.

The Non-response candidate has downstream effects that need a yes before anyone builds it:

- Demographic candidate counts grow by the people who are eligible but unlabeled. Age, gender, race, region, and field shares of the pool change. The stance quota gains a Non-response value, and the other stance targets scale by one minus that share. That is a different stance target from a fixed 25/25/50 with no fourth group.
- The notebook reads every row of `INT_GOVOCAL_SORTITION_TARGETS`. The targets model will emit the new value only after it is rebuilt from the new candidate table. Running the notebook on new people and old targets would hand the library a value it has not been given a quota for.
- A speaker who is currently absent from the candidate mart and who would newly match gets a sortition field-of-work rollup. Their stance string stays "None specified," because the speaker model does not map Non-response to Mixed.

The coerce-to-mix reading avoids a new feature value. It also records a missing label as Mixed. The published definition of Mixed is ambivalence, uncertainty, or both directions, including support that depends on oversight. A failed parse is not that definition.

Leaving the `where` in place avoids both of those changes. It also means a missing label is sufficient to keep a person out of every demographic quota, which is the behavior the comment says it is not doing.

The prompt in `int_govocal_ai_response_label.sql` still asks for `pro|anti|neutral` in the JSON line and uses the headings POS, NEG, and MIX, while the exemplar seed and the column description use `pos`, `neg`, and `mix`. The participant model already records that more than one of those vocabularies shows up. Aligning the prompt does not relabel existing rows: the label model is incremental and skips a respondent who already has a label. That edit does not answer the population question. `proposed_prompt_schema.md` separates it on purpose.

## Request

Please confirm the intended rule for a candidate who is otherwise eligible and whose label is null, missing, or not one of the six exact strings:

- remove them from the candidate table, as the `where` does now
- keep them and call the label `mix`, as the comment describes
- keep them and call the label Non-response, and accept the scaled stance targets and the notebook rebuild that go with that

A local test of the fixture is `python3 population_test.py` in this folder. We can turn the confirmed rule into a pull request after that answer. We will not open that pull request from this draft.
