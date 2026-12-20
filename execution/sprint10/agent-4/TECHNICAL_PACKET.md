# DWR issue 92 — review packet

December 20, 2026. Nothing here has been posted, pushed, or opened as a pull request.

## Upstream

- Repository: https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool
- Issue: https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool/issues/92
- `origin/main` fetched December 20, 2026: `eb8eeca9e59103234e035efb4f6980c2096902fa` (October 20, 2026, "precommit fixes"). Unchanged since the December 18 check.
- Issue 92 is still open. One comment thread: none. Author perryg83. Labels: bug, p0.
- Local branch: `local/issue-92-minimal`, uncommitted, based on that commit.
- Final diff: `execution/sprint10/agent-4/0001-dwr-issue-92-minimal.patch` (422 lines). The December 18 patch that also changed the export schema is superseded for the main fix.

## What main does

Reproduced on `eb8eeca` with a five-row pH series. Row 2 fails the gross-range test and the z-score test.

One toggle of row 2, including a numpy int64 selection index:

- stores row 2 in `flag_overrides['pH']`
- leaves `manual_flags` empty
- leaves both automated series true
- draws the point as `Pass` with hover `None`

A second toggle removes the override and shows `Multiple tests` again. It does not add a manual flag.

If row 2 is in both `flag_overrides` and `manual_flags`, the plot drops both test names and draws `Manually flagged`.

The export already blanks the outlier cell for an overridden row. `get_export_df` masks `flag_overrides` before writing test labels.

## Clearance semantics on main

A clearance applies to a point: one row index, for one analyte, in `flag_overrides`.

It is not stored per test. One override hides every automated label on that row.

It is not stored per test configuration. `save_od_result` replaces the series and the params for `(analyte, test_key)`. It does not read or clear `flag_overrides`. `run_od` calls `save_od_result` and does not call `clear_od_results`.

Checked on main:

- After a clearance, a rerun with new limits (`maximum` 8.5 instead of 9) left the override in place. The point stayed hidden because the new series still failed it.
- A rerun whose series no longer failed the point left the override stored. The plot showed `Pass`, because there was no current failure to hide.
- A later rerun that failed the point again hid the new failure with the old override, with no new click.

The minimal patch keeps that rule. Changing it would change established review behavior.

## Smallest correction

The export schema stays as on main. The patch changes the plot, adds `Clear flags`, and leaves toggle as main wrote it.

- A point with a stored automated failure and an override is drawn as `Cleared by reviewer`, open circle. The hover is `Cleared by reviewer. Automated findings: …`. The point stays on a flagged trace, so pass-point sampling cannot drop it.
- If the latest results no longer fail that point, the plot shows `Pass`. The override remains stored, same as main.
- If an override and a manual flag are both stored, the plot shows the clearance, not `Manually flagged`.
- `Clear flags` drops a manual flag on the selection and records the override when a test currently fails the point. A second click leaves it cleared. Toggle remains the way to restore a cleared point. Undo still restores the previous sets.
- The outlier column is unchanged: blank when the point is cleared, test names while a failure is open, `Manually flagged` for a point the tests passed.

## Optional export extension

Not required for issue 92. File: `execution/sprint10/agent-4/0003-dwr-issue-92-optional-export.patch`. That file is the minimal fix plus two extra columns, applied to main. Do not stack it on top of the minimal patch.

The outlier column keeps the main meaning. `{analyte}_automated_tests` holds the stored test names, including on a cleared row. `{analyte}_reviewer` is the word `Cleared`. A long file uses `automated_tests` and `reviewer`.

A Shiny download of the optional build, after clearing pH rows 10 and 11, wrote a blank `pH_outlier`, the test names only in `pH_automated_tests`, and `pH_reviewer` = `Cleared`. Saved at `evidence/issue-92/optional-export/exported.csv`.

## Tests

From `dwr` on the minimal branch:

```bash
uv run pytest tests/test_flag_review.py -q
uv run ruff check outlier_tool/plot.py outlier_tool/app.py outlier_tool/app_state.py outlier_tool/app_ui.py tests/test_flag_review.py
```

