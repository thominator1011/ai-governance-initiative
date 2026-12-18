# Workstream A — Agent 4

December 18, 2026. Nothing in this folder has been pushed, opened as a pull request, filed as an issue, or sent to a maintainer. The December 17 notes are updated below where the export and the Shiny session changed the recommendation.

Local checkouts:

- `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool`, branch `local/issue-92-clear-multi-test-flags`, base `eb8eeca9e59103234e035efb4f6980c2096902fa` (main, October 21, 2026).
- `execution/sprint10/agent-4/repos/benefits`, branch `local/issue-4395-unique-flow-admin-label`, base `ecc150ce1e8ef3790d182c8caf23c3908792f6ab` (main, December 17, 2026).

Exact diffs:

- `execution/sprint10/agent-4/0001-dwr-issue-92-clear-multi-test-flags.patch`
- `execution/sprint10/agent-4/0002-benefits-issue-4395-unique-flow-label.patch`

The two patches below are the ones worth a later yes-or-no. The other named issues are recorded so they are not reopened by accident.

## 1. DWR outlier tool, issue 92

https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool/issues/92

Open. P0, bug. Filed by perryg83 on October 26, 2026. No comments. No assignee.

The tool stores automated results in `od_results` and human decisions in `flag_overrides` and `manual_flags`. Undo and redo store those two sets. A toggle does not delete `od_results`.

### What main does today

Reproduced on `eb8eeca9` with a five-row series. Row 2 fails the gross-range test and the z-score test. Row 4 fails only the z-score test. Row 0 fails nothing.

One toggle of row 2:

- adds row 2 to `flag_overrides`
- leaves `manual_flags` empty
- leaves both automated series `True` at row 2
- draws the point as `Pass` with hover text `None`
- writes an empty outlier cell in the export

A second toggle removes the override and shows `Multiple tests` again. It still does not add a manual flag.

The reported sentence, that a multi-test toggle clears the flags and then manually flags the point, matches a different state that the display already produces: row 2 in both `flag_overrides` and `manual_flags`. The plot then drops `Plausible limits` and `Extreme values` and draws only `Manually flagged`. The machine series are still `True` on the file. The export would say `Manually flagged`.

That is the remaining failure. The clearance is invisible when only the override is set, and it is mislabeled as a new manual failure when a manual flag is also set. The review sidebar still counts the stored failures and does not say that a person cleared them. Passing points on a large file are sampled; a cleared point that has been painted as `Pass` can disappear from the plot.

### Patch

`0001-dwr-issue-92-clear-multi-test-flags.patch`

- A point with stored automated failures and an override is drawn as `Cleared by reviewer`. The hover says that first, then names the automated tests. The category is always drawn. It is not put in the sampled pass trace, and it is not labeled `Manually flagged`.
- Toggle on a machine failure records the override and drops any manual flag on that same point. A second toggle restores the machine display. A manual flag is only added on a point the tests passed.
- `Clear flags` records the same clearance and stays cleared if used again. Undo and redo restore the previous sets. Rerunning a test overwrites that test's series and leaves the clearance in place while the new series still fails the point. If the new series no longer fails it, the plot and the export stop calling it cleared. `od_results` is not deleted by a review action.
- The review count shows the active failures and, when some were overridden, how many were cleared.

Export, changed on December 18 after checking the Hydstra reading:

The first draft wrote `Cleared by reviewer: Plausible limits; Extreme values` into `{analyte}_outlier`. That cell is the list a reviewer scans. On main, a cleared point is already blank there, and an unresolved failure is the test names. Putting the names back into the same cell would make a cleared point match a search for those names.

The patch keeps `{analyte}_outlier` on the main contract: test names while the failure is still open, `Manually flagged` for a point the tests passed, and blank when a person has cleared it. Two new columns carry the rest. `{analyte}_automated_tests` is the stored test names, including on a cleared row. `{analyte}_reviewer` is the word `Cleared` and does not repeat the names. A long file uses `outlier`, `automated_tests`, and `reviewer`.

### Reproduce and test

From `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool`, on the local branch:

```bash
cd dwr
uv run pytest tests/test_flag_review.py -q
uv run ruff check outlier_tool/plot.py outlier_tool/app.py outlier_tool/app_ui.py tests/test_flag_review.py
```

Result on December 18, 2026: `10 passed`. Ruff reported no issues.

The ten tests cover one automated failure, two failures on one point, a repeated clear, a manual flag on a point the tests passed, undo and redo through the same stack the buttons use, a rerun that still fails and a rerun that passes, a wide file with pH and temperature kept apart, a long file, and a 14-column O&M row run through `gross_range_test`.

