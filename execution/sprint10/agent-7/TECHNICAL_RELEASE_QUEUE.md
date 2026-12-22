# Technical release queue

December 20, 2026. Nothing in this file is authorized for external submission. Do not publish, push, fork publicly, post comments, open issues or pull requests, contact maintainers, sign a CLA, or add a DCO certification from this packet.

This is the final technical preparation queue. It is not a research report. ChatGPT already has the December 20 review packets from Agents 4, 5, 8, and 9.

## Recheck immediately before this queue

Checked December 20, 2026, with read-only GitHub requests.

| Item | Result |
| --- | --- |
| GTFS Validator `master` | `11307a562a63ec6bf28041a81e44496347bd49a5` |
| GTFS #1775 | open, no assignee, no competing open pull request |
| GTFS #1637 | open, `status: Needs discussion`, one comment |
| GTFS #1960 | open; mackenziereading19 still offers to implement the two-stage workflow |
| DWR `main` | `eb8eeca9e59103234e035efb4f6980c2096902fa` |
| DWR #92 | open, 0 comments, 0 open pull requests |
| Benefits recommender `main` | `8f52fc34c33eef6a6e38114a4dc5b1195054953f` |
| Benefits recommender open issues and pull requests | none |
| Engaged California `main` | `40fb7b759f0a56c21c1ce8a924c74a2377838a11` |
| Engaged California open issues | 198, 180, 100, 15; none asks the demographic-count question below |
| climakitae `main` | `ce9a15ed0f19c18ec26bed2e0b031cfb000229d0` |
| climakitae #777 | open, 0 comments, no competing open pull request |
| OpenDSM `master` | `55c4da5f5f8ce664c0d365d5834017b53cd68574` |
| OpenDSM #661, #662, #663, #665 | each open, 0 comments, no competing open pull request |
| OpenDSM PR #652 | still open, not merged, `merged_at` null |
| Cal-ITP Benefits `main` | `d462d9491f031ee74e95c202177bdfd36163c0a0` |
| Cal-ITP #4395 | open; Scotchester's hold comment is still the only comment |

OpenDSM PR #652 remains a proposed contribution-policy change. It is not operative. The operative OpenDSM rules are `master` `CONTRIBUTING.md` and the current pull-request template, including DCO sign-off.

## Wording changes

Supplied public-facing wording is used as given, except these identified changes:

1. GTFS #1775 pull-request body. Added one paragraph because the corrected implementation reports unavailable `summary.unparsableFiles` metadata separately from an empty file list. The supplied sentences are otherwise unchanged.
2. OpenDSM #662 comment. Kept the supplied sentences and appended the verified eemeter 3.1.1 source link and the relevant code, because this assignment requires that verification in the final comment.
3. Benefits recommender, climakitae #777, OpenDSM #661, and OpenDSM #665 titles and descriptions are the supplied text. Test commands and results are recorded after those descriptions. They are not inserted into the supplied paragraphs.

---

# Proposed pull requests

## 1. GTFS Validator #1775

**Status:** prepared locally. Not opened.

**One-sentence explanation:** The validator can name the files that had unparsable rows, and the acceptance-test summary lists those files by feed without treating a missing report field as proof that every feed parsed.

**Upstream:** `MobilityData/gtfs-validator` `11307a562a63ec6bf28041a81e44496347bd49a5`

**Local patch hash:** `bad4e08c62e2305a48909a304593b8917342000a720a13d5f9b49d110d869540`

**Previously reviewed patch:** `execution/agent-8-caltrans-gtfs/patches/1775-unparsable-rows.patch`, SHA-256 `663fc6e688af886f4841ab2bb3366aea4585bb935fc6ecffdaf6e042a2fd03d8`. That patch was modified in this assignment.

**Working tree:** `/tmp/gtfs-agent8/gtfs-validator`, uncommitted, based on the upstream commit above.

### Correction made

Agent 8's collector treated a missing, unreadable, or malformed `summary.unparsableFiles` value as an empty list. The acceptance summary then said `No feeds had unparsable rows.` That sentence claimed every feed had been evaluated.

The corrected collector keeps an empty `unparsableFiles` array as confirmed absence. A missing report, missing summary, non-array field, non-string array entry, or unreadable JSON is recorded in `unavailableFeeds`. The summary says the metadata was unavailable. It does not say that no feeds had unparsable rows.

`ValidationReport.fromPath` was reviewed and not reused. `ValidationReportDeserializer` reads notices and a few summary timing fields, and it ignores `summary.unparsableFiles`. Reusing that abstraction would require changing the shared report model. The collector still reads only the summary field.

Checks covered by the rerun:

- malformed JSON and a non-array `unparsableFiles` value are unavailable
- an empty array is omitted from the feed list and can still produce `No feeds had unparsable rows.`
- duplicate filenames and a repeated `sourceId` are deduplicated
- existing acceptance goldens now record unavailable metadata, because those fixture reports have no `summary.unparsableFiles`
- a generated comment with 400 feeds that have unparsable rows and 400 feeds with unavailable metadata stayed under GitHub's 65,536-character comment limit

Existing consumers: Cal-ITP's validator hook reads `notices`. Extra JSON fields are ignored by consumers that bind only known fields. A consumer that requires an exact acceptance-report schema will see the new `unparsableRows` object.

### Title

```
feat: report unparsable rows by file in acceptance tests
```

### Description

```
Closes #1775.

Adds the filenames of tables with UNPARSABLE_ROWS status to report.json, then groups them by feed in acceptance_report.json and the acceptance-test PR summary.

Uses table status rather than truncated notice samples. Existing validation notices are unchanged.

If a latest report is missing summary.unparsableFiles, or that metadata cannot be read, the acceptance summary says the metadata was unavailable. It does not treat that feed as having no unparsable rows.

Tests: ./gradlew test spotlessCheck
```

The fourth paragraph is the only addition to the supplied description.

### Tests

```
JAVA_HOME=/tmp/ws-c/jdk/jdk-17.0.21.1+2/Contents/Home ./gradlew test spotlessCheck
```

Result on December 20, 2026, after the correction: `BUILD SUCCESSFUL in 20s`. JUnit XML: 1,358 tests, 0 failures, 0 errors, 0 skipped. `spotlessCheck` passed.

### Remaining limitations

- The full Mobility Database acceptance workflow was not run.
- Local acceptance comparison previously used two feeds. That earlier run is not a full workflow result.
- Out-of-memory sources stay excluded, matching the existing acceptance-test rule.
- HTML report output is unchanged.
- `summary.unparsableFiles` is omitted when feed metadata was not available, because Gson omits nulls. A missing key means unknown, not an empty list.
- A merge to validator `master` does not change current California monthly reports while Cal-ITP still pins validator 8.0.1.

### Contribution requirements

- Issue #1775 already exists.
- Contributors are asked to share intent on MobilityData Slack `#gtfs-validators`. Do not contact Slack from this packet.
- Pull-request titles must use a Conventional Commit prefix.
- Google Java Style. Local check used here: `./gradlew test spotlessCheck`.
- At least one core developer must approve.
- CLA is required. CLAassistant asks contributors to sign. CLA text: https://gist.github.com/barbeau/c4c2b76c40d08db13b6a58bf52666e86. Do not sign from this packet.
- No published AI-assisted contribution policy was found in `docs/CONTRIBUTING.md` or the pull-request template.
- No DCO requirement was recorded for this repository.

### Commands after explicit authorization

Do not run these now.

```bash
# From a clone of MobilityData/gtfs-validator at 11307a562a63ec6bf28041a81e44496347bd49a5
git checkout -b feat/1775-unparsable-rows
git apply /path/to/1775.diff
git add -A
git commit -m "$(cat <<'EOF'
feat: report unparsable rows by file in acceptance tests

EOF
)"
git push -u <your-fork> HEAD
gh pr create --repo MobilityData/gtfs-validator --title "feat: report unparsable rows by file in acceptance tests" --body "$(cat <<'EOF'
Closes #1775.

Adds the filenames of tables with UNPARSABLE_ROWS status to report.json, then groups them by feed in acceptance_report.json and the acceptance-test PR summary.

Uses table status rather than truncated notice samples. Existing validation notices are unchanged.

If a latest report is missing summary.unparsableFiles, or that metadata cannot be read, the acceptance summary says the metadata was unavailable. It does not treat that feed as having no unparsable rows.

Tests: ./gradlew test spotlessCheck
EOF
)"
```

The contributor must sign the CLA if CLAassistant asks. This packet does not sign it.

---

## 2. California Benefits Recommender

**Status:** prepared locally. Not opened.

**One-sentence explanation:** When the recommender shows English text because the requested translation is missing, the HTML now marks that heading and card text as English so a screen reader does not treat it as the requested language.

**Upstream:** `cagov/benefits-recommender` `8f52fc34c33eef6a6e38114a4dc5b1195054953f`

**Local patch hash:** `87257ab59ef57106125c440dee78bb12c59fa9005051381d05f1671f293e61c9`

**Previously reviewed patch:** `execution/sprint10/agent-5/benefits-recommender/PATCH.diff`, SHA-256 `175443a37922be1df47fc9812a98ace8a4681b190185154f554787b08efc6b1d`. That patch was narrowed in this assignment. Agent 5's earlier local commit `88e602f` remains on local `main` and is not the release patch.

**Working tree:** `execution/sprint10/agent-5/work/benefits-recommender`, branch `release/fallback-language`, uncommitted, based on the upstream commit above.

### Narrowing

Kept recommendation selection and requested-then-English fallback. The patch records the catalog language of the displayed heading, lead, and catalyst, and sets `lang` on those elements.

Removed, because no existing consumer requires them:

- `experimentNameLanguage`
- `taglineLanguage` — the tagline is returned in JSON and is not rendered in the HTML templates
- `urlLanguage` — a URL is not treated as evidence of the destination page's language
- mixed `contentLanguage`
- visible language-note labels and `.language-note` styling

Existing `language`, lead, catalyst, URL, icon, and analytics behavior are unchanged. Click markup still keeps the catalyst text inside the anchor.

### Title

```
Set the correct language for fallback benefit text
```

### Body

```
When a requested translation is unavailable, the recommender can display English text without identifying that text's language in the HTML.

This change records the catalog language of the selected text and adds lang attributes to the heading and card text. Recommendation selection, fallback behavior, URLs, and existing analytics remain unchanged.
```

### Tests actually run

```
npm run test:language
```

Result on December 20, 2026: 9 passed, 0 failed.

```
npm run widget:build
```

Result: esbuild wrote `widget/dist/cagov-benefits-recs.js`, 2.2kb. The widget source was not modified. `dist` is gitignored.

`npm run api:test` was not run. No production deployment was made. No live analytics beacon was sent. The production API was not called in this assignment.

### Contribution requirements

- MIT license.
- No `CONTRIBUTING` file, code of conduct, issue template, or pull-request template.
- The README asks departments to talk to the team before embedding the widget. It does not describe an outside contribution process.
- No AI-use restriction was found in this repository.
- Pull-request CI posts a preview URL and does not run these tests.
- No CLA or DCO requirement was found.

### Commands after explicit authorization

Do not run these now.

