# Final review packet — DWR issue 92

December 20, 2026. Nothing in this packet has been posted, pushed, forked publicly, or opened as a pull request.

## Upstream commit

- Repository: https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool
- Branch checked: `origin/main`
- Exact commit: `eb8eeca9e59103234e035efb4f6980c2096902fa`
- Commit message: `precommit fixes`
- Commit time: 2026-10-20 17:17:39 -0700
- Fetched again on December 20, 2026, during this packet. `git rev-parse origin/main` returned the same SHA.
- GitHub commits page for `main` still lists `eb8eeca` as the latest commit.
- Local branch used for the minimal patch: `local/issue-92-minimal`, based on that commit, with the patch uncommitted.
- The working tree matches `0001-dwr-issue-92-minimal.patch`. `get_export_df` and `toggle_flag` are identical to `eb8eeca`.

## Existing issue discussion

Issue: https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool/issues/92

- State: open
- Title: `[bug] fix toggle flag for multiple failures`
- Author: perryg83
- Created and last updated: 2026-10-26T20:47:01Z
- Labels: `bug`, `p0 - Immediate need`
- Assignees: none
- Comments: none. The comments API returned `[]`. The timeline contains only the two label events.
- Open pull requests on the repository: none. The pulls API for `state=open` returned `[]`.

Issue body, verbatim:

```
The "toggle flag" tool toggles. If there is only one failed test, toggling will restore a data point to "validity". But if a point fails multiple tests, toggling is ambiguous- it appears to clear the multiple test flags, and then "manually flags" it. It would be really nice to have a way of "clearing all flags".
```

What was reproduced on `eb8eeca` for that report:

- One toggle of a point that fails two tests stores the row in `flag_overrides` and does not write a manual flag.
- The plot then draws that point as `Pass`, with hover text `None`.
- A second toggle removes the override and shows `Multiple tests` again.
- The sentence that toggling appears to clear the multiple test flags and then manually flag the point was not reproduced on a normal toggle of a failing point. The `Manually flagged` drawing appears on main when both an override and a manual flag are stored on the same row.

## Clearance semantics on main

A clearance is the row index for one analyte, stored in `flag_overrides`.

It is not stored per automated test. One override hides every automated label on that row.

It is not stored per test configuration. `save_od_result` replaces the series and the params. It does not read or clear `flag_overrides`.

Checked on main `eb8eeca` on December 20, 2026, with the five-row pH series used below:

- After one toggle of row 2, a save of the same failing series with new gross-range params (`maximum` 8.5) left the override in place. The plot still showed `Pass`. The export cell stayed blank.
- Saving all-false results left the override stored. The plot showed `Pass`. The export cell stayed blank.
- Restoring the failing series hid the failure again with the old override. The plot showed `Pass`. The export cell stayed blank.

The minimal patch keeps that storage rule.

## Stacked override and manual flag

This is the outstanding concern. It was checked against the implementation on December 20, 2026.

`flag_overrides` and `manual_flags` are separate sets. Neither `toggle_flag` nor the export writer refuses a row that is present in both.

`toggle_flag` on main, and unchanged in the patch:

```python
if idx in manual:
    manual.discard(idx)
elif idx in test_flagged and idx not in overrides:
    overrides.add(idx)
elif idx in overrides:
    overrides.discard(idx)
else:
    manual.add(idx)
```

Sequences tried on both main and the patch:

- Four toggles of a currently failing row 2 produced only override, then neither, then override, then neither. Manual flags stayed empty.
- Manually flagging row 2 while both tests passed, then restoring the failing results, left a manual flag and no override.
- One toggle after that removed the manual flag and did not add an override.
- A second toggle then added the override.

Those toggle sequences did not create a row that was in both sets. The stacked state was produced by writing both sets directly, which the storage model allows.

Results for row 2 with both sets stored and both tests still failing:

| Surface | Main `eb8eeca` | Minimal patch |
| --- | --- | --- |
| Plot category | `Manually flagged` | `Cleared by reviewer` |
| Plot hover | `Manually flagged` | `Cleared by reviewer. Automated findings: Plausible limits; Extreme values` |
| Export `pH_outlier` | `Manually flagged` | `Manually flagged` |

On main, the plot and the export agree: both report `Manually flagged`. The override is still stored, and the automated labels are omitted from both surfaces.

The discrepancy is introduced by the patch. The patch plot writes `Cleared by reviewer` whenever the override hid a current automated failure, including when a manual flag is also stored. The hover rewrite drops `Manually flagged`. `get_export_df` is unchanged, so it still masks the override and then appends `Manually flagged`.

The patch currently prefers the clearance on the plot. The new test `test_stacked_manual_flag_does_not_hide_the_clearance` asserts that plot choice. This packet does not treat that choice as the intended precedence.

If the same stacked row is stored and the latest results no longer fail it, both main and the patch draw `Manually flagged`, and the export cell is `Manually flagged`. The plot disagreement appears only while the override is hiding a current automated failure.

`Clear flags` on the stacked row discarded the manual flag and left the override. That path was checked on the patched `File.clear_all_flags`.

A related case that toggle can reach: a manual flag on a row that later fails tests, with no override. On both main and the patch, the plot category is `Multiple tests`, the hover is `Plausible limits; Extreme values; Manually flagged`, and the export cell is `Plausible limits; Extreme values; Manually flagged`. That plot-category rule is main's rule: a manual flag gets its own category only when no automated test is still showing.

## Actual test commands and results

Working directory for the patched commands: `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool/dwr`.

```bash
uv run pytest tests/test_flag_review.py -v
```

```
============================= test session starts ==============================
platform darwin -- Python 3.13.14, pytest-8.4.1, pluggy-1.6.0 -- .../caldata-dsa-outlier-tool/.venv/bin/python
rootdir: .../caldata-dsa-outlier-tool
configfile: pyproject.toml
plugins: anyio-4.10.0, shiny-1.4.0
collected 6 items

tests/test_flag_review.py::test_one_toggle_clears_every_test_on_the_point_and_the_plot_says_so PASSED
tests/test_flag_review.py::test_second_toggle_restores_the_machine_display PASSED
tests/test_flag_review.py::test_clear_all_stays_cleared_and_undo_restores PASSED
tests/test_flag_review.py::test_manual_flag_on_a_passing_point_is_unchanged PASSED
tests/test_flag_review.py::test_stacked_manual_flag_does_not_hide_the_clearance PASSED
tests/test_flag_review.py::test_clearance_follows_the_point_across_a_rerun PASSED

============================== 6 passed in 0.96s ===============================
```

