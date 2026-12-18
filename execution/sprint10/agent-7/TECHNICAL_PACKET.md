# Workstream A — technical packet

December 18, 2026. Nothing here has been pushed, opened as a pull request, or posted as an issue. Internal notes are marked. Text under "Proposed external text" is the text that would be posted if a later approval names that repository.

Agent 7 re-ran four local commands on December 18, 2026. It did not re-drive the DWR Shiny session and did not re-open the benefits-recommender browser fixture. It did not call the production benefits API.

## What was re-run on December 18

| Command | Where | Result |
| --- | --- | --- |
| `uv run pytest tests/test_flag_review.py -q` | `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool/dwr` | `10 passed` in 1.79s |
| `node --test language-fallback.test.js` | `execution/sprint10/agent-5/benefits-recommender` | 9 passed, 0 failed |
| `python3 population_test.py` | `execution/sprint10/agent-5/engaged-california` | 10 tests, OK |
| `python3 label_contract_test.py` | `execution/sprint10/agent-5/engaged-california` | 8 tests, OK |

Not re-run: DWR ruff, the DWR Shiny session, the Benefits 4395 Django tests, the benefits-recommender shadow-root browser check.

## Tested contributions

Four. The first two are the ones worth a yes-or-no. The third is on hold. The fourth is a diagnosis, not a merge.

| # | System | Tested change | External action if approved |
| --- | --- | --- | --- |
| 1 | DWR outlier tool, issue 92 | Plot, review state, export columns | Comment on the issue. Not a pull request yet. |
| 2 | Benefits recommender | Language fields and `lang` attributes | One pull request. |
| 3 | Cal-ITP Benefits, issue 4395 | Admin widget label | Do not open. Maintainer hold, December 14, 2026. |
| 4 | Engaged California sortition | Synthetic population contract | An issue that asks which rule is intended. Not a pull request. |

---

# 1. DWR outlier tool, issue 92

## Status

Tested. Comment ready. Pull request not ready to open.

- Repository: `DWR-QA-Program/caldata-dsa-outlier-tool`
- Issue: https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool/issues/92
- Local checkout: `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool`
- Branch: `local/issue-92-clear-multi-test-flags`
- Base: `eb8eeca9e59103234e035efb4f6980c2096902fa` (main, October 21, 2026)
- Patch: `execution/sprint10/agent-4/0001-dwr-issue-92-clear-multi-test-flags.patch`
- The exact patch is appended at the end of this file under "Patch A."

## Before

On main, one toggle of a point that fails two tests:

- adds the point to `flag_overrides`
- leaves `manual_flags` empty
- leaves both automated series true
- draws the point as `Pass` with hover `None`
- writes an empty outlier cell

If a manual flag is also stored on that point, the plot drops `Plausible limits` and `Extreme values` and draws only `Manually flagged`. The machine series stay true. The export would say `Manually flagged`. Passing points on a large file are sampled, so a cleared point painted as Pass can disappear. The sidebar counts stored failures and does not say a person cleared them.

## After

- A point with stored automated failures and an override is drawn as `Cleared by reviewer`. The hover says that first, then names the automated tests. The point is not put in the sampled pass trace and is not labeled `Manually flagged`.
- Toggle on a machine failure records the override and drops any manual flag on that point. A second toggle restores the machine display. A manual flag is added only on a point the tests passed.
- `Clear flags` records the same clearance and stays cleared if used again. Undo and redo restore the previous sets. Rerunning a test leaves the clearance in place while the new series still fails the point. If the new series no longer fails it, the plot and the export stop calling it cleared. `od_results` is not deleted by a review action.
- The review count shows active failures and, when some were overridden, how many were cleared.
- `{analyte}_outlier` keeps the main contract: test names while the failure is open, `Manually flagged` for a point the tests passed, and blank when a person has cleared it. `{analyte}_automated_tests` holds the stored test names, including on a cleared row. `{analyte}_reviewer` is the word `Cleared` and does not repeat the names. A long file uses `outlier`, `automated_tests`, and `reviewer`.

The December 17 export draft would have written the test names back into the outlier cell. That draft is superseded. A Hydstra reviewer scanning that cell for a test name would have treated a cleared point as an open failure.

## Reproduction

From `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool`:

```bash
cd dwr
uv run pytest tests/test_flag_review.py -q
uv run ruff check outlier_tool/plot.py outlier_tool/app.py outlier_tool/app_ui.py tests/test_flag_review.py
```

Agent 4, December 18: `10 passed`. Ruff reported no issues. Agent 7, December 18: `10 passed`. Agent 7 did not re-run ruff.

The ten tests cover one automated failure, two failures on one point, a repeated clear, a manual flag on a point the tests passed, undo and redo through the same stack the buttons use, a rerun that still fails and a rerun that passes, a wide file with pH and temperature kept apart, a long file, and a 14-column O&M row run through `gross_range_test`.

`tests/test_statistical_functions.py` has two failures on this base without these edits: `test_spike` expects 44 flagged points and gets 71, and `test_rate_of_change` calls `threshold_value`, which `rate_of_change_test` does not accept. Those tests were not changed. They are not a result of this patch.

## End-to-end session

Agent 4 started Shiny from `dwr` with `uv run shiny run --host 127.0.0.1 --port 8765 main.py` and drove it in Chromium. Agent 7 did not repeat this session.

File: `execution/sprint10/agent-4/evidence/issue-92/synthetic-wide.csv`. Twelve hourly rows, pH and temperature. pH 9.5 fails only the range test (limits 6 and 9). pH 14.0 and pH 0.2 fail that test and a z-score at 2 standard deviations. Temperature 55 fails both of its tests.

Screenshots: `execution/sprint10/agent-4/evidence/issue-92/app/`. Unpatched-versus-patched figures: `execution/sprint10/agent-4/evidence/issue-92/figures/`.

What the session showed:

- Before review, the legend is Pass, Plausible limits, and Multiple tests. The sidebar says Plausible limits failed 3 points and Extreme values failed 2.
- Clear flags on the two multi-test points draws them as open circles, legend `Cleared by reviewer`. The sidebar then reads Plausible limits `1 (2 cleared)` and Extreme values `0 (2 cleared)`. Clearing that selection again leaves the same counts.
- Toggle on pH 9.5 moves the sidebar to `0 (3 cleared)` and `0 (2 cleared)`.
- Toggle on the first passing point adds a pink `Manually flagged` marker. Undo removes it. Redo puts it back. The cleared points stay cleared.
- Run selected tests again. The same clearances and the manual flag remain.
- The file downloaded from the Export tab is `evidence/issue-92/app/exported.csv`. The hand-flagged passing point has `pH_outlier` = `Manually flagged` and blank automated and reviewer cells. The three cleared pH rows have a blank `pH_outlier`, the test names only in `pH_automated_tests`, and `pH_reviewer` = `Cleared`. Temperature 55 was not cleared: `Temp_outlier` is still `Plausible limits; Extreme values`.

On main, one toggle of pH 14.0 moves that point onto the grey Pass trace and drops it out of the export rows. With the patch it stays an open circle, and the export row is kept with a blank outlier cell.

## Known limitations

- The export is wider. A reader that takes the last column as the outlier column would now read the reviewer column. A reader that selects `{analyte}_outlier` by name is unchanged.
- The tool does not import this file back into Hydstra. Issue 97 says scientists compare the export beside Hydstra.
- A clearance is remembered by row index. Replacing the file, or a rerun that stops failing that row and later fails it again, applies the old clearance without a new click. That matches the existing rule that a rerun must not throw away a reviewer's decision.
- A merge to main deploys staging (`.github/workflows/deploy-staging.yml`). The Azure test app tracks branch `dwr-deployment-testing` at `a151593e`, February 19, 2026. Main is 27 commits ahead of the merge base; that branch is 6 commits ahead of the same base. There are no GitHub releases. A merge is not a release and does not move the February branch.
- No CONTRIBUTING file. No merged pull request from outside JamesSLogan, perryg83, mbobra, and OneGneissGuy was found. Issue 92 was filed by perryg83 and has no reply.

## Proposed external text — issue comment

Post this. Do not open the pull request until perryg83 asks.

```text
I reproduced this on main. One toggle of a point that fails two tests stores
an override and leaves the automated series true, but the plot draws the
point as Pass and the export cell is blank. If a manual flag is also stored
on that point, the plot shows only "Manually flagged" and hides both names.

A local patch, not yet a pull request:

- The plot draws that point as "Cleared by reviewer". The hover names the
  automated tests after that decision. The point stays on the plot instead
  of falling into the sampled pass trace.
- Toggle on a machine failure records the clearance and does not also store
  a manual flag. A second toggle restores the machine display. A manual flag
  is still only for a point the tests passed.
- Clear flags accepts every selected failure and stays cleared if used again.
  Undo and redo restore the previous sets. Rerunning the tests does not drop
  the clearance while those tests still fail the point.

I did not put the original test names back into the outlier column. On main
a cleared point is already blank there. A Hydstra reviewer scanning that
column for "Plausible limits" or "Extreme values" would read a filled cell
as an open failure. The patch leaves {analyte}_outlier with that meaning.
It adds {analyte}_automated_tests for the stored findings and
{analyte}_reviewer with the word "Cleared" and no test names. A long file
uses outlier, automated_tests, and reviewer.

I ran this in the Shiny app on a 12-row wide file with pH and temperature,
and pytest (10 tests) covers one failure, several failures, a repeated
clear, undo, redo, a rerun, a long file, and an O&M-shaped table. The
downloaded CSV has a blank pH_outlier on the cleared rows.

If this shape is what you want, I can open the pull request. If the extra
columns should not be in the download, the plot change can stand on its own.
```

## Pull-request text, only if they ask

Title: `Show a cleared multi-test point without putting the test names back in the outlier column`

```text
Fixes #92.

A point that fails two tests can be cleared, and the automated series stay
on the file. On main that clearance is drawn as Pass. If a manual flag is
also stored on the point, the plot drops both test names and shows only
"Manually flagged".

The plot now draws the clearance as "Cleared by reviewer" and keeps the
test names in the hover, after the decision. Toggle does not leave a manual
flag on a point the tests failed. Clear flags accepts the selection and
does not toggle it back on a second click. Undo and redo still restore the
previous decision. Rerunning tests does not discard the clearance.

The outlier column keeps its current meaning: test names while a failure is
open, "Manually flagged" for a point the tests passed, and blank when a
reviewer has cleared it. Stored findings go in {analyte}_automated_tests.
The word "Cleared" goes in {analyte}_reviewer, without the test names, so a
scan of the outlier column does not treat an accepted point as an open
failure.

od_results is not rewritten.
```

## Files the patch touches

`dwr/outlier_tool/app.py`, `app_state.py`, `app_ui.py`, `plot.py`, `text.py`, and a new `dwr/tests/test_flag_review.py`.

---

# 2. Benefits recommender

## Status

Tested locally. Pull request not opened. Not rechecked against the production API after the patch.

