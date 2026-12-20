# Agent 9 independent review packet

Checked 20 December 2026. Nothing was published, pushed, opened as an issue or pull request, or signed. Local working copies:

- climakitae: `/Users/thomas/Desktop/ai-governance-initiative/execution/agent-9-california-eval/climakitae` at `ce9a15ed0f19c18ec26bed2e0b031cfb000229d0`
- OpenDSM: `/Users/thomas/Desktop/ai-governance-initiative/execution/agent-9-california-eval/opendsm` at `55c4da5f5f8ce664c0d365d5834017b53cd68574`

Observed facts and estimates are labeled separately.

## Strongest contributions that remain unclaimed

1. OpenDSM mathematical correctness patches for #661 (documentation only), #662, #663, and #665.
2. climakitae #777 metadata for `one_in_x`. This is smaller and less scientific than the OpenDSM work.

Do not submit:

- climakitae #837, #826, #842: assigned, sensitive, or already in maintainer triage.
- climakitae #843: open PR #844 by kadnaoui already implements exact source/member matching.
- OpenDSM #666: open PR #673 by steps-re already keeps clustering settings unchanged.

## Government relationship

### climakitae / Cal-Adapt Analytics Engine

Observed: CEC final report CEC-500-2026-035 (December 2026, agreement EPC-20-007) states that the Analytics Engine project created the climakitae Python package. Recipient: Eagle Rock Analytics. Follow-on CEC agreement EPC-23-024 is listed as active, 2024-05-01 to 2028-03-31, $3.5M award. The GitHub repository is `cal-adapt/climakitae`, not a CEC-owned repository. License BSD-3-Clause. No CLA found. README asks contributors to tag at least two maintainers.

### OpenDSM

Observed: OpenDSM is an LF Energy project, Apache-2.0, DCO sign-off required, no CLA. `MAINTAINERS.md` states OpenEEmeter was created in 2014 by Phil Ngo, later incubated at Recurve, and that development was funded partially by California Energy Commission grants. The CalTRACK history page records CPUC decision D.12-05-015 as the origin of the CalTRACK process and states that OpenEEmeter development was funded in part by the CEC. OpenDSM is not owned by CPUC or CEC.

## Issue qualification

| Repo | Issue | Status on 2026-12-20 | Decision |
| --- | --- | --- | --- |
| climakitae | #837 leap-year persistence XMY timestamps | Open, unassigned. External PR #840 closed by neilSchroeder: sensitive product, internal triage. | Do not patch |
| climakitae | #777 `one_in_x` attributes | Open, unassigned, enhancement | Patch prepared |
| climakitae | #826 GWL month sorting | Assigned to claalmve; draft PR #839 | Do not duplicate |
| climakitae | #841 TMY wind direction | Open, unassigned. Needs catalog/data stores and published-file regeneration | Not a small local code patch |
| climakitae | #842 TMY leap-day drop | Assigned to acordonez and nicolejkeeney; maintainers will handle with #837 | Do not patch |
| climakitae | #843 substring simulation match | Open; PR #844 opened 2026-12-19 | Do not duplicate |
| OpenDSM | #661 squared correlation named R² | Open, unassigned | Document; do not change the number |
| OpenDSM | #662 savings-uncertainty month count | Open, unassigned | Patch prepared |
| OpenDSM | #663 prediction-interval factor | Open, unassigned | Patch prepared |
| OpenDSM | #664 `safe_divide` negative denominator | Open. Existing test and changelog treat negative observed mean as NaN | Do not patch without a methodology decision |
| OpenDSM | #665 weighted std estimator / mutation | Open, unassigned | Patch prepared |
| OpenDSM | #666 clustering settings mutation | Open; PR #673 opened 2026-12-08 | Do not duplicate |
| OpenDSM | #667 robust Yeo-Johnson bias | Open, unassigned. Reproduced; cause not isolated | No patch |
| OpenDSM | #669 small comparison group error type | Open. API classification, not math | No patch |

## Contribution 1 — OpenDSM #663 prediction-interval factor

**Problem.** `unc_factor(..., interval="PI")` returned `t * (1 + 1/sqrt(n))`. The daily model uses this factor for `f_unc` and coefficient uncertainty. The interval was wider than a standard prediction interval at every `n`.

**Reproduction on upstream.** At alpha=0.05: n=10 gave 2.9775 versus 2.3726; n=365 gave 2.0694 versus 1.9692.

**Math.** For one new observation, Var(new - mean_hat) = sigma^2 (1 + 1/n), so the half-width is `t * s * sqrt(1 + 1/n)`. Adding the two standard deviations linearly is not a prediction interval. The CI factor `t/sqrt(n)` was already correct.

**Patch.** Return `t_stat(alpha, n-1) * sqrt(1 + 1/n)`. Daily-model fixture `f_unc` changes from 2.1556496051287013 to 1.5465469573678254.

**Tests.** `tests/common/stats/test_basic_stats.py::test_unc_factor` and `tests/eemeter/daily_model/test_optimize_results.py` pass.