`tests/test_statistical_functions.py` has two failures on this base without these edits: `test_spike` expects 44 flagged points and gets 71, and `test_rate_of_change` calls `threshold_value`, which `rate_of_change_test` does not accept. Those tests were not changed.

Shiny was started from `dwr` with `uv run shiny run --host 127.0.0.1 --port 8765 main.py` and driven in Chromium. The file is `evidence/issue-92/synthetic-wide.csv`: twelve hourly rows, pH and temperature. pH 9.5 fails only the range test (limits 6 and 9). pH 14.0 and pH 0.2 fail that test and a z-score at 2 standard deviations. Temperature 55 fails both of its tests. Screenshots are in `evidence/issue-92/app/` and the unpatched-versus-patched figures are in `evidence/issue-92/figures/`.

What the session showed:

- Before review, the plot legend is Pass, Plausible limits, and Multiple tests. The sidebar says Plausible limits failed 3 points and Extreme values failed 2.
- Clear flags on the two multi-test points draws them as open circles, legend `Cleared by reviewer`. The sidebar then reads Plausible limits `1 (2 cleared)` and Extreme values `0 (2 cleared)`. Clearing that selection again leaves the same counts.
- Toggle on the single-test point (pH 9.5) moves the sidebar to `0 (3 cleared)` and `0 (2 cleared)`.
- Toggle on the first passing point adds a pink `Manually flagged` marker. Undo removes it. Redo puts it back. The cleared points stay cleared across those two steps.
- Run selected tests again. The same clearances and the manual flag are still on the plot.
- The file downloaded from the Export tab is `evidence/issue-92/app/exported.csv`. The passing point that was flagged by hand has `pH_outlier` = `Manually flagged` and blank automated and reviewer cells. The three cleared pH rows have a blank `pH_outlier`, the test names only in `pH_automated_tests`, and `pH_reviewer` = `Cleared`. Temperature 55 was not cleared: `Temp_outlier` is still `Plausible limits; Extreme values`.

The figure pair uses the same series. On main, one toggle of pH 14.0 moves that point onto the grey Pass trace and drops it out of the export rows. With the patch it stays an open circle, and the export row is kept with a blank outlier cell.

### Next step: comment, not a pull request

Do not open the pull request yet. The repository has no CONTRIBUTING file. Merged pull requests are from JamesSLogan, perryg83, mbobra, and OneGneissGuy. I found no merged pull request from anyone else. Issue 92 was filed by perryg83, who is the recent committer, and it has no reply. A direct pull request would also lock in two new export columns before the person who files Hydstra reviews has said whether they want those columns in the download.

Post the comment below on issue 92, and open a pull request only if perryg83 asks for one. The comment is the whole proposed public text.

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

Pull request text, for later, if they ask:

Title: Show a cleared multi-test point without putting the test names back in the outlier column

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

### Maintainers and outsiders

MIT license. No CONTRIBUTING file. The README is local setup and Azure deploy notes.

Commits and merged pull requests are from JamesSLogan, perryg83, mbobra, and OneGneissGuy. `pyproject.toml` lists Monica Bobra at innovation.ca.gov. I found no merged pull request from anyone else. The repository is public, and acceptance of an outside patch is unproven.

Last push to main: October 21, 2026. Issue 92 was filed five days later and has no reply.

### Merged, released, deployed

A merge to `main` is the staging source. `.github/workflows/deploy-staging.yml` deploys to staging on a push to `main`.

The Azure workflow `dwr-deployment-testing_testoutlierdetectionwebapp.yml` deploys branch `dwr-deployment-testing` to TestOutlierDetectionWebApp. That branch is `a151593e`, February 19, 2026. Compared with main it has diverged: main is 27 commits ahead of the merge base, and that branch is 6 commits ahead of the same base.

There are no GitHub releases.

A merge to main would update staging. It would not move the February deployment branch, and it would not be a release.

### Remaining risk

The outlier cell for a cleared point is blank, which is what main already writes, so a search of that column for a test name does not hit an accepted point. The file is wider: each wide analyte gains `_automated_tests` and `_reviewer`, and a long file gains `automated_tests` and `reviewer`. A reader that takes the last column as the outlier column would now read the reviewer column. A reader that selects `{analyte}_outlier` by name is unchanged. The tool does not import this file back into Hydstra. Issue 97 says the scientists compare it beside Hydstra.

A clearance is remembered by row index. Rerunning the same tests keeps it. Replacing the file, or a rerun that stops failing that row and later fails it again, applies the old clearance without a new click. That matches the existing rule that a rerun must not throw away a reviewer's decision.