- Repository: `cagov/benefits-recommender`
- Base: `8f52fc34c33eef6a6e38114a4dc5b1195054953f` (commit time December 18, 2026, 01:11 UTC)
- Patch: `execution/sprint10/agent-5/benefits-recommender/PATCH.diff`
- Test: `execution/sprint10/agent-5/benefits-recommender/language-fallback.test.js`
- The exact diff is appended under "Patch B."

## Before

`assembleLinks` fills a missing translation from English and then stores the requested language on the link. `templates.js` sets no `lang` attribute. On December 17, a public `GET` to `https://br.api.innovation.ca.gov/benefits?language=es&host=https://example.ca.gov/page` returned:

- `language.selection`: `es`
- a Spanish header
- an English tagline, "You might be able to get:"
- Spanish CalEITC and WIC cards
- a Los Angeles fires card whose lead was "Help for people affected by the Los Angeles fires" and whose catalyst was "How to get disaster assistance", with the link language set to `es`

The HTML put that English card under the Spanish heading. `data-language-selection` was `es`. The tagline was not in the HTML.

A target with no English object throws while building an English request and fails the whole response. That path was reproduced by the test. It was not claimed as a production incident.

## After

`language` stays the language the caller asked for. The link gains `contentLanguage`, `leadLanguage`, `catalystLanguage`, and `urlLanguage`. An English-only card requested in Spanish has `contentLanguage` `en`. A Spanish lead with an English URL is `mixed`, and the HTML does not emit `lang="mixed"`. The heading and the chosen lead and catalyst get `lang` when the code is a short token. The visible language name appears when the text is not in the requested language. A Spanish card does not get the note. A missing English object no longer throws. If another language has the field, that language is used and named.

The id, lead, catalyst, and URL are unchanged when the English fields exist. `rules.js` is untouched. The patch does not translate the fires card. The beacon still records the page language, not each card's language.

## Tests

`node --test language-fallback.test.js`: 9 passed on December 18, when Agent 5 recorded it and when Agent 7 re-ran it. The tests import the snapshot of main under `current/` and the proposed modules under `proposed/`. They do not call the network.

The ninth test documents a pre-existing defect in `tests/http-test.js`: it compares `link.id` with `"CALFRESH"` while sample and live ids are lowercase, and it passes an already-parsed `json()` result to `JSON.parse`. The GitHub workflow deploys pull requests and does not run that test. This patch does not edit that file.

Agent 5's browser check, not repeated by Agent 7: a local page in a shadow root. The accessibility tree showed the Spanish heading with language `es`, the fires lead with language `en` and a visible name ending in "English," and the CalEITC lead with language `es` and no English note. It did not request `br.api.innovation.ca.gov`.

## Known limitations

- Merging the repository does not update the API or the CDN.
- No outside contributor is in the visible history. Acceptance is plausible and not established.
- The product header says to check eligibility. The API does not collect the facts eligibility would require. This patch does not change that.
- `getThrottles` returns an empty list if the lookup throws, so a `limit: 0` kill switch does not apply. That path was read and not executed. It is not in the patch.
- Five English requests the same evening returned four different sets of three links. The shuffle is live. It is not the defect this patch changes.

## Proposed external text — pull request

Title: `Show the language a benefit card actually uses`

The body is the text in `benefits-recommender/PULL_REQUEST.md` and in `APPROVAL_PACKET.md`, Item K. Do not open the pull request until that item is approved.

---

# 3. Cal-ITP Benefits, issue 4395 — held

## Status

Tested by Agent 4. Not re-run by Agent 7. Do not open a pull request while the December 14, 2026 hold stands.

- Repository: `cal-itp/benefits`
- Issue: https://github.com/cal-itp/benefits/issues/4395
- Base: `ecc150ce1e8ef3790d182c8caf23c3908792f6ab` (main, December 17, 2026)
- Branch: `local/issue-4395-unique-flow-admin-label`
- Patch: `execution/sprint10/agent-4/0002-benefits-issue-4395-unique-flow-label.patch`
- The exact patch is appended under "Patch C."

## Before and after

On main, two `EnrollmentFlow` rows with `label="CalFresh cardholder"` both render as `CalFresh cardholder` in the agency field, because the field uses `__str__`. `system_name` is not unique, so swapping the widget to `system_name` alone still collides.

The patch labels the agency widget `{system_name} - {public label} (#{pk})`. `EnrollmentFlow.__str__` is still the public badge. The rider-facing badge does not change. Attaching the wrong flow attaches the wrong eligibility configuration. That is a staff mistake at configuration time. It is not issue 4376.

## Tests Agent 4 recorded

```bash
PYTHONPATH=. uv run pytest \
  tests/pytest/core/admin/test_transit.py::TestTransitAgencyAdmin::test_enrollment_flow_choices_distinguish_shared_public_labels \
  -q
```

Result: `1 passed`.

```bash
PYTHONPATH=. uv run pytest tests/pytest/core/admin/test_transit.py tests/pytest/core/admin/test_enrollment.py -q
```

Result: `17 passed`. SQLite, via `tests.pytest.settings`. The Django admin was not clicked in a browser.

## Why it is held

Scotchester wrote on December 14, 2026, that the idea is good and that it may be unnecessary if the CalWORKs badge has to change, and said to hold. Two thumbs-up. The patch does not edit `EnrollmentFlow.label` or `__str__`, so a later badge decision does not invalidate the diff. It becomes unnecessary only if the data is then edited so every public label is unique.

A merge to main is not production. Production deploys from an annotated tag `YYYY.0M.R`. Latest tag `2026.11.1`, November 20, 2026. No next tag is scheduled.

The pull-request text, not to be posted now, is in `APPROVAL_PACKET.md`, Item P.

---

# 4. Engaged California — issue, not a patch

## Status

The SQL was read at main `eb56998838b8b5e7f42d5dd267283a76fd39853e`, November 19, 2026. No warehouse connection. Synthetic tests passed. The issue is ready to post. Neither SQL file is a merge request.

## What the code does

`int_govocal_sortition_candidates.sql` maps the exact strings `pro`, `anti`, and `neutral`, then keeps a row only when the mapped value is `pos`, `neg`, or `mix`. The `coalesce(..., 'mix')` does not run for rows the `where` removes. A missing label row is removed too. The targets model counts age, gender, race and ethnicity, region, field of work, and the label from those remaining rows. A person dropped for the label is dropped from the age count.

The comment above the join says unexpected values are converted to `mix`. The published method treats a skipped demographic answer as Non-response and scales the other targets. The `where` does neither. Mixed, in the published definition, is ambivalence or conditional support, not a parse failure.

On the 12-person fixture:

| Policy | People remaining | Age 18–24 | Age 45–64 | Stance |
| --- | ---: | ---: | ---: | --- |
| Current `where` | 8 | 3 | 0 | pos 3, neg 3, mix 2 |
| Comment: coerce to `mix` | 12 | 4 | 2 | pos 3, neg 3, mix 6 |
| Case-fold, else Non-response | 12 | 4 | 2 | pos 4, neg 3, mix 2, Non-response 3 |

These are invented rows. They are not a count from the survey. The published page's difference between 2,194 interested people and a lottery of 2,170 is not explained by this trace.

## Tests

`population_test.py`: 10 passed, December 18, Agent 5 and Agent 7. `label_contract_test.py`: 8 passed, same. They read SQL copied from main. They do not connect to Snowflake.

## Downstream risk if Non-response were merged

Demographic shares change. The stance quota gains a fourth value and the other stance targets scale by one minus that share. The notebook reads every row of the targets table. New people and old targets would hand the library a value it has not been given a quota for. A newly matched speaker gets a field-of-work rollup. The stance display stays "None specified."

`proposed_sortition_labels.sql` is the Non-response candidate. `proposed_coerce_to_mix.sql` is the comment's reading. Neither is proposed for merge. `proposed_prompt_schema.md` aligns future prompt vocabulary on `pos|neg|mix` and does not relabel stored rows, because the label model is incremental. It does not answer the population question. Do not send it as if it did.

Issue 180 is a separate cleanup. The label-model predicate and the mart predicate are not the same. Do not close issue 180 by pointing the label model at the mart.

## Proposed external text — the issue

Title: `Confirm which population the sortition denominators use when an AI label is missing`

Repository: `cagov/caldata-engaged-california`

The body to post is the next fenced block. It is the text of `execution/sprint10/agent-5/engaged-california/ISSUE.md` without that file's local-draft header.