```bash
uv run ruff check outlier_tool/plot.py outlier_tool/app.py outlier_tool/app_state.py outlier_tool/app_ui.py tests/test_flag_review.py
uv run ruff format --check outlier_tool/plot.py outlier_tool/app.py outlier_tool/app_state.py outlier_tool/app_ui.py tests/test_flag_review.py
```

```
All checks passed!
5 files already formatted
```

```bash
uv run pytest -q --tb=no
```

```
.............FF.....                                                     [100%]
FAILED tests/test_statistical_functions.py::test_spike - assert 71 == 44
FAILED tests/test_statistical_functions.py::test_rate_of_change - TypeError: ...
2 failed, 18 passed in 0.93s
```

The same two failures occur on unmodified main `eb8eeca`:

```
.......FF.....                                                           [100%]
FAILED tests/test_statistical_functions.py::test_spike - assert 71 == 44
FAILED tests/test_statistical_functions.py::test_rate_of_change - TypeError: rate_of_change_test() got an unexpected keyword argument 'threshold_value'
2 failed, 12 passed
```

`test_spike` expects 44 flagged points and receives 71. `test_rate_of_change` calls `rate_of_change_test(..., threshold_value=1.1)`, and that function does not accept `threshold_value`. These two failures are present on main. The six new tests are the ones added by the patch.

Patch application checks against a clean `eb8eeca` worktree:

```
git apply --check 0001-dwr-issue-92-minimal.patch
git apply --check 0003-dwr-issue-92-optional-export.patch
```

Both exited 0.

Python reproduction used for the stacked-flag table and the main toggle result, run once with `PYTHONPATH` pointing at main and once at the patched tree:

- Five-row pH series: `[7.0, 7.1, 14.0, 7.2, 0.1]`
- `gross_range_test` fails row 2
- `z_score_test` fails rows 2 and 4
- Plot columns read from `_build_flag_columns` and `_add_flag_display_columns`
- Export cells built with the same order as `get_export_df`: mask `flag_overrides`, write test labels, then append `Manually flagged`

Main, one toggle of row 2 with a numpy int64 index:

- overrides `[2]`, manual `[]`
- both automated results true
- plot category `Pass`, hover `None`
- export cell empty

Patch, the same toggle:

- plot category `Cleared by reviewer`
- hover `Cleared by reviewer. Automated findings: Plausible limits; Extreme values`
- export cell empty

Shiny evidence from the earlier December 20 session, re-read for this packet. The app was the minimal patch, driven in Chromium against `synthetic-wide.csv`.

- Before clear: pH 14.0 and pH 0.2 drawn as `Multiple tests`; pH 9.5 drawn as `Plausible limits`. Sidebar: Plausible limits 3, Extreme values 2.
- After Clear flags on the two multi-test points: those points drawn as open circles, legend `Cleared by reviewer`. Sidebar still Plausible limits 3, Extreme values 2.
- After running the tests again: those points still drawn as `Cleared by reviewer`.
- Downloaded CSV columns: `time,pH,Temp,pH_outlier,Temp_outlier`.
- Cleared pH rows 10 and 11 have a blank `pH_outlier`. Uncleared pH 9.5 still says `Plausible limits`. Temperature 55 still says `Plausible limits; Extreme values`.

Downloaded minimal export, verbatim:

```
time,pH,Temp,pH_outlier,Temp_outlier
2026-01-01 00:00:00,7.0,15.0,,
2026-01-01 01:00:00,7.0,15.0,,
2026-01-01 02:00:00,7.0,15.0,,
2026-01-01 03:00:00,7.0,15.0,,
2026-01-01 04:00:00,7.0,15.0,,
2026-01-01 05:00:00,7.0,15.0,,
2026-01-01 06:00:00,7.0,15.0,,
2026-01-01 07:00:00,7.0,15.0,,
2026-01-01 08:00:00,7.0,15.0,,
2026-01-01 09:00:00,9.5,15.0,Plausible limits,
2026-01-01 10:00:00,14.0,15.0,,
2026-01-01 11:00:00,0.2,55.0,,Plausible limits; Extreme values
```

Optional export download from the earlier December 20 session, verbatim. This build is not the minimal patch.

```
time,pH,Temp,pH_outlier,pH_automated_tests,pH_reviewer,Temp_outlier,Temp_automated_tests,Temp_reviewer
2026-01-01 00:00:00,7.0,15.0,,,,,,
2026-01-01 01:00:00,7.0,15.0,,,,,,
2026-01-01 02:00:00,7.0,15.0,,,,,,
2026-01-01 03:00:00,7.0,15.0,,,,,,
2026-01-01 04:00:00,7.0,15.0,,,,,,
2026-01-01 05:00:00,7.0,15.0,,,,,,
2026-01-01 06:00:00,7.0,15.0,,,,,,
2026-01-01 07:00:00,7.0,15.0,,,,,,
2026-01-01 08:00:00,7.0,15.0,,,,,,
2026-01-01 09:00:00,9.5,15.0,Plausible limits,Plausible limits,,,,
2026-01-01 10:00:00,14.0,15.0,,Extreme values; Plausible limits,Cleared,,,
2026-01-01 11:00:00,0.2,55.0,,Extreme values; Plausible limits,Cleared,Extreme values; Plausible limits,Extreme values; Plausible limits,
```

The optional download wrote a blank `pH_outlier` on the cleared rows, the stored test names in `pH_automated_tests`, and `Cleared` in `pH_reviewer`. Label order in that file is `Extreme values; Plausible limits`.

This packet did not start a new Shiny server. The Shiny statements above come from the saved December 20 screenshots and CSV files.

## Proposed external comment

The comment below was checked against the December 20 reproduction and the saved Shiny files. It does not mention the stacked-flag discrepancy, the optional export, or the two pre-existing test failures.

