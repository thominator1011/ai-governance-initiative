# Final technical submission review

Date: 2026-12-20  
Scope: Workstream A technical submission packet. Nothing in this packet has been published, pushed, forked, opened as an issue or pull request, or signed.

## Status

Ready for contributor sign-off and later submission:

- climakitae #777: metadata for the `one_in_x` coordinate
- OpenDSM #661: documentation of `r_squared` and `r_squared_adj`
- OpenDSM #665: stop `weighted_std` from mutating caller weights

Awaiting maintainer clarification; no code change is proposed:

- OpenDSM #663: linear prediction-interval factor
- OpenDSM #662: reporting-period month count `M`

Each ready contribution is independent. The OpenDSM working copy currently contains both #661 and #665 because they touch different files except `CHANGELOG.md`. The diffs below are against upstream and contain only one issue each.

## Exact upstream commits

| Repository | Branch checked | Commit | Commit date | Subject |
|---|---|---|---|---|
| `cal-adapt/climakitae` | `main` | `ce9a15ed0f19c18ec26bed2e0b031cfb000229d0` | 2026-12-16 09:59:36 -0600 | Merge pull request #834 from cal-adapt/fix/833-clip-nan-fallback |
| `opendsm/opendsm` | `master` | `55c4da5f5f8ce664c0d365d5834017b53cd68574` | 2026-12-16 10:03:21 -0600 | Fix the import warning on scikit-learn 1.10 and update locked dependencies (#674) |

GitHub API checks on 2026-12-20 returned the same SHAs for `main` and `master`. Local working copies are uncommitted patches on those SHAs.

## Current contribution requirements

### climakitae (operative)

Sources: `docs-mkdocs/contributing.md`, `.github/pull_request_template.md`, `README.md`.

- Use `uv`. Do not use bare `pip` or `conda` outside the project environment.
- CI requires `black climakitae/ tests/` and `isort climakitae/ tests/`.
- NumPy-style docstrings on public symbols.
- Tests live under `tests/` and mirror source layout.
- Default PR tests: `uv run python -m pytest -n auto -m "not advanced"`.
- README: when opening a pull request, tag at least two project maintainers for review.
- No `CODEOWNERS` file was found. `MAINTAINERS.md` is a release-operations guide, not a reviewer roster.
- No CLA, DCO, or AI-tool policy was found in the contributing guide, PR template, or README.
- License: BSD-3-Clause.

### OpenDSM (operative)

Sources: `CONTRIBUTING.md` on `master`, `.github/PULL_REQUEST_TEMPLATE.md`.

- PEP 8; the contributing guide says to check with `docker-compose run --rm blacken`. Current CI runs tox, not that Docker Compose command.
- Commit messages start with a capital letter.
- Write tests; coverage must not decrease. The guide still claims 100% coverage.
- Pull request against `master` from a `fix/` or `feature/` branch.
- Changelog bullets under `Development` in `CHANGELOG.md`.
- Google-style docstrings on new public functions, classes, and methods.
- `CONTRIBUTING.md` shows an Apache header for source files. Some existing files, including `opendsm/common/stats/basic.py`, still carry an older OpenEEmeter notice.
- Developer Certificate of Origin 1.1. The PR template requires every commit to include `Signed-off-by`. The actual contributor must add that line. This packet does not sign on anyone's behalf.
- License: Apache-2.0.

### OpenDSM PR #652 (proposed, not merged)

PR #652, "Add an AI tool policy and SPDX header rule to the contributing guide and fix stale references", is open and unmerged. It would add:

- An author-responsibility section allowing AI tools without disclosure, with the author responsible for the whole contribution.
- A statement that `Signed-off-by` certifies the right to submit AI-assisted parts.
- A rule against loosening existing tests or snapshots to make a failing test pass.
- A two-line year-free SPDX header.
- Coverage measured by `tox -e coverage` against `fail_under`.
- Explicit DCO-check language.

Those items are proposed requirements only. The operative guide remains the `master` `CONTRIBUTING.md` and the current PR template. DCO sign-off is already operative.

## Current competing PR and contributor checks

Checked 2026-12-20.

| Issue | State | Assignees | Comments | Competing open PR |
|---|---|---|---|---|
| climakitae #777 | open | none | 0 | none |
| OpenDSM #661 | open | none | 0 | none |
| OpenDSM #662 | open | none | 0 | none |
| OpenDSM #663 | open | none | 0 | none |
| OpenDSM #665 | open | none | 0 | none |

Search hits for those issue numbers were closed, unrelated pull requests.

Unrelated open work:

- climakitae #844, #839, #838, #836, #828, #827, #824
- OpenDSM #675, #673, #670, #660, #659, #656, #655, #654, #653, #652, #651, #639, #625, #624, #623, #615, #614, #612

Issue authors: climakitae #777 by `neilSchroeder`; OpenDSM #661, #662, #663, and #665 by `travis-recurve`.

---

# Ready contributions

## climakitae #777 — `one_in_x` coordinate metadata

### Finding

`one_in_x` is a dual-use coordinate.

- If `return_periods` is set, `metric_calc.py` assigns `one_in_x=self.return_periods`. The processor documents `return_periods` as years. `_fit_return_variable_1d` uses `event_prob = block_size / return_periods`, and `block_size` is documented in years. The data variables on this path are `return_values`.
- If `return_values` is set, the same coordinate is assigned `self.return_values`. Those values are thresholds in the input variable's units. The data variables on this path are `return_periods`.

Issue #777 asks for descriptive attributes, at least `description`.

The patch sets:

- return-period path: `long_name="return period"`, a description, and `units="year"`
- return-value path: `long_name="return value"` and a description

Threshold units are omitted. The processor can merge multi-variable Dataset results onto one shared `one_in_x` coordinate, so copying one variable's units onto that coordinate can mislabel the others. Parameter validation rejects multi-variable `one_in_x` queries, but the processor merge path still exists.

Downstream xarray output from `_create_one_in_x_result_dataset`:

```
RETURN PERIODS
attrs {'long_name': 'return period', 'description': '1-in-X return period in years for the fitted gev extreme-value distribution', 'units': 'year'}
data vars ['return_values', 'conf_int_lower_limit', 'conf_int_upper_limit']
coord values [10 50]

RETURN VALUES
attrs {'long_name': 'return value', 'description': 'Threshold whose 1-in-X return period is estimated from the fitted gumbel extreme-value distribution'}
data vars ['return_periods', 'conf_int_period_lower_limit', 'conf_int_period_upper_limit', 'return_probabilities', 'conf_int_prob_lower_limit', 'conf_int_prob_upper_limit']
coord values [10 50]
```

### Tests

Command:

```
.venv/bin/python -m pytest tests/new_core/processors/test_metric_one_in_x.py -q --no-header --tb=line
```

Result: `91 passed, 25 warnings in 39.73s`

`black --check` on the two changed files: unchanged.

`isort` is not installed in the local climakitae virtualenv.

### Proposed PR title

Add descriptive attributes to the one_in_x coordinate

### Proposed PR body

```
## Summary of changes and related issue
Fixes #777.

Adds `long_name` and `description` to the `one_in_x` coordinate. Return periods are labeled in years. Return-value coordinates are labeled as thresholds.

## Testing
- [x] Unit tests written for new/modified code
- [ ] Verified that notebooks utilizing affected functions still work
- [ ] Appropriate manual testing completed

## How to Test
pytest tests/new_core/processors/test_metric_one_in_x.py

## Review Process
Scientific review of the coordinate labels. Please tag at least two maintainers.
```

No DCO sign-off is required by the climakitae contributing guide. The contributor should still tag two maintainers, as the README asks.

### Complete diff

```
diff --git a/climakitae/new_core/processors/metric_calc.py b/climakitae/new_core/processors/metric_calc.py
index a70ecd4..7c51468 100644
--- a/climakitae/new_core/processors/metric_calc.py
+++ b/climakitae/new_core/processors/metric_calc.py
@@ -2149,6 +2149,30 @@ class MetricCalc(DataProcessor):
             }
         )
 
+        if "one_in_x" in result.coords:
+            if self.return_periods is not UNSET:
+                result.coords["one_in_x"].attrs.update(
+                    {
+                        "long_name": "return period",
+                        "description": (
+                            "1-in-X return period in years for the fitted "
+                            f"{self.distribution} extreme-value distribution"
+                        ),
+                        "units": "year",
+                    }
+                )
+            elif self.return_values is not UNSET:
+                result.coords["one_in_x"].attrs.update(
+                    {
+                        "long_name": "return value",
+                        "description": (
+                            "Threshold whose 1-in-X return period is estimated "
+                            f"from the fitted {self.distribution} extreme-value "
+                            "distribution"
+                        ),
+                    }
+                )
+
         if self.conf_int_upper_bound is UNSET:
             # Do not return confidence limit variables
             conf_list = [
diff --git a/tests/new_core/processors/test_metric_one_in_x.py b/tests/new_core/processors/test_metric_one_in_x.py
index a877a05..d538a6c 100644
--- a/tests/new_core/processors/test_metric_one_in_x.py
+++ b/tests/new_core/processors/test_metric_one_in_x.py
@@ -918,6 +918,9 @@ class TestMetricCalcHelperMethods:
         assert "groupby" in result.attrs
         assert "fitted_distr" in result.attrs
         assert result.attrs["fitted_distr"] == "gev"
+        assert result.coords["one_in_x"].attrs["long_name"] == "return period"
+        assert "return period" in result.coords["one_in_x"].attrs["description"]
+        assert result.coords["one_in_x"].attrs["units"] == "year"
 
     def test_create_result_dataset_without_pvalues(self):
         """Test _create_one_in_x_result_dataset without p-values."""
@@ -1021,6 +1024,56 @@ class TestMetricCalcHelperMethods:
         assert np.isinf(result.return_probabilities.sel(one_in_x=50))
         assert np.isinf(result.conf_int_prob_upper_limit.sel(one_in_x=10))
         assert np.isnan(result.conf_int_prob_lower_limit.sel(one_in_x=50))
+        assert result.coords["one_in_x"].attrs["long_name"] == "return value"
+        assert "return period" in result.coords["one_in_x"].attrs["description"]
+        assert "units" not in result.coords["one_in_x"].attrs
+
+    def test_create_result_dataset_return_value_units_omitted(self):
+        """Return-value coordinates are thresholds, so year units are not applied."""
+        processor = MetricCalc(
+            {
+                "one_in_x": {
+                    "return_values": [10, 50],
+                    "distribution": "gumbel",
+                    "event_duration": (1, "day"),
+                    "goodness_of_fit_test": False,
+                    "alpha": 0.05,
+                    "bootstrap_runs": 1,
+                }
+            }
+        )
+
+        ret_vals = xr.DataArray(
+            np.array([[1.0, 0.5]]),
+            dims=["sim", "one_in_x"],
+            coords={"sim": ["sim_0"], "one_in_x": [10, 50]},
+        )
+        ci_lower = xr.DataArray(
+            np.array([[0.8, 0.4]]),
+            dims=["sim", "one_in_x"],
+            coords={"sim": ["sim_0"], "one_in_x": [10, 50]},
+        )
+        ci_upper = xr.DataArray(
+            np.array([[1.2, 0.6]]),
+            dims=["sim", "one_in_x"],
+            coords={"sim": ["sim_0"], "one_in_x": [10, 50]},
+        )
+        data_array = xr.DataArray(
+            np.random.rand(100, 1),
+            dims=["time", "sim"],
+            coords={
+                "time": pd.date_range("2000-01-01", periods=100),
+                "sim": ["sim_0"],
+            },
+            attrs={"units": "degC"},
+        )
+
+        result = processor._create_one_in_x_result_dataset(
+            ret_vals, ci_lower, ci_upper, None, data_array
+        )
+
+        assert "units" not in result.coords["one_in_x"].attrs
+        assert result.coords["one_in_x"].attrs["long_name"] == "return value"
 
     def test_add_dummy_time_with_time_delta(self):
         """Test add_dummy_time_to_wl with time_delta dimension."""
@@ -1197,6 +1250,30 @@ class TestMetricCalcCalculateOneInXSingle:
         assert "return_values" in result.data_vars
         assert "one_in_x" in result.dims
         assert "sim" in result.dims
+        assert result.coords["one_in_x"].attrs["long_name"] == "return period"
+        assert result.coords["one_in_x"].attrs["units"] == "year"
+        np.testing.assert_array_equal(result.coords["one_in_x"].values, [10, 50])
+
+    def test_one_in_x_return_values_coordinate_metadata(self, one_in_x_da_with_sim):
+        """Return-value mode labels one_in_x as thresholds, not years."""
+        data = one_in_x_da_with_sim.copy()
+        data.attrs["units"] = "degC"
+        processor = MetricCalc(
+            {
+                "one_in_x": {
+                    "return_values": [20.0, 30.0],
+                    "distribution": "gev",
+                    "goodness_of_fit_test": False,
+                }
+            }
+        )
+
+        result = processor._calculate_one_in_x_single(data)
+
+        assert "return_periods" in result.data_vars
+        assert result.coords["one_in_x"].attrs["long_name"] == "return value"
+        assert "units" not in result.coords["one_in_x"].attrs
+        np.testing.assert_array_equal(result.coords["one_in_x"].values, [20.0, 30.0])
 
 
 class TestMetricCalcAdaptiveBatchSize:
@@ -1329,6 +1406,9 @@ class TestMetricCalcExecuteOneInX:
 
         assert isinstance(result, xr.Dataset)
         assert "return_values" in result.data_vars
+        assert result.coords["one_in_x"].attrs["long_name"] == "return period"
+        assert result.coords["one_in_x"].attrs["units"] == "year"
+        np.testing.assert_array_equal(result.coords["one_in_x"].values, [10, 50])
 
     def test_execute_one_in_x_with_dataset(self, one_in_x_ds_with_sim):
         """Test execute method with 1-in-X on Dataset."""
```

---

## OpenDSM #661 — document `r_squared` and `r_squared_adj`

### Finding

`BaselineMetrics.r_squared` returns the square of the pandas correlation of predicted and observed. Existing tests already lock `r_squared == pearson_r**2` on the realistic baseline. `ModelMetrics` in v1.2.7 and current `master` uses the same correlation-square formula.

Issue reproduction on current `master`:

```
r_squared      1.0
r_squared_adj  1.0
pearson_r**2   1.0
1 - SSE/SST   -7.414006912925277
nse           -7.414006912925277
```

For non-constant in-sample ordinary least-squares fits with an intercept, squared correlation equals residual `1 - SSE/SST`. It does not penalize bias or scale error. `BaselineMetrics.nse` implements residual R² subject to denominator safeguards. `ModelMetrics` does not expose `nse`.

Edge cases:

- identical constant series: `r_squared` is NaN, `pearson_r` is 1.0
- intercept-only prediction of a non-constant series: `r_squared` is NaN, `nse` is 0.0

`r_squared_adj` applies the usual adjustment to that squared-correlation value. CalTRACK 2.0 methods §3.4.3.3.1 define adjusted R-squared from residual sums of squares:

`R²_adj = 1 - (SS_res / df_e) / (SS_tot / df_t)`

Daily-model selection named `r_squared` uses `1 - loss/TSS`, not `BaselineMetrics.r_squared`.

The patch changes documentation only. Numeric behavior is unchanged. Compatibility with existing serialized `r_squared` values is preserved.

### Tests

Independent patch, command:

```
.venv/bin/python -m pytest tests/common/test_metrics.py -q --no-header --tb=short
```

Result: `32 passed in 5.50s`

Hourly CalTRACK tests after the `ModelMetrics` docstring change:

```
.venv/bin/python -m pytest tests/eemeter/hourly_caltrack/test_caltrack_hourly.py -q --no-header --tb=line
```

Result: `15 passed in 9.72s`

`black --check` fails on the changed OpenDSM files and on the same files at upstream `HEAD`. The patch does not reformat those files.

### Proposed PR title

Document r_squared as squared Pearson correlation

### Proposed PR body

```
### Description

Fixes #661.

`BaselineMetrics.r_squared` and `ModelMetrics.r_squared` are squared Pearson correlation. `r_squared_adj` adjusts that value. Residual `1 - SSE/SST` remains available as `BaselineMetrics.nse`. Numeric values are unchanged.

### Checklist

- [ ] Pull a feature/bugfix branch against master
- [ ] Tests pass and coverage has not fallen
- [x] CHANGELOG.md updated under Development
- [ ] PEP 8 / blacken
- [x] Docstrings updated
- [ ] Signed-off-by on every commit
```

The contributor must add `Signed-off-by` before any commit is made. This packet does not sign. Full-suite and coverage boxes are left unchecked because only targeted tests were run.

### Complete diff

```
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 64f7632..079382c 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,7 @@ Changelog
 Development
 -----------
 
+* Documentation (`common/metrics`, `eemeter/models/hourly_caltrack/metrics`): `r_squared` is documented as squared Pearson correlation, and `r_squared_adj` as the adjustment of that value. Residual `1 - SSE/SST` remains available as `BaselineMetrics.nse`. The numeric values are unchanged.
 * scikit-learn 1.10 (`common/hourly_interpolation`): importing the package no longer warns. scikit-learn 1.10 made `IterativeImputer` stable and warns on the opt-in import, which now runs only on the older versions that need it.
 * Dependency updates: `uv.lock` moves to current releases, which clears the open security advisories on filelock and virtualenv. The Docker image takes uv 0.13.11, and the workflows take setup-python 7.1.0 and gh-action-pypi-publish 1.14.3.
 * Tests (`eemeter/hourly_caltrack`): the two single-record billing savings snapshots compare at `rtol` 1e-3, with an `atol` of 0.6 on every `std` value and of 1e-3 of the mean prediction on the other values in load units, the precision to which a billing fit on 60 days or four records determines its predictions; `pearson_r` keeps the default `atol`, and every other snapshot keeps the 1e-5 defaults. `TolerantJSONSnapshotExtension.with_tolerance` builds the per-test extension from an `atol` per top-level key and per leaf name, and integer leaves compare exactly in every snapshot.
diff --git a/opendsm/common/metrics.py b/opendsm/common/metrics.py
index 500ae81..05ca49f 100644
--- a/opendsm/common/metrics.py
+++ b/opendsm/common/metrics.py
@@ -298,9 +298,9 @@ class BaselineMetrics(ArbitraryPydanticModel):
     pnrmse_autocorr_adj : float
         Fully adjusted PNRMSE
     r_squared : float
-        Coefficient of determination
+        Squared Pearson correlation between predicted and observed
     r_squared_adj : float
-        Adjusted R-squared
+        Squared Pearson correlation adjusted for the number of model parameters
     mape : float
         Mean absolute percentage error
     smape : float
@@ -823,31 +823,42 @@ class BaselineMetrics(ArbitraryPydanticModel):
 
     @computed_field_cached_property()
     def r_squared(self) -> float:
-        """Calculate coefficient of determination (R²).
+        """Calculate the squared Pearson correlation between predicted and observed.
 
-        Represents the proportion of variance in the observed data that is
-        predictable from the model. Ranges from 0 to 1, with 1 indicating
-        perfect prediction.
+        This is the square of the pandas correlation of predicted and
+        observed. For non-constant series it equals ``pearson_r ** 2``.
+        ``pearson_r`` returns 1.0 when the two series are identical, including
+        constant series, while this property is undefined in that case.
+
+        It equals residual ``1 - SSE/SST`` (``nse``) for non-constant
+        ordinary least-squares fits that include an intercept. It does not
+        penalize bias or mis-scaling: a prediction that is an affine
+        transform of the observations can score 1.0.
+
+        The numeric value is unchanged. Residual R-squared remains available
+        as ``nse``. Daily-model selection named ``r_squared`` uses
+        ``1 - loss/TSS``, not this property.
 
         Returns
         -------
         float
-            R-squared value.
+            Squared Pearson correlation.
         """
         return self._df[["predicted", "observed"]].corr().iloc[0, 1] ** 2
 
     @computed_field_cached_property()
     def r_squared_adj(self) -> float:
-        """Calculate adjusted R-squared.
+        """Adjust squared Pearson correlation for the number of model parameters.
 
-        Adjusts R-squared for the number of model parameters, penalizing
-        model complexity. More appropriate than R-squared when comparing
-        models with different numbers of parameters.
+        Uses ``r_squared`` (squared Pearson correlation), not residual
+        ``1 - SSE/SST``. The adjustment therefore inherits the same
+        definition and does not penalize bias. CalTRACK model selection
+        defines adjusted R-squared from residual sums of squares.
 
         Returns
         -------
         float
-            Adjusted R-squared value.
+            Adjusted squared Pearson correlation.
         """
         n = self.n
         n_adj = self.ddof
diff --git a/opendsm/eemeter/models/hourly_caltrack/metrics.py b/opendsm/eemeter/models/hourly_caltrack/metrics.py
index e1e2519..66e0c30 100644
--- a/opendsm/eemeter/models/hourly_caltrack/metrics.py
+++ b/opendsm/eemeter/models/hourly_caltrack/metrics.py
@@ -206,11 +206,12 @@ class ModelMetrics(object):
     predicted_cvstd : :any:`float`
         The coefficient of standard deviation of the predicted_input series.
     r_squared : :any:`float`
-        The r-squared of the model from which the predicted_input series was
-        produced.
+        The squared Pearson correlation between the predicted_input and
+        observed_input series. This is not residual ``1 - SSE/SST``.
     r_squared_adj : :any:`float`
-        The r-squared of the predicted_input series relative to the
-        observed_input series, adjusted by the number of parameters in the model.
+        The squared Pearson correlation of the predicted_input series relative
+        to the observed_input series, adjusted by the number of parameters in
+        the model.
     cvrmse : :any:`float`
         The coefficient of variation (root-mean-squared error) of the
         predicted_input series relative to the observed_input series.
diff --git a/tests/common/test_metrics.py b/tests/common/test_metrics.py
index ae5e279..61d7698 100644
--- a/tests/common/test_metrics.py
+++ b/tests/common/test_metrics.py
@@ -244,6 +244,32 @@ def test_baseline_metrics_goodness_of_fit_relationships(realistic_baseline):
     assert m.kge <= 1.0
 
 
+def test_r_squared_is_squared_correlation_and_nse_is_residual_r_squared():
+    """Squared correlation can be 1 for a biased affine prediction; nse cannot."""
+    rng = np.random.default_rng(0)
+    observed = rng.normal(10.0, 2.0, 20)
+    predicted = 2.0 * observed - 5.0
+    m = BaselineMetrics(
+        df=pd.DataFrame({"observed": observed, "predicted": predicted}),
+        num_model_params=1,
+    )
+    sse = np.sum((observed - predicted) ** 2)
+    sst = np.sum((observed - observed.mean()) ** 2)
+
+    assert m.r_squared == pytest.approx(1.0)
+    assert m.r_squared == pytest.approx(m.pearson_r**2)
+    assert m.r_squared_adj == pytest.approx(1.0)
+    assert m.nse == pytest.approx(1.0 - sse / sst)
+    assert m.nse < 0.0
+
+    constant = BaselineMetrics(
+        df=pd.DataFrame({"observed": np.ones(8), "predicted": np.ones(8)}),
+        num_model_params=1,
+    )
+    assert np.isnan(constant.r_squared)
+    assert constant.pearson_r == pytest.approx(1.0)
+
+
 def test_baseline_metrics_accuracy_fractions_are_monotone(realistic_baseline):
     """A10 <= A20 <= A30 and each is a fraction in [0, 1]."""
     m = realistic_baseline
```

---

## OpenDSM #665 — caller-weight mutation only

### Finding

Issue #665 reports two problems:

1. Equal weights use population `np.std` (`ddof=0`). Unequal weights call `weighted_std`, which divides by `(1 - 1/n)`.
2. `weighted_std` normalizes with `w /= w_sum`, which rewrites the caller's array when the weights do not already sum to 1.

Problem 2 is unambiguous. The patch replaces `w /= w_sum` with `w = w / w_sum`. After the patch, the issue reproduction leaves the caller's weights unchanged:

```
weights after [2. 2. 1. 1. 4.]
```

Problem 1 is an estimator-choice question. Unweighted `fast_std` uses population standard deviation. Weighted `weighted_std` currently uses the equal-weight sample correction `(1 - 1/n)`. For unequal weights the reliability correction is not `(1 - 1/n)`. Changing that correction would change comparison-group uncertainty snapshots. This packet does not change estimator semantics.

Current numeric behavior after the mutation-only patch:

```
equal weights           1.4142
last weight 1.0001      1.5812
np.std ddof=0, ddof=1   1.4142 1.5811
```

The existing test `test_weighted_std_applies_sample_size_correction` still passes. Model-correction snapshots are unchanged.

### Tests

Independent patch, command:

```
.venv/bin/python -m pytest tests/common/stats/test_basic_stats.py tests/comparison_groups/savings/test_model_correction.py -q --no-header --tb=short
```

Result: `84 passed in 4.79s`

### Proposed PR title

Stop weighted_std from mutating caller weights

### Proposed PR body

```
### Description

Fixes the in-place weight normalization reported in #665.

`weighted_std` now normalizes weights without rewriting the caller's array. The existing weighted standard-deviation formula is unchanged.

This pull request does not change the population versus sample estimator used by `fast_std` and `weighted_std`.

### Checklist

- [ ] Pull a feature/bugfix branch against master
- [ ] Tests pass and coverage has not fallen
- [x] CHANGELOG.md updated under Development
- [ ] PEP 8 / blacken
- [x] Docstrings updated
- [ ] Signed-off-by on every commit
```

The contributor must add `Signed-off-by`. This packet does not sign.

### Complete diff

```
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 64f7632..689293b 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,7 @@ Changelog
 Development
 -----------
 
+* Bug fix (`common/stats/basic`): `weighted_std` no longer normalizes the caller's weight array in place.
 * scikit-learn 1.10 (`common/hourly_interpolation`): importing the package no longer warns. scikit-learn 1.10 made `IterativeImputer` stable and warns on the opt-in import, which now runs only on the older versions that need it.
 * Dependency updates: `uv.lock` moves to current releases, which clears the open security advisories on filelock and virtualenv. The Docker image takes uv 0.13.11, and the workflows take setup-python 7.1.0 and gh-action-pypi-publish 1.14.3.
 * Tests (`eemeter/hourly_caltrack`): the two single-record billing savings snapshots compare at `rtol` 1e-3, with an `atol` of 0.6 on every `std` value and of 1e-3 of the mean prediction on the other values in load units, the precision to which a billing fit on 60 days or four records determines its predictions; `pearson_r` keeps the default `atol`, and every other snapshot keeps the 1e-5 defaults. `TolerantJSONSnapshotExtension.with_tolerance` builds the per-test extension from an `atol` per top-level key and per leaf name, and integer leaves compare exactly in every snapshot.
diff --git a/opendsm/common/stats/basic.py b/opendsm/common/stats/basic.py
index fd18a9d..32431d2 100644
--- a/opendsm/common/stats/basic.py
+++ b/opendsm/common/stats/basic.py
@@ -117,6 +117,8 @@ def weighted_std(
 ) -> float:
     """Calculate weighted standard deviation with optional normalization.
 
+    Weights are normalized without rewriting the caller's array.
+
     Args:
         x: Input data array
         w: Weights for each data point
@@ -130,7 +132,7 @@ def weighted_std(
 
     w_sum = np.sum(w)
     if w_sum < 1 - w_sum_err or w_sum > 1 + w_sum_err:
-        w /= w_sum
+        w = w / w_sum
 
     if mean is None:
         mean = np.sum(w * x)
diff --git a/tests/common/stats/test_basic_stats.py b/tests/common/stats/test_basic_stats.py
index 03747bf..3520c04 100644
--- a/tests/common/stats/test_basic_stats.py
+++ b/tests/common/stats/test_basic_stats.py
@@ -261,6 +261,28 @@ def test_fast_std_uses_weighted_path_for_nonuniform_weights():
     assert result == pytest.approx(expected)
 
 
+def test_weighted_std_does_not_mutate_caller_weights():
+    """Normalizing weights must not rewrite the caller's array."""
+    x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
+    weights = np.array([2.0, 2.0, 1.0, 1.0, 4.0])
+    original = weights.copy()
+
+    weighted_std(x, weights)
+
+    np.testing.assert_array_equal(weights, original)
+
+
+def test_fast_std_does_not_mutate_caller_weights():
+    """The weighted fast_std path must not rewrite the caller's array."""
+    x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
+    weights = np.array([2.0, 2.0, 1.0, 1.0, 4.0])
+    original = weights.copy()
+
+    fast_std(x, weights)
+
+    np.testing.assert_array_equal(weights, original)
+
+
 def test_weighted_quantile_old_style_matches_numpy_quantile():
     """old_style=True reproduces numpy.quantile's endpoint convention."""
     x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
```

---

# Awaiting maintainer clarification

No patch is proposed for these two issues. Reported uncertainty is left unchanged.

## OpenDSM #663 — prediction-interval factor

### Current behavior

```python
return t_stat(alpha, n - 1) * (1 + 1 / np.sqrt(n))
```

The docstring does not say that the factor is a conservative substitute for a prediction interval. Issue #663 states that if the linear sum is deliberate, the docstring should say the result is not a standard prediction interval. That statement is not in the current code.

The daily model uses this factor for `f_unc` and `x_unc`. `f_unc` uses `np.std(resid)` and autocorrelation-adjusted degrees of freedom. `x_unc` uses a Jacobian covariance. Changing the factor would reduce reported daily-model uncertainty. Current `test_unc_factor` expects `2.977` at `n=10`, `alpha=0.05`. Current daily `f_unc` snapshot is `2.1556496051287013`.

### Standard quadrature formula

For one new observation `Y_new` from an i.i.d. normal sample of size `n`:

- sample mean `Ȳ ~ N(μ, σ²/n)`
- new observation `Y_new ~ N(μ, σ²)`, independent of the sample
- prediction error `Y_new - Ȳ` has variance `σ² (1 + 1/n)`
- if `s²` estimates `σ²` with `n-1` degrees of freedom, the usual interval is

`Ȳ ± t_{1-α/2, n-1} s √(1 + 1/n)`

Assumptions: independent normal residuals, common variance, prediction of one new observation, and a mean estimated from the same sample. The formula is for a single new observation, not for a regression prediction at a new `x`, and not for an interval on the mean.

The current factor adds the two standard deviations:

`t (s + s/√n) = t s (1 + 1/√n)`

Because `1 + 1/√n > √(1 + 1/n)` for finite `n`, the current interval is wider than the standard prediction interval.

Measured at `alpha=0.05`:

| n | current `t(1+1/√n)` | standard `t√(1+1/n)` | ratio |
|---|---|---|---|
| 10 | 2.9775 | 2.3726 | 1.2550 |
| 30 | 2.4186 | 2.0790 | 1.1633 |
| 100 | 2.1826 | 1.9941 | 1.0945 |
| 365 | 2.0694 | 1.9692 | 1.0509 |

The code matches the linear formula. Whether that linear formula is intentional is not established by the current docstring, changelog, or issue thread. The standard independent-observation formula also does not by itself establish the correct replacement for the daily model's `f_unc` and `x_unc`.

### Proposed maintainer question

```
Is the linear PI factor in unc_factor intentional? For one new independent normal observation the usual factor is t * sqrt(1 + 1/n). Should OpenDSM keep and document the current factor, or change it?
```

## OpenDSM #662 — reporting-period month count

### Current behavior

Daily and billing `total_savings_uncertainty` set

```python
M = len(self._df.index.month.unique())
```

`index.month` is the month of the year, so `M` cannot exceed 12 and depends on calendar alignment.

Issue reproduction on current `master`:

```
2021-01-01 +  31 days: calendarM= 1 yearmonthM= 1 days/30=1.03 unc=18.80
2021-01-15 +  31 days: calendarM= 2 yearmonthM= 2 days/30=1.03 unc=19.43
2021-01-01 + 365 days: calendarM=12 yearmonthM=12 days/30=12.17 unc=86.54
2021-01-01 + 730 days: calendarM=12 yearmonthM=24 days/30=24.33 unc=122.38
```

### Methodology

CalTRACK 2.0 methods §4.3.2.4.3: "`M` is the number of months in the reporting period." The same section separately defines `Q` as the number of periods in the reporting period. The methods text does not say whether `M` is a year-month count, `days/30`, or a billing-period count.

Historical eemeter 3.1.1:

- billing `post_obs` is `round((index[-1] - index[0]).days / 30.0)`
- daily `post_obs` is the count of non-missing reporting observations
- billing `months_reporting = float(post_obs)`
- daily `months_reporting = float(post_obs) / 30.0`

Sun and Baltazar (2013), as quoted by SBW / BPA (2017): `M` is the number of months of reporting-period data. The polynomial replaces the ASHRAE 1.26 factor. BPA synthetic analyses used reporting lengths of 30, 60, 90, 180, and 365 days. The same report also discusses a 24-month reporting period for one real-data set. The public sources reviewed here do not state a hard maximum of 12, and they do not define `M` as distinct calendar-month labels.

Daily polynomial values:

| M | aM²+bM+c |
|---|---|
| 1 | 1.03797 |
| 2 | 1.07260 |
| 12 | 1.39250 |
| 24 | 1.71302 |
| 31 | 1.86807 |
| 180 | -0.41014 |

The polynomial becoming negative at large `M` is evidence that unrestricted extrapolation is unsafe. The supported reporting-period range is not stated in the OpenDSM code or in the CalTRACK methods text reviewed here.

`len(index.to_period("M").unique())` would raise the 12-month ceiling. It would still give `M=1` for 31 days in January and `M=2` for 15 January–14 February. `days/30` would give about 1.03 for both 31-day windows. An explicit `min(M, 12)` would keep a 12-month cap. Those choices are not equivalent. The intended definition is not established.

### Proposed maintainer question

```
How should M be defined for daily and billing savings uncertainty, and over what reporting-period range are the Sun and Baltazar polynomials valid? Counting distinct year-months removes the 12-month ceiling and still depends on calendar alignment.
```

---

# Known limitations

- No pull request, issue comment, or maintainer contact was made.
- No commit was created, so no DCO `Signed-off-by` line exists. The OpenDSM contributor must sign before submission.
- climakitae has no DCO requirement in the operative guide. The README still requires tagging two maintainers. No official two-person maintainer list was found.
- OpenDSM `black --check` fails on the changed files and on the same upstream files. The patches do not reformat those files. The contributing guide names `docker-compose run --rm blacken`; current CI runs tox. Neither full check was run here.
- climakitae `isort` was not available in the local virtualenv.
- Full OpenDSM and climakitae suites were not run. The targeted suites listed above were run.
- Notebook checks required by the climakitae PR template were not run.
- #661 does not change the numeric definition to residual R-squared. Callers that treat `r_squared` as residual R-squared will still see squared correlation.
- #665 does not resolve the estimator switch between equal and unequal weights.
- #663 and #662 have no proposed code change.
- PR #652 is not treated as operative.
- Threshold units are omitted from the #777 return-value path.

# Independent audit

A ChatGPT audit of the first packet returned pass with fixes. The blocking items were mixed-unit threshold metadata, unqualified R² equivalence, unsupported coverage checkboxes, and unauthorized local commits that combined the OpenDSM patches. Those items were corrected: threshold units are omitted, the R² docstring is qualified, PR coverage boxes are unchecked, and the working copies were restored to uncommitted independent patches on the upstream SHAs.

A second ChatGPT audit of the revised packet returned pass with fixes. It confirmed the six prior blocking items were resolved and reran 222 targeted tests, all passing. Remaining packet fixes were applied: the residual R² claim now notes `nse` denominator safeguards, the OLS equivalence is limited to non-constant in-sample fits with an intercept, and the stale `uv.lock` limitation was removed. No implementation change was required after the second audit.