```text
Repository: cagov/caldata-engaged-california
Snapshot: main eb56998838b8b5e7f42d5dd267283a76fd39853e, November 19, 2026.

We have not queried the warehouse. Nothing below is a count from the AI-impact survey, and it is not a claim that a published chart or the discussion group was wrong. The figures are from a 12-person synthetic fixture.

## The question

int_govocal_sortition_candidates is the people table for the sortition notebook and the source of int_govocal_sortition_targets. Those targets are unpivoted across age, gender, race and ethnicity, region, field of work, and ai_response_label from the same rows.

A person whose label is missing, blank, or outside pos / neg / mix after the exact synonym map is removed from that table. They then disappear from the age count as well as from the stance count.

Three texts describe three different treatments:

1. The where clause removes them.
2. The comment on add_ai_labels, and the coalesce(..., 'mix') that the where prevents from running, convert an unexpected label to mix.
3. The published method treats a skipped demographic answer as its own Non-response group and scales the other targets in that category. It does not say that a missing stance label removes the person from the demographic quotas. It also defines Mixed as ambivalence or conditional support, not as a parse failure.

Which of those is the population you want for the demographic quotas, and which is the population you want for the stance quota?

## What the code does

Eligibility, before the label join, keeps a respondent who has an id, is not a draft, is not internal, answered Yes or Maybe to availability, has a region, is not under 18, and has a work status other than retired, blank, or "I don't want to say." age <> 'Under 18' also removes a null age, because the comparison is unknown. A null gender is not removed there. The later CASE would have mapped a null age to Non-response, but that CASE never sees it.

The label CTE maps only the exact strings pro, anti, and neutral. add_ai_labels then requires the mapped value to be pos, neg, or mix.

int_ai_engagement_participants.sql describes the stored labels as "mostly pos/neg/mix, with some neutral/pro/anti" and normalizes those three synonyms without dropping the row. A leadership note in that file, dated 2026-09-18, says the open-text flag does not decide who counts as a Phase 1 participant. That is a different population from the candidate table. We are not asking to change it.

The sortition notebook passes ai_response_label into the same feature list as the five demographic columns. The Sortition Foundation library requires each candidate value to exist in the feature table. A null left in the people frame would not satisfy that. The current filter guarantees a value by removing everyone else. The comment would guarantee a value by writing mix.

phase2_speaker_ai_survey.sql left-joins the candidate mart and only renders Positive, Negative, and Mixed. Any other value, including a null from a failed join, becomes "None specified."

## Synthetic fixture

Twelve constructed rows pass the eligibility predicates. Labels: pos, neg, mix, pro, anti, neutral, POS, unclear, a null label on a label row, and no label row. One age is "I don't want to say." One gender is null. Six other constructed rows fail eligibility, including a null age with an otherwise valid pos label. That null age is out under every policy below.

| Policy | People remaining | Age 18–24 | Age 45–64 | Stance counts |
| --- | ---: | ---: | ---: | --- |
| Current where | 8 | 3 | 0 | pos 3, neg 3, mix 2 |
| Comment: coerce to mix | 12 | 4 | 2 | pos 3, neg 3, mix 6 |
| Case-fold synonyms, else Non-response | 12 | 4 | 2 | pos 4, neg 3, mix 2, Non-response 3 |

pro, anti, and neutral are kept as pos, neg, and mix under all three readings. The four rows the current filter removes are POS, unclear, the null label, and the missing label row. Coerce-to-mix turns all four into mix, so mix goes from 2 to 6. The Non-response reading case-folds POS to pos and leaves the other three as Non-response.

Using the target formula already in int_govocal_sortition_targets.sql, a stance target_pct of t is unchanged when there is no Non-response group. With 3 Non-response rows out of 12, the same formula sets the Non-response share to 0.25 and multiplies every other stance target by 0.75. The 0.25/0.25/0.50 numbers used to check that arithmetic are an assumption. The method page says the sentiment target was a 25/25/50 split and the extracted text does not say which label receives 50.

The progress flag in govocal_sortition_target_progress.sql compares candidate_count with round(adjusted_target_pct * num_participants). The model sets num_participants to 120. On this fixture, with an illustrative panel size of 10 and an illustrative 45–64 target of 0.20, the current count of 0 is below the rounded target and the flag is the impossible state. The count of 2 is not below that target. That contrast is a property of the formula on these invented counts. It is not a statement about a real age group.

An archived status is not a draft, so the candidate predicate keeps it. The label model requires published, so that row has no label row in this fixture. The current filter then removes it. The respondent mart uses publication_status <> 'draft', which is the candidate predicate, not the label-model predicate. Issue 180 asks both label copies to reference that mart. Those predicates are not the same, and substituting the mart would not decide the question in this issue.

## What we are not asking you to merge

A local Non-response candidate and a local coerce-to-mix candidate exist. Neither is proposed for merge.

The Non-response candidate has downstream effects that need a yes before anyone builds it:

- Demographic candidate counts grow by the people who are eligible but unlabeled. Age, gender, race, region, and field shares of the pool change. The stance quota gains a Non-response value, and the other stance targets scale by one minus that share. That is a different stance target from a fixed 25/25/50 with no fourth group.
- The notebook reads every row of INT_GOVOCAL_SORTITION_TARGETS. The targets model will emit the new value only after it is rebuilt from the new candidate table. Running the notebook on new people and old targets would hand the library a value it has not been given a quota for.
- A speaker who is currently absent from the candidate mart and who would newly match gets a sortition field-of-work rollup. Their stance string stays "None specified," because the speaker model does not map Non-response to Mixed.

The coerce-to-mix reading avoids a new feature value. It also records a missing label as Mixed. The published definition of Mixed is ambivalence, uncertainty, or both directions, including support that depends on oversight. A failed parse is not that definition.

Leaving the where in place avoids both of those changes. It also means a missing label is sufficient to keep a person out of every demographic quota, which is the behavior the comment says it is not doing.

The prompt in int_govocal_ai_response_label.sql still asks for pro|anti|neutral in the JSON line and uses the headings POS, NEG, and MIX, while the exemplar seed and the column description use pos, neg, and mix. The participant model already records that more than one of those vocabularies shows up. Aligning the prompt does not relabel existing rows: the label model is incremental and skips a respondent who already has a label. That edit does not answer the population question.

## Request

Please confirm the intended rule for a candidate who is otherwise eligible and whose label is null, missing, or not one of the six exact strings:

- remove them from the candidate table, as the where does now
- keep them and call the label mix, as the comment describes
- keep them and call the label Non-response, and accept the scaled stance targets and the notebook rebuild that go with that

We can turn the confirmed rule into a pull request after that answer. We will not open that pull request from this issue.
```

The authoritative line-by-line issue, including the table markup, remains `execution/sprint10/agent-5/engaged-california/ISSUE.md`. The block above is the same request with the local file names and the local test command removed, so a posted issue does not point maintainers at this private directory. If the approval is to post the file verbatim, post `ISSUE.md` and delete the first two lines ("This issue is a local draft. It has not been posted." and the blank line under it) plus the sentence that names `population_test.py` "in this folder."

## Prompt note — internal, not a submission

From `proposed_prompt_schema.md`. Not applied.

Replace the heading words `POS`, `NEG`, and `MIX` with `pos`, `neg`, and `mix`.

Replace:

```text
{"label": "pro|anti|neutral", "rationale": "one sentence"}
```

with:

```text
{"label": "pos|neg|mix", "rationale": "one sentence"}
```

The JSON extractor is `REGEXP_SUBSTR(..., '\\{[^}]+\\}')`. A rationale that contains `}` ends the match. The note says to parse the Cortex message with `TRY_PARSE_JSON` on the message text itself, after removing a markdown fence if one is present, and to keep the regex only as a fallback. A failed parse should remain null so a future sortition rule can record Non-response rather than delete the row. That last clause assumes the Non-response rule. It should not be sent until the maintainers choose that rule.

---

# 5. Repository issues that were reproduced and not patched

## Benefits issue 4376

On main `ecc150ce`, with `get_transit_account` returning `None` and `supports_expiration=False`:

- status `Status.EXCEPTION`
- exception `AttributeError: 'NoneType' object has no attribute 'Id'`
- `post_cardholder` was not called

The rider gets the generic exception path. Pull request 4378, an open draft by the issue author, updated December 17, 2026, returns `Status.NO_TRANSIT_ACCOUNT_ERROR` before the cardholder call. No second implementation was written.

## State Web Template issues 281, 289, and 290

Pull request 292 was merged October 27, 2026, commit `e1a8dea8` inside merge `518e537d`. The focus-outline fallback is on main. `package.json` is still `"version": "6.6.0"`. The latest GitHub release is `v6.6.0`, August 3, 2026, before that merge. An agency that installs the released package does not have the fix until a release is cut. No second patch was opened. This is not this project's contribution.

## DWR issues 97 and 22, data-infra 5455 and 5900, Benefits 3728 and 4400

Recorded in `execution/sprint10/agent-4/DELIVERY.md` under "Stopped." No patch.

---

# 6. AskCA — a test design, not a result

`execution/sprint10/agent-5/askca/SYNTHETIC_EVAL.md` contains eight prompts. None was sent to ask.ca.gov or to the CalHR tool. Do not send them from this packet. The failure mode they target is an official source that is not a step the person can take. The published method, as described in the September 9, 2026 release, does not say that case was tested. There is no public repository. A thumbs-down inside a beta is a different record. It does not replace this score, and this score was not produced.

---

# Patch A — DWR issue 92

The following is the exact file `execution/sprint10/agent-4/0001-dwr-issue-92-clear-multi-test-flags.patch`.