```bash
cd execution/sprint10/agent-5/work/benefits-recommender
git checkout release/fallback-language
git add package.json src/http/get-benefits/index.js src/shared/links.js src/shared/snippets.js src/shared/templates.js tests/language-fallback.test.js
git commit -m "$(cat <<'EOF'
Set the correct language for fallback benefit text

EOF
)"
git push -u <your-fork> HEAD
gh pr create --repo cagov/benefits-recommender --title "Set the correct language for fallback benefit text" --body "$(cat <<'EOF'
When a requested translation is unavailable, the recommender can display English text without identifying that text's language in the HTML.

This change records the catalog language of the selected text and adds lang attributes to the heading and card text. Recommendation selection, fallback behavior, URLs, and existing analytics remain unchanged.

Tests: npm run test:language
Widget build: npm run widget:build
EOF
)"
```

---

## 3. Cal-Adapt climakitae #777

**Status:** unchanged from Agent 9's latest implementation. Not opened.

**One-sentence explanation:** The `one_in_x` coordinate now says whether its values are return periods in years or return-value thresholds, so the two calculation modes are not labeled as the same thing.

**Upstream:** `cal-adapt/climakitae` `ce9a15ed0f19c18ec26bed2e0b031cfb000229d0`

**Local patch hash:** `d155fd2eff83c3381e41867f7b71aa5b85db0d1031ecfac284d75bbc200778ca`

**Previously reviewed file:** `execution/agent-9-california-eval/deliverables/climakitae-777.diff`, same SHA-256. The working-tree diff matches that file. The complete diff is not repeated here.

**Working tree:** `execution/agent-9-california-eval/climakitae`, uncommitted, based on the upstream commit above.

Return periods are labeled in years. Return-value thresholds are not labeled as years, and threshold units are omitted.

### Title

```
Add descriptive attributes to the one_in_x coordinate
```

### Description

```
Closes #777.

Adds long_name and description to the one_in_x coordinate, distinguishing return periods from return-value thresholds. Return periods are labeled in years.

Adds regression coverage for both calculation modes.
```

### Tests

Previously completed by Agent 9, and preserved here because this assignment did not change the patch:

```
.venv/bin/python -m pytest tests/new_core/processors/test_metric_one_in_x.py -q --no-header --tb=line
```

Result recorded by Agent 9: `91 passed, 25 warnings in 39.73s`. Those 91 tests were not rerun in this assignment.

Additional checks run in this assignment:

- `uvx isort --check-only` on the two changed files. `tests/new_core/processors/test_metric_one_in_x.py` passed. `climakitae/new_core/processors/metric_calc.py` failed. The same isort diff is already present on the upstream copy of that file. The patch does not change imports. The file was not reformatted.
- `.venv/bin/black --check` on the two changed files: both unchanged.

Not run: the default pull-request suite `uv run python -m pytest -n auto -m "not advanced"`, notebook checks, and `isort climakitae/ tests/` across the repository. `uv run isort` could not start because the project environment failed to rebuild `netcdf4`.

### Maintainers to tag

The README says to tag at least two project maintainers. There is no CODEOWNERS file, and collaborator permissions are not visible without push access. These two GitHub accounts are the maintainers to tag, based on merge and review records checked on December 20, 2026:

- `neilSchroeder` — GitHub association `COLLABORATOR`; merged pull requests #834, #832, #829, and #825.
- `claalmve` — GitHub association `COLLABORATOR`; approved pull request #834.

`bethem` merged #831 and has association `CONTRIBUTOR`. `acordonez` approved #834 and has association `CONTRIBUTOR`. Those two are not used as the required pair.

### Contribution requirements

- Use `uv`. CI requires `black climakitae/ tests/` and `isort climakitae/ tests/`.
- NumPy-style docstrings on public symbols.
- README: tag at least two project maintainers.
- No CLA, DCO, or AI-tool policy was found in the contributing guide, pull-request template, or README.
- License: BSD-3-Clause.

### Commands after explicit authorization

Do not run these now.

```bash
cd execution/agent-9-california-eval/climakitae
git checkout -b feature/777-one-in-x-attrs
git add climakitae/new_core/processors/metric_calc.py tests/new_core/processors/test_metric_one_in_x.py
git commit -m "$(cat <<'EOF'
Add descriptive attributes to the one_in_x coordinate

EOF
)"
git push -u <your-fork> HEAD
gh pr create --repo cal-adapt/climakitae --title "Add descriptive attributes to the one_in_x coordinate" --body "$(cat <<'EOF'
Closes #777.

Adds long_name and description to the one_in_x coordinate, distinguishing return periods from return-value thresholds. Return periods are labeled in years.

Adds regression coverage for both calculation modes.
EOF
)"
gh pr edit --repo cal-adapt/climakitae <pr-number> --add-reviewer neilSchroeder,claalmve
```

---

## 4. OpenDSM #661

**Status:** prepared locally. Not opened.

**One-sentence explanation:** The documentation now says that `r_squared` is squared Pearson correlation, which can be 1 even when predictions are biased, and that residual evaluation is `nse`.

**Upstream:** `opendsm/opendsm` `55c4da5f5f8ce664c0d365d5834017b53cd68574`

**Local patch hash:** `f3069038459a682566377d715a525633f000cf43029c43f443958fbf0e767270`

**Previously reviewed patch:** `execution/agent-9-california-eval/deliverables/opendsm-661.diff`, SHA-256 `cda7813941fa7e81d21ab3708810cf9c192eb104dcf4378ee0079b2d9b484fd5`. The docstrings were shortened in this assignment. Numerical behavior is unchanged. The regression example is unchanged.

**Working tree:** `/tmp/opendsm-661-release`, uncommitted, based on the upstream commit above. This worktree contains only the #661 change.

### Title

```
Document r_squared as squared Pearson correlation
```

### Description

```
Addresses #661.

Clarifies that r_squared is squared Pearson correlation rather than residual 1 - SSE/SST, and that r_squared_adj adjusts the same correlation-based quantity. BaselineMetrics.nse remains available for residual-based evaluation.

Adds a regression example showing that a biased affine prediction can have squared correlation of 1. Numerical behavior is unchanged.
```

### Tests

```
.venv/bin/python -m pytest tests/common/test_metrics.py -q --no-header --tb=short
```

Result: `32 passed in 6.46s`

```
.venv/bin/python -m pytest tests/eemeter/hourly_caltrack/test_caltrack_hourly.py -q --no-header --tb=line
```

Result: `15 passed in 10.19s`

Changelog entry under `Development`:

```
* Documentation (`common/metrics`, `eemeter/models/hourly_caltrack/metrics`): `r_squared` is documented as squared Pearson correlation, and `r_squared_adj` as the adjustment of that value. Residual `1 - SSE/SST` remains available as `BaselineMetrics.nse`. The numeric values are unchanged.
```

The permanent `r_squared` and `r_squared_adj` docstrings no longer say that the numeric value is unchanged, and they no longer mention daily-model selection or CalTRACK residual definitions.

Not verified: full test suite, `tox -e coverage`, `docker-compose run --rm blacken`, and repository-wide formatting. Agent 9 recorded that `black --check` fails on these files and on the same upstream files. That formatting check was not rerun here.

### Contribution requirements

- Pull request against `master` from a `fix/` or `feature/` branch.
- Changelog bullet under `Development`.
- Google-style docstrings.
- DCO 1.1. The pull-request template requires `Signed-off-by` on every commit. The contributor must add that line. This packet does not sign.
- GitHub reports `web_commit_signoff_required`: true.
- PR #652 is not merged and is not operative.
- License: Apache-2.0.

### Commands after explicit authorization

Do not run these now. The contributor must add the DCO sign-off. These commands do not add it.

```bash
cd /tmp/opendsm-661-release
git checkout -b fix/661-r-squared-docs
git add CHANGELOG.md opendsm/common/metrics.py opendsm/eemeter/models/hourly_caltrack/metrics.py tests/common/test_metrics.py
git commit -m "$(cat <<'EOF'
Document r_squared as squared Pearson correlation

EOF
)"
# Contributor adds Signed-off-by before push. Do not treat the commit above as signed.
git push -u <your-fork> HEAD
gh pr create --repo opendsm/opendsm --title "Document r_squared as squared Pearson correlation" --body "$(cat <<'EOF'
Addresses #661.

Clarifies that r_squared is squared Pearson correlation rather than residual 1 - SSE/SST, and that r_squared_adj adjusts the same correlation-based quantity. BaselineMetrics.nse remains available for residual-based evaluation.

Adds a regression example showing that a biased affine prediction can have squared correlation of 1. Numerical behavior is unchanged.

Tests:
.venv/bin/python -m pytest tests/common/test_metrics.py -q --no-header --tb=short
32 passed in 6.46s
.venv/bin/python -m pytest tests/eemeter/hourly_caltrack/test_caltrack_hourly.py -q --no-header --tb=line
15 passed in 10.19s
EOF
)"
```

---

## 5. OpenDSM #665

**Status:** unchanged mutation-only patch. Not opened.

**One-sentence explanation:** `weighted_std` now divides a copy of the weights, so calling it no longer changes the caller's weight array.

**Upstream:** `opendsm/opendsm` `55c4da5f5f8ce664c0d365d5834017b53cd68574`

**Local patch hash:** `2fbb5ddb2aa4c24513ba07f85d49f681796fd3400f5933f4bde7092ec9fc8c40`

**Previously reviewed file:** `execution/agent-9-california-eval/deliverables/opendsm-665.diff`, same SHA-256. An independent worktree at `/tmp/opendsm-665-release` reproduces that diff. The complete diff is not repeated here.

The patch keeps `w = w / w_sum`. It does not change the estimator or the sample-size correction. Both regression tests and the changelog entry are preserved.

### Title

```
Stop weighted_std from mutating caller weights
```

### Description

```
Addresses the in-place normalization problem reported in #665.

Normalizes weights without modifying the caller's array. The existing weighted standard-deviation formula and estimator selection are unchanged.

Adds regression tests for weighted_std and fast_std.
```

The description does not use a closing keyword. The separate estimator issue in #665 remains unresolved.

### Tests

Previously completed by Agent 9. Not rerun in this assignment, because the patch was not modified:

```
.venv/bin/python -m pytest tests/common/stats/test_basic_stats.py tests/comparison_groups/savings/test_model_correction.py -q --no-header --tb=short
```

Result recorded by Agent 9: `84 passed in 4.79s`

Not verified here: full suite, coverage, and formatting.

### Contribution requirements

Same operative OpenDSM requirements as #661, including DCO sign-off by the contributor. PR #652 is not operative.

### Commands after explicit authorization

Do not run these now. The contributor must add `Signed-off-by`.

```bash
cd /tmp/opendsm-665-release
git checkout -b fix/665-weighted-std-copy
git add CHANGELOG.md opendsm/common/stats/basic.py tests/common/stats/test_basic_stats.py
git commit -m "$(cat <<'EOF'
Stop weighted_std from mutating caller weights

EOF
)"
git push -u <your-fork> HEAD
gh pr create --repo opendsm/opendsm --title "Stop weighted_std from mutating caller weights" --body "$(cat <<'EOF'
Addresses the in-place normalization problem reported in #665.

Normalizes weights without modifying the caller's array. The existing weighted standard-deviation formula and estimator selection are unchanged.

Adds regression tests for weighted_std and fast_std.
EOF
)"
```

---

# Proposed maintainer communications

None of these have been posted.

## GTFS Validator #1637

**Status:** local patch preserved. Do not open a pull request.