```
I reproduced this on main (eb8eeca). In a five-row pH series, row 2 fails the gross-range test and the z-score test. One toggle stores that row in flag_overrides and leaves manual_flags empty. Both automated results stay true. The plot draws the point as Pass, with hover text None. A second toggle restores Multiple tests. The toggle does not write a manual flag.

The clearance on main is the row index for that analyte. It is not stored per test, and it is not stored per test setting. Saving a new result replaces the automated series and leaves the override in place. If a later result fails that same row again, the old clearance still hides it.

A local patch, not a pull request, keeps that storage rule. It changes the plot so a cleared point that still has a stored failure is drawn as Cleared by reviewer. The hover names the automated findings. Clear flags records that same row clearance for the current selection and stays cleared if used again. Toggle still restores a cleared point.

The export is unchanged. A cleared point stays blank in the outlier column, which is what main already writes.

pytest tests/test_flag_review.py: 6 passed.

Would you welcome a pull request with this plot and Clear flags change?
```

Statement check:

- `eb8eeca` is the current `origin/main` commit.
- Row 2 of the five-row series fails both tests: verified.
- One toggle stores the override and leaves `manual_flags` empty: verified on main.
- Both automated results stay true: verified.
- Plot draws `Pass` with hover `None`: verified on main.
- Second toggle restores `Multiple tests`: verified.
- Toggle does not write a manual flag: verified.
- Clearance is the row index, not per test and not per setting: verified from storage and from the rerun checks.
- A later failing result is still hidden by the old override: verified on main.
- The patch draws a still-failing cleared point as `Cleared by reviewer` and names the automated findings in the hover: verified on the patch.
- Clear flags stays cleared if used again: covered by `test_clear_all_stays_cleared_and_undo_restores`. The earlier Shiny session also clicked Clear flags a second time.
- Toggle still restores a cleared point: covered by `test_second_toggle_restores_the_machine_display`.
- Export unchanged, cleared outlier cell blank, same as main: `get_export_df` is identical to main; the saved minimal CSV has blank cleared `pH_outlier` cells.
- `6 passed`: verified today.

The comment does not claim that the issue text about a toggle writing a manual flag was reproduced.

## Limitations and unresolved concerns

1. Stacked override and manual flag. Introduced by the patch, as documented above. The plot can say `Cleared by reviewer` while the unchanged export says `Manually flagged`. The intended precedence is unresolved. The current patch and its stacked-flag test prefer the clearance on the plot.

2. Clearance survival. A clearance is the row. After a rerun that stops failing the point, the plot shows `Pass` and the override remains stored. A later failure of that same row is cleared again without a new click. That is main's rule. The patch keeps it.

3. Review sidebar counts. `review_test_summary` counts stored automated failures and does not subtract overrides. After the saved Shiny clear, the sidebar still read Plausible limits 3 and Extreme values 2. The minimal patch does not change that table.

4. Issue wording. On this main, one toggle of a multi-test point does not write a manual flag. The visible problem reproduced here is that the cleared point is drawn as `Pass`.

5. Optional export. The extra columns are not required for the main fix. The optional patch is an alternative against main, not a second patch to apply on top of the minimal patch. The optional writer follows `od_results` insertion order, so the saved optional download listed `Extreme values; Plausible limits`.

6. Pre-existing tests. `test_spike` and `test_rate_of_change` fail on main and on the patched tree.

7. Shiny was not re-driven while writing this packet. The Shiny claims rest on the files saved earlier on December 20.

## Contribution requirements and AI-use restrictions

DWR repository `DWR-QA-Program/caldata-dsa-outlier-tool`:

- License: MIT. Copyright (c) 2024 Office of Data & Innovation.
- No `CONTRIBUTING` file, pull-request template, or code of conduct was present in the repository root or in `.github`. `.github` contains only `workflows`.
- No AI-use, ChatGPT, Copilot, or generated-code restriction was found in the repository files searched.
- GitHub reports `pull_request_creation_policy`: `all`. Forking is allowed. Signed commits are not required.
- CI on pull request and on push to `main`: `.github/workflows/pre-commit.yml` runs `uv run pre-commit run --all-files`. The pre-commit config runs ruff check, ruff format, and codespell on markdown.
- `pyproject.toml` requires Python `>=3.13,<3.14`. Ruff line length 108, single quotes.
- Tests documented in `dwr/README.md` are run with pytest from the `dwr` directory.
- The planned first external action is an issue comment, not a pull request. This packet does not authorize that comment.

Cal-ITP Benefits, recorded because the hold was rechecked:

- Issue 4395 remains open. The only comment is still Scotchester, MEMBER, 2026-12-14T21:51:12Z: "This is a good idea, but it might become superfluous if we end up also supporting CalWORKs for Metro and the badge for that flow has to change. Maybe hold out for a decision on that?" The hold has not been lifted.
- No open pull request matching issue 4395 was found.
- `origin/main` on December 20, 2026: `d462d9491f031ee74e95c202177bdfd36163c0a0`, `chore(deps): bump psycopg from 3.3.9 to 3.3.10 (#4394)`.
- Issue 4376 remains open. Draft pull request 4378, `[WIP] feat: /enrollment/tap-first error page`, remains open and was last updated 2026-12-17T22:00:06Z. No second patch was written.
- Benefits license: AGPL-3.0. GitHub reports `pull_request_creation_policy`: `collaborators_only`.
- Benefits docs require Conventional Commits and pull requests targeting `main`. No AI-use restriction was found in the Benefits docs searched for this packet.
- The local 4395 patch was not edited.

## Complete minimal patch

Unified diff against `eb8eeca9e59103234e035efb4f6980c2096902fa`. Every line is included.