December 20, 2026: `6 passed`. Ruff reported no issues.

The six tests cover a multi-test toggle, a second toggle that restores the machine display, an idempotent clear with undo, a manual flag on a passing point, a stacked manual flag that no longer hides the clearance, and a rerun that changes settings, then passes the point, then fails it again.

Shiny was started from `dwr` and driven in Chromium on `evidence/issue-92/synthetic-wide.csv`. Before clear, pH 14.0 and pH 0.2 were `Multiple tests` and pH 9.5 was `Plausible limits`. Clear flags on the two multi-test points drew open circles, legend `Cleared by reviewer`. A second clear left them cleared. Run selected tests again left them cleared. The download is `evidence/issue-92/minimal/exported.csv`. Columns are `time`, `pH`, `Temp`, `pH_outlier`, `Temp_outlier`. The cleared pH rows have a blank `pH_outlier`. pH 9.5, which was not cleared, still says `Plausible limits`. Temperature 55 still says `Extreme values; Plausible limits`.

Screenshots: `evidence/issue-92/minimal/before-clear.png`, `after-clear.png`, `after-rerun.png`, `export.png`.

## Remaining concern

The clearance is the row. After a rerun that stops failing the point, the plot shows a pass, and a later failure of that same row is cleared again without a new click. That is main's rule, and the patch keeps it. A reviewer who changes limits and reruns should know the old clearance still applies to that row.

The review sidebar still shows the stored failure counts. After the Shiny clear, it still read Plausible limits 3 and Extreme values 2. The plot is what shows the clearance. The minimal patch does not change that table.

The issue text says a multi-test toggle appears to clear the flags and then manually flag the point. On this main, one toggle clears the point and does not write a manual flag. The plot then draws the point as Pass. The `Manually flagged` drawing appears when both an override and a manual flag are stored.

## Proposed issue comment

```text
I reproduced this on main (eb8eeca). Row 2 of a short pH series fails the
gross-range test and the z-score test. One toggle stores that row in
flag_overrides and leaves both automated results true. The plot then draws
the point as Pass, with hover text None. A second toggle restores
"Multiple tests". The toggle does not write a manual flag.

The clearance on main is the row index for that analyte. It is not stored
per test, and it is not stored per test setting. Rerunning tests replaces
the automated series and leaves the override in place. If a later run fails
that same row again, the old clearance still hides it.

A local patch, not yet a pull request, keeps that storage rule and changes
the plot:

- A cleared point that still has a stored failure is drawn as
  "Cleared by reviewer". The hover names the automated findings after that
  decision. The automated series are not rewritten.
- Clear flags accepts every selected failure and stays cleared if used
  again. Toggle still restores a cleared point. Undo still restores the
  previous decision.
- The export is unchanged. A cleared point stays blank in the outlier
  column, which is what main already writes.

An optional addition, not part of that fix, can add the stored test names
and the word "Cleared" in separate columns, so the outlier column stays
the list of open failures.

pytest: 6 tests passed, covering the multi-test toggle, restore, repeated
clear, undo, a manual flag on a passing point, and a rerun with new
settings. In the Shiny app, clearing the two pH points that failed both
tests drew them as cleared, a rerun left them cleared, and the downloaded
CSV kept the current columns, with those two pH outlier cells blank.

Would you welcome a pull request with this plot and Clear flags change?
```

## Cal-ITP

Issue 4395 is still open. The only comment is still Scotchester, December 14, 2026, asking to hold for the CalWORKs badge decision. `origin/main` is now `d462d9491f031ee74e95c202177bdfd36163c0a0` (December 18, 2026, a psycopg bump). The three files in the local patch are unchanged between `ecc150ce` and that main. The local branch `local/issue-4395-unique-flow-admin-label` and `0002-benefits-issue-4395-unique-flow-label.patch` were not edited. No pull request was opened.

Issue 4376 is still open. Draft pull request 4378 is still open and was updated December 17, 2026. No second patch was written.

## Final diff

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