**Risk.** Reported daily-model uncertainty becomes smaller. If the linear sum was a deliberate conservative choice, maintainers may want a docstring rather than a formula change. No such statement exists in the current docstring.

**PR title.** Use the standard prediction-interval factor in `unc_factor`

**PR body.**

```
Fixes #663.

`unc_factor(..., interval="PI")` added the residual standard deviation and the standard error of the mean linearly. For one new observation those variances add, so the factor is `t * sqrt(1 + 1/n)`. The daily model uses this factor for prediction uncertainty.

The confidence-interval factor is unchanged. Tests now compare the PI factor with `scipy.stats.t`.
```

## Contribution 2 — OpenDSM #665 weighted standard deviation

**Problem.** Equal weights used population `np.std` (`ddof=0`). Unequal weights used a sample correction `(1 - 1/n)` and normalized the caller's weight array in place. A 1e-4 change in one weight moved the result from 1.4142 to 1.5812.

**Math.** Unweighted `fast_std` already uses the population estimator. The matching weighted formula is `sqrt(sum w_i (x_i - mean)^2)` after weights sum to 1. The reliability correction for unequal weights is `1 - sum(w^2)`, not `1 - 1/n`. This patch keeps the population estimator on both paths so the discontinuity disappears. An alternative would keep a sample estimator on both paths.

**Callers.** Daily-model regularization and comparison-group model correction. Model-correction point estimates are unchanged. Weighted uncertainty snapshots fall by about 8-10%.

**Tests.** New tests cover population equality, non-mutation, and nearly equal weights. `tests/comparison_groups/savings/test_model_correction.py` snapshots updated. 145 affected tests passed.

**Risk.** Any downstream consumer of weighted `fast_std` will see smaller standard deviations. The existing test `test_weighted_std_applies_sample_size_correction` previously locked the sample correction.

**PR title.** Use one population standard-deviation estimator in `fast_std`

## Contribution 3 — OpenDSM #662 savings-uncertainty month count

**Problem.** Daily and billing `total_savings_uncertainty` set `M = len(index.month.unique())`. That is calendar month-of-year, so `M` cannot exceed 12 and depends on alignment. A 730-day period received the same `M=12` as a 365-day period.

**CalTRACK text.** CalTRACK 2.0/2.1: "`M` is the number of months in the reporting period." The methods document does not define whether `M` is an integer year-month count or `days/30`. Historical eemeter used `post_obs/30.0` for daily data. CAMBER documents `reporting days / 30`.

**Patch choice.** `len(index.to_period("M").unique())`. This matches the issue's first suggested fix and the phrase "number of months." It still makes a 31-day January period `M=1` and a 31-day 15 Jan-14 Feb period `M=2`. A days/30 definition would make both about 1.03.

**Reproduction after patch.** 31 days from 2021-01-01: M=1, unc=18.80. 31 days from 2021-01-15: M=2, unc=19.43. 365 days: M=12, unc=86.54. 730 days: M=24, unc=150.55.

**Risk.** This is the least uniquely determined of the four OpenDSM patches. Maintainers may prefer `days/30` or an explicit cap at 12.

**PR title.** Count reporting-period months by year-month in savings uncertainty

## Contribution 4 — OpenDSM #661 r_squared definition

**Intended definition.** Do not replace the number. Evidence:

- Historical OpenEEmeter `_compute_r_squared` is squared Pearson correlation.
- Existing tests lock `r_squared == pearson_r**2`.
- CalTRACK 2.0 model selection defines adjusted R² as `1 - (SS_res/df_e)/(SS_tot/df_t)`.
- Daily-model selection named `r_squared` already uses residual `1 - loss/TSS`.
- `BaselineMetrics.nse` already reports residual `1 - SSE/SST`.
- Sufficiency checks do not use `BaselineMetrics.r_squared`.

**Reproduction.** Predicted = 2*observed - 5: `r_squared=1.0`, `nse=-7.414`.

**Patch.** Documentation only. Numeric value unchanged. Regression test records that squared correlation can be 1 while `nse` is negative.

**PR title.** Document `BaselineMetrics.r_squared` as squared Pearson correlation

## Contribution 5 — climakitae #777 one-in-x attributes

**Problem.** The `one_in_x` coordinate on extreme-event results had no descriptive attributes, so returned objects were harder to interpret.

**Patch.** When `return_periods` is set, `one_in_x` gets `long_name=return period`, a description, and `units=year`. When `return_values` is set, it gets `long_name=return value` and a description.

**Tests.** Helper tests for return-period and return-value result datasets pass. Full one-in-x file: 10 helper tests passed in the earlier run; later exact helper tests passed.

**PR title.** Add descriptive attributes to the one_in_x coordinate

**Review tagging.** Tag at least two maintainers. Observed maintainers from recent activity: neilSchroeder, nicolejkeeney, acordonez, vdmachuca, claalmve, bethem.

## Local diffs