**One-sentence explanation:** The same Los Angeles feed can get different expiration notices depending on the computer's time zone, and the local patch uses the agency's calendar date unless `--date` is set.

**Preserved patch:** `execution/agent-8-caltrans-gtfs/patches/1637-agency-timezone-date.patch`, SHA-256 `689456a417ff700528bf96c9bc14ee113561e16caead7eec5b1b94fa98eda8ee`. `git apply --check` against `11307a562a63ec6bf28041a81e44496347bd49a5` succeeded. The patch was not modified.

**Issue check on December 20, 2026:** #1637 is open. The only comment is bradyhunsaker, 2024-01-11: the remaining design question is what to do when the timezone is invalid, and whether to fall back to the system timezone. That question has not been answered. Before any eventual post, check again that the issue is still open and that the question is still unanswered.

**Eventual pull-request constraint:** existing programmatic callers of `setDateForValidation` must keep explicit date semantics. In the preserved patch, only the CLI `--date` path sets `dateForValidationExplicit` to true. The builder default is false, and `setDateForValidation` does not set the flag. A library caller that sets a date and does not use the CLI can therefore have that date replaced after `agency.txt` is loaded. That must be fixed before any pull request. The preserved patch was not changed in this assignment.

### Exact proposed comment

```
A local reproduction confirms that the same Los Angeles feed can receive different expiration notices depending on the JVM's time zone. A patch using the agency's calendar date resolves the discrepancy and preserves the explicit --date override.

Would falling back to the existing system time zone be appropriate when agency_timezone is missing, invalid, or inconsistent across agencies?
```

### Command after explicit authorization

Do not run this now. Recheck the issue first.

```bash
gh issue comment 1637 --repo MobilityData/gtfs-validator --body "$(cat <<'EOF'
A local reproduction confirms that the same Los Angeles feed can receive different expiration notices depending on the JVM's time zone. A patch using the agency's calendar date resolves the discrepancy and preserves the explicit --date override.

Would falling back to the existing system time zone be appropriate when agency_timezone is missing, invalid, or inconsistent across agencies?
EOF
)"
```

---

## DWR #92

**Status:** do not submit the current patch. Ask first.

**One-sentence explanation:** Clearing a point that failed more than one test currently makes the plot call that point a pass, and the proposed display change is not ready to submit because a manual flag and a clearance can disagree.

**Preserved patches, unmodified:**

- `execution/sprint10/agent-4/0001-dwr-issue-92-minimal.patch`, SHA-256 `9006fac0403b478be1c55dea88c3ebefc91c6e8012511cdb3e677705e10dfbfd`
- `execution/sprint10/agent-4/0003-dwr-issue-92-optional-export.patch`, SHA-256 `ab95c8b9c99fd3fadf64d82ffa4c9bcbec9eba5dca41943d0e353f0b95a68a6d`

The optional export extension is not part of a first submission. The intended precedence when both a manual flag and an override exist is not established.

**Issue check:** #92 is open, with 0 comments. `main` is still `eb8eeca`.

### Exact proposed comment

```
A local test on main (eb8eeca) shows that toggling a point with multiple automated failures stores an override and retains the original test results. However, the plot then displays the point as Pass.

A prototype adds a Clear flags action and displays cleared failures separately as Cleared by reviewer, with the original test names in the hover text. The existing CSV format is unchanged.

Would this behavior be useful? One remaining question is whether a manual flag should take precedence when both a manual flag and an override exist.

Six targeted tests passed. The two existing statistical-function test failures also occur on unmodified main.
```

### Command after explicit authorization

Do not run this now.

```bash
gh issue comment 92 --repo DWR-QA-Program/caldata-dsa-outlier-tool --body "$(cat <<'EOF'
A local test on main (eb8eeca) shows that toggling a point with multiple automated failures stores an override and retains the original test results. However, the plot then displays the point as Pass.

A prototype adds a Clear flags action and displays cleared failures separately as Cleared by reviewer, with the original test names in the hover text. The existing CSV format is unchanged.

Would this behavior be useful? One remaining question is whether a manual flag should take precedence when both a manual flag and an override exist.

Six targeted tests passed. The two existing statistical-function test failures also occur on unmodified main.
EOF
)"
```

DWR contribution notes: MIT license. No `CONTRIBUTING` file was found. No AI-use restriction was found. CI runs `uv run pre-commit run --all-files`.

---

## Engaged California demographic counts

**Status:** proposed new issue. Not opened. Population, vocabulary, and parser patches stay on hold.

**One-sentence explanation:** The candidate table drops people whose AI label is missing or unrecognized, and those people then disappear from the demographic counts even if they otherwise qualify.

**Upstream:** `cagov/caldata-engaged-california` `40fb7b759f0a56c21c1ce8a924c74a2377838a11`

### Exact proposed issue

Title:

```
Missing AI labels exclude candidates from demographic counts
```

Body:

```
In int_govocal_sortition_candidates.sql, the left join to AI response labels is followed by:

    where ai.ai_response_label in ('pos', 'neg', 'mix')

The preceding comment says unexpected labels are converted to mix, but the filter removes missing and unexpected labels before the coalesce can apply.

Since int_govocal_sortition_targets also uses this candidate table for demographic counts, respondents who otherwise meet the candidate criteria are excluded from those counts when their AI label is missing or unrecognized.

For example, with three otherwise eligible synthetic respondents:

- Age 18–24, label pos
- Age 45–64, label NULL
- Age 45–64, label unclear

Only the first respondent is retained.

Should respondents with missing or unrecognized labels remain in the demographic population, or is their exclusion intentional?

This example is synthetic; no warehouse data or published counts were checked.
```

### Command after explicit authorization

Do not run this now. Do not also open the held patches.

```bash
gh issue create --repo cagov/caldata-engaged-california --title "Missing AI labels exclude candidates from demographic counts" --body "$(cat <<'EOF'
In int_govocal_sortition_candidates.sql, the left join to AI response labels is followed by:

    where ai.ai_response_label in ('pos', 'neg', 'mix')

The preceding comment says unexpected labels are converted to mix, but the filter removes missing and unexpected labels before the coalesce can apply.

Since int_govocal_sortition_targets also uses this candidate table for demographic counts, respondents who otherwise meet the candidate criteria are excluded from those counts when their AI label is missing or unrecognized.

For example, with three otherwise eligible synthetic respondents:

- Age 18–24, label pos
- Age 45–64, label NULL
- Age 45–64, label unclear

Only the first respondent is retained.

Should respondents with missing or unrecognized labels remain in the demographic population, or is their exclusion intentional?

This example is synthetic; no warehouse data or published counts were checked.
EOF
)"
```

Engaged California notes: MIT license. No `CONTRIBUTING` file. No AI-use restriction was found in this repository. Pull-request CI builds dbt against Snowflake and runs pre-commit, including sqlfluff.

---

## OpenDSM #662

**Status:** proposed comment. No patch.

**One-sentence explanation:** Current savings uncertainty counts distinct month names, so two equally long periods can get different uncertainty, and the older eemeter code used reporting duration instead.

**Issue check:** #662 is open and has 0 comments. The issue body already shows that `M` depends on calendar alignment and suggests duration as one possible definition. It does not cite the eemeter 3.1.1 source. The historical implementation is not already in the discussion.

**Source verified directly** from tag `eemeter-3.1.1`, commit `db2140c79b4161f9c8ee7884ceb82c1fb79a2121`, file `eemeter/derivatives.py`:

- billing `post_obs` is `round((index[-1] - index[0]).days / 30.0)`
- daily `post_obs` is the count of non-missing reporting observations
- billing `months_reporting = float(post_obs)`
- daily `months_reporting = float(post_obs) / 30.0`

Stable link: https://github.com/opendsm/opendsm/blob/eemeter-3.1.1/eemeter/derivatives.py

### Final comment

The first four paragraphs are the supplied text. The source link and code were added after direct verification.

```
The historical eemeter 3.1.1 implementation appears to derive the number of reporting months from reporting duration rather than distinct month-of-year values. For daily data, it uses the observation count divided by 30.

Would restoring a duration-based definition be appropriate here? That would also avoid different uncertainty estimates for equally long periods crossing different calendar boundaries.

Is there a supported reporting-period range for the uncertainty polynomial?

Source: https://github.com/opendsm/opendsm/blob/eemeter-3.1.1/eemeter/derivatives.py

    if interval.startswith("billing"):
        ...
        months_reporting = float(post_obs)
    else:  # daily
        ...
        months_reporting = float(post_obs) / 30.0

    if (interval.startswith("billing")) & (len(results.dropna().index) > 0):
        post_obs = float(round((results.index[-1] - results.index[0]).days / 30.0))
    else:
        post_obs = float(results["reporting_observed"].dropna().shape[0])
```

### Command after explicit authorization

Do not run this now. Recheck that the discussion still lacks this source.

```bash
gh issue comment 662 --repo opendsm/opendsm --body "$(cat <<'EOF'
The historical eemeter 3.1.1 implementation appears to derive the number of reporting months from reporting duration rather than distinct month-of-year values. For daily data, it uses the observation count divided by 30.

Would restoring a duration-based definition be appropriate here? That would also avoid different uncertainty estimates for equally long periods crossing different calendar boundaries.

Is there a supported reporting-period range for the uncertainty polynomial?

Source: https://github.com/opendsm/opendsm/blob/eemeter-3.1.1/eemeter/derivatives.py

    if interval.startswith("billing"):
        ...
        months_reporting = float(post_obs)
    else:  # daily
        ...
        months_reporting = float(post_obs) / 30.0

    if (interval.startswith("billing")) & (len(results.dropna().index) > 0):
        post_obs = float(round((results.index[-1] - results.index[0]).days / 30.0))
    else:
        post_obs = float(results["reporting_observed"].dropna().shape[0])
EOF
)"
```

---

# HOLD

Do not submit these.

- **GTFS Validator #1960.** mackenziereading19 offered on 2026-09-03 to implement the two-stage workflow. No later comment releases that work. Do not duplicate it.
- **OpenDSM #663.** The issue author already asked whether the wider factor is intentionally conservative. A further question would add no new information. Do not post.
- **Cal-ITP Benefits #4395.** Scotchester asked to hold for a decision on CalWORKs support. That hold is still the only comment. Preserve `execution/sprint10/agent-4/0002-benefits-issue-4395-unique-flow-label.patch`, SHA-256 `4d4e9dac4f88df28f9eff153417fb8ef642015bfe014aad94b9bece2caa38efa`.
- **DWR #92 patches.** Keep both local patches for possible maintainer feedback. Do not open a pull request. Do not include the optional export extension in a first submission.
- **Engaged California population patch, vocabulary patch, and parser patch.** Wait for maintainer guidance. The vocabulary patch has source-text tests only, not model-output evaluation. Do not open overlapping contributions beside the demographic-count issue.
- **GTFS Validator #1637 pull request.** Keep the local patch. Ask the fallback question only after authorization, and fix library-caller date semantics before any later pull request.

---

# Complete diffs for patches modified in this assignment

Unchanged patches are identified above by file and hash. Their diffs are not repeated.

## GTFS Validator #1775