### Forecast

Today is December 18, 2026. Main has not moved since October 21.

- Earliest merge: the week of January 12, 2027, about four weeks out, and only if a comment goes up now and perryg83 accepts the plot and the two new columns without a rewrite. There is no record of an outside patch landing, so this date is the optimistic case, not a likely one.
- Earliest release: none. The repository has no GitHub releases and no release workflow. A merge does not create one.
- Earliest deployment: the same push as that merge. `deploy-staging.yml` deploys staging when main moves. The Azure test app on `dwr-deployment-testing` does not move with main. Nothing deploys that app until someone updates that branch. There is no date for that.

### Sentence, only after a merge to main

"I changed the Department of Water Resources outlier tool so a reviewer's clearance of a point that failed more than one automated test stays visible on the plot, the original test results remain stored, and the outlier column still goes blank for a point the reviewer accepted."

A staging deploy is a running copy of main. It is not the February test-app branch, and it is not a release.

## 2. Cal-ITP Benefits, issue 4395

https://github.com/cal-itp/benefits/issues/4395

Open. Bug. Filed by jgravois on December 14, 2026. No assignee. No pull request.

`EnrollmentFlow.__str__` returns `label`. The agency admin uses that string for the many-to-many widget. The issue shows the public badge "CalFresh cardholder" on more than one flow. `system_name` is a slug with choices and is not unique, so swapping the widget to `system_name` alone still collides when two CalFresh records share the slug and the badge.

Attaching the wrong flow attaches the wrong eligibility configuration to an agency. That is a staff mistake at configuration time. It is not the rider-facing failure in issue 4376.

Scotchester, a member, wrote on December 14, 2026 that the idea is good and that it may be unnecessary if the CalWORKs badge has to change. He said to hold for that decision. Two people marked the comment with a thumbs-up.

December 18: the hold still stands. No pull request was opened. The local branch and `0002-benefits-issue-4395-unique-flow-label.patch` are unchanged. The patch does not edit `EnrollmentFlow.label` or `__str__`, so a later decision about the public badge does not invalidate the diff. It remains the right widget label if badges stay shared, including a new CalWORKs badge that reuses an existing public string. It becomes unnecessary only if the data is then edited so every public label is unique. `system_name` alone is still not enough, because that slug is not unique.

### Patch

`0002-benefits-issue-4395-unique-flow-label.patch`

The agency widget label is `{system_name} - {public label} (#{pk})`. `EnrollmentFlow.__str__` is still the public badge.

### Reproduce and test

On main, two `EnrollmentFlow` rows with `label="CalFresh cardholder"` both render as `CalFresh cardholder` in the agency field, because the field uses `__str__`.

On the local branch, from `execution/sprint10/agent-4/repos/benefits`:

```bash
PYTHONPATH=. uv run pytest \
  tests/pytest/core/admin/test_transit.py::TestTransitAgencyAdmin::test_enrollment_flow_choices_distinguish_shared_public_labels \
  -q
```

Result: `1 passed`.

The admin module, including the existing agency tests:

```bash
PYTHONPATH=. uv run pytest tests/pytest/core/admin/test_transit.py tests/pytest/core/admin/test_enrollment.py -q
```

Result: `17 passed`. SQLite, via `tests.pytest.settings`. The Django admin was not clicked in a browser.

### Proposed pull request text

Do not post this while the December 14 hold stands.

Title: Give agency admins a unique enrollment-flow choice

```text
Fixes #4395.

The agency admin lists enrollment flows by their public label. "CalFresh
cardholder" is used for more than one flow, and system_name is not unique,
so the widget can attach the wrong flow to an agency.

The widget now shows the system name, the public label, and the record id.
EnrollmentFlow.__str__ is unchanged, so the rider-facing badge stays as it is.
```

### Maintainers and outsiders

AGPL-3.0. Maintained by Compiler LLC for CDT, Caltrans, and agency partners. `.github/CODEOWNERS` assigns the tree to `@cal-itp/benefits-admin`.

The project merges several times a week. December 2026 merges include jgravois, angela-tran, lalver1, Scotchester, thekaveman, and indexing. cmajel has merged documentation edits (copy style and design), including pull request 4320 on December 1, 2026. I did not find a recent merged pull request from outside that group that changes enrollment behavior.

### Merged, released, deployed

A merge to `main` is the integration branch. It is not production.

`docs/guides/release.md` says an annotated tag `YYYY.0M.R` deploys production and creates the GitHub release. The latest release is `2026.11.1`, November 20, 2026. Main has moved since that tag, including merges on December 17, 2026. A December merge waits for the next tag before it is the production release.