- Proposed OpenDSM: `deliverables/opendsm-proposed.diff`
- Full OpenDSM working copy, including unsubmitted #666 verification: `deliverables/opendsm-local.diff`
- climakitae #777: `deliverables/climakitae-777.diff`
- Unsubmitted climakitae #843 verification: `deliverables/climakitae-843-already-claimed.diff`
- Unsubmitted OpenDSM #666 verification: `deliverables/opendsm-666-already-claimed.diff`

## Test results

OpenDSM, Python 3.13.14:

```
pytest -n0 --no-cov tests/common/stats/test_basic_stats.py tests/common/test_metrics.py tests/comparison_groups/cg_clustering/test_create_comparison_groups.py tests/comparison_groups/savings/test_model_correction.py tests/eemeter/daily_model/test_optimize_results.py
145 passed
```

climakitae, Python 3.12.13:

```
pytest tests/explore/test_simulation_matching.py  -> 3 passed
pytest tests/new_core/processors/test_metric_one_in_x.py plus TMY non-advanced -> 105 passed, 20 deselected
exact helper tests for one_in_x attributes -> passed
```

The full OpenDSM suite and full climakitae advanced suite were not run. Local climakitae import required `xsdba==0.7.0` and binary wheels for netcdf4/rasterio.

## Acceptance evidence

Observed, climakitae:

- vicford PR #791, author_association CONTRIBUTOR, created 2026-06-25 18:32 UTC, merged 20:08 UTC the same day (~1.6 h).
- vicford PR #779, created 2026-06-08, merged 2026-06-09 (~23 h).
- vicford PR #665, created 2025-10-30, merged 2025-11-03 (~4 days).
- wkrantz PR #655, CONTRIBUTOR, created 2025-10-10, merged 2025-11-06 (~27 days).
- External PR #840 by kadnaoui (association NONE) was closed without merge because the product was judged sensitive.
- Releases: v1.7.0 on 2026-12-16, same day as HEAD merge; v1.6.0 on 2026-10-30. Maintainer guide: release about every two months.

Observed, OpenDSM:

- 2026 merged PRs in the latest closed list are travis-recurve, brian-recurve, or dependabot.
- Last clearly external merged PR found: emmanuel-ferdman #551, created 2025-06-02, first maintainer comment the same day, merged 2025-06-04 (~2 days). Association CONTRIBUTOR.
- ssuffian is a TSC member, so those merges are not external-acceptance evidence.
- Open external PRs still waiting: #673 (2026-12-08), #670 (2026-12-01), #660 (2026-11-07).
- travis-recurve on #664, 2026-11-19: review backlog; a PR is welcome but may take quite some time.
- Latest release v1.2.7 on 2026-02-11. Master has moved since then without a new numbered release.

Estimate, not observed: a new external OpenDSM mathematical PR in December 2026 may wait weeks or longer. A small climakitae metadata PR has a better chance of review within days or weeks, based on 2025-2026 contributor merges, unless maintainers treat it as low priority.

## Policies

climakitae: contributing guide at docs; black and isort; NumPy docstrings; new features in `new_core`. No AI-use policy found. No CLA found.

OpenDSM: CONTRIBUTING.md on master still claims 100% coverage and requires DCO. PR #652, which would add an AI-tool policy allowing AI use without disclosure, is still open and unmerged. No project-specific AI policy is in the current master guide.

## Task C screening

| Repository | Observed state | External contribution opportunity |
| --- | --- | --- |
| california-energy-commission/MIDAS | Pushed 2026-12-03. 4 open issues, including live-API bugs. Last merged PR #7 by sdattri in ~40 s. No license SPDX. | Documentation/API repo, not a scientific evaluation library. External PR #1 was closed unmerged. |
| CBECC-software/cbecc | Pushed 2026-10-19. 3 stale issues. No PRs returned. | No observed PR workflow. |
| california-energy-commission/CBECC | Pushed 2026-12-17. Issues disabled. | No issue/PR path. |
| cdphmodeling/CalCORVID | Last push 2024-09-05. 0 issues. | Inactive. |
| StateOfCalifornia/CalCAT | Last push 2024-01-23. Open issues are stale COVID items. Last merges in 2020. | Inactive. |
| LBNL-ETA/QUOP | Last push 2023-11-02. | Inactive. |

No additional California government-backed scientific or AI evaluation repository with an active external-merge path was found beyond climakitae and OpenDSM.

## Unresolved assumptions

- Whether OpenDSM maintainers want residual R² under the name `r_squared`, or only a documentation correction.
- Whether CalTRACK `M` should be year-month count, `days/30`, or capped at 12.
- Whether the old linear PI factor was intentionally conservative.
- Whether weighted `fast_std` should stay population or become sample on both paths.
- Whether #664's NaN for negative means is intended for exporting meters.
- Which of the three documented Yeo-Johnson deviations causes the #667 bias.
- Whether climakitae will accept an external #777 PR while leap-year climate-profile bugs are in internal triage.
