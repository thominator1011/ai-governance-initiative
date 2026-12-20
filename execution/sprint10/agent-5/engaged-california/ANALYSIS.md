# Sortition population trace

December 18, 2026. Read against main `eb56998838b8b5e7f42d5dd267283a76fd39853e`. No warehouse query. The published pages were read the same day. This file does not say a published report used the wrong denominator.

December 20, 2026. Main is now `40fb7b759f0a56c21c1ce8a924c74a2377838a11`. The two commits since the earlier snapshot change only `uv.lock`. The label model and the candidate model are unchanged. The short issue is `ISSUE.md`. The full trace below is retained. The candidate-population SQL drafts are not offered for merge. A separate label-model patch, `LABEL_PATCH.diff`, aligns the prompt vocabulary and the JSON extractor without changing the candidate filter.

## Two populations that the code already separates

**Phase 1 participants.** `int_ai_engagement_participants.sql` defines a Phase 1 participant as a non-admin user with a published survey response. A note dated 2026-09-18 says the quality filters — internal email, age, California region, and an open-text answer — are flags. They do not remove the person from that table. The open-text flag is `ai.survey_respondent_id is not null`: a row exists in the label model. The label value may still be null if parsing failed. The same file says the stored label column mixes vocabularies, mostly `pos` / `neg` / `mix`, with some `neutral` / `pro` / `anti`, and it maps only those three synonyms.

**Sortition candidates.** `int_govocal_sortition_candidates.sql` starts from `int_govocal_users_x_ai_survey` and then applies the eligibility predicates and the label `where`. The mart `govocal_sortition_candidates` is that table unchanged. `int_govocal_sortition_targets` counts it. `govocal_sortition_target_progress` and `govocal_sortition_candidate_counts` read the targets. The sortition notebook reads both the targets and the candidates and passes six columns into the lottery: age, gender, race and ethnicity, region, field of work, and `ai_response_label`.

`govocal_user_counts.sql` left-joins the same synonym map and does not drop a row for the label. A survey-wide demographic count and the sortition denominator are not the same query.

The published method page, "Convening California" (Tyler Haas, Carl Hollingsworth, Summer Mothwood), describes 2,702 published responses and 2,194 people interested in a discussion, then poses the lottery as 2,170 interested people. This trace does not explain that difference of 24. The page says the label was one of six inputs and was never the only factor in an invitation, and that the label was not used as a finding about how people feel. The report page "How we did this work" repeats that invitees were chosen by lottery, that the invitee list reflected California demographics, and that AI was used to assess outlook so the group would mix viewpoints. The five demographic charts are age, gender, race and ethnicity, region, and field of work. Stance is not one of those charts.

## Pipeline

1. `int_govocal_ai_response_label` classifies rows with `publication_status = 'published'` and at least one non-empty open-text field. It is incremental. A respondent who already has a label is not relabeled. The prompt's headings say POS, NEG, and MIX. The JSON schema in the same prompt says `pro|anti|neutral`. The exemplar seed uses `pos`, `neg`, and `mix`. The extractor `REGEXP_SUBSTR` with `\{[^}]+\}` returns null when a rationale contains `}`.

2. The candidate eligibility CTE keeps non-draft, non-internal, available (Yes or Maybe), region present, age not under 18, and a work status that is present and is neither retired nor "I don't want to say."

3. Demographic CASE expressions map a null or "I don't want to say" age, gender, race, or field to Non-response, and roll field of work into the sortition groups. Region has no Non-response branch. A null region was already removed. A null age was also already removed by `age <> 'Under 18'`, so the age Non-response branch is reachable for the explicit "I don't want to say" value and not for a blank age. A null gender is still in the set and becomes Non-response. That split is in the current SQL. The label patch does not change it.

4. The label join maps `neutral` to `mix`, `pro` to `pos`, and `anti` to `neg`. The `where` keeps `pos`, `neg`, and `mix` only. The select's `coalesce` to `mix` does not run for the rows the `where` removes, and it would not have changed `POS` or `unclear` even if it ran, because those values are not null.

