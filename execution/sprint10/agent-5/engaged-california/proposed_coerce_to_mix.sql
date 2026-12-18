-- ALTERNATE reading. Not applied. Not submitted. Not the candidate patch.
--
-- This is what the comment on add_ai_labels describes: keep the person, and
-- convert a missing or unexpected label to mix. It does not add a stance
-- category, so the sortition notebook's existing pos/neg/mix features still
-- match. It does count a parse failure as Mixed, which the published
-- definition of Mixed does not say.
--
-- The candidate patch in proposed_sortition_labels.sql does the other thing.
-- Neither should be merged before the maintainers choose.

add_ai_labels as (
    select
        g.*,
        case
            when ai.ai_response_label in ('pos', 'neg', 'mix') then ai.ai_response_label
            else 'mix'
        end as ai_response_label
    from group_categorize as g
    left join ai_response_label as ai
        on g.survey_respondent_id = ai.survey_respondent_id
)