```diff
diff --git a/dwr/outlier_tool/app.py b/dwr/outlier_tool/app.py
index e77b32a..745e4ba 100644
--- a/dwr/outlier_tool/app.py
+++ b/dwr/outlier_tool/app.py
@@ -583,54 +583,34 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
     @render.ui
     def review_test_summary():
         results_df()
+        active_df()  # re-run when a reviewer clears or restores a flag
 
         req(selected_file := input.sel_files_viz())
         req(analyte := input.sel_review_analyte())
 
         file_obj = user_state().get_file(selected_file)
+        counts = plot.review_failure_counts(file_obj, analyte)
 
-        method_to_test = {
-            method_key: test_key
-            for test_key, test_info in od.OD_TESTS.items()
-            for method_key in test_info['methods']
-        }
-
-        failed_by_test = {}
-
-        for (result_analyte, method_key), entry in file_obj.od_results.items():
-            if result_analyte != analyte or entry['error'] is not None:
-                continue
-
-            test_key = method_to_test.get(method_key)
-            if test_key is None:
-                continue
-
-            result = entry['result']
-            if result is None:
-                continue
-
-            result = result.fillna(False).astype(bool)
-            failed_by_test.setdefault(test_key, set()).update(result[result].index.tolist())
-
-        if not failed_by_test:
+        if not counts:
             return ui.p(
                 'No test results for this analyte.',
                 class_='text-muted small',
             )
 
         rows = []
-        for test_key, test_info in od.OD_TESTS.items():
-            if test_key not in failed_by_test:
-                continue
+        for row in counts:
+            failed_text = str(row['n_active'])
+            if row['n_cleared']:
+                failed_text = f'{row["n_active"]} ({row["n_cleared"]} cleared)'
 
             rows.append(
                 ui.tags.tr(
                     ui.tags.td(
-                        test_info['label'],
+                        row['label'],
                         class_='text-center',
                     ),
                     ui.tags.td(
-                        len(failed_by_test[test_key]),
+                        failed_text,
                         class_='text-center',
                     ),
                 )
@@ -655,112 +635,11 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
             class_='table table-sm table-bordered mb-0',
         )
 
-    # Build the frame the user downloads: the original data plus one column per
-    # test result, flattened out of file_obj.od_results.
-    #
-    # Wide files get one column per analyte+test ("PH_failed_z_score_test") since
-    # each analyte is its own column. Long files get one column per test, filled at
-    # the rows belonging to each analyte, because the analyte column already
-    # distinguishes them.
+    # Original rows, the outlier action list, and two columns that do not
+    # change that list: automated findings, and the reviewer's clearance.
+    # A cleared point stays blank in the outlier column, as it does on main.
     def get_export_df(file_obj):
-        df = file_obj.df.copy(deep=False)
-
-        method_to_test = {
-            method_key: test_key
-            for test_key, test_info in od.OD_TESTS.items()
-            for method_key in test_info['methods']
-        }
-
-        def result_label(method_key):
-            if method_key == 'time_gap_test':
-                return 'Missing data before this point'
-
-            if method_key == 'value_gap_test':
-                return 'Missing value'
-
-            test_key = method_to_test.get(method_key)
-
-            if test_key is not None:
-                return od.OD_TESTS[test_key]['label']
-
-            return od.OD_IMPLEMENTED.get(
-                method_key,
-                {},
-            ).get(
-                'plain',
-                method_key,
-            )
-
-        def outlier_col(analyte):
-            if file_obj.is_long:
-                return 'outlier'
-
-            return f'{analyte}_outlier'
-
-        def add_result(
-            analyte,
-            indices,
-            label,
-        ):
-            col = outlier_col(analyte)
-
-            indices = df.index.intersection(indices)
-
-            if len(indices) == 0:
-                return
-
-            current = df.loc[indices, col].fillna('').astype(str)
-
-            df.loc[indices, col] = np.where(
-                current.eq(''),
-                label,
-                current + '; ' + label,
-            )
-
-        # Create the final outlier columns.
-        if file_obj.is_long:
-            df['outlier'] = ''
-        else:
-            for analyte in file_obj.get_analyte_names():
-                df[f'{analyte}_outlier'] = ''
-
-        # Add automated test results.
-        for (
-            analyte,
-            method_key,
-        ), entry in file_obj.od_results.items():
-            if entry['error'] is not None or entry['result'] is None:
-                continue
-
-            result = entry['result'].fillna(False).astype(bool)
-
-            # Respect flags that the user manually cleared
-            # during Review.
-            overrides = file_obj.get_flag_overrides(analyte)
-
-            if overrides:
-                result = result & ~result.index.isin(list(overrides))
-
-            failed_indices = result[result].index
-
-            add_result(
-                analyte,
-                failed_indices,
-                result_label(method_key),
-            )
-
-        # Add points manually flagged during Review.
-        for analyte, indices in file_obj.manual_flags.items():
-            if not indices:
-                continue
-
-            add_result(
-                analyte,
-                indices,
-                'Manually flagged',
-            )
-
-        return df[[col for col in df.columns if col not in m.INTERNAL_COLS]]
+        return plot.export_review_frame(file_obj)
 
     @reactive.calc
     def export_df():
@@ -1095,8 +974,8 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
         file_obj.df = dfcp
         active_df.set(dfcp)
 
-    # Manually flag/unflag data points via toggle
-    def manual_flag() -> None:
+    # Manually flag/unflag data points via toggle, or clear every selected flag.
+    def apply_flag_action(action: str) -> None:
         selected_points = plot_state.get_selected_points()
         if len(selected_points) == 0:
             util.show_warning(
@@ -1115,18 +994,16 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
         # normalize indices
         selected_points = np.unique(np.asarray(selected_points, dtype=int))
 
-        # Points a test currently flags. Needed so the toggle can tell "clear this
-        # test result for this point" apart from "add a manual flag".
-        test_flagged = set()
-        for entry in file_obj.get_od_results_for(analyte).values():
-            if entry['error'] is not None or entry['result'] is None:
-                continue
-            result = entry['result'].fillna(False).astype(bool)
-            test_flagged.update(result[result].index.tolist())
+        # Stored machine findings, not the overridden display. Toggle uses this to
+        # clear a machine flag instead of recording a new manual one.
+        test_flagged = file_obj.automated_flagged_indices(analyte)
 
         prev_state = file_obj.get_flag_state(analyte)
 
-        file_obj.toggle_flag(analyte, selected_points, test_flagged)
+        if action == 'clear':
+            file_obj.clear_all_flags(analyte, selected_points, test_flagged)
+        else:
+            file_obj.toggle_flag(analyte, selected_points, test_flagged)
 
         new_state = file_obj.get_flag_state(analyte)
 
@@ -1144,7 +1021,7 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
     @reactive.event(input.btn_toggle_flag)
     def toggle_flag():
         try:
-            manual_flag()
+            apply_flag_action('toggle')
             reset_graph_selection()
         except Exception as e:
             if not isinstance(e, SilentException):
@@ -1154,6 +1031,20 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
                     type='error',
                 )
 
+    @reactive.effect
+    @reactive.event(input.btn_clear_flags)
+    def clear_flags():
+        try:
+            apply_flag_action('clear')
+            reset_graph_selection()
+        except Exception as e:
+            if not isinstance(e, SilentException):
+                ui.notification_show(
+                    ui.p(f'Please report this to the admin: "clear_flags": {e!r}'),
+                    duration=None,
+                    type='error',
+                )
+
     @reactive.effect
     @reactive.event(input.btn_undo_flag)
     def undo_flag():
diff --git a/dwr/outlier_tool/app_state.py b/dwr/outlier_tool/app_state.py
index f1fda4c..e11badb 100644
--- a/dwr/outlier_tool/app_state.py
+++ b/dwr/outlier_tool/app_state.py
@@ -1,9 +1,21 @@
+import numpy as np
 import pandas as pd
 
 from . import upload_util
 from .schema import get_schema
 
 
+def normalize_idx(value):
+    """Row labels stored on a File are compared in sets.
+
+    Plotly sends the selection back as numpy integers. Those do not always match a
+    Python int already stored from a pandas index, so every write goes through here.
+    """
+    if isinstance(value, np.integer):
+        return int(value)
+    return value
+
+
 # Tracks the state of a user's session
 class State:
     def __init__(self):
@@ -182,23 +194,71 @@ class File:
     def get_flag_overrides(self, analyte: str) -> set:
         return self.flag_overrides.get(analyte, set())
 
+    def automated_flagged_indices(self, analyte: str) -> set:
+        """Row labels where a stored automated result is True.
+
+        Overrides are not applied. The machine findings stay in `od_results`; this
+        is only the set the review actions need in order to tell a machine flag
+        from a point the tests passed.
+        """
+        flagged = set()
+        for entry in self.get_od_results_for(analyte).values():
+            if entry['error'] is not None or entry['result'] is None:
+                continue
+            result = entry['result']
+            if not isinstance(result, pd.Series):
+                continue
+            result = result.fillna(False).astype(bool)
+            flagged.update(normalize_idx(idx) for idx in result[result].index.tolist())
+        return flagged
+
     def toggle_flag(self, analyte: str, indices, test_flagged) -> None:
-        """Toggle points. A point currently showing as flagged gets cleared; one
-        showing as clean gets manually flagged. `test_flagged` is the set of
-        indices that tests currently flag, so the two cases can be told apart."""
+        """Move each selected point one step, without turning a machine flag into a manual one.
+
+        A point the tests currently show as failed is cleared (an override). A cleared
+        point is restored to those machine findings. A manual flag is only added or
+        removed on a point the tests did not fail. Clearing also drops a manual flag
+        on that same point, so the two decisions cannot stack.
+        """
         manual = self.manual_flags.setdefault(analyte, set())
         overrides = self.flag_overrides.setdefault(analyte, set())
+        test_flagged = {normalize_idx(idx) for idx in test_flagged}
 
-        for idx in indices:
-            if idx in manual:
-                manual.discard(idx)
-            elif idx in test_flagged and idx not in overrides:
+        for raw_idx in indices:
+            idx = normalize_idx(raw_idx)
+            machine_visible = idx in test_flagged and idx not in overrides
+            if machine_visible:
                 overrides.add(idx)
+                manual.discard(idx)
             elif idx in overrides:
                 overrides.discard(idx)
+                manual.discard(idx)
+            elif idx in manual:
+                manual.discard(idx)
             else:
                 manual.add(idx)
 
+    def clear_all_flags(self, analyte: str, indices, test_flagged) -> None:
+        """Clear every human and machine-visible flag on the selection.
+
+        Machine findings stay in `od_results`. A point the tests failed is recorded
+        as cleared and stays cleared if this is called again. A point the tests
+        passed loses a manual flag and does not gain an override. This is the
+        explicit "clear all flags" action; toggle remains the way to restore a
+        cleared point.
+        """
+        manual = self.manual_flags.setdefault(analyte, set())
+        overrides = self.flag_overrides.setdefault(analyte, set())
+        test_flagged = {normalize_idx(idx) for idx in test_flagged}
+
+        for raw_idx in indices:
+            idx = normalize_idx(raw_idx)
+            manual.discard(idx)
+            if idx in test_flagged:
+                overrides.add(idx)
+            else:
+                overrides.discard(idx)
+
     def get_flag_state(self, analyte: str) -> tuple[set, set]:
         return set(self.get_manual_flags(analyte)), set(self.get_flag_overrides(analyte))
 
diff --git a/dwr/outlier_tool/app_ui.py b/dwr/outlier_tool/app_ui.py
index 35b1dbb..cab75e3 100644
--- a/dwr/outlier_tool/app_ui.py
+++ b/dwr/outlier_tool/app_ui.py
@@ -400,7 +400,7 @@ app_ui = ui.page_sidebar(
                                     ' in the upper-right corner of the graph',
                                 ),
                                 ui.tags.li(
-                                    'Click "Toggle Flag" to manually flag data',
+                                    'Click "Clear flags" to accept selected failures, or "Toggle Flag" to change one point',
                                 ),
                                 style='padding-left: 1.5rem; margin-bottom: 2px;',
                             ),
@@ -463,6 +463,11 @@ app_ui = ui.page_sidebar(
                                 'Toggle Flag',
                                 class_='btn-secondary',
                             ),
+                            ui.input_action_button(
+                                'btn_clear_flags',
+                                'Clear flags',
+                                class_='btn-secondary',
+                            ),
                             ui.input_action_button(
                                 'btn_redo_flag',
                                 'Redo',
diff --git a/dwr/outlier_tool/plot.py b/dwr/outlier_tool/plot.py
index 7ffc33d..1546b13 100644
--- a/dwr/outlier_tool/plot.py
+++ b/dwr/outlier_tool/plot.py
@@ -19,14 +19,22 @@ import pandas as pd
 import plotly.graph_objs as go
 
 from . import m, od, schema
+from .app_state import normalize_idx
 from .util import jlog1
 
 MULTIPLE_TESTS = 'Multiple tests'
 MANUALLY_FLAGGED = 'Manually flagged'
+CLEARED_BY_REVIEWER = 'Cleared by reviewer'
+# Export-only words. The outlier column stays the action list Hydstra reviewers
+# already scan. Findings and the human decision do not share that cell.
+REVIEWER_CLEARED = 'Cleared'
+AUTOMATED_COL = 'automated_tests'
+REVIEWER_COL = 'reviewer'
 
 PASS_COLOR = '#999999'
 MULTIPLE_COLOR = '#a65628'
 MANUAL_COLOR = '#f781bf'
+CLEARED_COLOR = '#2166ac'
 
 # Most passing points drawn at full detail. 20k was tested smooth; raise it if
 # your users' machines handle more.
@@ -128,15 +136,17 @@ def _get_test_info(method_key):
     }
 
 
-def _build_flag_columns(df, y_col, file_obj):
+def _raw_test_labels(df, y_col, file_obj) -> dict:
+    """Automated labels exactly as stored, before any human override."""
     labels = {}
-
     if file_obj is None:
         return labels
 
     for method_key, entry in file_obj.get_od_results_for(y_col).items():
         if entry['error'] is not None or entry['result'] is None:
             continue
+        if not isinstance(entry['result'], pd.Series):
+            continue
 
         _, test_info = _get_test_info(method_key)
         label = test_info['label']
@@ -146,29 +156,64 @@ def _build_flag_columns(df, y_col, file_obj):
             labels[label] = labels[label] | result
         else:
             labels[label] = result
+    return labels
 
-    # Overrides let the user clear a test-generated flag.
-    overrides = file_obj.get_flag_overrides(y_col)
 
-    if overrides:
-        cleared = pd.Series(df.index.isin(list(overrides)), index=df.index)
-        for name, value in labels.items():
-            labels[name] = value & ~cleared
+def _index_mask(df, indices) -> pd.Series:
+    if not indices:
+        return pd.Series(False, index=df.index)
+    normalized = {normalize_idx(idx) for idx in indices}
+    index = [normalize_idx(idx) for idx in df.index]
+    return pd.Series(pd.Index(index).isin(normalized), index=df.index)
 
-    # Manual flags are kept separately.
-    manual = file_obj.get_manual_flags(y_col)
 
-    if manual:
-        labels[MANUALLY_FLAGGED] = pd.Series(df.index.isin(list(manual)), index=df.index)
+def _build_flag_columns(df, y_col, file_obj):
+    """Active flag columns, plus the automated names a reviewer has cleared.
 
-    return labels
+    Clearing a point hides it from the failure colors. The names are returned
+    separately so the plot can still say which tests the machine failed.
+    """
+    raw = _raw_test_labels(df, y_col, file_obj)
+    if file_obj is None:
+        return {'active': {}, 'cleared_text': pd.Series('', index=df.index, dtype='object')}
+
+    cleared = _index_mask(df, file_obj.get_flag_overrides(y_col))
+    active = {name: value & ~cleared for name, value in raw.items()}
+
+    cleared_text = pd.Series('', index=df.index, dtype='object')
+    order = [info['label'] for info in od.OD_TESTS.values()]
+    for name in order:
+        if name not in raw:
+            continue
+        mask = cleared & raw[name]
+        if not mask.any():
+            continue
+        current = cleared_text.loc[mask]
+        cleared_text.loc[mask] = np.where(current.eq(''), name, current + '; ' + name)
+
+    manual = file_obj.get_manual_flags(y_col)
+    # A clearance already records the human decision. A manual flag on the same
+    # point would hide the machine findings behind "Manually flagged".
+    manual_only = _index_mask(df, manual) & ~cleared
+    if manual_only.any():
+        active[MANUALLY_FLAGGED] = manual_only
+
+    return {'active': active, 'cleared_text': cleared_text}
 
 
 def _add_flag_display_columns(df, labels):
-    if not labels:
+    cleared_text = None
+    if isinstance(labels, dict) and 'active' in labels:
+        cleared_text = labels['cleared_text']
+        labels = labels['active']
+
+    if not labels and (cleared_text is None or not cleared_text.ne('').any()):
         return None
 
-    flags = pd.DataFrame(labels, index=df.index).fillna(False).astype(bool)
+    if labels:
+        flags = pd.DataFrame(labels, index=df.index).fillna(False).astype(bool)
+    else:
+        flags = pd.DataFrame(index=df.index)
 
     test_names = [name for name in flags.columns if name != MANUALLY_FLAGGED]
 
@@ -195,6 +240,14 @@ def _add_flag_display_columns(df, labels):
         manual_only = n_test_flags.eq(0) & flags[MANUALLY_FLAGGED]
         category.loc[manual_only] = MANUALLY_FLAGGED
 
+    # A cleared point stays out of the passing sample. Pass points on a large
+    # file are thinned; flagged categories are always drawn. The marker is not
+    # "Manually flagged": that word is a new failure, and this point is a human
+    # accepting machine findings that are still stored on the file.
+    if cleared_text is not None:
+        cleared_rows = cleared_text.ne('')
+        category.loc[cleared_rows] = CLEARED_BY_REVIEWER
+
     df[m.OUTLIER_TYPE] = category
 
     # Build hover text by looping over columns rather than row by row.
@@ -207,6 +260,14 @@ def _add_flag_display_columns(df, labels):
         current = failure_text.loc[mask]
         failure_text.loc[mask] = np.where(current.eq(''), name, current + '; ' + name)
 
+    if cleared_text is not None:
+        cleared_rows = cleared_text.ne('')
+        # The names stay visible on the plot, after the decision, so a hover
+        # is not a bare failure list a reviewer could copy into Hydstra.
+        failure_text.loc[cleared_rows] = (
+            CLEARED_BY_REVIEWER + '. Automated findings: ' + cleared_text.loc[cleared_rows]
+        )
+
     df[m.FAILURES] = failure_text.mask(failure_text.eq(''), 'None')
 
     category_order = [m.PASS, *test_names]
@@ -217,6 +278,9 @@ def _add_flag_display_columns(df, labels):
     if MANUALLY_FLAGGED in flags.columns and (category == MANUALLY_FLAGGED).any():
         category_order.append(MANUALLY_FLAGGED)
 
+    if (category == CLEARED_BY_REVIEWER).any():
+        category_order.append(CLEARED_BY_REVIEWER)
+
     return category_order
 
 
@@ -225,12 +289,185 @@ def _color_map():
         m.PASS: PASS_COLOR,
         MULTIPLE_TESTS: MULTIPLE_COLOR,
         MANUALLY_FLAGGED: MANUAL_COLOR,
+        CLEARED_BY_REVIEWER: CLEARED_COLOR,
     }
     for test_info in od.OD_TESTS.values():
         color_map[test_info['label']] = test_info.get('color', '#6c757d')
     return color_map
 
 
+def export_result_label(method_key: str) -> str:
+    """Cell text for one automated method. Gap tests keep their more specific words."""
+    if method_key == 'time_gap_test':
+        return 'Missing data before this point'
+    if method_key == 'value_gap_test':
+        return 'Missing value'
+    _, test_info = _get_test_info(method_key)
+    return test_info.get('label', method_key)
+
+
+def _export_label_order() -> list[str]:
+    labels = []
+    for test_info in od.OD_TESTS.values():
+        for method_key in test_info['methods']:
+            label = export_result_label(method_key)
+            if label not in labels:
+                labels.append(label)
+    return labels
+
+
+def _join_export_labels(labels: list[str]) -> str:
+    rank = {name: i for i, name in enumerate(_export_label_order())}
+    ordered = sorted(dict.fromkeys(labels), key=lambda name: rank.get(name, 10_000))
+    return '; '.join(ordered)
+
+
+def _review_cells(file_obj) -> dict[str, dict[str, dict]]:
+    """Analyte -> role -> {row label: cell text}.
+
+    Roles are `outlier`, `automated`, and `reviewer`.
+
+    `outlier` is the action list, and it keeps the meaning it has on main.
+    An unresolved failure is the test labels. A point the tests passed that a
+    person flagged is "Manually flagged". A point a person cleared is blank,
+    which is how main already exports a clearance. Putting the original test
+    names back into that cell would make a Hydstra reviewer treat an accepted
+    point as an open failure.
+
+    `automated` is those test names for every machine failure, cleared or not.
+    `reviewer` is the word "Cleared" and does not repeat the test names.
+    `od_results` is not modified.
+    """
+    active: dict[str, dict] = {}
+    automated: dict[str, dict] = {}
+    reviewer: dict[str, dict] = {}
+
+    for (analyte, method_key), entry in file_obj.od_results.items():
+        if entry['error'] is not None or entry['result'] is None:
+            continue
+        if not isinstance(entry['result'], pd.Series):
+            continue
+
+        result = entry['result'].fillna(False).astype(bool)
+        label = export_result_label(method_key)
+        overrides = {normalize_idx(idx) for idx in file_obj.get_flag_overrides(analyte)}
+
+        for raw_idx in result[result].index.tolist():
+            idx = normalize_idx(raw_idx)
+            automated.setdefault(analyte, {}).setdefault(idx, [])
+            if label not in automated[analyte][idx]:
+                automated[analyte][idx].append(label)
+            if idx in overrides:
+                reviewer.setdefault(analyte, {})[idx] = REVIEWER_CLEARED
+                continue
+            active.setdefault(analyte, {}).setdefault(idx, [])
+            if label not in active[analyte][idx]:
+                active[analyte][idx].append(label)
+
+    cells: dict[str, dict[str, dict]] = {}
+    analytes = set(active) | set(automated) | set(file_obj.manual_flags)
+    for analyte in analytes:
+        roles = {'outlier': {}, 'automated': {}, 'reviewer': {}}
+        for idx, labels in automated.get(analyte, {}).items():
+            roles['automated'][idx] = _join_export_labels(labels)
+        for idx, labels in active.get(analyte, {}).items():
+            roles['outlier'][idx] = _join_export_labels(labels)
+        roles['reviewer'].update(reviewer.get(analyte, {}))
+
+        overrides = {normalize_idx(idx) for idx in file_obj.get_flag_overrides(analyte)}
+        for raw_idx in file_obj.get_manual_flags(analyte):
+            idx = normalize_idx(raw_idx)
+            if idx in overrides or idx in reviewer.get(analyte, {}):
+                continue
+            existing = roles['outlier'].get(idx, '')
+            roles['outlier'][idx] = MANUALLY_FLAGGED if not existing else f'{existing}; {MANUALLY_FLAGGED}'
+
+        if any(roles.values()):
+            cells[analyte] = roles
+    return cells
+
+
+def _export_column_names(file_obj, analyte: str) -> dict[str, str]:
+    if file_obj.is_long:
+        return {
+            'outlier': 'outlier',
+            'automated': AUTOMATED_COL,
+            'reviewer': REVIEWER_COL,
+        }
+    return {
+        'outlier': f'{analyte}_outlier',
+        'automated': f'{analyte}_{AUTOMATED_COL}',
+        'reviewer': f'{analyte}_{REVIEWER_COL}',
+    }
+
+
+def export_review_frame(file_obj) -> pd.DataFrame:
+    """The export table the Download tab writes.
+
+    Wide files get three columns per analyte. Long files get one set of
+    columns, filled on the rows of each analyte. Existing outlier cells for
+    unresolved failures and manual flags are unchanged.
+    """
+    df = file_obj.df.copy(deep=False)
+
+    if file_obj.is_long:
+        for col in ('outlier', AUTOMATED_COL, REVIEWER_COL):
+            df[col] = ''
+    else:
+        for analyte in file_obj.get_analyte_names():
+            for col in _export_column_names(file_obj, analyte).values():
+                df[col] = ''
+
+    for analyte, roles in _review_cells(file_obj).items():
+        names = _export_column_names(file_obj, analyte)
+        for role, idx_to_text in roles.items():
+            col = names[role]
+            for idx, text in idx_to_text.items():
+                if idx not in df.index:
+                    continue
+                df.at[idx, col] = text
+
+    return df[[col for col in df.columns if col not in m.INTERNAL_COLS]]
+
+
+def review_failure_counts(file_obj, analyte: str) -> list[dict]:
+    """Per-test counts for the review sidebar.
+
+    `n_machine` is the stored result. `n_cleared` is how many of those rows a
+    reviewer has overridden. The findings themselves stay in `od_results`.
+    """
+    overrides = {normalize_idx(idx) for idx in file_obj.get_flag_overrides(analyte)}
+    by_test: dict[str, set] = {}
+
+    for (result_analyte, method_key), entry in file_obj.od_results.items():
+        if result_analyte != analyte or entry['error'] is not None or entry['result'] is None:
+            continue
+        if not isinstance(entry['result'], pd.Series):
+            continue
+        test_key, _test_info = _get_test_info(method_key)
+        if test_key is None:
+            continue
+        result = entry['result'].fillna(False).astype(bool)
+        failed = {normalize_idx(idx) for idx in result[result].index.tolist()}
+        by_test.setdefault(test_key, set()).update(failed)
+
+    rows = []
+    for test_key, test_info in od.OD_TESTS.items():
+        if test_key not in by_test:
+            continue
+        failed = by_test[test_key]
+        n_cleared = len(failed & overrides)
+        rows.append(
+            {
+                'label': test_info['label'],
+                'n_machine': len(failed),
+                'n_cleared': n_cleared,
+                'n_active': len(failed) - n_cleared,
+            }
+        )
+    return rows
+
+
 def _plot_x(series: pd.Series):
     """Return (float values, is_date) for the x axis.
 
@@ -323,8 +560,9 @@ def build_plot_data(
 
     df = df.copy(deep=False)
 
-    labels = _build_flag_columns(df, y_col, file_obj)
-    category_order = _add_flag_display_columns(df, labels)
+    flag_info = _build_flag_columns(df, y_col, file_obj)
+    category_order = _add_flag_display_columns(df, flag_info)
+    labels = flag_info['active'] if isinstance(flag_info, dict) else flag_info
 
     if category_order is None:
         category = np.full(len(df), m.PASS, dtype=object)
@@ -480,7 +718,11 @@ def make_figure(data: dict, view=None, uirevision=None, selectionrevision=None):
     hover_flagged = hover + '<br>Failures: %{text}'
 
     color_map = _color_map()
-    symbol_map = {MULTIPLE_TESTS: 'diamond', MANUALLY_FLAGGED: 'square'}
+    symbol_map = {
+        MULTIPLE_TESTS: 'diamond',
+        MANUALLY_FLAGGED: 'square',
+        CLEARED_BY_REVIEWER: 'circle-open',
+    }
 
     traces = []
 
diff --git a/dwr/outlier_tool/text.py b/dwr/outlier_tool/text.py
index e817a10..e8d44a1 100644
--- a/dwr/outlier_tool/text.py
+++ b/dwr/outlier_tool/text.py
@@ -91,7 +91,10 @@ WARN_NO_NUMERIC_COLS = (
 
 REVIEW_TITLE = 'Review and flag outliers'
 REVIEW_STEP_1 = '1. Select outliers using'  # icon appended at call site
-REVIEW_STEP_2 = '2. Click "toggle flag" to manually flag/unflag data'
+REVIEW_STEP_2 = (
+    '2. "Toggle flag" clears a machine failure or restores it, and flags a point the tests passed. '
+    '"Clear flags" clears every selected flag and leaves it cleared.'
+)
 REVIEW_TEST_SUMMARY = 'Test summary:'
 
 
diff --git a/dwr/tests/test_flag_review.py b/dwr/tests/test_flag_review.py
new file mode 100644
index 0000000..7b884d9
--- /dev/null
+++ b/dwr/tests/test_flag_review.py
@@ -0,0 +1,346 @@
+"""Issue 92: clearing a point that failed more than one automated test.
+
+The machine result stays on the file. The human clearance must stay visible and
+must not be relabeled as a new manual failure.
+"""
+
+import json
+from pathlib import Path
+
+import numpy as np
+import pandas as pd
+from outlier_tool import m, od_core, plot
+from outlier_tool.app_state import File
+
+MULTI = 2
+SINGLE = 4
+CLEAN = 0
+
+
+def _file():
+    df = pd.DataFrame(
+        {
+            'time': pd.date_range('2026-01-01', periods=5, freq='h'),
+            'pH': [7.0, 7.1, 14.0, 7.2, 0.1],
+        }
+    )
+    file_obj = File('sample.csv', df, 'none')
+    file_obj.save_od_result(
+        'pH',
+        'gross_range_test',
+        result=pd.Series([False, False, True, False, False], index=df.index),
+    )
+    file_obj.save_od_result(
+        'pH',
+        'z_score_test',
+        result=pd.Series([False, False, True, False, True], index=df.index),
+    )
+    return file_obj, df
+
+
+def _status(file_obj, df):
+    info = plot._build_flag_columns(df.copy(), 'pH', file_obj)
+    work = df.copy()
+    plot._add_flag_display_columns(work, info)
+    return work
+
+
+def _machine_still_failed(file_obj, idx):
+    for method in ('gross_range_test', 'z_score_test'):
+        result = file_obj.get_od_result('pH', method)['result']
+        if idx == MULTI or (idx == SINGLE and method == 'z_score_test'):
+            assert bool(result.loc[idx])
+
+
+def test_one_toggle_of_a_multi_test_point_clears_without_a_manual_flag():
+    file_obj, df = _file()
+    flagged = file_obj.automated_flagged_indices('pH')
+    selected = np.unique(np.asarray([MULTI], dtype=int))
+
+    file_obj.toggle_flag('pH', selected, flagged)
+
+    assert MULTI in file_obj.get_flag_overrides('pH')
+    assert MULTI not in file_obj.get_manual_flags('pH')
+    _machine_still_failed(file_obj, MULTI)
+
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown[m.OUTLIER_TYPE] != plot.MANUALLY_FLAGGED
+    assert 'Plausible limits' in shown[m.FAILURES]
+    assert 'Extreme values' in shown[m.FAILURES]
+    assert shown[m.FAILURES].startswith('Cleared by reviewer. Automated findings:')
+
+    frame = plot.export_review_frame(file_obj)
+    # The action list stays blank, which is what an existing export already
+    # means for a cleared point. The test names are not in that cell.
+    assert frame.loc[MULTI, 'pH_outlier'] == ''
+    assert 'Plausible limits' not in frame.loc[MULTI, 'pH_outlier']
+    assert 'Extreme values' not in frame.loc[MULTI, 'pH_outlier']
+    assert frame.loc[MULTI, 'pH_automated_tests'] == 'Plausible limits; Extreme values'
+    assert frame.loc[MULTI, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+    assert 'Manually flagged' not in frame.loc[MULTI].astype(str).str.cat(sep=' ')
+
+
+def test_second_toggle_restores_machine_findings_and_does_not_add_a_manual_flag():
+    file_obj, df = _file()
+    flagged = file_obj.automated_flagged_indices('pH')
+    selected = np.asarray([MULTI], dtype=int)
+
+    file_obj.toggle_flag('pH', selected, flagged)
+    file_obj.toggle_flag('pH', selected, flagged)
+
+    assert file_obj.get_flag_overrides('pH') == set()
+    assert file_obj.get_manual_flags('pH') == set()
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+    assert shown[m.FAILURES] == 'Plausible limits; Extreme values'
+
+
+def test_stacked_manual_flag_does_not_hide_multiple_machine_findings():
+    file_obj, df = _file()
+    file_obj.flag_overrides['pH'] = {MULTI}
+    file_obj.manual_flags['pH'] = {MULTI}
+
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert 'Plausible limits' in shown[m.FAILURES]
+    assert 'Extreme values' in shown[m.FAILURES]
+    assert 'Manually flagged' not in shown[m.FAILURES]
+
+    data = plot.build_plot_data(df, 'time', 'pH', None, file_obj=file_obj)
+    cleared = next(item for item in data['flagged'] if item['name'] == plot.CLEARED_BY_REVIEWER)
+    assert MULTI in set(cleared['idx'].tolist())
+    assert MULTI not in set(data['pass_idx'].tolist())
+
+
+def test_clear_all_flags_is_idempotent_and_undoable():
+    file_obj, df = _file()
+    flagged = file_obj.automated_flagged_indices('pH')
+    before = file_obj.get_flag_state('pH')
+
+    file_obj.clear_all_flags('pH', [MULTI, SINGLE, CLEAN], flagged)
+    file_obj.clear_all_flags('pH', [MULTI, SINGLE, CLEAN], flagged)
+
+    assert file_obj.get_manual_flags('pH') == set()
+    assert file_obj.get_flag_overrides('pH') == {MULTI, SINGLE}
+    _machine_still_failed(file_obj, MULTI)
+    _machine_still_failed(file_obj, SINGLE)
+    shown = _status(file_obj, df)
+    assert shown.loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown.loc[SINGLE, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown.loc[CLEAN, m.OUTLIER_TYPE] == m.PASS
+
+    counts = {row['label']: row for row in plot.review_failure_counts(file_obj, 'pH')}
+    assert counts['Plausible limits']['n_machine'] == 1
+    assert counts['Plausible limits']['n_active'] == 0
+    assert counts['Plausible limits']['n_cleared'] == 1
+    # Rows 2 and 4 both failed Extreme values, and both were in the selection.
+    assert counts['Extreme values']['n_machine'] == 2
+    assert counts['Extreme values']['n_active'] == 0
+    assert counts['Extreme values']['n_cleared'] == 2
+
+    file_obj.set_flag_state('pH', before)
+    assert file_obj.get_flag_overrides('pH') == set()
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+
+
+def test_toggle_on_a_point_the_tests_passed_is_still_a_manual_flag():
+    file_obj, df = _file()
+    file_obj.toggle_flag(
+        'pH', np.asarray([CLEAN], dtype=np.int64), file_obj.automated_flagged_indices('pH')
+    )
+
+    assert CLEAN in file_obj.get_manual_flags('pH')
+    assert CLEAN not in file_obj.get_flag_overrides('pH')
+    assert _status(file_obj, df).loc[CLEAN, m.OUTLIER_TYPE] == plot.MANUALLY_FLAGGED
+    frame = plot.export_review_frame(file_obj)
+    assert frame.loc[CLEAN, 'pH_outlier'] == 'Manually flagged'
+    assert frame.loc[CLEAN, 'pH_automated_tests'] == ''
+    assert frame.loc[CLEAN, 'pH_reviewer'] == ''
+
+
+def test_one_failed_test_is_cleared_rather_than_renamed_manual():
+    file_obj, df = _file()
+    file_obj.toggle_flag('pH', [SINGLE], file_obj.automated_flagged_indices('pH'))
+
+    shown = _status(file_obj, df).loc[SINGLE]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown[m.FAILURES] == 'Cleared by reviewer. Automated findings: Extreme values'
+    frame = plot.export_review_frame(file_obj)
+    assert frame.loc[SINGLE, 'pH_outlier'] == ''
+    assert frame.loc[SINGLE, 'pH_automated_tests'] == 'Extreme values'
+    assert frame.loc[SINGLE, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+    assert bool(file_obj.get_od_result('pH', 'z_score_test')['result'].loc[SINGLE])
+
+
+def _act(file_obj, state, analyte, indices, action):
+    """The Review tab's apply_flag_action sequence, including its undo entry."""
+    prev = file_obj.get_flag_state(analyte)
+    flagged = file_obj.automated_flagged_indices(analyte)
+    if action == 'toggle':
+        file_obj.toggle_flag(analyte, indices, flagged)
+    else:
+        file_obj.clear_all_flags(analyte, indices, flagged)
+    state.add_undo(analyte, prev, file_obj.get_flag_state(analyte))
+    state.reset_redo()
+
+
+def _undo(file_obj, state):
+    analyte, prev = state.undo()
+    file_obj.set_flag_state(analyte, prev)
+    return analyte
+
+
+def _redo(file_obj, state):
+    analyte, new = state.redo()
+    file_obj.set_flag_state(analyte, new)
+    return analyte
+
+
+def test_undo_and_redo_round_trip_a_clearance():
+    file_obj, df = _file()
+    state = plot.PlotState()
+    _act(file_obj, state, 'pH', [MULTI], 'clear')
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+
+    _undo(file_obj, state)
+    assert file_obj.get_flag_overrides('pH') == set()
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+    restored = plot.export_review_frame(file_obj)
+    assert restored.loc[MULTI, 'pH_outlier'] == 'Plausible limits; Extreme values'
+    assert restored.loc[MULTI, 'pH_reviewer'] == ''
+
+    _redo(file_obj, state)
+    cleared = plot.export_review_frame(file_obj)
+    assert cleared.loc[MULTI, 'pH_outlier'] == ''
+    assert cleared.loc[MULTI, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+    assert cleared.loc[MULTI, 'pH_automated_tests'] == 'Plausible limits; Extreme values'
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+
+
+def test_rerun_keeps_the_clearance_and_a_passing_rerun_hides_it():
+    file_obj, df = _file()
+    file_obj.clear_all_flags('pH', [MULTI], file_obj.automated_flagged_indices('pH'))
+    # od.run_od overwrites the stored series for the tests it runs. It does not
+    # call clear_od_results and it does not touch overrides or manual flags.
+    gross = file_obj.get_od_result('pH', 'gross_range_test')['result']
+    extreme = file_obj.get_od_result('pH', 'z_score_test')['result']
+    file_obj.save_od_result('pH', 'gross_range_test', result=gross.copy(), params={'rerun': 1})
+    file_obj.save_od_result('pH', 'z_score_test', result=extreme.copy(), params={'rerun': 1})
+
+    assert MULTI in file_obj.get_flag_overrides('pH')
+    assert bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[MULTI])
+    still = plot.export_review_frame(file_obj)
+    assert still.loc[MULTI, 'pH_outlier'] == ''
+    assert still.loc[MULTI, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+
+    passed = pd.Series(False, index=df.index)
+    file_obj.save_od_result('pH', 'gross_range_test', result=passed.copy())
+    file_obj.save_od_result('pH', 'z_score_test', result=passed.copy())
+    quiet = plot.export_review_frame(file_obj)
+    assert quiet.loc[MULTI, 'pH_outlier'] == ''
+    assert quiet.loc[MULTI, 'pH_automated_tests'] == ''
+    assert quiet.loc[MULTI, 'pH_reviewer'] == ''
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == m.PASS
+
+    file_obj.save_od_result('pH', 'gross_range_test', result=gross.copy())
+    file_obj.save_od_result('pH', 'z_score_test', result=extreme.copy())
+    back = plot.export_review_frame(file_obj)
+    assert back.loc[MULTI, 'pH_outlier'] == ''
+    assert back.loc[MULTI, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+
+
+def test_two_analytes_and_a_long_file_keep_decisions_apart():
+    wide = pd.DataFrame(
+        {
+            'time': pd.date_range('2026-01-01', periods=4, freq='h'),
+            'pH': [7.0, 14.0, 7.1, 7.2],
+            'Temp': [15.0, 15.1, 15.2, 80.0],
+        }
+    )
+    wide_file = File('wide.csv', wide, 'none')
+    wide_file.analyte_cols = ['pH', 'Temp']
+    wide_file.save_od_result(
+        'pH', 'gross_range_test', result=pd.Series([False, True, False, False], index=wide.index)
+    )
+    wide_file.save_od_result(
+        'pH', 'z_score_test', result=pd.Series([False, True, False, False], index=wide.index)
+    )
+    wide_file.save_od_result(
+        'Temp', 'gross_range_test', result=pd.Series([False, False, False, True], index=wide.index)
+    )
+    wide_file.clear_all_flags('pH', [1], wide_file.automated_flagged_indices('pH'))
+    wide_file.clear_all_flags('pH', [1], wide_file.automated_flagged_indices('pH'))
+
+    exported = plot.export_review_frame(wide_file)
+    assert exported.loc[1, 'pH_outlier'] == ''
+    assert exported.loc[1, 'pH_automated_tests'] == 'Plausible limits; Extreme values'
+    assert exported.loc[1, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+    assert exported.loc[3, 'Temp_outlier'] == 'Plausible limits'
+    assert exported.loc[3, 'Temp_automated_tests'] == 'Plausible limits'
+    assert exported.loc[3, 'Temp_reviewer'] == ''
+    assert 1 not in wide_file.get_flag_overrides('Temp')
+
+    long_df = pd.DataFrame(
+        {
+            'time': list(wide['time']) + list(wide['time']),
+            'analyte': ['pH'] * 4 + ['Temp'] * 4,
+            'value': list(wide['pH']) + list(wide['Temp']),
+        }
+    )
+    long_file = File('long.csv', long_df, 'none')
+    long_file.is_long = True
+    long_file.analyte_col = 'analyte'
+    long_file.value_col = 'value'
+    ph_rows = long_file.get_series('pH').index
+    temp_rows = long_file.get_series('Temp').index
+    long_file.save_od_result(
+        'pH',
+        'gross_range_test',
+        result=pd.Series([False, True, False, False], index=ph_rows),
+    )
+    long_file.save_od_result(
+        'Temp',
+        'z_score_test',
+        result=pd.Series([False, False, False, True], index=temp_rows),
+    )
+    ph_bad = int(ph_rows[1])
+    long_file.toggle_flag('pH', [ph_bad], long_file.automated_flagged_indices('pH'))
+    long_exported = plot.export_review_frame(long_file)
+    assert list(long_exported.columns[-3:]) == ['outlier', 'automated_tests', 'reviewer']
+    assert long_exported.loc[ph_bad, 'outlier'] == ''
+    assert long_exported.loc[ph_bad, 'automated_tests'] == 'Plausible limits'
+    assert long_exported.loc[ph_bad, 'reviewer'] == plot.REVIEWER_CLEARED
+    temp_bad = int(temp_rows[3])
+    assert long_exported.loc[temp_bad, 'outlier'] == 'Extreme values'
+    assert long_exported.loc[temp_bad, 'reviewer'] == ''
+
+
+def test_om_schema_rows_use_the_real_test_functions():
+    schema = json.loads(
+        (Path(__file__).resolve().parents[1] / 'outlier_tool' / 'schemas' / 'om.json').read_text()
+    )
+    names = [col['name'] for col in schema['columns']]
+    assert len(names) == 14
+    # One headerless O&M row shape: pH 14 fails the dictionary max, pH 7 does not.
+    values = ['SIT', '2026-01-01 00:00:00', 500, 15, 2, 7.0, 1, 3, 180, 60, 0, 1, 1, 1]
+    bad = values.copy()
+    bad[5] = 14.0
+    frame = pd.DataFrame([values, bad], columns=names)
+    file_obj = File('station.prn', frame, 'om')
+    file_obj.analyte_cols = ['pH']
+    series = file_obj.get_series('pH', 'pH')
+    gross = od_core.gross_range_test(series, 0, 14)
+    # The test flags values outside the min/max. 14 is equal to the max, so it passes.
+    assert list(gross.astype(bool)) == [False, False]
+    outside = od_core.gross_range_test(series, 6, 9)
+    file_obj.save_od_result('pH', 'gross_range_test', result=outside, params={'minimum': 6, 'maximum': 9})
+    flagged = file_obj.automated_flagged_indices('pH')
+    assert flagged == {1}
+    file_obj.clear_all_flags('pH', sorted(flagged), flagged)
+    exported = plot.export_review_frame(file_obj)
+    assert exported.loc[1, 'pH_outlier'] == ''
+    assert exported.loc[1, 'pH_automated_tests'] == 'Plausible limits'
+    assert exported.loc[1, 'pH_reviewer'] == plot.REVIEWER_CLEARED
+    assert bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[1])
```