```diff
diff --git a/dwr/outlier_tool/app.py b/dwr/outlier_tool/app.py
index e77b32a..0458037 100644
--- a/dwr/outlier_tool/app.py
+++ b/dwr/outlier_tool/app.py
@@ -1140,6 +1140,43 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
 
         _commit_flag_state(file_obj, analyte, new_state)
 
+    # Clear every selected flag and leave a machine failure cleared.
+    # Toggle stays the way to restore a cleared point.
+    def clear_selected_flags() -> None:
+        selected_points = plot_state.get_selected_points()
+        if len(selected_points) == 0:
+            util.show_warning(
+                'No data points are selected. Use the box or lasso selector in the top right.'
+            )
+            return
+
+        req(selected_file := input.sel_files_viz())
+        file_obj = user_state().get_file(selected_file)
+
+        with reactive.isolate():
+            analyte = input.sel_review_analyte()
+
+        req(analyte)
+
+        selected_points = np.unique(np.asarray(selected_points, dtype=int))
+
+        test_flagged = set()
+        for entry in file_obj.get_od_results_for(analyte).values():
+            if entry['error'] is not None or entry['result'] is None:
+                continue
+            result = entry['result'].fillna(False).astype(bool)
+            test_flagged.update(result[result].index.tolist())
+
+        prev_state = file_obj.get_flag_state(analyte)
+        file_obj.clear_all_flags(analyte, selected_points, test_flagged)
+        new_state = file_obj.get_flag_state(analyte)
+
+        plot_state.add_undo(analyte, prev_state, new_state)
+        emphasize_undo_button()
+        plot_state.reset_redo()
+        unemphasize_redo_button()
+        _commit_flag_state(file_obj, analyte, new_state)
+
     @reactive.effect
     @reactive.event(input.btn_toggle_flag)
     def toggle_flag():
@@ -1154,6 +1191,20 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
                     type='error',
                 )
 
+    @reactive.effect
+    @reactive.event(input.btn_clear_flags)
+    def clear_flags():
+        try:
+            clear_selected_flags()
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
index f1fda4c..3c1c104 100644
--- a/dwr/outlier_tool/app_state.py
+++ b/dwr/outlier_tool/app_state.py
@@ -182,6 +182,21 @@ class File:
     def get_flag_overrides(self, analyte: str) -> set:
         return self.flag_overrides.get(analyte, set())
 
+    def clear_all_flags(self, analyte: str, indices, test_flagged) -> None:
+        """Clear every flag on the selection and leave a cleared point cleared.
+
+        The override is the row index, the same record toggle already writes.
+        A second call does not restore the flags. A point the tests did not fail
+        loses a manual flag and does not gain an override.
+        """
+        manual = self.manual_flags.setdefault(analyte, set())
+        overrides = self.flag_overrides.setdefault(analyte, set())
+
+        for idx in indices:
+            manual.discard(idx)
+            if idx in test_flagged:
+                overrides.add(idx)
+
     def toggle_flag(self, analyte: str, indices, test_flagged) -> None:
         """Toggle points. A point currently showing as flagged gets cleared; one
         showing as clean gets manually flagged. `test_flagged` is the set of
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
index 7ffc33d..39f50b4 100644
--- a/dwr/outlier_tool/plot.py
+++ b/dwr/outlier_tool/plot.py
@@ -23,10 +23,12 @@ from .util import jlog1
 
 MULTIPLE_TESTS = 'Multiple tests'
 MANUALLY_FLAGGED = 'Manually flagged'
+CLEARED_BY_REVIEWER = 'Cleared by reviewer'
 
 PASS_COLOR = '#999999'
 MULTIPLE_COLOR = '#a65628'
 MANUAL_COLOR = '#f781bf'
+CLEARED_COLOR = '#2166ac'
 
 # Most passing points drawn at full detail. 20k was tested smooth; raise it if
 # your users' machines handle more.
@@ -132,7 +134,7 @@ def _build_flag_columns(df, y_col, file_obj):
     labels = {}
 
     if file_obj is None:
-        return labels
+        return labels, pd.Series('', index=df.index, dtype='object')
 
     for method_key, entry in file_obj.get_od_results_for(y_col).items():
         if entry['error'] is not None or entry['result'] is None:
@@ -147,12 +149,18 @@ def _build_flag_columns(df, y_col, file_obj):
         else:
             labels[label] = result
 
-    # Overrides let the user clear a test-generated flag.
+    # Overrides hide a test-generated flag on the plot. The stored result is
+    # unchanged. A clearance is the row index, not one test and not one setting.
     overrides = file_obj.get_flag_overrides(y_col)
+    cleared_text = pd.Series('', index=df.index, dtype='object')
 
     if overrides:
         cleared = pd.Series(df.index.isin(list(overrides)), index=df.index)
         for name, value in labels.items():
+            hidden = cleared & value
+            if hidden.any():
+                current = cleared_text.loc[hidden]
+                cleared_text.loc[hidden] = np.where(current.eq(''), name, current + '; ' + name)
             labels[name] = value & ~cleared
 
     # Manual flags are kept separately.
@@ -161,12 +169,14 @@ def _build_flag_columns(df, y_col, file_obj):
     if manual:
         labels[MANUALLY_FLAGGED] = pd.Series(df.index.isin(list(manual)), index=df.index)
 
-    return labels
+    return labels, cleared_text
 
 
-def _add_flag_display_columns(df, labels):
-    if not labels:
+def _add_flag_display_columns(df, labels, cleared_text=None):
+    if not labels and (cleared_text is None or not cleared_text.ne('').any()):
         return None
+    if not labels:
+        labels = {}
 
     flags = pd.DataFrame(labels, index=df.index).fillna(False).astype(bool)
 
@@ -195,6 +205,12 @@ def _add_flag_display_columns(df, labels):
         manual_only = n_test_flags.eq(0) & flags[MANUALLY_FLAGGED]
         category.loc[manual_only] = MANUALLY_FLAGGED
 
+    # A cleared point stays off the passing sample. The marker is the reviewer's
+    # decision. The hover still names the automated findings that remain stored.
+    if cleared_text is not None:
+        cleared_rows = cleared_text.ne('')
+        category.loc[cleared_rows] = CLEARED_BY_REVIEWER
+
     df[m.OUTLIER_TYPE] = category
 
     # Build hover text by looping over columns rather than row by row.
@@ -207,6 +223,12 @@ def _add_flag_display_columns(df, labels):
         current = failure_text.loc[mask]
         failure_text.loc[mask] = np.where(current.eq(''), name, current + '; ' + name)
 
+    if cleared_text is not None:
+        cleared_rows = cleared_text.ne('')
+        failure_text.loc[cleared_rows] = (
+            CLEARED_BY_REVIEWER + '. Automated findings: ' + cleared_text.loc[cleared_rows]
+        )
+
     df[m.FAILURES] = failure_text.mask(failure_text.eq(''), 'None')
 
     category_order = [m.PASS, *test_names]
@@ -217,6 +239,9 @@ def _add_flag_display_columns(df, labels):
     if MANUALLY_FLAGGED in flags.columns and (category == MANUALLY_FLAGGED).any():
         category_order.append(MANUALLY_FLAGGED)
 
+    if (category == CLEARED_BY_REVIEWER).any():
+        category_order.append(CLEARED_BY_REVIEWER)
+
     return category_order
 
 
@@ -225,6 +250,7 @@ def _color_map():
         m.PASS: PASS_COLOR,
         MULTIPLE_TESTS: MULTIPLE_COLOR,
         MANUALLY_FLAGGED: MANUAL_COLOR,
+        CLEARED_BY_REVIEWER: CLEARED_COLOR,
     }
     for test_info in od.OD_TESTS.values():
         color_map[test_info['label']] = test_info.get('color', '#6c757d')
@@ -323,8 +349,8 @@ def build_plot_data(
 
     df = df.copy(deep=False)
 
-    labels = _build_flag_columns(df, y_col, file_obj)
-    category_order = _add_flag_display_columns(df, labels)
+    labels, cleared_text = _build_flag_columns(df, y_col, file_obj)
+    category_order = _add_flag_display_columns(df, labels, cleared_text)
 
     if category_order is None:
         category = np.full(len(df), m.PASS, dtype=object)
@@ -480,7 +506,11 @@ def make_figure(data: dict, view=None, uirevision=None, selectionrevision=None):
     hover_flagged = hover + '<br>Failures: %{text}'
 
     color_map = _color_map()
-    symbol_map = {MULTIPLE_TESTS: 'diamond', MANUALLY_FLAGGED: 'square'}
+    symbol_map = {
+        MULTIPLE_TESTS: 'diamond',
+        MANUALLY_FLAGGED: 'square',
+        CLEARED_BY_REVIEWER: 'circle-open',
+    }
 
     traces = []
 
diff --git a/dwr/tests/test_flag_review.py b/dwr/tests/test_flag_review.py
new file mode 100644
index 0000000..aff36e2
--- /dev/null
+++ b/dwr/tests/test_flag_review.py
@@ -0,0 +1,164 @@
+"""Issue 92: a clearance of a multi-test point stays visible.
+
+Main already stores the clearance as a row index in flag_overrides and leaves
+od_results alone. The plot drew that point as Pass. These tests keep that
+storage rule and check the display, the clear-all action, and a rerun.
+"""
+
+import numpy as np
+import pandas as pd
+from outlier_tool import m, plot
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
+        params={'minimum': 6, 'maximum': 9},
+    )
+    file_obj.save_od_result(
+        'pH',
+        'z_score_test',
+        result=pd.Series([False, False, True, False, True], index=df.index),
+        params={'number_of_standard_deviations': 2},
+    )
+    return file_obj, df
+
+
+def _flagged(file_obj):
+    found = set()
+    for entry in file_obj.get_od_results_for('pH').values():
+        result = entry['result'].fillna(False).astype(bool)
+        found.update(result[result].index.tolist())
+    return found
+
+
+def _status(file_obj, df):
+    labels, cleared_text = plot._build_flag_columns(df.copy(), 'pH', file_obj)
+    work = df.copy()
+    plot._add_flag_display_columns(work, labels, cleared_text)
+    return work
+
+
+def test_one_toggle_clears_every_test_on_the_point_and_the_plot_says_so():
+    file_obj, df = _file()
+    file_obj.toggle_flag('pH', np.asarray([MULTI], dtype=int), _flagged(file_obj))
+
+    overrides = file_obj.get_flag_overrides('pH')
+    assert MULTI in overrides or np.int64(MULTI) in overrides
+    assert file_obj.get_manual_flags('pH') == set()
+    assert bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[MULTI])
+    assert bool(file_obj.get_od_result('pH', 'z_score_test')['result'].loc[MULTI])
+
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown[m.FAILURES].startswith('Cleared by reviewer. Automated findings:')
+    assert 'Plausible limits' in shown[m.FAILURES]
+    assert 'Extreme values' in shown[m.FAILURES]
+
+    data = plot.build_plot_data(df, 'time', 'pH', None, file_obj=file_obj)
+    cleared = next(item for item in data['flagged'] if item['name'] == plot.CLEARED_BY_REVIEWER)
+    assert MULTI in set(cleared['idx'].tolist())
+    assert MULTI not in set(data['pass_idx'].tolist())
+
+
+def test_second_toggle_restores_the_machine_display():
+    file_obj, df = _file()
+    selected = np.asarray([MULTI], dtype=int)
+    file_obj.toggle_flag('pH', selected, _flagged(file_obj))
+    file_obj.toggle_flag('pH', selected, _flagged(file_obj))
+
+    assert file_obj.get_flag_overrides('pH') == set()
+    assert file_obj.get_manual_flags('pH') == set()
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+    assert shown[m.FAILURES] == 'Plausible limits; Extreme values'
+
+
+def test_clear_all_stays_cleared_and_undo_restores():
+    file_obj, df = _file()
+    before = file_obj.get_flag_state('pH')
+    flagged = _flagged(file_obj)
+
+    file_obj.clear_all_flags('pH', [MULTI, SINGLE, CLEAN], flagged)
+    file_obj.clear_all_flags('pH', [MULTI, SINGLE, CLEAN], flagged)
+
+    assert file_obj.get_manual_flags('pH') == set()
+    assert set(file_obj.get_flag_overrides('pH')) == {MULTI, SINGLE}
+    shown = _status(file_obj, df)
+    assert shown.loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown.loc[SINGLE, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown.loc[CLEAN, m.OUTLIER_TYPE] == m.PASS
+    assert bool(file_obj.get_od_result('pH', 'z_score_test')['result'].loc[SINGLE])
+
+    file_obj.set_flag_state('pH', before)
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+
+
+def test_manual_flag_on_a_passing_point_is_unchanged():
+    file_obj, df = _file()
+    file_obj.toggle_flag('pH', [CLEAN], _flagged(file_obj))
+
+    assert CLEAN in file_obj.get_manual_flags('pH')
+    assert _status(file_obj, df).loc[CLEAN, m.OUTLIER_TYPE] == plot.MANUALLY_FLAGGED
+
+
+def test_stacked_manual_flag_does_not_hide_the_clearance():
+    file_obj, df = _file()
+    file_obj.flag_overrides['pH'] = {MULTI}
+    file_obj.manual_flags['pH'] = {MULTI}
+
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert 'Manually flagged' not in shown[m.FAILURES]
+    assert 'Extreme values' in shown[m.FAILURES]
+
+
+def test_clearance_follows_the_point_across_a_rerun():
+    file_obj, df = _file()
+    file_obj.clear_all_flags('pH', [MULTI], _flagged(file_obj))
+
+    # Same point, new limits. Main keeps the row override and does not key it
+    # to the previous parameters.
+    gross = file_obj.get_od_result('pH', 'gross_range_test')['result']
+    extreme = file_obj.get_od_result('pH', 'z_score_test')['result']
+    file_obj.save_od_result(
+        'pH',
+        'gross_range_test',
+        result=gross.copy(),
+        params={'minimum': 6.5, 'maximum': 8.5},
+    )
+    file_obj.save_od_result(
+        'pH',
+        'z_score_test',
+        result=extreme.copy(),
+        params={'number_of_standard_deviations': 3},
+    )
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert file_obj.get_od_result('pH', 'gross_range_test')['params']['maximum'] == 8.5
+
+    passed = pd.Series(False, index=df.index)
+    file_obj.save_od_result('pH', 'gross_range_test', result=passed.copy())
+    file_obj.save_od_result('pH', 'z_score_test', result=passed.copy())
+    # Nothing is failing, so the plot matches a pass. The row override is still stored.
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == m.PASS
+    assert MULTI in file_obj.get_flag_overrides('pH')
+
+    file_obj.save_od_result('pH', 'gross_range_test', result=gross.copy())
+    file_obj.save_od_result('pH', 'z_score_test', result=extreme.copy())
+    # The stored clearance applies again, without a new click. This is main's rule.
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[MULTI])
```

