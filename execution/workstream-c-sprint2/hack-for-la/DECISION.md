# Hack for LA and City of Los Angeles

2026-12-18. Read only. No pull request, issue, or email was opened.

No fast-track candidate. The live decision tool is real and city-deployed. The people merging it are Hack for LA members.

## TDM calculator

`hackforla/tdm-calculator`. Default branch `develop`. GPL-2.0. Pushed 2026-12-18. Homepage https://tdm.ladot.lacity.org returned HTTP 200. The README says DTLA Hack for LA is building the tool with the Los Angeles Department of Transportation so developers and LADOT planners can see how a project scores against the Mobility Plan 2035 TDM requirements.

The City fork `CityOfLosAngeles/tdm-calculator` has parent `hackforla/tdm-calculator` and was last pushed 2026-09-30. It had no merges in the window. The live line is the Hack for LA repo, not the City fork.

The point engine is data-backed. `client/src/helpers/Calculations.js` loads calculation records from `calculation.service`. Rule entry is in `client/src/components/ProjectWizard/RuleCalculation/` and `RuleStrategy/`, with `rule.service.js` beside them. This pass did not compare those records to the LAMC or to LADOT's published TDM sheet, and it did not find an unclaimed calculation defect.

Merges since 2026-11-27, thirty pull requests: seventeen by members and thirteen by `dependabot[bot]`. Member authors: `entrotech` (6), `mookwoo` (5), `heyitschien` (3), `Benettonkkb` (2), `geolunalg` (1). Association on every human merge is `MEMBER`. Zero `NONE` or `FIRST_TIME_CONTRIBUTOR`. The human titles are a TDM-plans refactor, migrations, a program-guidelines version selector, wording, and UI. Dependabot is the only `CONTRIBUTOR`, and those are dependency bumps.

The README's contribution path is the `#tdm-calculator` Slack channel, Tuesday hack night, the Contributing Code wiki, and issues that land in a "New Issue Approval" column. The contact given is `tdm@hackforla.org`. That is volunteer intake. The merge record in this window is members.

Open issues filed 2026-12-17 and 2026-12-18 are security findings, license and dependency work, a Quill-to-TinyMCE migration, and #3821, "Bug: Cron Job that deletes inactive accounts fails", opened by member `entrotech`. Those are not an unclaimed decision-rule defect.

## Other Hack for LA repos looked at

`hackforla/HomeUniteUs`. Shared-housing workflow for host-home nonprofits. Pushed 2026-12-07. Recent merges #969 and #970 are `ale210`, `MEMBER`, Azure deploy workflows. Not a city eligibility engine, and not an outside merge.

`hackforla/food-oasis`. Food-resource directory. Pushed 2026-12-17. Merges since November are `ale210` and `junjun107`, both `MEMBER`, plus dependabot. The last human non-member merge found was #2928, `VirginiaWu11`, `CONTRIBUTOR`, 2026-11-03, showing "[no data]" instead of "No" for unchecked food items. That is outside the twenty-one-day window and is a display string.

`hackforla/website` was pushed 2026-12-18. It is the brigade site. `hackforla/311-data` was last pushed 2026-03-04. `hackforla/expunge-assist` was last pushed 2026-01-13. `hackforla/lucky-parking` was last pushed 2026-10-21.

## City of Los Angeles repos pushed in the window

`CityOfLosAngeles` public repos pushed since 2026-11-27:

- `Google-Virtual-Drive`, 2026-12-17. Drive tooling.
- `angeleno-account-my-account`, 2026-12-15. Angeleno account profile, password, MFA, and app consent.
- `fetch-latest-github-release`, 2026-12-09. A GitHub Action that fetches the latest release.

Those are account and infrastructure repos. The next City repo by push date is the stale TDM fork, 2026-09-30. Archived City repos include `hcid-lookup-tool` (LAHD lookup, archived 2022). The `lacity` org's most recent public push in this pass was 2015.

City ownership of a live decision-support repo, plus a substantive outside merge inside twenty-one days, was not found.