# Patch B — benefits recommender

The following is the exact file `execution/sprint10/agent-5/benefits-recommender/PATCH.diff`.

```diff
--- a/src/shared/links.js
+++ b/src/shared/links.js
@@ -39,7 +39,15 @@
  * @property {string} id
  * The id of this target link.
  * @property {string} language
- * The language for this target link.
+ * The language the caller requested, as an ISO 639-1 code or a Chinese script code.
+ * @property {string|null} contentLanguage
+ * The language of the strings actually chosen. "mixed" when fields come from more than one language.
+ * @property {string|null} leadLanguage
+ * Language of the lead text that was selected.
+ * @property {string|null} catalystLanguage
+ * Language of the catalyst text that was selected.
+ * @property {string|null} urlLanguage
+ * Language of the URL that was selected.
  * @property {string} lead
  * The "lead text" of this target link.
  * @property {string} catalyst
@@ -51,6 +59,45 @@
  */
 
 /**
+ * Use a translated field when it is present. Otherwise use the English field.
+ * A missing English translation is an empty string, not a thrown error.
+ * @param {object|undefined} translation
+ * @param {object} english
+ * @param {string} key
+ * @param {string} requestedLanguage
+ * @returns {{value: string, language: (string|null)}}
+ */
+const pickField = (translations, requestedLanguage, key) => {
+  const translation = translations[requestedLanguage];
+  const english = translations.en;
+  if (translation && translation[key]) {
+    return { value: translation[key], language: requestedLanguage };
+  }
+  if (english && english[key]) {
+    return { value: english[key], language: "en" };
+  }
+  const alternate = Object.entries(translations).find(
+    ([code, pack]) => pack && pack[key] && code !== requestedLanguage
+  );
+  if (alternate) {
+    return { value: alternate[1][key], language: alternate[0] };
+  }
+  return { value: "", language: null };
+};
+
+/**
+ * @param {Array<string|null>} languages
+ * @returns {string|null}
+ */
+const summarizeLanguage = (languages) => {
+  const present = languages.filter((language) => language);
+  const unique = [...new Set(present)];
+  if (unique.length === 1) return unique[0];
+  if (unique.length === 0) return null;
+  return "mixed";
+};
+
+/**
  * From the list of target definitions, construct link objects for the given language and host.
  * @param {import('./s3.js').Target[]} targets
  * Target definitions from the Airtable-derived `benefits-recs-defs.json` file.
@@ -62,30 +109,36 @@
  * A processed list of target links in the requested language.
  */
 exports.assembleLinks = (targets, language, hostDef) => {
-  // Return a single set of values for each link, based on language.
-  // Default to English where values are unavailable.
   const links = targets.map((target) => {
-    const { id, translations } = target;
-
+    const { id, translations = {} } = target;
     const translation = translations[language];
-    const { en } = translations;
+    const english = translations.en || {};
 
-    // Get the SVG markup for the icon.
-    const iconKey = translation?.icon || en.icon;
-    const graphic = icons[iconKey];
+    const lead = pickField(translations, language, "lead");
+    const catalyst = pickField(translations, language, "catalyst");
+    const linkUrl = pickField(translations, language, "url");
+    const analytics = translation?.analytics || english.analytics || "";
+    const iconKey =
+      translation?.icon ||
+      english.icon ||
+      (lead.language ? translations[lead.language]?.icon : undefined);
+    const graphic = iconKey ? icons[iconKey] : "";
+    const urlWithAnalytics = addAnalytics(linkUrl.value, analytics, hostDef);
 
-    const lead = translation?.lead || en.lead || "";
-    const catalyst = translation?.catalyst || en.catalyst || "";
-    const linkUrl = translation?.url || en.url || "";
-    const analytics = translation?.analytics || en.analytics || "";
-    const urlWithAnalytics = addAnalytics(linkUrl, analytics, hostDef);
-
     return {
-      lead,
-      catalyst,
+      lead: lead.value,
+      catalyst: catalyst.value,
       url: urlWithAnalytics,
       graphic,
       language,
+      contentLanguage: summarizeLanguage([
+        lead.language,
+        catalyst.language,
+        linkUrl.language,
+      ]),
+      leadLanguage: lead.language,
+      catalystLanguage: catalyst.language,
+      urlLanguage: linkUrl.language,
       id,
     };
   });
--- a/src/shared/snippets.js
+++ b/src/shared/snippets.js
@@ -30,18 +30,29 @@
     .map((rankedSnippetDef) => rankedSnippetDef.snippetDef);
 
   // Find highest ranked snippet for each placement.
+  // The text may come from another language when this request has no snippet of its own.
+  // Return that language so the caller can tell a fallback from a translation.
 
-  const header = sortedSnippetDefs.find(
-    (snippetDef) => snippetDef.placement === "header"
-  )?.text;
+  const pick = (placement) => {
+    const snippetDef = sortedSnippetDefs.find(
+      (snippetDef) => snippetDef.placement === placement
+    );
+    return {
+      text: snippetDef?.text,
+      language: snippetDef?.language || null,
+    };
+  };
 
-  const tagline = sortedSnippetDefs.find(
-    (snippetDef) => snippetDef.placement === "tagline"
-  )?.text;
+  const header = pick("header");
+  const tagline = pick("tagline");
+  const experimentName = pick("experiment_name");
 
-  const experimentName = sortedSnippetDefs.find(
-    (snippetDef) => snippetDef.placement === "experiment_name"
-  )?.text;
-
-  return { header, tagline, experimentName };
+  return {
+    header: header.text,
+    headerLanguage: header.language,
+    tagline: tagline.text,
+    taglineLanguage: tagline.language,
+    experimentName: experimentName.text,
+    experimentNameLanguage: experimentName.language,
+  };
 };
--- a/src/shared/templates.js
+++ b/src/shared/templates.js
@@ -109,6 +109,17 @@
   background: var(--benefits-recs-icon-background, #EDEDEF);
   fill: var(--benefits-recs-icon-fill, #003688);
 }
+
+.language-note {
+  display: inline-block;
+  margin-left: 0.5rem;
+  font-size: 0.75rem;
+  font-weight: 700;
+  line-height: 1.2;
+  letter-spacing: 0.04em;
+  text-transform: uppercase;
+  color: var(--benefits-recs-text-color, #3B3A48);
+}
 `;
 
 const openIcon = /* html */ `
@@ -118,15 +129,60 @@
 </svg>
 `;
 
