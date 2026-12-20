# Agent 8 review packet: Caltrans / Cal-ITP GTFS validator contributions

December 20, 2026. Nothing in this packet has been posted, opened as a pull request, pushed, commented, emailed, or sent to a maintainer.

## Upstream

- Repository: [MobilityData/gtfs-validator](https://github.com/MobilityData/gtfs-validator)
- Inspected commit: `11307a562a63ec6bf28041a81e44496347bd49a5` (`master`, 2026-12-18, `ci: cache Gradle dependencies and use a Maven Central mirror (#2310)`)
- Latest release: `v9.0.1`, published 2026-12-01
- License: Apache 2.0
- Local clone used for patches: `/tmp/gtfs-agent8/gtfs-validator`
- Java used for tests: Temurin 17 (`/tmp/ws-c/jdk/jdk-17.0.21.1+2/Contents/Home`), matching CI

## California government connection

Cal-ITP, in partnership with Caltrans Division of Rail and Mass Transportation, publishes monthly GTFS quality reports at [https://reports.dds.dot.ca.gov/](https://reports.dds.dot.ca.gov/). The site FAQ states that MobilityData maintains the open-source GTFS validator used by Google Maps and other trip planners, that Cal-ITP deployed its own instance of that validator, and that each month Cal-ITP runs it on every California transit provider GTFS feed and compiles PDF reports.

Primary sources:

- Dashboard: [https://reports.dds.dot.ca.gov/](https://reports.dds.dot.ca.gov/)
- FAQ: [https://reports.dds.dot.ca.gov/faqs/](https://reports.dds.dot.ca.gov/faqs/)
- Report generator: [cal-itp/reports](https://github.com/cal-itp/reports), homepage `https://reports.dds.dot.ca.gov`, description “GTFS data quality reports for California transit providers”
- Pipeline: [cal-itp/data-infra](https://github.com/cal-itp/data-infra) `airflow/plugins/hooks/gtfs_validator_hook.py` currently lists validator `8.0.1` with `version_date` 2026-08-31. Earlier JARs remain for historical extracts.
- Upgrade tracking: [cal-itp/data-infra#5900](https://github.com/cal-itp/data-infra/issues/5900) “GTFS Schedule Validator v9.0+”, open, created 2026-12-03. Previous upgrade [cal-itp/data-infra#5331](https://github.com/cal-itp/data-infra/issues/5331) to v8.0+ is closed.
- [cal-itp/gtfs-validator-api](https://github.com/cal-itp/gtfs-validator-api) is marked deprecated and replaced by the data-infra job.
- [MobilityData/gtfs-validator-api](https://github.com/MobilityData/gtfs-validator-api) currently depends on validator `9.0.1`. That API is MobilityData infrastructure. A California government deployment of it was not demonstrated, so it is not a contribution target here.

Operational consequence: a merge to `MobilityData/gtfs-validator` `master` does not change this month’s California reports until Cal-ITP upgrades past 8.0.1. After #5900 lands, the same validator rules, report JSON, and acceptance-test machinery become the monthly California quality pipeline.

No additional repository met both tests required by the brief: a substantive independent contribution, and a demonstrated California government connection. Version-bump work in `cal-itp/data-infra` is a pin change, and #5900 is already the tracking issue.

## Contribution policies

Read from `docs/CONTRIBUTING.md` at the inspected commit, the pull-request template, CLAassistant comments on recent PRs, and the MobilityData CLA gist.

- An issue should exist before a pull request.
- Contributors are asked to share intent on MobilityData Slack `#gtfs-validators`.
- Pull request titles must use Conventional Commit prefixes.
- Google Java Style; `./gradlew test`.
- At least one core developer must approve.
- CLA is required. CONTRIBUTING.md itself does not spell out the CLA; CLAassistant comments on PRs and asks contributors to sign. The CLA text is [this gist](https://gist.github.com/barbeau/c4c2b76c40d08db13b6a58bf52666e86).
- No published AI-assisted contribution policy was found in CONTRIBUTING.md, the PR template, or repository docs. Absence of a written rule is recorded here; it is not treated as permission to skip human review, tests, or the CLA.
- Core developers listed in CONTRIBUTING.md: davidgamez, jcpitre, qcdyx, cka-y, bdferris-v2, KClough, aababilov, asvechnikov2.

## Task 1 — Actual acceptance speed

These records come from the GitHub API for merged pull requests. Issue closure was not treated as a merge. Third-party merge-time dashboards were not used.

`behind` in `gh api compare/TAG...MERGE_SHA` means the merge commit is contained in that tag.

| PR | Change | Author relationship | Opened | First substantive maintainer review | Merged | Release |
|---|---|---|---|---|---|---|
| [#2269](https://github.com/MobilityData/gtfs-validator/pull/2269) | Add `csvRowNumber` to `trip_distance_exceeds_shape_distance` | JooaoGui, first merged PR, not a public MobilityData org member | 2026-11-23 18:47 UTC | jcpitre posted the acceptance-test report 2026-11-30 18:08 UTC and approved 18:08:55 UTC | 2026-11-30 18:09 UTC | In `v9.0.0` and `v9.0.1` |
| [#2251](https://github.com/MobilityData/gtfs-validator/pull/2251) | Skip calendar rows with `start_date` after `end_date` in the service window | Srinivas-Vengaldas, first merged PR, not a public org member | 2026-11-10 06:51 UTC | davidgamez posted the acceptance-test report 2026-11-12 16:14 UTC and approved 16:52:36 UTC | 2026-11-12 16:52 UTC | In `v9.0.1` |
| [#2249](https://github.com/MobilityData/gtfs-validator/pull/2249) | Skip ZIP root `/` entry when checking for GTFS files in subfolders | draarivpatel-ui, first merged PR, not a public org member | 2026-11-09 02:35 UTC | Copilot commented 2026-11-09; first human maintainer comment is davidgamez’s acceptance report 2026-11-12 15:41 UTC; approved 15:48:07 UTC | 2026-11-12 15:49 UTC | In `v9.0.1` |
| [#2177](https://github.com/MobilityData/gtfs-validator/pull/2177) | Require transfer stop ids when `transfer_type` is empty | yasumorishima, first merged PR, not a public org member | 2026-08-26 21:42 UTC | skalexch approved 2026-08-27 17:24 UTC; davidgamez approved 2026-09-16 17:52 UTC | 2026-09-16 17:52 UTC | In `v9.0.1` |
| [#2170](https://github.com/MobilityData/gtfs-validator/pull/2170) | Validate `stair_count`, `traversal_time`, and `max_slope` against `pathway_mode` | vssinghh, first merged PR, not a public org member | 2026-08-05 05:14 UTC | skalexch commented 2026-08-05 16:45 UTC and approved 2026-08-06 18:50 UTC; jcpitre approved 2026-08-22 02:44 UTC | 2026-08-22 02:44 UTC | In `v9.0.1` |

Additional merged PRs used as speed context:

| PR | Change | Author | Opened | First maintainer review | Merged | Release |
|---|---|---|---|---|---|---|
| [#2240](https://github.com/MobilityData/gtfs-validator/pull/2240) | Transfer walking-speed validation | chajie0824, first merged PR | 2026-10-26 | ianktc commented 2026-10-28 17:34 UTC | 2026-11-16 | In `v9.0.1` |
| [#2165](https://github.com/MobilityData/gtfs-validator/pull/2165) | Use standard `fieldName` on `non_ascii_or_non_printable_char` | c-tonneslan, first merged PR | 2026-05-17 | skalexch commented 2026-08-26 | 2026-11-16 | In `v9.0.1` |
| [#2295](https://github.com/MobilityData/gtfs-validator/pull/2295) | Report detected line ending | brevitywithorion, later PR | 2026-11-27 | ianktc approved 2026-11-30 16:17 UTC | 2026-11-30 | In `v9.0.0` and `v9.0.1` |
| [#2314](https://github.com/MobilityData/gtfs-validator/pull/2314) | Retry URL downloads after HTTP 403 | brevitywithorion, later PR | 2026-12-04 | jcpitre commented 2026-12-08 23:18 UTC | 2026-12-11 | After `v9.0.1`; not in that release |

What this shows: small, tested fixes from first-time external authors have merged in two to seven days when a core developer reviews them. Spec-sensitive rules can take two to three weeks. A four-line notice-field rename sat from May to November. Acceptance-test comments on same-repository PRs are posted by maintainers; fork PRs currently fail to receive that comment (#1960).

## Task 2 — Named issues and backlog

All of the following were still open and unassigned on 2026-12-20.

| Issue | Status | Existing PR / claimant | Decision |
|---|---|---|---|
| [#1775](https://github.com/MobilityData/gtfs-validator/issues/1775) | Open, tests/flex. jcpitre checklist: put unparsable files in validation JSON; acceptance JSON list of `feed_id` and unparsable file; PR comment summary | No PR | Implement. Specified reporting change. |
| [#1637](https://github.com/MobilityData/gtfs-validator/issues/1637) | Open bug, `Needs discussion`. Validator uses JVM timezone for “today”. | No PR. Related merged refactor #1636. | Reproduce and implement a local patch. Maintainer agreement still required on fallback rules. |
| [#1960](https://github.com/MobilityData/gtfs-validator/issues/1960) | Open bug. Fork acceptance comments fail with `Resource not accessible by integration`. | No PR. mackenziereading19 proposed a two-stage `workflow_run` on 2026-09-03; no maintainer reply on the issue. | Implement locally. Maintainer agreement required on the privileged workflow. GitHub permission behavior cannot be proven without opening a fork PR. |
| [#1701](https://github.com/MobilityData/gtfs-validator/issues/1701) | Open, `Needs discussion`, new rule. Some feeds have huge stop-to-shape gaps. | No comments, no PR | Do not implement a new rule. Current `stop_too_far_from_shape` already warns at 100 m. Reproduced: a Los Angeles stop with a New York shape produced 2 `stop_too_far_from_shape` warnings. |
| [#1692](https://github.com/MobilityData/gtfs-validator/issues/1692) | Open. Compare PR acceptance results with previous release analytics. | No comments, no PR | Do not implement. Needs a release-analytics source of truth and feed-ID comparison design. |
| [#2325](https://github.com/MobilityData/gtfs-validator/issues/2325) | Open. Unused-stop notice. | mackenziereading19 expressed interest 2026-12-18 | Skip, as instructed. |
| [#2262](https://github.com/MobilityData/gtfs-validator/issues/2262) | Open. `stop_without_stop_time` fires for GTFS-Realtime `assigned_stop_id` platforms. | No comments, no PR | Reproduce only. Exemption is a policy change. Reproduced: 2 warnings for `NHV:track:1` and `NHV:track:2`. |
| [#1922](https://github.com/MobilityData/gtfs-validator/issues/1922) | Open, `Needs discussion`, new rule for first/last stop vs shape endpoints | — | Skip. Threshold not agreed. |
| [#2311](https://github.com/MobilityData/gtfs-validator/issues/2311), [#2319](https://github.com/MobilityData/gtfs-validator/issues/2319), [#2321](https://github.com/MobilityData/gtfs-validator/issues/2321), [#2322](https://github.com/MobilityData/gtfs-validator/issues/2322), [#2222](https://github.com/MobilityData/gtfs-validator/issues/2222), [#2214](https://github.com/MobilityData/gtfs-validator/issues/2214), [#2221](https://github.com/MobilityData/gtfs-validator/issues/2221), [#2326](https://github.com/MobilityData/gtfs-validator/issues/2326), [#1800](https://github.com/MobilityData/gtfs-validator/issues/1800) | Open | Open PRs #2313, #2320, #2329, #2291, #2290, #2255, #2331, #2296 | Skip to avoid duplicating active work. |

Ready-labeled items that remain are mostly new rules already claimed by open PRs, documentation, desktop signing, or memory instrumentation. Cosmetic work was not selected.

## Qualified contribution 1 — #1775 unparsable-row reporting

### Upstream and issue

- Repo/commit: `MobilityData/gtfs-validator` `11307a562a63ec6bf28041a81e44496347bd49a5`
- Issue: [https://github.com/MobilityData/gtfs-validator/issues/1775](https://github.com/MobilityData/gtfs-validator/issues/1775)
- Diff: `patches/1775-unparsable-rows.patch`

### What the patch does

When a GTFS file has valid headers but at least one unparsable row, `CsvFileLoader` marks the table `UNPARSABLE_ROWS` and drops the parsed entities. That is a consequential validation outcome: stop times, shapes, or fares in that file disappear from later checks.

The patch:

1. Writes `summary.unparsableFiles` in `report.json` from table status.
2. Adds `unparsableRows` to `acceptance_report.json`: feed count plus `{sourceId, sourceUrl, files}`.
3. Adds an “Unparsable rows” section to the acceptance-test PR comment.
4. Does not infer files from notice samples. Samples are truncated, and field notices such as `invalid_email` are not the table-status source of truth.

### Reproduction

Feed: `repro/unparsable.zip`. `stop_times.txt` contains `arrival_time=not-a-time`. The agency URL `https://example.test` is also rejected as `invalid_url`, so `agency.txt` is unparsable as well.

Command, after applying the patch and building the CLI jar:

```
java -jar cli/build/libs/gtfs-validator-*-cli.jar -i repro/unparsable.zip -o /tmp/out --skip_validator_update
```

Observed `report.json` summary, saved as `repro/1775-unparsable-report.json`:

```
unparsableFiles: ["agency.txt", "stop_times.txt"]
notice codes include invalid_time, invalid_url
```

On current master, that summary field is absent, and the acceptance comparator has no unparsable-row section.

### Tests

```
JAVA_HOME=.../jdk-17 ./gradlew test spotlessCheck
```

Result: BUILD SUCCESSFUL, 2026-12-20. Includes `:output-comparator:test`, `FeedMetadataTest.unparsableFiles_listsTablesWithUnparsableRows`, `JsonReportSummaryGeneratorTest`, `MetadataDocumentationTest`, and `UnparsableRowsCollectorTest`.

The patch does not add or remove validation notices. Valid feeds keep `unparsableFiles: []`.

### Proposed pull request

**Title:** `feat: report unparsable rows by file in validation and acceptance tests`

**Body:**

```
## Summary
- Record files whose table status is UNPARSABLE_ROWS in report.json as summary.unparsableFiles.
- Add those files to the acceptance-test JSON, grouped by feed id and URL.
- Show the same grouping in the acceptance-test PR comment.

Fixes #1775

## Expected behavior
A feed with an unparsable stop_times.txt row lists stop_times.txt in summary.unparsableFiles.
The acceptance report lists that feed and file. Feeds whose files all parse are omitted from the unparsable-rows section.

Notice samples are not used to reconstruct the file list, because samples are truncated.

## Tests
./gradlew test
```

### Acceptance speed, approval, California effect

This is a specified reporting change on an open issue with a maintainer checklist and no assignee. Comparable first-time reporting/notice PRs have merged in about a week when reviewed. Before opening: share intent on Slack, sign the CLA, keep the PR in draft until ready. No new validation rule is proposed.

If accepted and later picked up by Cal-ITP after the v9 pipeline upgrade, monthly California reports and MobilityData acceptance runs can see which feeds lost whole files to parse failures, instead of treating a dropped `stop_times.txt` as a merely incomplete notice list.

### Maintainer approval required before opening a PR

Standard process only: Slack intent, CLA, issue already exists. No extra policy decision is required for the reporting fields described in the issue checklist.

---

## Qualified contribution 2 — #1637 agency-timezone validation date

### Upstream and issue

- Repo/commit: `MobilityData/gtfs-validator` `11307a562a63ec6bf28041a81e44496347bd49a5`
- Issue: [https://github.com/MobilityData/gtfs-validator/issues/1637](https://github.com/MobilityData/gtfs-validator/issues/1637)
- Diff: `patches/1637-agency-timezone-date.patch`

### Reproduction on current master

Feed: `repro/tz.zip`. Agency timezone `America/Los_Angeles`. `feed_end_date=20261226`. No `--date`.

On 2026-12-20, local dates were:

- `Pacific/Kiritimati`: 2026-12-20
- `Pacific/Pago_Pago`: 2026-12-19
- `America/Los_Angeles`: 2026-12-19

Master results, saved under `repro/tz/`:

| JVM TZ | `dateForValidation` | Notice |
|---|---|---|
| Pacific/Kiritimati | 2026-12-20 | `feed_expiration_date7_days` (`currentDate=20261220`) |
| Pacific/Pago_Pago | 2026-12-19 | `feed_expiration_date30_days` (`currentDate=20261219`) |

The same California agency feed therefore receives different expiration warnings depending on where the validator process runs. Cal-ITP’s monthly run is exactly this class of deployment: a pipeline machine validating feeds whose agencies are in `America/Los_Angeles`.

### What the patch does

- Loads `agency.txt` before other files.
- If the caller did not pass `--date`, sets the validation date to today in the agency time zone.
- Leaves `--date` explicit and unchanged.
- If `agency.txt` is missing, unparsable, or lists more than one time zone, keeps the JVM date.
- Writes the date actually used into `report.json`.

`FeedExpirationDateValidator` is a single-entity validator that runs while `feed_info.txt` loads, and `FeedValidTodayValidator` is a single-file validator on `feed_info.txt`. Files otherwise load in parallel, so agency must load first.

### Reproduction after the patch

Saved under `repro/tz-fixed/`:

| Run | `dateForValidation` | Notice |
|---|---|---|
| TZ=Pacific/Kiritimati, no `--date` | 2026-12-19 | `feed_expiration_date30_days` |
| TZ=Pacific/Pago_Pago, no `--date` | 2026-12-19 | `feed_expiration_date30_days` |
| TZ=Pacific/Kiritimati, `--date 2026-12-20` | 2026-12-20 | `feed_expiration_date7_days` |

Both JVM zones now match the Los Angeles calendar date. Explicit `--date` still wins.

### Tests

```
JAVA_HOME=.../jdk-17 ./gradlew test spotlessCheck
```

Result: BUILD SUCCESSFUL, 2026-12-20. New tests: `AgencyValidationDateTest` (explicit date kept; Los Angeles date used at 05:30 UTC; missing agency falls back; mixed time zones fall back), `DateForValidationTest.setDate_replacesTheValidationDate`, CLI `--date` marks the date explicit.

The patch changes date-based notices only when the JVM calendar date differs from the agency calendar date. Feeds validated with `--date` keep current behavior.

### Proposed pull request

**Title:** `fix: use the agency time zone for the default validation date`

**Body:**

```
## Summary
- Use the current date in agency_timezone when --date is omitted.
- Load agency.txt before other files so feed_info expiration checks see that date.
- Keep --date as an explicit override.
- If agency.txt is missing, unparsable, or contains more than one time zone, keep the JVM date.

Fixes #1637

## Expected behavior
A Los Angeles feed validated at 05:30 UTC uses the previous calendar date in America/Los_Angeles, not the UTC date.
The same feed with --date 2026-12-20 uses 2026-12-20 in every JVM time zone.

## Tests
./gradlew test
```

### Acceptance speed, approval, California effect

The issue is labeled `Needs discussion`. Brady Hunsaker asked in 2024 what to do when the timezone is invalid. This patch’s fallback is: invalid or mixed time zones keep the JVM date. That fallback needs maintainer agreement before a PR is opened.

If accepted, California monthly validation would stop depending on the pipeline host’s clock date. Around UTC midnight, Los Angeles is still on the previous local date; expiration, “feed valid today”, and service-window notices would follow the agency calendar.

### Maintainer approval required before opening a PR

Yes. Confirm:

1. Default date should be agency-local, not UTC or JVM-local.
2. Mixed agency time zones should fall back to the JVM date.
3. Invalid time zones should fall back to the JVM date.
4. Loading `agency.txt` first is acceptable.

---

## Qualified contribution 3 — #1960 fork acceptance-test comments

### Upstream and issue

- Repo/commit: `MobilityData/gtfs-validator` `11307a562a63ec6bf28041a81e44496347bd49a5`
- Issue: [https://github.com/MobilityData/gtfs-validator/issues/1960](https://github.com/MobilityData/gtfs-validator/issues/1960)
- Diff: `patches/1960-fork-acceptance-comment.patch`

### Current failure

`.github/workflows/acceptance_test.yml` runs on `pull_request`, executes the proposed validator, then posts the summary with `GITHUB_TOKEN`. For fork PRs that token is read-only. The issue records `Resource not accessible by integration`. First-time external contributors typically open PRs from forks, so they currently do not receive the acceptance-test comment that maintainers use on same-repository PRs such as #2269 and #2251.

### What the patch does

- Same-repository PRs still comment from the acceptance workflow.
- Fork PRs write `pr-comment.md`, the PR number, and the head SHA as an artifact.
- A new `workflow_run` workflow downloads that artifact, checks out only the default branch, validates the artifact shape, verifies the PR is open, from a fork, and still at that SHA, then posts the comment.
- The privileged workflow does not check out or execute fork code.

### Tests

Local:

```
python3 scripts/validate_acceptance_comment_artifact_test.py
```

3 tests passed: valid artifact accepted; non-numeric PR number rejected; empty comment rejected.

```
ruby -ryaml -e 'YAML.load_file(...)'
```

Both workflow files parse. Workflow name `Rule acceptance tests` matches the `workflow_run` trigger.

GitHub token permissions for fork `workflow_run` cannot be exercised without opening a public fork PR. That test is intentionally not run.

### Proposed pull request

**Title:** `fix: post acceptance-test comments on fork pull requests`

**Body:**

```
## Summary
- Keep acceptance tests on pull_request.
- For fork PRs, upload the generated comment instead of posting it with the read-only token.
- Add a workflow_run job on the base repository that posts the comment after verifying the PR number, head SHA, and fork status.
- Do not check out or execute fork code in the privileged workflow.

Fixes #1960

## Expected behavior
A same-repository PR still receives the acceptance comment from acceptance_test.yml.
A fork PR receives the same comment from acceptance_test_comment.yml after the acceptance run completes.

## Tests
python3 scripts/validate_acceptance_comment_artifact_test.py
```

### Acceptance speed, approval, California effect

davidgamez opened this bug. A two-stage design was proposed on the issue and has no maintainer reply. Opening a PR without agreement on `workflow_run` permissions would be premature.

If accepted, external contributors whose patches affect California-relevant rules would actually see the Mobility Database acceptance result on the PR. That is the review signal maintainers already use to decide whether a change breaks real feeds.

### Maintainer approval required before opening a PR

Yes. Confirm the two-stage `workflow_run` design, artifact retention, and that posting untrusted comment text after SHA verification is acceptable.

---

## Issues investigated and not patched

### #1701 stop-to-shape

`ShapeToStopMatchingValidator` already emits `stop_too_far_from_shape` when a served stop is more than 100 m from the trip shape. Reproduction `repro/shape.zip` placed Los Angeles stops on a New York shape and produced 2 warnings. A stricter or additional rule needs a threshold discussion. No patch.

### #1692 release-analytics comparison

The request is to compare a PR’s acceptance feed IDs with the previous release analytics, separating new-logic changes from unrelated drift since the last release. That needs a stored release baseline and a comparison job. No patch.

### #2262 platform stops used only by GTFS-Realtime

Reproduced with `repro/platform.zip`: `stop_without_stop_time` fires for `NHV:track:1` and `NHV:track:2`. The proposed exemption is a policy change. No patch.

### #2325 unused stop

Open, and another contributor expressed interest on 2026-12-18. Not duplicated.

## What was not done

- No pull request, issue comment, Slack message, or email.
- No Cal-ITP pipeline change. California currently pins validator 8.0.1; upgrading that pin is already tracked in data-infra #5900.
- No new validation rule.

## Packet contents

- `REVIEW_PACKET.md` — this file
- `patches/1775-unparsable-rows.patch`
- `patches/1637-agency-timezone-date.patch`
- `patches/1960-fork-acceptance-comment.patch`
- `repro/` — feeds and validator reports used above
