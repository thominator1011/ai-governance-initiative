# Workstream A — Agent 5

December 17, 2026, continued December 18 and December 20, 2026. Nothing in this directory has been sent, filed, posted, or opened as a pull request. An approval of one item does not approve another. The December 20 packet is `REVIEW_PACKET.md`. The benefits patch now records the language of the existing English fallback and does not select a third language. The Engaged California issue is the short draft in `engaged-california/ISSUE.md`. The full population trace remains in `engaged-california/ANALYSIS.md`.

The December 18 continuation is the Engaged California issue draft in `engaged-california/ISSUE.md` and the benefits pull-request draft in `benefits-recommender/PULL_REQUEST.md`. The sortition `where` clause does remove unlabeled people from the demographic counts. The comment above that clause, the published non-response rule, and a coerce-to-mix reading do not agree with each other. The candidate SQL is not a merge request. The benefits patch was checked in a local browser fixture, including inside a shadow root, and was not sent back to the production API.

The two contributions that are ready for a yes-or-no decision are:

- Benefits recommender, language of the card actually shown: `execution/sprint10/agent-5/benefits-recommender/`
- Engaged California, who remains in the sortition counts when the model label is missing: `execution/sprint10/agent-5/engaged-california/`

The AskCA prompts in `execution/sprint10/agent-5/askca/SYNTHETIC_EVAL.md` are a test design. They were not run.

## Rank by adoption feasibility

Feasibility here means a specific maintainer can take a specific patch or test before February 15, 2027. It is not a judgment of which program matters more.

| Rank | System | What was verified | Path | Why this rank |
| --- | --- | --- | --- | --- |
| 1 | Benefits recommender, Office of Data and Innovation | A Spanish response from the public API included an English Los Angeles fires card and reported the language as Spanish. The same behavior is in `links.js` on main `8f52fc3`. | Pull request to `cagov/benefits-recommender`. The repository was merged to on December 17, 2026. | The defect is visible without credentials. The patch adds fields and `lang` attributes. It does not change which three links are chosen. |
| 2 | Engaged California AI labels, CalData | The sortition model drops a candidate whose label is missing or outside six exact strings. Age and the other demographic counts are computed from the rows that remain. | Issue, then a pull request, on `cagov/caldata-engaged-california`. Main is `eb569988`, November 19, 2026. The scheduled pipeline had a successful run on November 21, 2026. | The repository is public and active. The change alters who is counted toward sortition targets, so a maintainer has to decide that on purpose. No warehouse count was available. |
| 3 | AskCA, Office of Data and Innovation, with Stanford RegLab and U.S. Digital Response | The published evaluation and the residency rule were read. A new failure mode was specified and not executed. | Thumbs-down and the in-product survey, and only for a California resident who is accepted into the beta. | The named evaluators already own the method. There is no public repository for the assistant. |
| 4 | CalHR skills matching | The public page, its disclaimer, and the Attorney III, Fair Political Practices Commission specification were read. No resume was submitted. | CalCareers Help. No in-page feedback form and no public source repository were found. | The tool is operating. An outside test cannot be checked against it without sending a resume to CalHR. |
| 5 | data.ca.gov assistant | The documented MCP server is the public CKAN API. No official source repository was found. | The portal contact form. | A contact form can carry a note. It cannot take a patch. |
| 6 | U.S. Digital Response and the other named partners | Volunteer matching is not guaranteed. A partner-requested team starts in two to four weeks and the engagement runs two to four months. | A government has to request the work. | From December 17, a new volunteer is unlikely to land a change in a California system by February 15, 2027. |
| 7 | 2023 drinking-water shortage model | Last push January 30, 2025. The 2025 drinking-water needs assessment cites the Department of Water Resources shortage tool, and DWR issued a 2026 explorer update. | None that accepts a patch to this repository. | The repository is not the model the later official methods cite. No code change is proposed. |

## What the four outcomes mean

Independent research is this directory. It is done.

Agency feedback is a message the agency receives. A pull request, an issue, a contact-form note, and a thumbs-down are feedback once they are sent. None have been sent.