-const defaultLinkHtml = (link) => /* html */ `
-<li>
+const langAttr = (code) =>
+  typeof code === "string" && /^[a-z]{2}(?:-[A-Za-z]+)?$/.test(code)
+    ? ` lang="${code}"`
+    : "";
+
+const hreflangAttr = (code) =>
+  typeof code === "string" && /^[a-z]{2}(?:-[A-Za-z]+)?$/.test(code)
+    ? ` hreflang="${code}"`
+    : "";
+
+const LANGUAGE_NAMES = {
+  en: "English",
+  es: "Español",
+  "zh-Hans": "简体中文",
+  "zh-Hant": "繁體中文",
+};
+
+const languageNote = (fieldLanguage, requestedLanguage) => {
+  if (!fieldLanguage || fieldLanguage === requestedLanguage) return "";
+  const name = LANGUAGE_NAMES[fieldLanguage];
+  if (!name) return "";
+  return `<span class="language-note"${langAttr(fieldLanguage)}>${name}</span>`;
+};
+
+const defaultLinkHtml = (link) => {
+  const requested = link.language;
+  const leadNote =
+    link.leadLanguage && link.leadLanguage !== requested
+      ? languageNote(link.leadLanguage, requested)
+      : "";
+  const catalystNote =
+    link.catalystLanguage &&
+    link.catalystLanguage !== requested &&
+    link.catalystLanguage !== link.leadLanguage
+      ? languageNote(link.catalystLanguage, requested)
+      : "";
+  const urlNote =
+    link.urlLanguage &&
+    link.urlLanguage !== requested &&
+    link.urlLanguage !== link.catalystLanguage &&
+    link.urlLanguage !== link.leadLanguage
+      ? languageNote(link.urlLanguage, requested)
+      : "";
+
+  return /* html */ `
+<li${langAttr(link.contentLanguage)}>
   <span class="link-icon" aria-hidden="true">${link.graphic}</span>