~~~~diff
diff --git a/core/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummary.java b/core/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummary.java
index eb14ce8..ef01684 100644
--- a/core/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummary.java
+++ b/core/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummary.java
@@ -95,6 +95,12 @@ public class JsonReportSummary {
    */
   public final List<String> gtfsFeatures;
 
+  /**
+   * Files that failed to parse some rows ({@code UNPARSABLE_ROWS}). Empty when every present file
+   * parsed, or {@code null} when feed metadata was not available.
+   */
+  public final List<String> unparsableFiles;
+
   /**
    * Creates a summary without performance metrics. Kept so that code built against earlier versions
    * of the validator still compiles.
@@ -135,7 +141,8 @@ public class JsonReportSummary {
         memoryUsageRecords,
         null,
         jsonReportCounts,
-        gtfsFeatures);
+        gtfsFeatures,
+        null);
   }
 
   public JsonReportSummary(
@@ -157,6 +164,48 @@ public class JsonReportSummary {
       ValidationPerformanceMetrics performanceMetrics,
       JsonReportCounts jsonReportCounts,
       List<String> gtfsFeatures) {
+    this(
+        validatorVersion,
+        validatedAt,
+        gtfsInput,
+        threads,
+        outputDirectory,
+        systemErrorsReportName,
+        validationReportName,
+        htmlReportName,
+        countryCode,
+        dateForValidation,
+        feedInfo,
+        agencies,
+        files,
+        validationTimeSeconds,
+        memoryUsageRecords,
+        performanceMetrics,
+        jsonReportCounts,
+        gtfsFeatures,
+        null);
+  }
+
+  public JsonReportSummary(
+      String validatorVersion,
+      String validatedAt,
+      String gtfsInput,
+      int threads,
+      String outputDirectory,
+      String systemErrorsReportName,
+      String validationReportName,
+      String htmlReportName,
+      String countryCode,
+      String dateForValidation,
+      JsonReportFeedInfo feedInfo,
+      List<JsonReportAgencyMetadata> agencies,
+      Set<String> files,
+      Double validationTimeSeconds,
+      List<MemoryUsage> memoryUsageRecords,
+      ValidationPerformanceMetrics performanceMetrics,
+      JsonReportCounts jsonReportCounts,
+      List<String> gtfsFeatures,
+      List<String> unparsableFiles) {
     this.validatorVersion = validatorVersion;
     this.validatedAt = validatedAt;
     this.gtfsInput = gtfsInput;
@@ -175,5 +224,6 @@ public class JsonReportSummary {
     this.performanceMetrics = performanceMetrics;
     this.jsonReportCounts = jsonReportCounts;
     this.gtfsFeatures = gtfsFeatures;
+    this.unparsableFiles = unparsableFiles;
   }
 }
diff --git a/docs/ACCEPTANCE_TESTS.md b/docs/ACCEPTANCE_TESTS.md
index 47a9d47..09bf2c7 100644
--- a/docs/ACCEPTANCE_TESTS.md
+++ b/docs/ACCEPTANCE_TESTS.md
@@ -38,7 +38,10 @@ reports are gathered in a single folder (`output`) and compared - the percentage
 is output to the console.  The final acceptance test report is output at `acceptance_report.json`.
 It includes a summary of both new notice types and dropped notice types.  It also contains a list of
 "corrupted" sources: sources that could not be taken into account while generating the acceptance test 
-report because of I/O errors, or missing file.  
+report because of I/O errors, or missing file. The same report lists feeds whose latest validation
+found unparsable rows, grouped by file, so maintainers can see how common those parse failures are.
+A latest report whose `summary.unparsableFiles` field is missing or unreadable is listed separately.
+That feed is not treated as having no unparsable rows.
 
 To finish with, a comment that sums up the acceptance test result is issued on the PR.
 
@@ -95,6 +98,18 @@ Example output:
     "aboveThreshold": false,
     "corruptedSourcesCount": 2,
     "maxPercentageCorruptedSources": 2
+  },
+  "unparsableRows": {
+    "feedCount": 1,
+    "feeds": [
+      {
+        "sourceId": "source-id-3",
+        "sourceUrl": "url to the latest version of the dataset issued by source-id-3",
+        "files": ["stop_times.txt"]
+      }
+    ],
+    "unavailableFeedCount": 0,
+    "unavailableFeeds": []
   }
 }
 ```
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java
index 3057cf5..fc3fb1a 100644
--- a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java
@@ -61,7 +61,8 @@ public class JsonReportSummaryGenerator {
                     .filter(Map.Entry::getValue)
                     .map(Map.Entry::getKey)
                     .map(FeatureMetadata::getFeatureName)
-                    .collect(Collectors.toList()));
+                    .collect(Collectors.toList()),
+            feedMetadata != null ? feedMetadata.unparsableFiles() : null);
 
     if (config == null) {
       logger.atSevere().log(
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java
index 58b8ce6..11e678c 100644
--- a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java
@@ -832,6 +832,24 @@ public class FeedMetadata {
     this.tableMetaData = tableMetaData;
   }
 
+  /**
+   * Files whose table status is {@link TableStatus#UNPARSABLE_ROWS}: headers parsed, but at least
+   * one row could not be parsed.
+   */
+  public List<String> unparsableFiles() {
+    List<String> files = new ArrayList<>();
+    if (tableMetaData == null) {
+      return files;
+    }
+    for (TableMetadata table : tableMetaData.values()) {
+      if (table.getTableStatus() == TableStatus.UNPARSABLE_ROWS) {
+        files.add(table.getFilename());
+      }
+    }
+    Collections.sort(files);
+    return files;
+  }
+
   public void setFilenames(ImmutableSortedSet<String> filenames) {
     this.filenames = filenames;
   }
diff --git a/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadataTest.java b/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadataTest.java
index c609b13..06e696d 100644
--- a/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadataTest.java
+++ b/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadataTest.java
@@ -1045,6 +1045,43 @@ public class FeedMetadataTest {
             GtfsLocationGroupsTableDescriptor.class, GtfsStopTimeTableDescriptor.class));
   }
 
+  @Test
+  public void unparsableFiles_listsTablesWithUnparsableRows() {
+    FeedMetadata metadata = new FeedMetadata();
+    metadata.setTableMetaData(
+        java.util.Map.of(
+            "stops.txt",
+            new TableMetadata("stops.txt", TableStatus.PARSABLE_HEADERS_AND_ROWS, 3),
+            "shapes.txt",
+            new TableMetadata("shapes.txt", TableStatus.UNPARSABLE_ROWS, 0),
+            "stop_times.txt",
+            new TableMetadata("stop_times.txt", TableStatus.UNPARSABLE_ROWS, 0),
+            "agency.txt",
+            new TableMetadata("agency.txt", TableStatus.MISSING_FILE, 0)));
+
+    assertThat(metadata.unparsableFiles())
+        .containsExactly("shapes.txt", "stop_times.txt")
+        .inOrder();
+  }
+
+  @Test
+  public void unparsableFiles_emptyWhenNoTableHasUnparsableRows() {
+    FeedMetadata metadata = new FeedMetadata();
+    metadata.setTableMetaData(
+        java.util.Map.of(
+            "stops.txt",
+            new TableMetadata("stops.txt", TableStatus.PARSABLE_HEADERS_AND_ROWS, 3),
+            "agency.txt",
+            new TableMetadata("agency.txt", TableStatus.INVALID_HEADERS, 0)));
+
+    assertThat(metadata.unparsableFiles()).isEmpty();
+  }
+
+  @Test
+  public void unparsableFiles_emptyWhenTableMetadataIsMissing() {
+    assertThat(new FeedMetadata().unparsableFiles()).isEmpty();
+  }
+
   @Test
   public void omitsFixedStopsDemandResponseTransitFeatureWhenStopTimesWithNoLocationGroupId()
       throws IOException, InterruptedException {
diff --git a/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/JsonReportSummaryGeneratorTest.java b/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/JsonReportSummaryGeneratorTest.java
index c8695f9..0ef9fe2 100644
--- a/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/JsonReportSummaryGeneratorTest.java
+++ b/main/src/test/java/org/mobilitydata/gtfsvalidator/reportsummary/model/JsonReportSummaryGeneratorTest.java
@@ -12,6 +12,7 @@ import java.nio.file.Path;
 import java.time.LocalDate;
 import java.util.ArrayList;
 import java.util.Arrays;
+import java.util.List;
 import java.util.Map;
 import java.util.Optional;
 import org.junit.Test;
@@ -93,6 +94,7 @@ public class JsonReportSummaryGeneratorTest {
             new FeatureMetadata("Feature2", null),
             true);
     feedMetadata.validationTimeSeconds = 100.0;
+    when(feedMetadata.unparsableFiles()).thenReturn(List.of());
     return feedMetadata;
   }
 
@@ -143,11 +145,25 @@ public class JsonReportSummaryGeneratorTest {
             + "{\"name\":\"agency1\",\"url\":\"some URL 1\",\"phone\":\"phone1\",\"email\":\"email1\", \"timezone\":\"America/Los_Angeles\"}],"
             + "\"files\":[\"file1\",\"file2\"],"
             + "\"counts\":{\"Shapes\":1,\"Trips\":2},"
-            + "\"gtfsFeatures\":[\"Feature2\"]}";
+            + "\"gtfsFeatures\":[\"Feature2\"],"
+            + "\"unparsableFiles\":[]}";
 
     assertEquals(JsonParser.parseString(expected), gson.toJsonTree(summaryGenerator.summary));
   }
 