Incorporation is the maintainer merging the change into the repository they build from. A comment, a meeting, or a "thanks" is not incorporation.

Operational deployment is the running system using the change. For the benefits widget, that is a production deploy to `br.api.innovation.ca.gov` and `cdn.innovation.ca.gov`. For Engaged California, that is a dbt run in their warehouse after the merge. Merging the repository does not itself deploy either system.

## 1. Benefits recommender

### Acceptance

The operating system is the widget served from `https://cdn.innovation.ca.gov/br/cagov-benefits-recs.js` and the API at `https://br.api.innovation.ca.gov`. The Office of Data and Innovation runs both. The code is `cagov/benefits-recommender`, MIT licensed, main `8f52fc34c33eef6a6e38114a4dc5b1195054953f`, commit time December 18, 2026 at 01:11 UTC.

The accounts with the commit history are `xjensen`, `zakiya`, `javier-avitiavelazquez`, and `jbum`. The December 2026 merges are by Javier Avitia-Velazquez. There is no `CONTRIBUTING` file. The readme points maintainers to an internal engineering note and asks departments to talk to the team before embedding the widget. Outside pull requests are not forbidden by the license. None of the visible history is from an outside contributor, so acceptance is plausible and not established.

Proposed format, after a separate approval: one pull request containing `PATCH.diff`, `language-fallback.test.js`, and no change to the random selection of links. Do not open it from this packet.

### What was checked, and what failed

On December 17, 2026, in the evening Pacific time, five `GET` requests to `https://br.api.innovation.ca.gov/benefits?language=en&host=https://example.ca.gov/page` returned four different sets of three links. The host selection was `null`. The header was "Check if you are eligible for even more benefits." The experiment name was `2023-08-01-resume-tracking`. The code in `rules.js` shuffles the catalog and keeps three. That behavior is live. It is not the defect this patch changes. The header tells the person to check eligibility. The API does not collect the facts eligibility would require. That is a limit of the product, and the live header does not say the person is eligible.

A request with `language=es` and the same host returned:

- `language.selection`: `es`
- header: "Consulte si es elegible para recibir incluso más beneficios"
- tagline: "You might be able to get:"
- an `eitc` card and a `wic` card in Spanish
- an `lafires` card whose lead was "Help for people affected by the Los Angeles fires" and whose catalyst was "How to get disaster assistance", with the link's language field set to `es`

The HTML response for Spanish put that English card under the Spanish heading. The tagline was not in the HTML. `data-language-selection` was `es`.

The same request shape against the code on main reproduces it. `assembleLinks` uses the requested language's fields and, where those are missing, the English fields, then stores the requested language on the link. `assembleSnippets` can select a Spanish header and an English tagline and does not return the language of either snippet. `templates.js` does not set a `lang` attribute.

Two further code facts, both reproduced by the test and neither claimed as a production incident:

- A target with no English object throws while building an English request, which fails the whole response.
- `tests/http-test.js` compares `link.id` with `"CALFRESH"`. The sample definitions and the live API use lowercase ids, including `calfresh` in the sample and `lafires` in production. The comparison does not see a lowercase id. The same test passes `result.json()` to `JSON.parse`. On Node's `fetch`, `json()` is already an object, and `JSON.parse` throws. The GitHub workflow deploys pull requests. It does not run this test.

A matched host does remove the self-link. `host=https://myfamily.wic.ca.gov/Home/AmIEligible` selected `cdph_wic_elig`, and the three links in that one response were `eitc`, `lafires`, and `esa`. The `getcalfresh.org` URL in the repository's own test did not match a production host. The live links that were requested returned HTTP 200, including the CalEITC newsroom URL, which redirects to the Franchise Tax Board credit page. Those link checks are not a full audit of the catalog.

`getThrottles` returns an empty list if the throttle lookup throws. An empty list means a `limit: 0` kill switch does not apply. That path was read and not executed.

### The patch