-  <span class="lead">${link.lead}</span>
-  <a class="catalyst" href="${link.url}" target="_blank" rel="noopener noreferrer">
-    ${link.catalyst}<span class="open-icon" aria-hidden="true">${openIcon}</span>
+  <span class="lead"${langAttr(link.leadLanguage)}>${link.lead}${leadNote}</span>
+  <a class="catalyst"${langAttr(link.catalystLanguage)}${hreflangAttr(link.urlLanguage)} href="${link.url}" target="_blank" rel="noopener noreferrer">
+    ${link.catalyst}${catalystNote}${urlNote}<span class="open-icon" aria-hidden="true">${openIcon}</span>
   </a>
 </li>
 `;
+};
 
 const defaultHtml = (data) => {
   const linkList = data.links.map((link) => defaultLinkHtml(link)).join("\n");
@@ -141,7 +197,7 @@
       data-language-query="${data.language.query}"
       data-language-selection="${data.language.selection}"
     >
-      <h2>${data.header}</h2>
+      <h2${langAttr(data.headerLanguage)}>${data.header}</h2>
       <ul class="link-list">
         ${linkList}
       </ul>
```

# Patch C — Cal-ITP Benefits issue 4395 (do not open)

The following is the exact file `execution/sprint10/agent-4/0002-benefits-issue-4395-unique-flow-label.patch`.