+  @Test
+  public void withFeedMetadataIncludesUnparsableFiles() throws Exception {
+    FeedMetadata feedMetadata = generateFeedMetaData();
+    when(feedMetadata.unparsableFiles()).thenReturn(List.of("agency.txt", "stop_times.txt"));
+    JsonReportSummaryGenerator summaryGenerator =
+        new JsonReportSummaryGenerator(
+            feedMetadata, generateValidationRunnerConfig(), versionInfo, "now");
+
+    assertEquals(
+        JsonParser.parseString("[\"agency.txt\",\"stop_times.txt\"]"),
+        gson.toJsonTree(summaryGenerator.summary).getAsJsonObject().get("unparsableFiles"));
+  }
+
   @Test
   public void reportUsesOriginalGtfsSourceWhenAvailable() throws Exception {
     ValidationRunnerConfig.Builder builder = ValidationRunnerConfig.builder();
@@ -190,7 +206,8 @@ public class JsonReportSummaryGeneratorTest {
             + "{\"name\":\"agency1\",\"url\":\"some URL 1\",\"phone\":\"phone1\",\"email\":\"email1\",\"timezone\":\"America/Los_Angeles\"}],"
             + "\"files\":[\"file1\",\"file2\"],"
             + "\"counts\":{\"Shapes\":1,\"Trips\":2},"
-            + "\"gtfsFeatures\":[\"Feature2\"]}";
+            + "\"gtfsFeatures\":[\"Feature2\"],"
+            + "\"unparsableFiles\":[]}";
 
     assertEquals(JsonParser.parseString(expected), gson.toJsonTree(summaryGenerator.summary));
   }
diff --git a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparator.java b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparator.java
index 64fd00c..b99521d 100644
--- a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparator.java
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparator.java
@@ -13,6 +13,7 @@ import org.mobilitydata.gtfsvalidator.notice.SeverityLevel;
 import org.mobilitydata.gtfsvalidator.outputcomparator.io.ChangedNoticesCollector;
 import org.mobilitydata.gtfsvalidator.outputcomparator.io.CorruptedSourcesCollector;
 import org.mobilitydata.gtfsvalidator.outputcomparator.io.OutOfMemorySourcesCollector;
+import org.mobilitydata.gtfsvalidator.outputcomparator.io.UnparsableRowsCollector;
 import org.mobilitydata.gtfsvalidator.outputcomparator.io.ValidationPerformanceCollector;
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.FeedRun;
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.SourceUrlContainer;
@@ -77,6 +78,7 @@ public class ValidationReportComparator {
         new OutOfMemorySourcesCollector(args.getPercentCorruptedSourcesThreshold());
     ValidationPerformanceCollector validationPerformanceCollector =
         new ValidationPerformanceCollector();
+    UnparsableRowsCollector unparsableRowsCollector = new UnparsableRowsCollector();
 
     for (File file : reportDirs) {
       String sourceId = file.getName();
@@ -104,6 +106,9 @@ public class ValidationReportComparator {
         oomSources.addOomSource(sourceId, refOom, latestOom);
         continue;
       }
+      // Unparsable-row reporting uses the latest report when it exists, including sources that
+      // later fail the notice comparison because the reference report is missing or unreadable.
+      unparsableRowsCollector.addLatestReport(sourceId, sourceUrl, latestReportPath);
       corruptedSources.addSource();
       // in case a validation report does not exist for a sourceId we add the sourceId to
       // the list of corrupted sources
@@ -165,7 +170,8 @@ public class ValidationReportComparator {
             newInfoNotices.getChangedNotices(),
             droppedInfoNotices.getChangedNotices(),
             corruptedSources.toReport(),
-            validationPerformanceCollector.toReport());
+            validationPerformanceCollector.toReport(),
+            unparsableRowsCollector.toReport());
 
     boolean failure =
         !args.isReportOnly()
@@ -190,6 +196,7 @@ public class ValidationReportComparator {
             corruptedSources,
             oomSources,
             validationPerformanceCollector,
+            unparsableRowsCollector,
             args);
 
     return Result.create(report, reportSummaryString, failure);
@@ -266,6 +273,7 @@ public class ValidationReportComparator {
       CorruptedSourcesCollector corruptedSources,
       OutOfMemorySourcesCollector oomSources,
       ValidationPerformanceCollector validationPerformanceCollector,
+      UnparsableRowsCollector unparsableRowsCollector,
       Arguments args) {
     StringBuilder b = new StringBuilder();
     b.append("## \uD83D\uDCDD Acceptance Test Report\n");
@@ -308,6 +316,7 @@ public class ValidationReportComparator {
         .append("\n\n");
     b.append(corruptedSources.generateLogString()).append("\n").append("\n");
     b.append(oomSources.generateLogString(args.isReportOnly())).append("\n").append("\n");
+    b.append(unparsableRowsCollector.generateLogString()).append("\n").append("\n");
     b.append(validationPerformanceCollector.generateLogString()).append("\n");
     return b.toString();
   }
diff --git a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollector.java b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollector.java
new file mode 100644
index 0000000..dd7486c
--- /dev/null
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollector.java
@@ -0,0 +1,145 @@
+package org.mobilitydata.gtfsvalidator.outputcomparator.io;
+
+import com.google.gson.JsonArray;
+import com.google.gson.JsonElement;
+import com.google.gson.JsonObject;
+import com.google.gson.JsonParser;
+import java.io.IOException;
+import java.nio.file.Files;
+import java.nio.file.Path;
+import java.util.ArrayList;
+import java.util.Collections;
+import java.util.LinkedHashSet;
+import java.util.List;
+import java.util.Optional;
+import java.util.Set;
+import java.util.TreeMap;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableFileFeed;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableRowsSummary;
+
+/**
+ * Collects feeds whose latest validation report lists files with {@code UNPARSABLE_ROWS}.
+ *
+ * <p>The source of truth is {@code summary.unparsableFiles} in the validation report. Notice
+ * samples are truncated, so they cannot be used to recover the full set of files. A missing,
+ * unreadable, or malformed field is recorded as unavailable metadata. It is not treated as an empty
+ * file list.
+ *
+ * <p>{@code ValidationReport.fromPath} is not reused here. {@code ValidationReportDeserializer}
+ * reads notices and a few summary timing fields, and it ignores {@code summary.unparsableFiles}.
+ */
+public class UnparsableRowsCollector {
+
+  private final TreeMap<String, UnparsableFileFeed> feeds = new TreeMap<>();
+  private final TreeMap<String, UnparsableFileFeed> unavailableFeeds = new TreeMap<>();
+
+  public void addLatestReport(String sourceId, String sourceUrl, Path latestReportPath) {
+    Optional<List<String>> files = readUnparsableFiles(latestReportPath);
+    if (files.isEmpty()) {
+      feeds.remove(sourceId);
+      unavailableFeeds.put(sourceId, UnparsableFileFeed.create(sourceId, sourceUrl, List.of()));
+      return;
+    }
+    unavailableFeeds.remove(sourceId);
+    if (files.get().isEmpty()) {
+      feeds.remove(sourceId);
+    } else {
+      feeds.put(sourceId, UnparsableFileFeed.create(sourceId, sourceUrl, files.get()));
+    }
+  }
+
+  public UnparsableRowsSummary toReport() {
+    return UnparsableRowsSummary.create(
+        feeds.size(),
+        new ArrayList<>(feeds.values()),
+        unavailableFeeds.size(),
+        new ArrayList<>(unavailableFeeds.values()));
+  }
+
+  public String generateLogString() {
+    StringBuilder b = new StringBuilder();
+    b.append("### Unparsable rows\n");
+    if (feeds.isEmpty() && unavailableFeeds.isEmpty()) {
+      b.append("No feeds had unparsable rows.\n");
+      return b.toString();
+    }
+    if (feeds.isEmpty()) {
+      b.append("No feeds with available unparsable-row metadata had unparsable rows.\n");
+    } else {
+      b.append(
+          String.format(
+              "<details>\n<summary><strong>%d feed(s) had unparsable rows.</strong></summary>\n\n",
+              feeds.size()));
+      b.append("| Dataset | Files |\n");
+      b.append("|---------|-------|\n");
+      for (UnparsableFileFeed feed : feeds.values()) {
+        b.append("| ")
+            .append(feed.sourceId())
+            .append(" | ")
+            .append(String.join(", ", feed.files()))
+            .append(" |\n");
+      }
+      b.append("\n</details>\n");
+    }
+    if (!unavailableFeeds.isEmpty()) {
+      b.append(
+          String.format(
+              "Unparsable-row metadata was unavailable for %d feed(s).\n",
+              unavailableFeeds.size()));
+      b.append("<details>\n<summary>Feeds with unavailable unparsable-row metadata</summary>\n\n");
+      for (UnparsableFileFeed feed : unavailableFeeds.values()) {
+        b.append("- ").append(feed.sourceId()).append("\n");
+      }
+      b.append("\n</details>");
+    }
+    return b.toString();
+  }
+
+  /**
+   * Returns the sorted unique file list when {@code summary.unparsableFiles} is a JSON array of
+   * strings. Returns empty when the report is missing, unreadable, or does not contain that array.
+   */
+  static Optional<List<String>> readUnparsableFiles(Path reportPath) {
+    if (!Files.exists(reportPath)) {
+      return Optional.empty();
+    }
+    try {
+      JsonObject root = JsonParser.parseString(Files.readString(reportPath)).getAsJsonObject();
+      if (!root.has("summary") || !root.get("summary").isJsonObject()) {
+        return Optional.empty();
+      }
+      JsonObject summary = root.getAsJsonObject("summary");
+      if (!summary.has("unparsableFiles") || !summary.get("unparsableFiles").isJsonArray()) {
+        return Optional.empty();
+      }
+      Optional<List<String>> values = jsonStringArray(summary.getAsJsonArray("unparsableFiles"));
+      if (values.isEmpty()) {
+        return Optional.empty();
+      }
+      return Optional.of(sortedUnique(values.get()));
+    } catch (IOException | RuntimeException e) {
+      return Optional.empty();
+    }
+  }
+
+  private static Optional<List<String>> jsonStringArray(JsonArray array) {
+    List<String> values = new ArrayList<>();
+    for (JsonElement element : array) {
+      if (!element.isJsonPrimitive() || !element.getAsJsonPrimitive().isString()) {
+        return Optional.empty();
+      }
+      values.add(element.getAsString());
+    }
+    return Optional.of(values);
+  }
+
+  private static List<String> sortedUnique(Iterable<String> values) {
+    Set<String> unique = new LinkedHashSet<>();
+    for (String value : values) {
+      unique.add(value);
+    }
+    List<String> sorted = new ArrayList<>(unique);
+    Collections.sort(sorted);
+    return sorted;
+  }
+}
diff --git a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/AcceptanceReport.java b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/AcceptanceReport.java
index 3412c0e..84fb0ea 100644
--- a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/AcceptanceReport.java
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/AcceptanceReport.java
@@ -23,6 +23,8 @@ public abstract class AcceptanceReport {
 
   public abstract List<ValidationPerformance> validationPerformance();
 
+  public abstract UnparsableRowsSummary unparsableRows();
+
   public static AcceptanceReport create(
       List<ChangedNotice> newErrors,
       List<ChangedNotice> droppedErrors,
@@ -31,7 +33,8 @@ public abstract class AcceptanceReport {
       List<ChangedNotice> newInfoNotices,
       List<ChangedNotice> droppedInfoNotices,
       CorruptedSources corruptedSources,
-      List<ValidationPerformance> validationPerformance) {
+      List<ValidationPerformance> validationPerformance,
+      UnparsableRowsSummary unparsableRows) {
     return new AutoValue_AcceptanceReport(
         newErrors,
         droppedErrors,
@@ -40,6 +43,7 @@ public abstract class AcceptanceReport {
         newInfoNotices,
         droppedInfoNotices,
         corruptedSources,
-        validationPerformance);
+        validationPerformance,
+        unparsableRows);
   }
 }
diff --git a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableFileFeed.java b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableFileFeed.java
new file mode 100644
index 0000000..dd8d676
--- /dev/null
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableFileFeed.java
@@ -0,0 +1,18 @@
+package org.mobilitydata.gtfsvalidator.outputcomparator.model.report;
+
+import com.google.auto.value.AutoValue;
+import java.util.List;
+
+/** One acceptance-test feed and the files that had unparsable rows. */
+@AutoValue
+public abstract class UnparsableFileFeed {
+  public abstract String sourceId();
+
+  public abstract String sourceUrl();
+
+  public abstract List<String> files();
+
+  public static UnparsableFileFeed create(String sourceId, String sourceUrl, List<String> files) {
+    return new AutoValue_UnparsableFileFeed(sourceId, sourceUrl, files);
+  }
+}
diff --git a/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableRowsSummary.java b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableRowsSummary.java
new file mode 100644
index 0000000..4675f3f
--- /dev/null
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableRowsSummary.java
@@ -0,0 +1,30 @@
+package org.mobilitydata.gtfsvalidator.outputcomparator.model.report;
+
+import com.google.auto.value.AutoValue;
+import java.util.List;
+
+/**
+ * Feeds in the latest acceptance-test run that had unparsable rows, grouped by file.
+ *
+ * <p>{@code unavailableFeeds} lists feeds whose latest report did not provide readable {@code
+ * summary.unparsableFiles} metadata. Those feeds are not treated as having no unparsable rows.
+ */
+@AutoValue
+public abstract class UnparsableRowsSummary {
+  public abstract int feedCount();
+
+  public abstract List<UnparsableFileFeed> feeds();
+
+  public abstract int unavailableFeedCount();
+
+  public abstract List<UnparsableFileFeed> unavailableFeeds();
+
+  public static UnparsableRowsSummary create(
+      int feedCount,
+      List<UnparsableFileFeed> feeds,
+      int unavailableFeedCount,
+      List<UnparsableFileFeed> unavailableFeeds) {
+    return new AutoValue_UnparsableRowsSummary(
+        feedCount, feeds, unavailableFeedCount, unavailableFeeds);
+  }
+}
diff --git a/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java
index 38025aa..ec06a05 100644
--- a/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java
+++ b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java
@@ -29,6 +29,7 @@ import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.AcceptanceRe
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.AffectedSource;
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.ChangedNotice;
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.CorruptedSources;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableFileFeed;
 
 public class ValidationReportComparatorTest {
 
@@ -106,6 +107,58 @@ public class ValidationReportComparatorTest {
     assertThat(corruptedSources.sourceIdCount()).isEqualTo(4);
     assertThat(corruptedSources.corruptedSourcesCount()).isEqualTo(1);
     assertThat(corruptedSources.corruptedSources()).containsExactly("feed-id-c");
+    assertThat(report.unparsableRows().feedCount()).isEqualTo(0);
+    assertThat(report.unparsableRows().feeds()).isEmpty();
+    // These fixture reports have no summary.unparsableFiles field.
+    assertThat(report.unparsableRows().unavailableFeedCount()).isEqualTo(4);
+  }
+
+  @Test
+  public void unparsableRows_areGroupedByFeedAndFile() throws IOException {
+    Arguments args = defaultArgs();
+    File clean =
+        constructBeforeAndAfterReports(
+            "feed-id-a",
+            ImmutableList.of(new MissingRequiredFileNotice("a.txt")),
+            ImmutableList.of(new MissingRequiredFileNotice("a.txt")));
+    File unparsable =
+        constructBeforeAndAfterReports(
+            "feed-id-b",
+            ImmutableList.of(new MissingRequiredFileNotice("a.txt")),
+            ImmutableList.of(new MissingRequiredFileNotice("a.txt")));
+    writeUnparsableLatestReport(
+        unparsable.toPath().resolve(LATEST_REPORT_NAME), "stop_times.txt", "shapes.txt");
+    File corruptedLatestOnly = new File(reportsDir.getRoot(), "feed-id-c");
+    corruptedLatestOnly.mkdirs();
+    writeUnparsableLatestReport(
+        corruptedLatestOnly.toPath().resolve(LATEST_REPORT_NAME), "agency.txt");
+
+    SourceUrlContainer sourceUrlContainer =
+        new SourceUrlContainer(
+            ImmutableMap.of(
+                "feed-id-a", "url-a",
+                "feed-id-b", "url-b",
+                "feed-id-c", "url-c"));
+
+    Result result =
+        new ValidationReportComparator()
+            .compareValidationRuns(
+                args, ImmutableList.of(clean, unparsable, corruptedLatestOnly), sourceUrlContainer);
+
+    assertThat(result.report().unparsableRows().feedCount()).isEqualTo(2);
+    assertThat(result.report().unparsableRows().feeds())
+        .containsExactly(
+            UnparsableFileFeed.create(
+                "feed-id-b", "url-b", ImmutableList.of("shapes.txt", "stop_times.txt")),
+            UnparsableFileFeed.create("feed-id-c", "url-c", ImmutableList.of("agency.txt")))
+        .inOrder();
+    assertThat(result.reportSummary()).contains("2 feed(s) had unparsable rows.");
+    assertThat(result.reportSummary()).contains("| feed-id-b | shapes.txt, stop_times.txt |");
+    assertThat(result.reportSummary()).contains("| feed-id-c | agency.txt |");
+    assertThat(result.reportSummary())
+        .contains("Unparsable-row metadata was unavailable for 1 feed(s).");
+    assertThat(result.report().unparsableRows().unavailableFeedCount()).isEqualTo(1);
+    assertThat(result.report().corruptedSources().corruptedSources()).containsExactly("feed-id-c");
   }
 
   @Test
@@ -168,6 +221,15 @@ public class ValidationReportComparatorTest {
                 + "0 out of 2 sources (~0 %) are corrupted.\n\n\n\n"
                 + "### 💾 Out of Memory Check\n"
                 + "No datasets experienced an OutOfMemoryError.\n\n\n"
+                + "### Unparsable rows\n"
+                + "No feeds with available unparsable-row metadata had unparsable rows.\n"
+                + "Unparsable-row metadata was unavailable for 2 feed(s).\n"
+                + "<details>\n"
+                + "<summary>Feeds with unavailable unparsable-row metadata</summary>\n\n"
+                + "- feed-id-a\n"
+                + "- feed-id-b\n"
+                + "\n"
+                + "</details>\n\n"
                 + "### ⏱️ Performance Assessment\n\n"
                 + "No performance data to compare.\n\n");
   }
@@ -613,4 +675,18 @@ public class ValidationReportComparatorTest {
         reportDir.resolve(LATEST_REPORT_NAME));
     return reportDir.toFile();
   }
+
+  private static void writeUnparsableLatestReport(Path latestReport, String... files)
+      throws IOException {
+    com.google.gson.JsonObject root = new com.google.gson.JsonObject();
+    com.google.gson.JsonObject summary = new com.google.gson.JsonObject();
+    com.google.gson.JsonArray fileArray = new com.google.gson.JsonArray();
+    for (String file : files) {
+      fileArray.add(file);
+    }
+    summary.add("unparsableFiles", fileArray);
+    root.add("summary", summary);
+    root.add("notices", new com.google.gson.JsonArray());
+    Files.writeString(latestReport, root.toString());
+  }
 }
diff --git a/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollectorTest.java b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollectorTest.java
new file mode 100644
index 0000000..ee0bba9
--- /dev/null
+++ b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollectorTest.java
@@ -0,0 +1,191 @@
+package org.mobilitydata.gtfsvalidator.outputcomparator.io;
+
+import static com.google.common.truth.Truth.assertThat;
+
+import com.google.gson.Gson;
+import com.google.gson.JsonArray;
+import com.google.gson.JsonObject;
+import java.io.IOException;
+import java.nio.charset.StandardCharsets;
+import java.nio.file.Files;
+import java.nio.file.Path;
+import java.util.List;
+import org.junit.Rule;
+import org.junit.Test;
+import org.junit.rules.TemporaryFolder;
+import org.mobilitydata.gtfsvalidator.notice.InvalidFloatNotice;
+import org.mobilitydata.gtfsvalidator.notice.MissingRequiredFileNotice;
+import org.mobilitydata.gtfsvalidator.notice.NoticeContainer;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableFileFeed;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableRowsSummary;
+
+public class UnparsableRowsCollectorTest {
+
+  @Rule public final TemporaryFolder folder = new TemporaryFolder();
+
+  @Test
+  public void summaryUnparsableFiles_areGroupedByFeed() throws IOException {
+    Path report = folder.newFile("latest.json").toPath();
+    JsonObject root = new JsonObject();
+    JsonObject summary = new JsonObject();
+    JsonArray files = new JsonArray();
+    files.add("stop_times.txt");
+    files.add("shapes.txt");
+    summary.add("unparsableFiles", files);
+    root.add("summary", summary);
+    root.add("notices", new JsonArray());
+    writeJson(root, report);
+
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport("mdb-1", "https://example.test/1.zip", report);
+
+    UnparsableRowsSummary result = collector.toReport();
+    assertThat(result.feedCount()).isEqualTo(1);
+    assertThat(result.unavailableFeedCount()).isEqualTo(0);
+    assertThat(result.feeds())
+        .containsExactly(
+            UnparsableFileFeed.create(
+                "mdb-1", "https://example.test/1.zip", List.of("shapes.txt", "stop_times.txt")));
+    assertThat(collector.generateLogString()).contains("mdb-1");
+    assertThat(collector.generateLogString()).contains("shapes.txt, stop_times.txt");
+  }
+
+  @Test
+  public void missingSummaryField_isUnavailableAndDoesNotInferFilesFromNotices()
+      throws IOException {
+    Path report = folder.newFile("latest.json").toPath();
+    NoticeContainer notices = new NoticeContainer();
+    notices.addValidationNotice(
+        new InvalidFloatNotice("stop_times.txt", 4, "shape_dist_traveled", "x"));
+    notices.addValidationNotice(new MissingRequiredFileNotice("feed_info.txt"));
+    writeJson(notices.exportValidationNotices(), report);
+
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport("mdb-2", "https://example.test/2.zip", report);
+
+    UnparsableRowsSummary result = collector.toReport();
+    assertThat(result.feedCount()).isEqualTo(0);
+    assertThat(result.feeds()).isEmpty();
+    assertThat(result.unavailableFeedCount()).isEqualTo(1);
+    assertThat(result.unavailableFeeds())
+        .containsExactly(
+            UnparsableFileFeed.create("mdb-2", "https://example.test/2.zip", List.of()));
+    assertThat(collector.generateLogString()).doesNotContain("No feeds had unparsable rows.");
+    assertThat(collector.generateLogString())
+        .contains("Unparsable-row metadata was unavailable for 1 feed(s).");
+  }
+
+  @Test
+  public void malformedMetadata_isUnavailable() throws IOException {
+    Path report = folder.newFile("latest.json").toPath();
+    Files.writeString(report, "{not-json", StandardCharsets.UTF_8);
+
+    Path nonArray = folder.newFile("non-array.json").toPath();
+    JsonObject root = new JsonObject();
+    JsonObject summary = new JsonObject();
+    summary.addProperty("unparsableFiles", "stop_times.txt");
+    root.add("summary", summary);
+    writeJson(root, nonArray);
+
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport("mdb-bad", "https://example.test/bad.zip", report);
+    collector.addLatestReport("mdb-shape", "https://example.test/shape.zip", nonArray);
+
+    UnparsableRowsSummary result = collector.toReport();
+    assertThat(result.feedCount()).isEqualTo(0);
+    assertThat(result.unavailableFeedCount()).isEqualTo(2);
+    assertThat(collector.generateLogString()).doesNotContain("No feeds had unparsable rows.");
+  }
+
+  @Test
+  public void duplicateFilesAndRepeatedFeed_areDeduplicated() throws IOException {
+    Path first = folder.newFile("first.json").toPath();
+    Path second = folder.newFile("second.json").toPath();
+    writeUnparsableReport(first, "stop_times.txt", "stop_times.txt", "shapes.txt");
+    writeUnparsableReport(second, "agency.txt");
+
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport("mdb-4", "https://example.test/4.zip", first);
+    collector.addLatestReport("mdb-4", "https://example.test/4.zip", second);
+    collector.addLatestReport("mdb-5", "https://example.test/5.zip", first);
+
+    UnparsableRowsSummary result = collector.toReport();
+    assertThat(result.feedCount()).isEqualTo(2);
+    assertThat(result.unavailableFeedCount()).isEqualTo(0);
+    assertThat(result.feeds())
+        .containsExactly(
+            UnparsableFileFeed.create("mdb-4", "https://example.test/4.zip", List.of("agency.txt")),
+            UnparsableFileFeed.create(
+                "mdb-5", "https://example.test/5.zip", List.of("shapes.txt", "stop_times.txt")))
+        .inOrder();
+  }
+
+  @Test
+  public void missingReport_isUnavailable() {
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport(
+        "mdb-6", "https://example.test/6.zip", folder.getRoot().toPath().resolve("missing.json"));
+
+    UnparsableRowsSummary result = collector.toReport();
+    assertThat(result.feedCount()).isEqualTo(0);
+    assertThat(result.feeds()).isEmpty();
+    assertThat(result.unavailableFeedCount()).isEqualTo(1);
+    assertThat(collector.generateLogString()).doesNotContain("No feeds had unparsable rows.");
+  }
+
+  @Test
+  public void feedWithoutUnparsableRows_isOmitted() throws IOException {
+    Path report = folder.newFile("latest.json").toPath();
+    JsonObject root = new JsonObject();
+    JsonObject summary = new JsonObject();
+    summary.add("unparsableFiles", new JsonArray());
+    root.add("summary", summary);
+    root.add("notices", new JsonArray());
+    writeJson(root, report);
+
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport("mdb-3", "https://example.test/3.zip", report);
+
+    assertThat(collector.toReport().feedCount()).isEqualTo(0);
+    assertThat(collector.toReport().unavailableFeedCount()).isEqualTo(0);
+    assertThat(collector.generateLogString()).contains("No feeds had unparsable rows.");
+  }
+
+  @Test
+  public void generatedComment_staysWithinGitHubCommentLimit() throws IOException {
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    for (int i = 0; i < 400; i++) {
+      Path report = folder.newFile("feed-" + i + ".json").toPath();
+      writeUnparsableReport(report, "stop_times.txt", "shapes.txt", "agency.txt");
+      collector.addLatestReport("mdb-" + i, "https://example.test/" + i + ".zip", report);
+    }
+    for (int i = 0; i < 400; i++) {
+      collector.addLatestReport(
+          "missing-" + i,
+          "https://example.test/missing-" + i + ".zip",
+          folder.getRoot().toPath().resolve("absent-" + i + ".json"));
+    }
+
+    String comment = collector.generateLogString();
+    assertThat(comment.length()).isLessThan(65536);
+    assertThat(comment).contains("400 feed(s) had unparsable rows.");
+    assertThat(comment).contains("Unparsable-row metadata was unavailable for 400 feed(s).");
+  }
+
+  private static void writeUnparsableReport(Path path, String... files) throws IOException {
+    JsonObject root = new JsonObject();
+    JsonObject summary = new JsonObject();
+    JsonArray fileArray = new JsonArray();
+    for (String file : files) {
+      fileArray.add(file);
+    }
+    summary.add("unparsableFiles", fileArray);
+    root.add("summary", summary);
+    root.add("notices", new JsonArray());
+    writeJson(root, path);
+  }
+
+  private static void writeJson(JsonObject json, Path path) throws IOException {
+    Files.writeString(path, new Gson().toJson(json), StandardCharsets.UTF_8);
+  }
+}
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-droppedNoticeTypes.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-droppedNoticeTypes.json
index 0c30014..987a383 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-droppedNoticeTypes.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-droppedNoticeTypes.json
@@ -36,5 +36,22 @@
     "percentCorruptedSourcesThreshold": 5.0,
     "aboveThreshold": false
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": [],
+    "unavailableFeedCount": 2,
+    "unavailableFeeds": [
+      {
+        "sourceId": "source-id-1",
+        "sourceUrl": "url1",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-2",
+        "sourceUrl": "url2",
+        "files": []
+      }
+    ]
+  }
 }