`proposed/links.js` keeps `language` as the language the caller asked for. It adds `contentLanguage`, `leadLanguage`, `catalystLanguage`, and `urlLanguage`. An English-only card requested in Spanish has `contentLanguage` `en`. A Spanish lead with an English URL is `mixed`, and the HTML does not emit `lang="mixed"`. A missing English object no longer throws. If another language has the field, that language is used and named.

`proposed/snippets.js` adds `headerLanguage` and `taglineLanguage`. The ranking is unchanged.

`proposed/templates.js` sets `lang` on the heading and on the lead and catalyst when the language code is a short token.

The patch does not translate the fires card, does not change the shuffle, and does not change the widget's analytics beacon. The beacon still records the language of the page, not the language of each card. That is a follow-on, not this patch.

### Test

`node --test language-fallback.test.js` from `benefits-recommender/`, December 17, 2026: 8 tests, 8 passed. The tests import the snapshot of main and the proposed modules. They do not call the network.

### Two, three, and four weeks

Counted from December 17, 2026, and only if a pull request is approved and opened.

- Two weeks, December 31. The pull request can be open. That is feedback. It is not a review, a merge, or a deploy.
- Three weeks, January 7. A review is possible. The repository took a dependency pull request on December 17, so the maintainers are looking at it. A review is still not incorporation.
- Four weeks, January 14. A merge is possible because the diff is limited to disclosure and does not change which links appear. A merge is incorporation into the GitHub repository. It is not on the production API or the CDN until the Office of Data and Innovation runs the production deploy. This packet does not estimate that deploy inside four weeks.

## 2. Engaged California

### Acceptance

The repository is `cagov/caldata-engaged-california`. The readme says it is the CalData data-operations repository for Engaged California, published so the analysis behind the public reports can be inspected. Main is `eb56998838b8b5e7f42d5dd267283a76fd39853e`, November 19, 2026. The largest commit histories belong to `summer-mothwood`, `carlhollingsworth`, `mmarks13`, `haaspt`, and `ian-r-rose`.

Issue 180 is open. It was filed June 9, 2026 by `summer-mothwood` and contains the review note from `carlhollingsworth` on pull request 179. There are no comments. The practical acceptance authority is those maintainers. A pull request from outside the team is not documented. The repository does take pull requests from the people who work in it, including a merged change on November 19 and a pipeline run on November 21.

Proposed format, after a separate approval: open an issue that includes the test output and `proposed_sortition_labels.sql`. Do not open a pull request that changes candidate membership until a maintainer says the `Non-response` treatment is the one they want. The prompt edit in `proposed_prompt_schema.md` can be a second, smaller pull request. It does not relabel existing rows, because the label model is incremental and skips respondents who already have a label.

### Issue 180 is not a harmless refactor, and it is not the defect that changes the counts

Pull request 179 added the label model. The review said both copies of the respondent filter could reference the mart `govocal_ai_survey_respondents`, which "contains the same logic." On current main the predicates are not the same.

- The label model keeps `publication_status = 'published'` and requires at least one of the three open-text fields to be non-empty.
- The exemplar model keeps `publication_status = 'published'` and does not apply that text filter.
- The mart keeps `publication_status <> 'draft'`.

A published row with three empty texts is in the mart and is not sent to the classifier. A status other than `published` or `draft` is in the mart and is not sent to the classifier. This review did not query the warehouse, so it does not say how many such rows exist. Pointing the label model at the mart, which is what issue 180 asks for, would not by itself preserve the non-empty-text rule. The issue should stay open as a cleanup, not be closed by a mechanical substitution.

The human taxonomy for the discussion themes is a separate path, and this review did not find a defect in it. `phase2_transcript_curated_theme_tags.sql` tags turns against a fixed, human-curated concept list. It deletes ids the taxonomy no longer contains, drops cited turn indexes that are not in the transcript, and fails the build when a classifier call fails. Renaming a concept changes its id. Rewording only the description does not, and the model comment says a full refresh is required for that case. That limitation is documented in the model. It is not a silent second classifier.