```diff
diff --git a/benefits/core/admin/enrollment.py b/benefits/core/admin/enrollment.py
index 7d8ca2e..facd9bf 100644
--- a/benefits/core/admin/enrollment.py
+++ b/benefits/core/admin/enrollment.py
@@ -89,6 +89,23 @@ class EnrollmentFlowForm(forms.ModelForm):
             self.add_error(None, validation_error)
 
 
+def enrollment_flow_admin_label(flow) -> str:
+    """Label used when an agency is associated with a flow.
+
+    ``EnrollmentFlow.label`` is the public badge. More than one flow can share it,
+    and ``system_name`` is not unique either. This screen is where a staff user
+    chooses which record an agency will use, so the choice names the record.
+    The public badge itself is unchanged.
+    """
+    public = (getattr(flow, "label", "") or "").strip() or "(no public label)"
+    return f"{flow.system_name} - {public} (#{flow.pk})"
+
+
+class EnrollmentFlowChoiceField(forms.ModelMultipleChoiceField):
+    def label_from_instance(self, obj: EnrollmentFlow) -> str:
+        return enrollment_flow_admin_label(obj)
+
+
 @admin.register(models.EnrollmentFlow)
 class SortableEnrollmentFlowAdmin(StaffPermissionMixin, SortableAdminMixin, admin.ModelAdmin):
     list_display = ("system_name", "label")
diff --git a/benefits/core/admin/transit.py b/benefits/core/admin/transit.py
index 276fa72..f580e45 100644
--- a/benefits/core/admin/transit.py
+++ b/benefits/core/admin/transit.py
@@ -3,6 +3,7 @@ from django.contrib.auth.models import Group
 
 from benefits.core import models
 
+from .enrollment import EnrollmentFlowChoiceField
 from .forms import TransitAgencyGroupForm
 from .mixins import StaffPermissionMixin
 
@@ -25,6 +26,14 @@ class TransitAgencyAdmin(StaffPermissionMixin, admin.ModelAdmin):
 
         return fields or super().get_exclude(request, obj)
 
+    def formfield_for_manytomany(self, db_field, request, **kwargs):
+        # The default widget labels each flow with EnrollmentFlow.__str__, which is the
+        # public badge. That badge is shared by more than one flow, so the wrong record
+        # can be attached to an agency. The public badge stays on the model.
+        if db_field.name == "enrollment_flows":
+            kwargs["form_class"] = EnrollmentFlowChoiceField
+        return super().formfield_for_manytomany(db_field, request, **kwargs)
+
     def save_model(self, request, obj, form, change):
 
         if not change:
diff --git a/tests/pytest/core/admin/test_transit.py b/tests/pytest/core/admin/test_transit.py
index 171ecee..6975b72 100644
--- a/tests/pytest/core/admin/test_transit.py
+++ b/tests/pytest/core/admin/test_transit.py
@@ -3,8 +3,10 @@ from django.contrib import admin
 from django.contrib.auth.models import Group
 
 from benefits.core import models
+from benefits.core.admin.enrollment import EnrollmentFlowChoiceField
 from benefits.core.admin.mixins import StaffPermissionMixin
 from benefits.core.admin.transit import TransitAgencyAdmin
+from benefits.core.models.enrollment import EnrollmentFlow
 
 
 @pytest.mark.django_db
@@ -96,3 +98,25 @@ class TestTransitAgencyAdmin:
 
         assert obj.customer_service_group.name == f"{obj.short_name} Customer Service"
         assert Group.objects.count() == initial_group_count
+
+    def test_enrollment_flow_choices_distinguish_shared_public_labels(self, admin_user_request):
+        older = EnrollmentFlow.objects.create(system_name="senior", label="CalFresh cardholder")
+        first_calfresh = EnrollmentFlow.objects.create(system_name="calfresh", label="CalFresh cardholder")
+        second_calfresh = EnrollmentFlow.objects.create(system_name="calfresh", label="CalFresh cardholder")
+
+        request = admin_user_request("super")
+        field = self.model_admin.formfield_for_manytomany(
+            models.TransitAgency._meta.get_field("enrollment_flows"),
+            request,
+        )
+
+        assert isinstance(field, EnrollmentFlowChoiceField)
+        labels = [field.label_from_instance(flow) for flow in (older, first_calfresh, second_calfresh)]
+        assert len(set(labels)) == 3
+        assert labels[0] == f"senior - CalFresh cardholder (#{older.pk})"
+        assert labels[1] == f"calfresh - CalFresh cardholder (#{first_calfresh.pk})"
+        assert labels[2] == f"calfresh - CalFresh cardholder (#{second_calfresh.pk})"
+        # The rider-facing badge is still the shared label.
+        assert str(older) == "CalFresh cardholder"
+        assert str(first_calfresh) == "CalFresh cardholder"
+        assert str(second_calfresh) == "CalFresh cardholder"
```
