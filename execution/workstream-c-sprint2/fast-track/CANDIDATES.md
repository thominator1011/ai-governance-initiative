# Fast-track candidates

2026-12-18. Internal discovery only. No pull request, issue, or email was opened.

Window: a substantive outside pull request merged on or after 2026-11-27, twenty-one days before this pass. Association `NONE` or `FIRST_TIME_CONTRIBUTOR` counts as outside. `MEMBER`, `COLLABORATOR`, a maintainer or contracted delivery team merging its own work, and bots do not. The pull request has to change decision logic. Cosmetic edits, docs-only edits, and dependency bumps do not. The repository has to be US government-owned or a nonprofit with a named government deployment, in AI evaluation, computational decision-making, public-benefit eligibility, housing, healthcare decision support, or government services. A genuine unresolved substantive issue has to remain, unclaimed, that an outsider could still pick up.

Repos already in this project were not re-qualified: usnistgov/dioptra, PolicyEngine/policyengine-us, NYCOpportunity ACCESS-NYC, JustFixNYC/gce-screener, Research-Division/policy-rules-database, cqframework/cql-execution, cqframework/clinical_quality_language, HHRI-Transplantation/organ-allocation-simulator, codeforamerica/sebt-self-service-portal, GSA px-benefit-finder, usagov/usagov-2021, navapbc/oscer, MyFriendBen, DSACMS/MedicareClaimsPricerSource, projecttacoma/fqm-execution, usnistgov/ai-metrology-submissions, PolicyEngine/policybench. ACCESS NYC, the organ-allocation simulator, and Hack for LA are written up in their own decision files.

## Result

Zero repositories met all three tests. The bar was not lowered.

The search covered public repos in federal, state, and city orgs and in the civic-tech orgs that deploy benefits and housing systems (Code for America, Civiform, Bloom Housing, Exygy, Nava, mRelief, HHS, CMS, GSA, CFPB, HUD, USDA, VA search, NYC Planning, SF Digital Services, California ODI and Cal-ITP, City of Los Angeles, Hack for LA, and the other orgs named in the method note below). Busy orgs return their staff merges first. Dedicated repo searches were then run on the systems closest to the domain. Human `NONE` merges inside the window were rare, and the ones that were substantive were not government decision systems.

## Closest near-misses

### SF Digital Services, DAHLIA — city housing portal, no outsider

`SFDigitalServices/sf-dahlia-web`. City and County of San Francisco. Description: the affordable housing portal for the City and County. Live site recorded on the repo: https://housing.sfgov.org. Pushed 2026-12-18.

The last 30 merges since 2026-11-27 are 22 `CONTRIBUTOR` and 8 `COLLABORATOR`. Zero `NONE` or `FIRST_TIME_CONTRIBUTOR`. Recent authors include `cade-exygy`. Example of the work: #3202, `cade-exygy`, opened 2026-12-11, merged 2026-12-15, removes the housing-counselor access section from housing-counselor accounts. That is a vendor maintainer changing the city's housing application, not an outside contributor.

Fails the outside-merge test.

### Civiform — benefits applications, maintainer merges

`civiform/civiform`. Exygy's benefits-application platform, used by US state and local agencies. In the last 30 merges since 2026-11-27: 5 `MEMBER`, 15 `COLLABORATOR`, 10 `CONTRIBUTOR`, zero `NONE` or `FIRST_TIME_CONTRIBUTOR`. Named authors in that window include `gwendolyngoetz`, `melanie-exygy`, `tallulahkay`, and `swatkat1`. The changes are admin UI, CI, and a cache-query reduction (#14887). No first-time decision-logic merge.

Fails the outside-merge test.

### Bloom LA — one outside merge, and it is cosmetic

`bloom-housing/bloom-la`. Exygy affordable-housing platform, LA repository. Homepage on the repo is https://bloomhousing.com. Apache-2.0. Pushed 2026-12-10. Issues are disabled.

Pull request #99. Author `ludtkemorgan`, association `NONE`. Opened 2026-11-24. Merged 2026-12-10 by `YazeedLoonat` (16 days). It deletes four lines from `sites/public/page_content/locale_overrides/general.json` so the "Looking for housing elsewhere?" card no longer renders. No eligibility, ranking, or listing rule changes.

The other merges in the window, and all 10 merges on `bloom-housing/bloom` in the same window, are `COLLABORATOR`.

