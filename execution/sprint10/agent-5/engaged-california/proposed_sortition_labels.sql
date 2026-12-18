-- CANDIDATE patch. Not applied. Not submitted. Do not merge this population
-- change until the maintainers answer the question in ISSUE.md.
--
-- This fragment is one of three readings of the current model. It is the
-- reading that gives a missing or unrecognized label the same Non-response
-- treatment the demographic CASE expressions use. It is not a claim that
-- this is the rule the published method already uses for stance.
--
-- Replacing the two label CTEs in
-- transform/models/intermediate/go_vocal/int_govocal_sortition_candidates.sql
-- Snapshot of main: eb56998838b8b5e7f42d5dd267283a76fd39853e (2026-11-19).
--
-- The current model maps only the exact strings pro, anti, and neutral, then
-- keeps a candidate only when the mapped label is pos, neg, or mix. A missing
-- label, a blank label, and any other string — including POS, NEG, and MIX —
-- remove the person from the candidate table. Age, gender, race, region, and
-- field counts are computed from that table, so a classifier miss also removes
-- the person from those strata.
--
-- Age, gender, race, and field of work already keep the person and record a
-- missing answer as Non-response. This fragment does the same for the model
-- label. Known synonyms are case-folded. Anything else stays Non-response,
-- which is not the same as mix.

ai_response_label as (
    select
        survey_respondent_id,
        case lower(trim(ai_response_label))
            when 'pos' then 'pos'
            when 'pro' then 'pos'
            when 'neg' then 'neg'
            when 'anti' then 'neg'
            when 'mix' then 'mix'
            when 'neutral' then 'mix'
            else null
        end as ai_response_label,
        case
            when ai_response_label is null or trim(ai_response_label) = '' then 'Non-response'
            when lower(trim(ai_response_label)) in (
                'pos', 'pro', 'neg', 'anti', 'mix', 'neutral'
            ) then 'mapped'
            else 'Non-response'
        end as ai_response_label_status
    from {{ ref('int_govocal_ai_response_label') }}
),

add_ai_labels as (
    select
        g.*,
        case
            when ai.ai_response_label_status = 'mapped' then ai.ai_response_label
            else 'Non-response'
        end as ai_response_label,
        coalesce(ai.ai_response_label_status, 'Non-response') as ai_response_label_status
    from group_categorize as g
    left join ai_response_label as ai
        on g.survey_respondent_id = ai.survey_respondent_id
)