\ No newline at end of file
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json
index f139596..e20346e 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json
@@ -84,5 +84,27 @@
     "percentCorruptedSourcesThreshold": 5.0,
     "aboveThreshold": false
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": [],
+    "unavailableFeedCount": 3,
+    "unavailableFeeds": [
+      {
+        "sourceId": "source-id-1",
+        "sourceUrl": "url1",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-2",
+        "sourceUrl": "url2",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-3",
+        "sourceUrl": "url3",
+        "files": []
+      }
+    ]
+  }
 }
\ No newline at end of file
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json
index e932928..3f0b705 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json
@@ -12,5 +12,17 @@
     "percentCorruptedSourcesThreshold": 5.0,
     "aboveThreshold": false
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": [],
+    "unavailableFeedCount": 1,
+    "unavailableFeeds": [
+      {
+        "sourceId": "source-id-1",
+        "sourceUrl": "url1",
+        "files": []
+      }
+    ]
+  }
 }
\ No newline at end of file
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json
index 60db175..7a58a0f 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json
@@ -15,5 +15,37 @@
     "percentCorruptedSourcesThreshold": 2.0,
     "aboveThreshold": true
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": [],
+    "unavailableFeedCount": 5,
+    "unavailableFeeds": [
+      {
+        "sourceId": "source-id-1",
+        "sourceUrl": "url1",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-2",
+        "sourceUrl": "url2",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-3",
+        "sourceUrl": "url3",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-4",
+        "sourceUrl": "url4",
+        "files": []
+      },
+      {
+        "sourceId": "source-id-5",
+        "sourceUrl": "url5",
+        "files": []
+      }
+    ]
+  }
 }