5. Targets unpivot the six columns. For an answer equal to Non-response, `adjusted_target_pct` is the observed non-response share. Every other answer is `target_pct * (1 - nonresponse_pct)`. The source of `target_pct` is `DEMOGRAPHICS.AI_SORTITION_TARGETS`, which is not in the repository. The seed `demographic_targets.csv` is the Los Angeles fire engagement, not this one.

6. The notebook filters candidates by invite count and attendee status, drops anyone whose six values intersect `groups_already_filled`, and unpivots the same six columns for the quota math. `people_df.fillna("")` runs before `read_in_people`. The library's documented rule is that a candidate value must exist in the feature collection. The public concepts page also says missing demographic data has to be imputed, given an unknown category, or the record excluded, before import.

7. `phase2_speaker_ai_survey` left-joins the candidate mart onto speakers. A speaker who is not a candidate keeps survey demographics from `int_govocal_users_x_ai_survey` and gets a null sortition label. The display string is then "None specified."

## Is the exclusion intentional?

The `where` is intentional in the sense that it is the predicate that runs. The comment two lines above it says the filter exists so unexpected values are converted to `mix`. Those two instructions cannot both be the rule. The coalesce is the conversion, and the `where` stops it.

The published Step 2 is about optional demographic questions and the "I don't want to say" choice. It says the project did not want to penalize someone for declining to answer, and that Non-response is its own group whose share scales the other targets in that category. It does not mention classifier failures. Using that paragraph as proof that missing labels must stay in the pool would be stretching it. It does show the rule they published for a missing answer in a category that has a quota: keep the person, name the gap, scale the other targets.

The participant-model note is evidence that a null or unnormalized label is a state they preserve for Phase 1, and that an open-text miss is not supposed to define that population. It is not a decision about the lottery pool.

So the exclusion is what the candidate query does. It is not something this review can call the agreed method. The issue asks them to say which method is the one they want.

## Stance quota and demographic quota are coupled

Because the notebook and the targets model use one row per person for all six categories, a label filter changes the denominator of the five demographic quotas. There is no second people table that counts an unlabeled person toward age and leaves them out of stance.

A stance Non-response group does not leave a fixed 25/25/50 untouched. The targets SQL scales the other answers in the same category. The page says sentiment used a 25/25/50 split "described above." The text extracted from that page does not contain the assignment of 50 to a named label. Final discussion participants are described as a roughly even split across the three labels. Those are different statements. This review does not reconcile them against warehouse output.

Coercing failures to `mix` keeps one people table and the existing three feature values. It changes the mix count. On the fixture, mix goes from 2 of 8 to 6 of 12. That is the cost of following the comment literally.

Keeping the `where` leaves demographic quotas computed on the labeled subset only. On the fixture, age 18–24 is 3 of 8 instead of 4 of 12, and age 45–64 is absent instead of 2. The progress-flag contrast in the test uses panel size 10, not the model's 120, so that a small fixture can cross the comparison. It is not a reconstruction of a reported flag.

## What the candidate patch would disturb

`proposed_sortition_labels.sql` implements the Non-response reading and case-folds the six known strings, so `POS` becomes `pos` rather than Non-response. It must be built with `int_govocal_sortition_targets` before the next notebook run. Otherwise `read_in_people` can reject the new value. Speaker field-of-work rollups change for anyone who joins the candidate table; the stance display string does not become Mixed. `govocal_user_counts` and `int_ai_engagement_participants` do not reference this CTE and would not change.

`proposed_coerce_to_mix.sql` is the other local reading. It is not the patch being offered as the default.

The prompt alignment in `proposed_prompt_schema.md` does not change a stored label and does not change a denominator. It can be reviewed on its own.

## Tests

`python3 population_test.py` — 10 tests, passed December 18, 2026.
`python3 label_contract_test.py` — 8 tests, passed December 18, 2026.

Both use the synthetic fixture and the SQL copied from that snapshot.