### The defect that changes who is counted

`int_govocal_sortition_candidates.sql` maps the exact strings `pro`, `anti`, and `neutral` to `pos`, `neg`, and `mix`. It then keeps a candidate only when the mapped value is one of `pos`, `neg`, and `mix`. The `coalesce(..., 'mix')` in the select list does not run for rows the `where` removes. A left join plus that `where` also removes candidates who have no label row.

The strings that survive are `pos`, `neg`, `mix`, `pro`, `anti`, and `neutral`. The strings that do not survive include `POS`, `NEG`, `MIX`, `Pro`, `Neutral`, a blank, a null, and any other word. The prompt in `int_govocal_ai_response_label.sql` uses all three vocabularies at once. The headings say `POS`, `NEG`, and `MIX`. The JSON line says `pro|anti|neutral`. The exemplar seed and the column description use `pos`, `neg`, and `mix`. The seed file on main contains only `pos`, `neg`, and `mix`.

`int_govocal_sortition_targets.sql` counts age, gender, race and ethnicity, region, field of work, and the AI label by unpivoting the candidate table. A person dropped for the label is dropped from the age count as well. For age, gender, race, and field of work, the same model already turns a missing answer into `Non-response` and keeps the person. The label does the opposite of that rule. The comment above the label join says unexpected values are converted to `mix`. The `where` clause deletes them instead. Converting them to `mix` would also be the wrong repair: a missing classifier output is not an ambivalent answer, and the demographic questions do not treat a missing answer as a substantive category.

`govocal_user_counts.sql` left-joins the same mapper and does not drop the row. A `POS` label would be its own bar there, and would be absent from the sortition counts. This review did not read the warehouse, and it does not say that any published chart is wrong.

The JSON extractor keeps the first `{...}` that contains no `}`. A rationale that contains `}` becomes null. Under the current sortition filter, that respondent is removed from every stratum.

### The proposal

`proposed_sortition_labels.sql` case-folds the six known synonyms and keeps every candidate. A missing row, a null, a blank, and any other string become `Non-response` on the label only. They do not become `mix`. The person remains in the age, gender, race, region, and field counts. The target model already assigns a `Non-response` answer its observed share rather than a spreadsheet target, so the existing formula can carry the new label value. The next dbt run after a merge would change the candidate counts. That is the point of the change, and it is why it should be an issue before it is a pull request.

`proposed_prompt_schema.md` aligns the headings and the JSON schema on `pos|neg|mix`. Because the label model is incremental, that edit affects respondents who are not yet labeled. It does not rewrite labels already stored.

### Test

`python3 label_contract_test.py` from `engaged-california/`, December 17, 2026: 8 tests, 8 passed. The tests include the current drop of `POS` and of a missing row, the proposal's `Non-response` result, the two population predicates on a blank published row and an archived row, and the brace case that the current extractor loses. They read the SQL copied from main `eb569988`. They do not connect to Snowflake.

### Two, three, and four weeks

Counted from December 17, 2026, and only if the issue is approved and opened.

- Two weeks, December 31. The issue can be open. That is feedback. The candidate table is unchanged.
- Three weeks, January 7. A maintainer reply is possible. A reply that has not merged the SQL is not incorporation. The membership change should not be merged on a silent assumption.
- Four weeks, January 14. The prompt-only edit could be merged if they want one vocabulary for labels that have not been written yet. The sortition change could also be merged, and the existing pipeline would then be the deployment path, but only after they accept the new counts. This packet does not treat that acceptance as likely inside four weeks. Incorporation of the sortition SQL is a separate decision from opening the issue.

## The other systems

### AskCA

The public evaluation record is summarized in `askca/SYNTHETIC_EVAL.md`. The new case that record does not describe is an official source that is not a step the person can take: wrong government, closed program, wrong language, or a strength label on a classification whose minimum qualifications are unmet. The eight prompts were not sent.

Registration requires age 18 or older and California residency. That is the rule in the September 9, 2026 release and on the about page. This review did not try to register. The homepage still showed a chat box on December 17, which does not settle whether the November 1 date in a later news item closed new signups.