\ No newline at end of file
~~~~

## California Benefits Recommender

~~~~diff
diff --git a/package.json b/package.json
index 0c370a3..cb54b53 100644
--- a/package.json
+++ b/package.json
@@ -5,6 +5,7 @@
   "scripts": {
     "api:start": "npx sandbox",
     "api:test": "node tests/http-test.js",
+    "test:language": "node --test tests/language-fallback.test.js",
     "widget:build": "npm run build --workspace=widget",
     "widget:build:preview": "npm run build:preview --workspace=widget",
     "serve": "node utils/stack-server.js",
diff --git a/src/http/get-benefits/index.js b/src/http/get-benefits/index.js
index adb7c23..1e78ed0 100644
--- a/src/http/get-benefits/index.js
+++ b/src/http/get-benefits/index.js
@@ -71,6 +71,7 @@ exports.handler = arc.http.async(async (req) => {
 
   const data = {
     header: snippets.header || "Apply for more benefits!",
+    headerLanguage: snippets.header ? snippets.headerLanguage : "en",
     tagline: snippets.tagline || "You might be able to get:",
     experimentName: snippets.experimentName || "2023-08-01-resume-tracking",
     experimentVariation: links.map((link) => link.id).join("-"),
diff --git a/src/shared/links.js b/src/shared/links.js
index 33ca718..0df7891 100644
--- a/src/shared/links.js
+++ b/src/shared/links.js
@@ -39,7 +39,11 @@ const addAnalytics = (linkUrl, analytics, hostDef) => {
  * @property {string} id
  * The id of this target link.
  * @property {string} language
- * The language for this target link.
+ * The language the caller requested. Unchanged from the previous response shape.
+ * @property {string|null} leadLanguage
+ * Catalog language of the lead text that was selected.
+ * @property {string|null} catalystLanguage
+ * Catalog language of the catalyst text that was selected.
  * @property {string} lead
  * The "lead text" of this target link.
  * @property {string} catalyst
@@ -50,6 +54,21 @@ const addAnalytics = (linkUrl, analytics, hostDef) => {
  * The SVG icon for this target link, as a string.
  */
 
+/**
+ * Record which catalog language supplied a displayed text field, using the same
+ * requested-then-English order as the existing fallback.
+ * @param {object|undefined} translation
+ * @param {object} english
+ * @param {string} key
+ * @param {string} requestedLanguage
+ * @returns {string|null}
+ */
+const catalogLanguage = (translation, english, key, requestedLanguage) => {
+  if (translation?.[key]) return requestedLanguage;
+  if (english?.[key]) return "en";
+  return null;
+};
+
 /**
  * From the list of target definitions, construct link objects for the given language and host.
  * @param {import('./s3.js').Target[]} targets
@@ -86,6 +105,8 @@ exports.assembleLinks = (targets, language, hostDef) => {
       url: urlWithAnalytics,
       graphic,
       language,
+      leadLanguage: catalogLanguage(translation, en, "lead", language),
+      catalystLanguage: catalogLanguage(translation, en, "catalyst", language),
       id,
     };
   });
diff --git a/src/shared/snippets.js b/src/shared/snippets.js
index d44ceba..8a9394c 100644
--- a/src/shared/snippets.js
+++ b/src/shared/snippets.js
@@ -31,9 +31,10 @@ exports.assembleSnippets = (snippetDefs, language, hostDef) => {
 
   // Find highest ranked snippet for each placement.
 
-  const header = sortedSnippetDefs.find(
+  const headerSnippet = sortedSnippetDefs.find(
     (snippetDef) => snippetDef.placement === "header"
-  )?.text;
+  );
+  const header = headerSnippet?.text;
 
   const tagline = sortedSnippetDefs.find(
     (snippetDef) => snippetDef.placement === "tagline"
@@ -43,5 +44,10 @@ exports.assembleSnippets = (snippetDefs, language, hostDef) => {
     (snippetDef) => snippetDef.placement === "experiment_name"
   )?.text;
 
-  return { header, tagline, experimentName };
+  return {
+    header,
+    headerLanguage: headerSnippet?.language || null,
+    tagline,
+    experimentName,
+  };
 };
diff --git a/src/shared/templates.js b/src/shared/templates.js
index 4421318..61fc720 100644
--- a/src/shared/templates.js
+++ b/src/shared/templates.js
@@ -118,11 +118,18 @@ const openIcon = /* html */ `
 </svg>
 `;
 
+// Emit lang only for tags this API already produces: a two-letter code,
+// zh-Hans, or zh-Hant.
+const langAttr = (code) =>
+  typeof code === "string" && /^(?:[a-z]{2}|zh-Hans|zh-Hant)$/.test(code)
+    ? ` lang="${code}"`
+    : "";
+
 const defaultLinkHtml = (link) => /* html */ `
 <li>
   <span class="link-icon" aria-hidden="true">${link.graphic}</span>
-  <span class="lead">${link.lead}</span>
-  <a class="catalyst" href="${link.url}" target="_blank" rel="noopener noreferrer">
+  <span class="lead"${langAttr(link.leadLanguage)}>${link.lead}</span>
+  <a class="catalyst"${langAttr(link.catalystLanguage)} href="${link.url}" target="_blank" rel="noopener noreferrer">
     ${link.catalyst}<span class="open-icon" aria-hidden="true">${openIcon}</span>
   </a>
 </li>
@@ -141,7 +148,7 @@ const defaultHtml = (data) => {
       data-language-query="${data.language.query}"
       data-language-selection="${data.language.selection}"
     >
-      <h2>${data.header}</h2>
+      <h2${langAttr(data.headerLanguage)}>${data.header}</h2>
       <ul class="link-list">
         ${linkList}
       </ul>
diff --git a/tests/language-fallback.test.js b/tests/language-fallback.test.js
new file mode 100644
index 0000000..08c61d0
--- /dev/null
+++ b/tests/language-fallback.test.js
@@ -0,0 +1,339 @@
+const test = require("node:test");
+const assert = require("node:assert/strict");
+const { assembleLinks } = require("../src/shared/links");
+const { assembleSnippets } = require("../src/shared/snippets");
+const { generateHtml } = require("../src/shared/templates");
+
+const icon = "taxBook";
+
+const englishCard = {
+  lead: "Help for people affected by the Los Angeles fires",
+  catalyst: "How to get disaster assistance",
+  url: "https://www.ca.gov/lafires/",
+  icon,
+  analytics: "",
+};
+
+const spanishCard = {
+  lead: "Créditos fiscales para trabajadores",
+  catalyst: "Cómo solicitar",
+  url: "https://example.com/eitc-es",
+  icon,
+  analytics: "",
+};
+
+const targets = [
+  {
+    id: "lafires",
+    translations: { en: englishCard },
+  },
+  {
+    id: "eitc",
+    translations: {
+      en: {
+        lead: "Tax credits for working",
+        catalyst: "How to apply",
+        url: "https://example.com/eitc-en",
+        icon,
+        analytics: "",
+      },
+      es: spanishCard,
+    },
+  },
+];
+
+const snippets = [
+  { placement: "header", language: "es", text: "Consulte si es elegible" },
+  { placement: "header", language: "en", text: "Check if you are eligible" },
+  { placement: "tagline", language: "en", text: "You might be able to get:" },
+  {
+    placement: "experiment_name",
+    language: "en",
+    text: "2023-08-01-resume-tracking",
+  },
+];
+
+const htmlData = (links, extras = {}) => ({
+  header: "Consulte si es elegible",
+  headerLanguage: "es",
+  links,
+  experimentName: "2023-08-01-resume-tracking",
+  experimentVariation: "lafires",
+  host: { query: "https://example.ca.gov/page", selection: "null" },
+  language: { query: "es", selection: "es" },
+  ...extras,
+});
+
+test("fallback keeps the requested language field and records the catalog language of the displayed text", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const fires = links.find((link) => link.id === "lafires");
+  const eitc = links.find((link) => link.id === "eitc");
+
+  assert.equal(fires.language, "es");
+  assert.equal(fires.lead, englishCard.lead);
+  assert.equal(fires.catalyst, englishCard.catalyst);
+  assert.equal(fires.url, englishCard.url);
+  assert.equal(fires.leadLanguage, "en");
+  assert.equal(fires.catalystLanguage, "en");
+  assert.equal(Object.hasOwn(fires, "urlLanguage"), false);
+  assert.equal(Object.hasOwn(fires, "contentLanguage"), false);
+
+  assert.equal(eitc.language, "es");
+  assert.equal(eitc.lead, spanishCard.lead);
+  assert.equal(eitc.catalyst, spanishCard.catalyst);
+  assert.equal(eitc.url, spanishCard.url);
+  assert.equal(eitc.leadLanguage, "es");
+  assert.equal(eitc.catalystLanguage, "es");
+});
+
+test("a missing Spanish field falls back to English and does not use a third language", () => {
+  const mixedCatalog = [
+    {
+      id: "third",
+      translations: {
+        en: {
+          lead: "English lead",
+          catalyst: "English catalyst",
+          url: "https://example.com/en",
+          icon,
+        },
+        fr: {
+          lead: "Texte français",
+          catalyst: "Continuer",
+          url: "https://example.com/fr",
+          icon,
+        },
+      },
+    },
+  ];
+  const [link] = assembleLinks(mixedCatalog, "es", undefined);
+  assert.equal(link.lead, "English lead");
+  assert.equal(link.catalyst, "English catalyst");
+  assert.equal(link.url, "https://example.com/en");
+  assert.equal(link.leadLanguage, "en");
+  assert.equal(link.catalystLanguage, "en");
+  assert.equal(link.language, "es");
+});
+
+test("a missing Spanish lead or catalyst still falls back to the English field", () => {
+  const [lead] = assembleLinks(
+    [
+      {
+        id: "nolead",
+        translations: {
+          en: {
+            lead: "English lead",
+            catalyst: "Go",
+            url: "https://example.com/en",
+            icon,
+          },
+          es: { catalyst: "Ir", url: "https://example.com/es", icon },
+        },
+      },
+    ],
+    "es",
+    undefined
+  );
+  assert.equal(lead.lead, "English lead");
+  assert.equal(lead.leadLanguage, "en");
+  assert.equal(lead.catalyst, "Ir");
+  assert.equal(lead.catalystLanguage, "es");
+
+  const [catalyst] = assembleLinks(
+    [
+      {
+        id: "nocat",
+        translations: {
+          en: {
+            lead: "English lead",
+            catalyst: "English go",
+            url: "https://example.com/en",
+            icon,
+          },
+          es: { lead: "Texto", url: "https://example.com/es", icon },
+        },
+      },
+    ],
+    "es",
+    undefined
+  );
+  assert.equal(catalyst.lead, "Texto");
+  assert.equal(catalyst.leadLanguage, "es");
+  assert.equal(catalyst.catalyst, "English go");
+  assert.equal(catalyst.catalystLanguage, "en");
+});
+
+test("a target with no English translation still throws", () => {
+  const spanishOnly = [
+    {
+      id: "solo",
+      translations: {
+        es: {
+          lead: "Solo español",
+          catalyst: "Continuar",
+          url: "https://example.com/solo",
+          icon,
+        },
+      },
+    },
+  ];
+  assert.throws(() => assembleLinks(spanishOnly, "en", undefined));
+});
+
+test("existing link fields and analytics parameters stay unchanged", () => {
+  const [link] = assembleLinks(targets, "es", undefined);
+  for (const key of ["id", "language", "lead", "catalyst", "url", "graphic"]) {
+    assert.equal(Object.hasOwn(link, key), true);
+  }
+
+  const hostDef = { id: "cdph_wic_elig" };
+  const [tracked] = assembleLinks(
+    [
+      {
+        id: "wic",
+        translations: {
+          en: {
+            lead: "Cash aid",
+            catalyst: "How to get WIC",
+            url: "https://myfamily.wic.ca.gov/Home/HowCanIGetWIC",
+            icon,
+            analytics: "ga",
+          },
+        },
+      },
+    ],
+    "en",
+    hostDef
+  );
+  assert.equal(
+    tracked.url,
+    "https://myfamily.wic.ca.gov/Home/HowCanIGetWIC?utm_source=cdph_wic_elig&utm_medium=referral&utm_campaign=odibr"
+  );
+
+  const [bad] = assembleLinks(
+    [
+      {
+        id: "bad",
+        translations: {
+          en: {
+            lead: "Lead",
+            catalyst: "Go",
+            url: "not a url",
+            icon,
+            analytics: "ga",
+          },
+        },
+      },
+    ],
+    "en",
+    hostDef
+  );
+  assert.equal(bad.url, "not a url");
+});
+
+test("snippet ranking is unchanged and the chosen header language is recorded", () => {
+  const result = assembleSnippets(snippets, "es", undefined);
+  assert.equal(result.header, "Consulte si es elegible");
+  assert.equal(result.headerLanguage, "es");
+  assert.equal(result.tagline, "You might be able to get:");
+  assert.equal(result.experimentName, "2023-08-01-resume-tracking");
+  assert.equal(Object.hasOwn(result, "taglineLanguage"), false);
+  assert.equal(Object.hasOwn(result, "experimentNameLanguage"), false);
+});
+
+test("HTML marks the catalog language of the heading and card text", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const html = generateHtml(htmlData(links), undefined);
+  assert.match(html, /<h2 lang="es">Consulte si es elegible<\/h2>/);
+  assert.match(
+    html,
+    /<span class="lead" lang="en">Help for people affected by the Los Angeles fires<\/span>/
+  );
+  assert.match(
+    html,
+    /<a class="catalyst" lang="en" href="https:\/\/www.ca.gov\/lafires\/"/
+  );
+  assert.match(
+    html,
+    /<span class="lead" lang="es">Créditos fiscales para trabajadores<\/span>/
+  );
+  assert.match(html, /Cómo solicitar<span class="open-icon"/);
+  assert.equal(html.includes("hreflang="), false);
+  assert.equal(html.includes("language-note"), false);
+  assert.equal(html.includes('lang="en" href="https://www.ca.gov/lafires/"') && html.includes('<a class="catalyst" lang="en"'), true);
+});
+
+test("zh-Hans is a valid lang value, and an unknown tag is omitted", () => {
+  const chinese = [
+    {
+      id: "zh",
+      translations: {
+        en: englishCard,
+        "zh-Hans": {
+          lead: "火灾援助",
+          catalyst: "如何申请",
+          url: "https://example.com/zh",
+          icon,
+        },
+      },
+    },
+  ];
+  const links = assembleLinks(chinese, "zh-Hans", undefined);
+  assert.equal(links[0].leadLanguage, "zh-Hans");
+  const html = generateHtml(
+    htmlData(links, {
+      header: "查看资格",
+      headerLanguage: "zh-Hans",
+      language: { query: "zh-Hans", selection: "zh-Hans" },
+    }),
+    undefined
+  );
+  assert.match(html, /<h2 lang="zh-Hans">查看资格<\/h2>/);
+  assert.match(html, /<span class="lead" lang="zh-Hans">火灾援助<\/span>/);
+
+  const unknown = generateHtml(
+    htmlData(
+      [
+        {
+          ...links[0],
+          leadLanguage: "not a tag",
+          catalystLanguage: "not a tag",
+          language: "es",
+        },
+      ],
+      { header: "查看资格", headerLanguage: "not a tag" }
+    ),
+    undefined
+  );
+  assert.equal(unknown.includes('lang="not a tag"'), false);
+  assert.match(unknown, /<h2>查看资格<\/h2>/);
+});
+
+test("templates still render when the language fields are absent", () => {
+  const html = generateHtml(
+    {
+      header: "Check if you are eligible",
+      links: [
+        {
+          id: "lafires",
+          language: "en",
+          lead: englishCard.lead,
+          catalyst: englishCard.catalyst,
+          url: englishCard.url,
+          graphic: "",
+        },
+      ],
+      experimentName: "2023-08-01-resume-tracking",
+      experimentVariation: "lafires",
+      host: { query: "https://example.ca.gov/page", selection: "null" },
+      language: { query: "en", selection: "en" },
+    },
+    undefined
+  );
+  assert.match(html, /<h2>Check if you are eligible<\/h2>/);
+  assert.match(
+    html,
+    /<span class="lead">Help for people affected by the Los Angeles fires<\/span>/
+  );
+  assert.match(html, /<a class="catalyst" href="https:\/\/www.ca.gov\/lafires\/"/);
+});
~~~~

## OpenDSM #661

~~~~diff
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
index 500ae81..40f47b2 100644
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
@@ -823,31 +823,29 @@ class BaselineMetrics(ArbitraryPydanticModel):
 
     @computed_field_cached_property()
     def r_squared(self) -> float:
-        """Calculate coefficient of determination (R²).
+        """Return the squared Pearson correlation between predicted and observed.
 
-        Represents the proportion of variance in the observed data that is
-        predictable from the model. Ranges from 0 to 1, with 1 indicating
-        perfect prediction.
+        This value can equal 1 for a biased prediction. Residual evaluation is
+        provided by ``nse``, subject to that property's existing denominator
+        handling.
 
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
+        """Adjust the squared Pearson correlation for the number of model parameters.
 
-        Adjusts R-squared for the number of model parameters, penalizing
-        model complexity. More appropriate than R-squared when comparing
-        models with different numbers of parameters.
+        This adjusts ``r_squared``, which is squared Pearson correlation.
 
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
~~~~