## Separate optional export diff

This diff is the minimal fix plus the optional export columns, against the same main commit. Do not apply it on top of the minimal patch.

```diff
diff --git a/dwr/outlier_tool/app.py b/dwr/outlier_tool/app.py
index e77b32a..b0e7a24 100644
--- a/dwr/outlier_tool/app.py
+++ b/dwr/outlier_tool/app.py
@@ -717,12 +717,39 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
                 current + '; ' + label,
             )
 
-        # Create the final outlier columns.
+        def findings_col(analyte):
+            if file_obj.is_long:
+                return 'automated_tests'
+            return f'{analyte}_automated_tests'
+
+        def reviewer_col(analyte):
+            if file_obj.is_long:
+                return 'reviewer'
+            return f'{analyte}_reviewer'
+
+        def add_findings(analyte, indices, label):
+            col = findings_col(analyte)
+            indices = df.index.intersection(indices)
+            if len(indices) == 0:
+                return
+            current = df.loc[indices, col].fillna('').astype(str)
+            df.loc[indices, col] = np.where(
+                current.eq(''),
+                label,
+                current + '; ' + label,
+            )
+
+        # Create the final outlier columns. The optional findings and reviewer
+        # columns do not change what the outlier column means.
         if file_obj.is_long:
             df['outlier'] = ''
+            df['automated_tests'] = ''
+            df['reviewer'] = ''
         else:
             for analyte in file_obj.get_analyte_names():
                 df[f'{analyte}_outlier'] = ''
+                df[f'{analyte}_automated_tests'] = ''
+                df[f'{analyte}_reviewer'] = ''
 
         # Add automated test results.
         for (
@@ -733,12 +760,17 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
                 continue
 
             result = entry['result'].fillna(False).astype(bool)
+            label = result_label(method_key)
+            add_findings(analyte, result[result].index, label)
 
             # Respect flags that the user manually cleared
             # during Review.
             overrides = file_obj.get_flag_overrides(analyte)
 
             if overrides:
+                cleared = result & result.index.isin(list(overrides))
+                if cleared.any():
+                    df.loc[df.index.intersection(cleared[cleared].index), reviewer_col(analyte)] = 'Cleared'
                 result = result & ~result.index.isin(list(overrides))
 
             failed_indices = result[result].index
@@ -746,7 +778,7 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
             add_result(
                 analyte,
                 failed_indices,
-                result_label(method_key),
+                label,
             )
 
         # Add points manually flagged during Review.
@@ -1140,6 +1172,43 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
 
         _commit_flag_state(file_obj, analyte, new_state)
 
+    # Clear every selected flag and leave a machine failure cleared.
+    # Toggle stays the way to restore a cleared point.
+    def clear_selected_flags() -> None:
+        selected_points = plot_state.get_selected_points()
+        if len(selected_points) == 0:
+            util.show_warning(
+                'No data points are selected. Use the box or lasso selector in the top right.'
+            )
+            return
+
+        req(selected_file := input.sel_files_viz())
+        file_obj = user_state().get_file(selected_file)
+
+        with reactive.isolate():
+            analyte = input.sel_review_analyte()
+
+        req(analyte)
+
+        selected_points = np.unique(np.asarray(selected_points, dtype=int))
+
+        test_flagged = set()
+        for entry in file_obj.get_od_results_for(analyte).values():
+            if entry['error'] is not None or entry['result'] is None:
+                continue
+            result = entry['result'].fillna(False).astype(bool)
+            test_flagged.update(result[result].index.tolist())
+
+        prev_state = file_obj.get_flag_state(analyte)
+        file_obj.clear_all_flags(analyte, selected_points, test_flagged)
+        new_state = file_obj.get_flag_state(analyte)
+
+        plot_state.add_undo(analyte, prev_state, new_state)
+        emphasize_undo_button()
+        plot_state.reset_redo()
+        unemphasize_redo_button()
+        _commit_flag_state(file_obj, analyte, new_state)
+
     @reactive.effect
     @reactive.event(input.btn_toggle_flag)
     def toggle_flag():
@@ -1154,6 +1223,20 @@ def server(input: Inputs, output: Outputs, session: Session):  # noqa: PLR0915
                     type='error',
                 )
 
+    @reactive.effect
+    @reactive.event(input.btn_clear_flags)
+    def clear_flags():
+        try:
+            clear_selected_flags()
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
index f1fda4c..3c1c104 100644
--- a/dwr/outlier_tool/app_state.py
+++ b/dwr/outlier_tool/app_state.py
@@ -182,6 +182,21 @@ class File:
     def get_flag_overrides(self, analyte: str) -> set:
         return self.flag_overrides.get(analyte, set())
 
+    def clear_all_flags(self, analyte: str, indices, test_flagged) -> None:
+        """Clear every flag on the selection and leave a cleared point cleared.
+
+        The override is the row index, the same record toggle already writes.
+        A second call does not restore the flags. A point the tests did not fail
+        loses a manual flag and does not gain an override.
+        """
+        manual = self.manual_flags.setdefault(analyte, set())
+        overrides = self.flag_overrides.setdefault(analyte, set())
+
+        for idx in indices:
+            manual.discard(idx)
+            if idx in test_flagged:
+                overrides.add(idx)
+
     def toggle_flag(self, analyte: str, indices, test_flagged) -> None:
         """Toggle points. A point currently showing as flagged gets cleared; one
         showing as clean gets manually flagged. `test_flagged` is the set of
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
index 7ffc33d..39f50b4 100644
--- a/dwr/outlier_tool/plot.py
+++ b/dwr/outlier_tool/plot.py
@@ -23,10 +23,12 @@ from .util import jlog1
 
 MULTIPLE_TESTS = 'Multiple tests'
 MANUALLY_FLAGGED = 'Manually flagged'
+CLEARED_BY_REVIEWER = 'Cleared by reviewer'
 
 PASS_COLOR = '#999999'
 MULTIPLE_COLOR = '#a65628'
 MANUAL_COLOR = '#f781bf'
+CLEARED_COLOR = '#2166ac'
 
 # Most passing points drawn at full detail. 20k was tested smooth; raise it if
 # your users' machines handle more.
@@ -132,7 +134,7 @@ def _build_flag_columns(df, y_col, file_obj):
     labels = {}
 
     if file_obj is None:
-        return labels
+        return labels, pd.Series('', index=df.index, dtype='object')
 
     for method_key, entry in file_obj.get_od_results_for(y_col).items():
         if entry['error'] is not None or entry['result'] is None:
@@ -147,12 +149,18 @@ def _build_flag_columns(df, y_col, file_obj):
         else:
             labels[label] = result
 
-    # Overrides let the user clear a test-generated flag.
+    # Overrides hide a test-generated flag on the plot. The stored result is
+    # unchanged. A clearance is the row index, not one test and not one setting.
     overrides = file_obj.get_flag_overrides(y_col)
+    cleared_text = pd.Series('', index=df.index, dtype='object')
 
     if overrides:
         cleared = pd.Series(df.index.isin(list(overrides)), index=df.index)
         for name, value in labels.items():
+            hidden = cleared & value
+            if hidden.any():
+                current = cleared_text.loc[hidden]
+                cleared_text.loc[hidden] = np.where(current.eq(''), name, current + '; ' + name)
             labels[name] = value & ~cleared
 
     # Manual flags are kept separately.
@@ -161,12 +169,14 @@ def _build_flag_columns(df, y_col, file_obj):
     if manual:
         labels[MANUALLY_FLAGGED] = pd.Series(df.index.isin(list(manual)), index=df.index)
 
-    return labels
+    return labels, cleared_text
 
 
-def _add_flag_display_columns(df, labels):
-    if not labels:
+def _add_flag_display_columns(df, labels, cleared_text=None):
+    if not labels and (cleared_text is None or not cleared_text.ne('').any()):
         return None
+    if not labels:
+        labels = {}
 
     flags = pd.DataFrame(labels, index=df.index).fillna(False).astype(bool)
 
@@ -195,6 +205,12 @@ def _add_flag_display_columns(df, labels):
         manual_only = n_test_flags.eq(0) & flags[MANUALLY_FLAGGED]
         category.loc[manual_only] = MANUALLY_FLAGGED
 
+    # A cleared point stays off the passing sample. The marker is the reviewer's
+    # decision. The hover still names the automated findings that remain stored.
+    if cleared_text is not None:
+        cleared_rows = cleared_text.ne('')
+        category.loc[cleared_rows] = CLEARED_BY_REVIEWER
+
     df[m.OUTLIER_TYPE] = category
 
     # Build hover text by looping over columns rather than row by row.
@@ -207,6 +223,12 @@ def _add_flag_display_columns(df, labels):
         current = failure_text.loc[mask]
         failure_text.loc[mask] = np.where(current.eq(''), name, current + '; ' + name)
 
+    if cleared_text is not None:
+        cleared_rows = cleared_text.ne('')
+        failure_text.loc[cleared_rows] = (
+            CLEARED_BY_REVIEWER + '. Automated findings: ' + cleared_text.loc[cleared_rows]
+        )
+
     df[m.FAILURES] = failure_text.mask(failure_text.eq(''), 'None')
 
     category_order = [m.PASS, *test_names]
@@ -217,6 +239,9 @@ def _add_flag_display_columns(df, labels):
     if MANUALLY_FLAGGED in flags.columns and (category == MANUALLY_FLAGGED).any():
         category_order.append(MANUALLY_FLAGGED)
 
+    if (category == CLEARED_BY_REVIEWER).any():
+        category_order.append(CLEARED_BY_REVIEWER)
+
     return category_order
 
 
@@ -225,6 +250,7 @@ def _color_map():
         m.PASS: PASS_COLOR,
         MULTIPLE_TESTS: MULTIPLE_COLOR,
         MANUALLY_FLAGGED: MANUAL_COLOR,
+        CLEARED_BY_REVIEWER: CLEARED_COLOR,
     }
     for test_info in od.OD_TESTS.values():
         color_map[test_info['label']] = test_info.get('color', '#6c757d')
@@ -323,8 +349,8 @@ def build_plot_data(
 
     df = df.copy(deep=False)
 
-    labels = _build_flag_columns(df, y_col, file_obj)
-    category_order = _add_flag_display_columns(df, labels)
+    labels, cleared_text = _build_flag_columns(df, y_col, file_obj)
+    category_order = _add_flag_display_columns(df, labels, cleared_text)
 
     if category_order is None:
         category = np.full(len(df), m.PASS, dtype=object)
@@ -480,7 +506,11 @@ def make_figure(data: dict, view=None, uirevision=None, selectionrevision=None):
     hover_flagged = hover + '<br>Failures: %{text}'
 
     color_map = _color_map()
-    symbol_map = {MULTIPLE_TESTS: 'diamond', MANUALLY_FLAGGED: 'square'}
+    symbol_map = {
+        MULTIPLE_TESTS: 'diamond',
+        MANUALLY_FLAGGED: 'square',
+        CLEARED_BY_REVIEWER: 'circle-open',
+    }
 
     traces = []
 
diff --git a/dwr/tests/test_flag_review.py b/dwr/tests/test_flag_review.py
new file mode 100644
index 0000000..aff36e2
--- /dev/null
+++ b/dwr/tests/test_flag_review.py
@@ -0,0 +1,164 @@
+"""Issue 92: a clearance of a multi-test point stays visible.
+
+Main already stores the clearance as a row index in flag_overrides and leaves
+od_results alone. The plot drew that point as Pass. These tests keep that
+storage rule and check the display, the clear-all action, and a rerun.
+"""
+
+import numpy as np
+import pandas as pd
+from outlier_tool import m, plot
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
+        params={'minimum': 6, 'maximum': 9},
+    )
+    file_obj.save_od_result(
+        'pH',
+        'z_score_test',
+        result=pd.Series([False, False, True, False, True], index=df.index),
+        params={'number_of_standard_deviations': 2},
+    )
+    return file_obj, df
+
+
+def _flagged(file_obj):
+    found = set()
+    for entry in file_obj.get_od_results_for('pH').values():
+        result = entry['result'].fillna(False).astype(bool)
+        found.update(result[result].index.tolist())
+    return found
+
+
+def _status(file_obj, df):
+    labels, cleared_text = plot._build_flag_columns(df.copy(), 'pH', file_obj)
+    work = df.copy()
+    plot._add_flag_display_columns(work, labels, cleared_text)
+    return work
+
+
+def test_one_toggle_clears_every_test_on_the_point_and_the_plot_says_so():
+    file_obj, df = _file()
+    file_obj.toggle_flag('pH', np.asarray([MULTI], dtype=int), _flagged(file_obj))
+
+    overrides = file_obj.get_flag_overrides('pH')
+    assert MULTI in overrides or np.int64(MULTI) in overrides
+    assert file_obj.get_manual_flags('pH') == set()
+    assert bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[MULTI])
+    assert bool(file_obj.get_od_result('pH', 'z_score_test')['result'].loc[MULTI])
+
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown[m.FAILURES].startswith('Cleared by reviewer. Automated findings:')
+    assert 'Plausible limits' in shown[m.FAILURES]
+    assert 'Extreme values' in shown[m.FAILURES]
+
+    data = plot.build_plot_data(df, 'time', 'pH', None, file_obj=file_obj)
+    cleared = next(item for item in data['flagged'] if item['name'] == plot.CLEARED_BY_REVIEWER)
+    assert MULTI in set(cleared['idx'].tolist())
+    assert MULTI not in set(data['pass_idx'].tolist())
+
+
+def test_second_toggle_restores_the_machine_display():
+    file_obj, df = _file()
+    selected = np.asarray([MULTI], dtype=int)
+    file_obj.toggle_flag('pH', selected, _flagged(file_obj))
+    file_obj.toggle_flag('pH', selected, _flagged(file_obj))
+
+    assert file_obj.get_flag_overrides('pH') == set()
+    assert file_obj.get_manual_flags('pH') == set()
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+    assert shown[m.FAILURES] == 'Plausible limits; Extreme values'
+
+
+def test_clear_all_stays_cleared_and_undo_restores():
+    file_obj, df = _file()
+    before = file_obj.get_flag_state('pH')
+    flagged = _flagged(file_obj)
+
+    file_obj.clear_all_flags('pH', [MULTI, SINGLE, CLEAN], flagged)
+    file_obj.clear_all_flags('pH', [MULTI, SINGLE, CLEAN], flagged)
+
+    assert file_obj.get_manual_flags('pH') == set()
+    assert set(file_obj.get_flag_overrides('pH')) == {MULTI, SINGLE}
+    shown = _status(file_obj, df)
+    assert shown.loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown.loc[SINGLE, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert shown.loc[CLEAN, m.OUTLIER_TYPE] == m.PASS
+    assert bool(file_obj.get_od_result('pH', 'z_score_test')['result'].loc[SINGLE])
+
+    file_obj.set_flag_state('pH', before)
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.MULTIPLE_TESTS
+
+
+def test_manual_flag_on_a_passing_point_is_unchanged():
+    file_obj, df = _file()
+    file_obj.toggle_flag('pH', [CLEAN], _flagged(file_obj))
+
+    assert CLEAN in file_obj.get_manual_flags('pH')
+    assert _status(file_obj, df).loc[CLEAN, m.OUTLIER_TYPE] == plot.MANUALLY_FLAGGED
+
+
+def test_stacked_manual_flag_does_not_hide_the_clearance():
+    file_obj, df = _file()
+    file_obj.flag_overrides['pH'] = {MULTI}
+    file_obj.manual_flags['pH'] = {MULTI}
+
+    shown = _status(file_obj, df).loc[MULTI]
+    assert shown[m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert 'Manually flagged' not in shown[m.FAILURES]
+    assert 'Extreme values' in shown[m.FAILURES]
+
+
+def test_clearance_follows_the_point_across_a_rerun():
+    file_obj, df = _file()
+    file_obj.clear_all_flags('pH', [MULTI], _flagged(file_obj))
+
+    # Same point, new limits. Main keeps the row override and does not key it
+    # to the previous parameters.
+    gross = file_obj.get_od_result('pH', 'gross_range_test')['result']
+    extreme = file_obj.get_od_result('pH', 'z_score_test')['result']
+    file_obj.save_od_result(
+        'pH',
+        'gross_range_test',
+        result=gross.copy(),
+        params={'minimum': 6.5, 'maximum': 8.5},
+    )
+    file_obj.save_od_result(
+        'pH',
+        'z_score_test',
+        result=extreme.copy(),
+        params={'number_of_standard_deviations': 3},
+    )
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert file_obj.get_od_result('pH', 'gross_range_test')['params']['maximum'] == 8.5
+
+    passed = pd.Series(False, index=df.index)
+    file_obj.save_od_result('pH', 'gross_range_test', result=passed.copy())
+    file_obj.save_od_result('pH', 'z_score_test', result=passed.copy())
+    # Nothing is failing, so the plot matches a pass. The row override is still stored.
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == m.PASS
+    assert MULTI in file_obj.get_flag_overrides('pH')
+
+    file_obj.save_od_result('pH', 'gross_range_test', result=gross.copy())
+    file_obj.save_od_result('pH', 'z_score_test', result=extreme.copy())
+    # The stored clearance applies again, without a new click. This is main's rule.
+    assert _status(file_obj, df).loc[MULTI, m.OUTLIER_TYPE] == plot.CLEARED_BY_REVIEWER
+    assert bool(file_obj.get_od_result('pH', 'gross_range_test')['result'].loc[MULTI])
```