Fails the substantive-change test. There is no open issue list on this repo to pick up.

### CMS ECTA — federal clinical questionnaires, one repeat author

`CMSgov/ECTA`. Pushed 2026-12-18. Seven merges since 2026-11-27, all by `jash-mettles`, all `CONTRIBUTOR`. Titles are terminology and DTR library fixes for panniculectomy, cervical fusion, and rhinoplasty questionnaires, plus one questionnaire PDF. That is CMS coverage-requirement content maintained by the person already landing the series.

Fails the outside-merge test. `CONTRIBUTOR` here is a repeat author, not a first-time outsider.

### Code for America VITA — income limits, staff

`codeforamerica/vita-min` #6718. Author `embarnard`, association `CONTRIBUTOR`. Opened 2026-12-14, merged 2026-12-16. It updates income limits in the Assist and FileMyself triage (`eligibility_wages_controller.rb`, `triage_result_service.rb`, and the wage specs). The last 30 merges on this repo in the window are all `CONTRIBUTOR`. The same pattern holds on `codeforamerica/work-requirements-self-advocacy-tool` (30 of 30 `CONTRIBUTOR`). These are the delivery team.

Fails the outside-merge test. A staff income-limit update is not evidence that a first outside correction lands inside three weeks.

### CMS Emmy — a real logic fix, already merged by the team

`CMS-Enterprise/emmy-app`. Employment-services reporting. #226, `jakewheeler`, `CONTRIBUTOR`, opened 2026-12-15, merged 2026-12-17: leaving a month-selection edit could drop saved hours and let an incomplete report be submitted. The last 30 merges are all `CONTRIBUTOR`. The defect in that pull request is merged. No `NONE` or `FIRST_TIME_CONTRIBUTOR` merge was in the window.

Fails the outside-merge test, and the logic fix found in the search is already closed.

### OHDSI Data Quality Dashboard — outside and substantive, not a government system

`OHDSI/DataQualityDashboard` #728. Author `zhom`, association `NONE`. Opened 2026-12-11, merged 2026-12-14. It stops the run at the start when the concept-threshold file contains duplicate concepts. Open issues remain, including #725 (lab units that cannot apply to MCHC, urate, and HbA1c) and #722 (a completeness check that duplicates its table and stops the run on `develop`). Neither was reproduced here.

OHDSI is a research collaborative. This pass did not find a US government owner or a named government deployment of this repository. Healthcare data-quality checks are adjacent to evaluation. They are not a government eligibility or clinical decision system.

Fails the ownership test.

### HHS simpler-grants — federal, delivery team only

`HHS/simpler-grants-gov`. The last 30 merges since 2026-11-27 are all `COLLABORATOR`. Grants-product delivery is also closer to internal government IT than to an eligibility or clinical decision. Fails the outside-merge test.

### Others seen and set aside

- `CityOfPhiladelphia/vizwit` #4, `floptical`, `NONE`, 2026-12-07 to 2026-12-11. Neon hosting, a generic endpoint, and a GitHub workflow. Generic IT.
- `civictechdc/DeltaTrack` #892 and #888, `KevinWSteele`, `NONE`, merged 2026-12-12. CLI error text for a volunteer appropriations comparison. Not a government-owned decision system.
- `18F/saml_idp` #182, `NONE`, dependency bump.
- `openfisca/openfisca-france` #2864 and #2875, `JoDurGas`, `NONE`, merged 2026-12-17, French benefit parameters. Non-US.
- `cagov/benefits-recommender` #32, semver bump. Dependency bump, and that repo is already in this project's sprint 10 work.
- `hackforla/tdm-calculator`, ACCESS NYC, and the organ-allocation simulator: see the three decision files. None is a fast-track candidate.

## How the search was bounded

GitHub search returns one hundred merged pull requests per query, and on CMS, Code for America, NYC Planning, and GSA those hundred are staff and contractor merges. A separate pass listed the fifteen most recently pushed public repos in each org and the twenty-five most recently updated closed pull requests. Repo-specific searches then covered bloom, bloom-la, DAHLIA, Civiform, vita-min, the work-requirements tool, ECTA, Emmy, the TDM calculator, the organ simulator's sibling searches, simpler-grants, and OHDSI. A merge by a person outside that set, on a quiet repository this pass did not open, is still possible. Nothing this pass opened met all three tests.