### Forecast

Do not open a competing pull request. There is no merge date while the December 14 hold stands.

If the decision is that badges stay shared, the team merges several times a week, so a merge could follow within a few days of them asking for the patch. Production is not that merge. `docs/guides/release.md` deploys production from an annotated tag `YYYY.0M.R`. The latest tag is `2026.11.1`, November 20, 2026. The earliest production deploy is the next tag after a merge, and no such tag is scheduled. If the decision makes every public label unique, do not send the patch.

### Sentence, only after a merge to main

"I changed the Cal-ITP Benefits agency admin so staff can tell enrollment flows apart when they share the public label CalFresh cardholder."

That sentence describes a merged admin fix. It describes a production enrollment change only after the next release tag.

## Stopped

### CDT State Web Template, issues 281, 289, and 290

https://github.com/Office-of-Digital-Services/California-State-Web-Template-Development

All three are still open. The code they describe is already on main.

Pull request 292, "Fixed outline colors a11y issues #289 #290 #281", was merged on October 27, 2026, commit `e1a8dea8` inside merge `518e537d`. `src/css/cagov/button.css` on main gives `.btn-outline-primary:focus` the fallback `var(--outline-primary-outline-btn, var(--outline-default-color))`. The same pull request edits the Ukiah and Ventura dark themes for the footer and highlight-outline focus colors named in 289 and 290.

`package.json` on main is still `"version": "6.6.0"`. The latest GitHub release is `v6.6.0`, August 3, 2026, before the October 27 commits. Recent merged pull requests in the sample are from kkoryaka and carterm. kkoryaka wrote the October 27 fix after edcupaioli reported issue 281.

Merged to main: yes. Released: no, the latest release predates the fix. Deployed to an agency that installs the released package: no, until a release is cut. I did not open a second patch.

### Cal-ITP Benefits, issue 4376

https://github.com/cal-itp/benefits/issues/4376

This is the rider-facing failure. When card tokenization succeeds and INIT returns no TransitAccount, `Client.get_transit_account` returns `None`. `enroll` still reaches `post_cardholder(..., transit_account_id=transit_account.Id)` for a flow that does not use calculated expiration. Reproduced December 17 against main `ecc150ce` with `get_transit_account` returning `None` and `supports_expiration=False`:

- status `Status.EXCEPTION`
- exception `AttributeError: 'NoneType' object has no attribute 'Id'`
- `post_cardholder` was not called

The rider gets the generic exception path. Issue 4376 asks for a dedicated error page.

Pull request 4378, "[WIP] feat: /enrollment/tap-first error page", is an open draft by jgravois, the issue author. It was updated December 17, 2026. The diff returns `Status.NO_TRANSIT_ACCOUNT_ERROR` before the cardholder call and adds the page, the route, and tests. I did not write a second implementation.

### Cal-ITP Benefits, issue 4400

https://github.com/cal-itp/benefits/issues/4400

Safari stops animating the in-person loading bar after tokenization. The author describes a known WebKit painting quirk, already has a branch `fix/safari-in-person-loading`, and said to wait for the next slush. The expected behavior in the issue is that the animation continue until redirect. That is a frozen indicator during a submit that still proceeds. I did not treat it as the enrollment failure, and I did not copy the patch.

### DWR issues 97 and 22

Issue 97, P1, asks for a view or export of only the outliers so a scientist can sit beside Hydstra and edit quality codes without importing a file back. That would help the review. The issue says the export may be the wrong surface. After the issue 92 patch, `{analyte}_outlier` is blank for a cleared point and for a point the tests passed, and it still holds the test names for an open failure. A filter for a non-empty outlier cell is the unresolved list. The clearance itself is in `{analyte}_reviewer`. I did not add a second screen.

Issue 22, P2, asks for a JSON Schema that validates the data-dictionary files. `schema.py` still has the comment that this validation does not exist. A bad dictionary can misread columns. The issue does not fix a decision on a file that already loaded, and it is a new schema artifact rather than a short correction. I did not write one.

### Other California repositories

The state open-source work I checked sits under `github.com/cagov` and the Cal-ITP organizations. The recently updated cagov repositories are sites and training material (benefits recommender, Engaged California, innovation.ca.gov). They are not a better automated-review target than the outlier tool.

`cal-itp/data-infra` is the statewide GTFS validation pipeline. Issue 5455, the GTFS-RT parser dropping files that are not named `feed`, is open and assigned to fsalemi. Issue 5900, the schedule validator upgrade, was updated December 3, 2026. I left both alone. One is assigned. The other is a version upgrade of an internal pipeline, not a local patch I could finish against a failing test in this pass.