The adoption path beyond ordinary feedback is the skills tool, which is already a deployment of the engine. It does not accept an external test file. The feedback controls on AskCA are the thumbs control and the survey.

### CalHR skills matching

The tool is the pilot at `https://calcareers.ca.gov/Core/search/classification/`. The page says it is a pilot and that results do not determine minimum qualifications, examination eligibility, or a hiring decision. The upload posts to `/Core/Search/Classification/Results`. Manual entry is a separate page. The page says to upload only one's own information. No resume and no work history were submitted. There is no feedback form on the page. The help link is `https://www.calcareers.ca.gov/CalHrPublic/GeneralInfo/Help.aspx`.

CalHR is the program owner. The Office of Data and Innovation built the AskCA engine that the October 19, 2026 Governor's Office release says this tool uses. Monica Erickson is named there as CalHR director. There is no public source repository.

The Sacramento Bee reported on October 19, 2026 that a law-professor curriculum vitae returned "Attorney III, Political Practices Commission" and "Tax Counsel III." The class specification for Attorney III, Fair Political Practices Commission, class code 6204, requires five years of legal experience in the practice of law, and State Bar membership before appointment. Practice of law, as that specification defines it, is experience after admission to a bar, a qualifying clerkship, or work under the State Bar's provisional license. Teaching is not on that list. This review did not re-run the tool, so it does not confirm the Bee's result and does not say the tool omitted the requirement. The public disclaimer already says the result is not a minimum-qualification determination. Prompt 7 in the AskCA file is the unsent check for whether a strength label still reads as one.

### data.ca.gov

The assistant documentation at `https://data.ca.gov/docs/ai-assistants`, read December 17, 2026, says each MCP tool is the portal API action of the same name. The public endpoint is `https://mcp.data.ca.gov/mcp`. The API base in the developer documentation is `https://publish.data.ca.gov/api/3/action/`. No official source repository for the MCP server was found. The California Department of Technology manages the portal. A dataset question goes to the data steward. A portal question goes through the contact page. Neither is a patch queue.

Three public reads, and no claim of a server defect:

- `package_search` for `benefits` returned 85 datasets. The first was Hospital Community Benefit Plans.
- `datastore_search_sql` count of Drinking Water Watch public water system facilities returned the JSON number 7603, with field type `int8`.
- One of those 7,603 system names had a leading space.

Those are properties of search and of one published table. They are not a patch to an open MCP implementation, because that implementation was not found.

### Drinking-water shortage model

`CAWaterBoardDataCenter/ODA-Drought-RA-2023` was last pushed on January 30, 2025. It has no license and no issues. The readme says to clone `cagov/aae-dsa-water`, which is not this repository's address. The readme says the model was intended to run monthly.

The State Water Board's 2025 needs-assessment appendix scores drought shortage with the Department of Water Resources Drought and Water Shortage Risk Scoring Tool, not with this repository. DWR's September 16, 2026 update is for the Water Shortage Vulnerability Explorer. This repository is not the system those documents describe. No test or patch is proposed.

### Civic-technology partnerships

U.S. Digital Response is the technical partner named, with Stanford RegLab, on the AskCA evaluation. The Governor's Office release also names Anthropic for the model and technical assistance, the Department of Technology for security, and 211 as a partner. Those are not intakes for an outside code contribution.

U.S. Digital Response's own pages, read December 17, 2026, say a volunteer is matched when a project fits, that a match is not guaranteed, and that a government partner's request is staffed with volunteers starting within two to four weeks. Engagements typically run two to four months. AskCA's evaluation method is already attributed to a U.S. Digital Response team. A new volunteer application filed after December 17 does not have a published path onto that team, and the calendar to February 15, 2027 does not cover a two-to-four-month engagement even under the shortest published start. The probability of an outside person delivering a government-facing change through that route before February 15, 2027 is low. The route that can move sooner is a pull request to a repository the state already builds from. That is rank 1 and rank 2 above.
