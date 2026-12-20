# Final review: MobilityData GTFS Schedule Validator

Date: 2026-12-20. Nothing in this file has been published, pushed, forked, opened as an issue or pull request, sent to a maintainer, or signed.

## Upstream

- Repository: https://github.com/MobilityData/gtfs-validator
- Commit: `11307a562a63ec6bf28041a81e44496347bd49a5`
- Commit message: `ci: cache Gradle dependencies and use a Maven Central mirror (#2310)`
- Commit date: 2026-12-18T16:50:21Z
- Latest release checked: `v9.0.1`, published 2026-12-01T19:36:21Z
- Java used for tests: Temurin 17
- Both patches below apply independently to this commit with `git apply --check`.

California operational use: Cal-ITP publishes monthly GTFS quality reports at https://reports.dds.dot.ca.gov/. The site FAQ states that Cal-ITP deployed an instance of the MobilityData validator and runs it each month on California feeds. `cal-itp/data-infra` currently pins validator `8.0.1`. Issue https://github.com/cal-itp/data-infra/issues/5900 tracks an upgrade to v9.0+. A merge to validator `master` does not change the current California pin until that upgrade lands.

Cal-ITP’s validator hook reads `report.json` and extracts `notices`. It does not currently require `summary.unparsableFiles`.

## Contribution requirements

Read from `docs/CONTRIBUTING.md` at the inspected commit, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/semantic.yml`, and CLAassistant comments on recent pull requests.

- An issue should exist before a pull request.
- Contributors are asked to share intent on MobilityData Slack `#gtfs-validators`.
- Pull request titles must use a Conventional Commit prefix. `semantic.yml` validates the title only.
- Google Java Style. Local tests: `./gradlew test`.
- At least one core developer must approve.
- CLA is required. CLAassistant comments on pull requests and asks contributors to sign. CLA text: https://gist.github.com/barbeau/c4c2b76c40d08db13b6a58bf52666e86
- No published AI-assisted contribution policy was found in `docs/CONTRIBUTING.md`, the pull request template, or the other files under `docs/`.
- Core developers listed in CONTRIBUTING.md: davidgamez, jcpitre, qcdyx, cka-y, bdferris-v2, KClough, aababilov, asvechnikov2.

## External-contributor merge examples

These records are GitHub pull request objects, reviews, and comments. Issue closure was not used as a merge date. `behind` in `compare/v9.0.1...MERGE_SHA` means the merge commit is contained in `v9.0.1`.

| PR | Author | Opened | First substantive maintainer review | Merged | In v9.0.1 |
|---|---|---|---|---|---|
| https://github.com/MobilityData/gtfs-validator/pull/2269 | JooaoGui, 1 merged PR, not a public MobilityData org member | 2026-11-23T18:47:01Z | jcpitre acceptance report 2026-11-30T18:08:43Z; approved 2026-11-30T18:08:55Z | 2026-11-30T18:09:51Z | yes (`behind`) |
| https://github.com/MobilityData/gtfs-validator/pull/2251 | Srinivas-Vengaldas, 1 merged PR, not a public org member | 2026-11-10T06:51:32Z | davidgamez acceptance report 2026-11-12T16:14:03Z; approved 2026-11-12T16:52:36Z | 2026-11-12T16:52:52Z | yes |
| https://github.com/MobilityData/gtfs-validator/pull/2249 | draarivpatel-ui, 1 merged PR, not a public org member | 2026-11-09T02:35:50Z | Copilot review 2026-11-09T02:37:18Z; first human maintainer comment is davidgamez acceptance report 2026-11-12T15:41:06Z; approved 2026-11-12T15:48:07Z | 2026-11-12T15:49:16Z | yes |
| https://github.com/MobilityData/gtfs-validator/pull/2177 | yasumorishima, 1 merged PR, not a public org member | 2026-08-26T21:42:07Z | skalexch approved 2026-08-27T17:24:00Z | 2026-09-16T17:52:47Z | yes |
| https://github.com/MobilityData/gtfs-validator/pull/2170 | vssinghh, first of 5 merged PRs, not a public org member | 2026-08-05T05:14:37Z | skalexch commented 2026-08-05T16:45:42Z; approved 2026-08-06T18:50:35Z; jcpitre approved 2026-08-22T02:44:03Z | 2026-08-22T02:44:22Z | yes |

Additional merged pull requests checked the same way:

| PR | Author | Opened | First maintainer review | Merged | In v9.0.1 |
|---|---|---|---|---|---|
| https://github.com/MobilityData/gtfs-validator/pull/2240 | chajie0824 | 2026-10-26T05:03:19Z | ianktc commented 2026-10-28T17:34:03Z | 2026-11-16T15:15:58Z | yes |
| https://github.com/MobilityData/gtfs-validator/pull/2165 | c-tonneslan | 2026-05-17T23:39:46Z | skalexch commented 2026-08-26T14:57:10Z | 2026-11-16T19:02:29Z | yes |
| https://github.com/MobilityData/gtfs-validator/pull/2295 | brevitywithorion | 2026-11-27T19:31:44Z | ianktc approved 2026-11-30T16:17:12Z | 2026-11-30T16:53:12Z | yes |
| https://github.com/MobilityData/gtfs-validator/pull/2314 | brevitywithorion | 2026-12-04T17:39:57Z | jcpitre commented 2026-12-09T00:43:24Z | 2026-12-11T17:46:56Z | no (`ahead`) |

## Current competing work

Checked 2026-12-20 against open issues and open pull requests.

| Issue | State | Assignee | Open PR | Other claimant | Disposition |
|---|---|---|---|---|---|
| #1775 | open | none | none | none | Submission-ready local patch |
| #1637 | open, Needs discussion | none | none | none | Preserve local patch; ask about fallback |
| #1960 | open | none | none | mackenziereading19 offered to implement the two-stage workflow on 2026-09-03; no later comment releasing the work | Hold |
| #1701 | open, Needs discussion, new rule | none | none | none | No patch |
| #1692 | open | none | none | none | No patch |
| #2262 | open | none | none | none | No patch |
| #2325 | open, new rule | none | none | mackenziereading19 expressed interest 2026-12-18 | Do not duplicate |

Open pull requests on 2026-12-20 include #2331, #2329, #2320, #2313, #2296, #2291, #2290, and #2255. None of those implement #1775, #1637, or #1960.

---

## Contribution 1 — Issue 1775

Issue: https://github.com/MobilityData/gtfs-validator/issues/1775

Maintainer comment by jcpitre, 2024-06-03T14:42:41Z:

```
Tasks:

- [ ] Determine where in the report to put this information (it might already be there) 
   - [ ] Decide what language to use for flagging this in the report
- [ ] Put it in validation report (json)
- [ ] Add to acceptance tests: json and PR comments
   - [ ] In the PR comment: summary # of feeds with unparseable rows and files associated with it
   - [ ] In json: have a list of feed_id, unparseable_file
```

The issue body asks to see, in the acceptance tests, which feeds have unparseable rows, grouped by file.

### Requirement check

| Requirement | Result |
|---|---|
| Location in the report | Current `report.json` lists filenames in `summary.files` and does not list table status. The patch adds `summary.unparsableFiles`. |
| Language | Uses the existing validator term `UNPARSABLE_ROWS` / `unparsableFiles` / `unparsableRows`. |
| Validation report JSON | `summary.unparsableFiles` is a sorted list of files whose table status is `UNPARSABLE_ROWS`. |
| Acceptance-test JSON | `unparsableRows.feedCount` and `unparsableRows.feeds[]` with `sourceId`, `sourceUrl`, and `files`. |
| PR comment summary | Section `### Unparsable rows` with feed count and a Dataset / Files table. Empty case: `No feeds had unparsable rows.` |
| Grouping and deduplication | Files are unique and sorted. Feeds are unique by `sourceId` and ordered by `sourceId`. A later report for the same `sourceId` replaces the earlier one. |
| Empty-result behavior | Valid feeds write `unparsableFiles: []`. Feeds with an empty list are omitted from the acceptance section. |
| Backward compatibility | Existing `JsonReportSummary` constructors remain and pass `null` for the new field. Gson omits nulls, so a summary built without feed metadata does not emit the field. `ValidationReportDeserializer` ignores unknown summary fields other than timings. Reports that lack `summary.unparsableFiles` contribute no files; notices are not used to reconstruct the list. |
| Regression coverage | Unit tests listed below. Full `./gradlew test spotlessCheck` passed. |
| Existing report consumers | Extra JSON fields are ignored by Gson consumers that bind only known fields. Cal-ITP’s hook reads `notices`. The web rules page documents summary fields from generated `summary-metadata.json`, which the annotation processor regenerates at compile time. That file is gitignored. |
| Notices unchanged | Master and patched runs of `repro/unparsable.zip` produced the same notice codes, severities, and totals. |

`INVALID_HEADERS` is not listed. The issue asks for unparsable rows, which `TableStatus.UNPARSABLE_ROWS` already defines as valid headers with at least one unparsable row.

Out-of-memory sources stay excluded, matching the existing acceptance-test rule that those datasets are left out of every other check. If `latest.json` exists, unparsable files are read even when the source is later marked corrupted because the reference report is missing.

### Reproduction

Feed: `execution/agent-8-caltrans-gtfs/repro/unparsable.zip`. `stop_times.txt` has `arrival_time=not-a-time`. `agency.txt` has `agency_url=https://example.test`, which the current validator treats as `invalid_url`, so `agency.txt` is also `UNPARSABLE_ROWS`.

Master `report.json` summary has no `unparsableFiles` field. Saved as `repro/1775-master-unparsable-report.json`.

Patched command:

```
java -jar cli/build/libs/gtfs-validator-0.1.0-SNAPSHOT-cli.jar -i repro/unparsable.zip -o /tmp/out --skip_validator_update
```

Patched `summary.unparsableFiles`: `["agency.txt", "stop_times.txt"]`. Saved as `repro/1775-unparsable-report.json`.

A second feed, `repro/tz.zip`, produced `unparsableFiles: []`.

Local acceptance comparison of those two patched reports:

```
java -jar output-comparator/build/libs/output-comparator-*-cli.jar \
  --report_directory /tmp/gtfs-agent8/acc-1775/reports \
  --source_urls /tmp/gtfs-agent8/acc-1775/sources.json \
  --new_error_threshold 1 \
  --percent_invalid_datasets_threshold 1 \
  --percent_corrupted_sources 2 \
  --reference_report_name reference.json \
  --latest_report_name latest.json \
  --output_base /tmp/gtfs-agent8/acc-1775/out \
  --report_only
```

Observed `acceptance_report.json` fragment, saved as `repro/1775-acceptance-report.json`:

```
"unparsableRows": {
  "feedCount": 1,
  "feeds": [
    {
      "sourceId": "mdb-unparsable",
      "sourceUrl": "https://example.test/unparsable.zip",
      "files": ["agency.txt", "stop_times.txt"]
    }
  ]
}
```

Observed PR-comment section, saved as `repro/1775-acceptance-summary.md`:

```
### Unparsable rows
<details>
<summary><strong>1 feed(s) had unparsable rows.</strong></summary>

| Dataset | Files |
|---------|-------|
| mdb-unparsable | agency.txt, stop_times.txt |

</details>

```

### Tests

```
JAVA_HOME=/tmp/ws-c/jdk/jdk-17.0.21.1+2/Contents/Home ./gradlew test spotlessCheck
```

Result on 2026-12-20 after the 1775 patch: `BUILD SUCCESSFUL in 45s`.

New and modified tests, all included in the diff below:

- `FeedMetadataTest.unparsableFiles_listsTablesWithUnparsableRows`
- `FeedMetadataTest.unparsableFiles_emptyWhenNoTableHasUnparsableRows`
- `FeedMetadataTest.unparsableFiles_emptyWhenTableMetadataIsMissing`
- `JsonReportSummaryGeneratorTest.withFeedMetadataWithConfigTest` expected JSON now includes `"unparsableFiles":[]`
- `JsonReportSummaryGeneratorTest.withFeedMetadataNoConfigTest` expected JSON now includes `"unparsableFiles":[]`
- `JsonReportSummaryGeneratorTest.withFeedMetadataIncludesUnparsableFiles`
- `UnparsableRowsCollectorTest.summaryUnparsableFiles_areGroupedByFeed`
- `UnparsableRowsCollectorTest.missingSummaryField_doesNotInferFilesFromNotices`
- `UnparsableRowsCollectorTest.duplicateFilesAndRepeatedFeed_areDeduplicated`
- `UnparsableRowsCollectorTest.missingReport_isOmitted`
- `UnparsableRowsCollectorTest.feedWithoutUnparsableRows_isOmitted`
- `ValidationReportComparatorTest.acceptanceReport` now asserts empty `unparsableRows`
- `ValidationReportComparatorTest.unparsableRows_areGroupedByFeedAndFile`
- `ValidationReportComparatorTest.addedErrorNotice_summaryString` now expects the empty unparsable-rows section
- `MainTest-*.json` goldens now include `"unparsableRows": {"feedCount": 0, "feeds": []}`
- `MetadataDocumentationTest` passed after compile regenerated `summary-metadata.json`

### Proposed pull request

Title:

```
feat: report unparsable rows by file in validation and acceptance tests
```

Body:

```
## Summary
- Record files whose table status is UNPARSABLE_ROWS in report.json as summary.unparsableFiles.
- Add those files to acceptance_report.json as unparsableRows, grouped by source id and URL.
- Show the feed count and file list in the acceptance-test PR comment.

Fixes #1775

## Expected behavior
A feed with an unparsable stop_times.txt row lists stop_times.txt in summary.unparsableFiles.
The acceptance report lists that feed and file. Feeds whose files all parse write unparsableFiles as [] and are omitted from the unparsable-rows section.
Reports that do not contain summary.unparsableFiles contribute no files. Notice samples are not used to reconstruct the list.

## Tests
./gradlew test
```

Maintainer approval required before opening: standard process only. Share intent on Slack, sign the CLA, keep the pull request in draft until ready. The issue already exists. No new validation rule is proposed.

What acceptance would change: validation reports and acceptance runs would list the files dropped because of unparsable rows, instead of leaving that table status only in loader internals and truncated notice samples.

### Complete diff

```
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
index 47a9d47..b747366 100644
--- a/docs/ACCEPTANCE_TESTS.md
+++ b/docs/ACCEPTANCE_TESTS.md
@@ -38,7 +38,8 @@ reports are gathered in a single folder (`output`) and compared - the percentage
 is output to the console.  The final acceptance test report is output at `acceptance_report.json`.
 It includes a summary of both new notice types and dropped notice types.  It also contains a list of
 "corrupted" sources: sources that could not be taken into account while generating the acceptance test 
-report because of I/O errors, or missing file.  
+report because of I/O errors, or missing file. The same report lists feeds whose latest validation
+found unparsable rows, grouped by file, so maintainers can see how common those parse failures are.
 
 To finish with, a comment that sums up the acceptance test result is issued on the PR.
 
@@ -95,6 +96,16 @@ Example output:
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
+    ]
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
index 0000000..5be8a43
--- /dev/null
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollector.java
@@ -0,0 +1,104 @@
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
+import java.util.Set;
+import java.util.TreeMap;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableFileFeed;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableRowsSummary;
+
+/**
+ * Collects feeds whose latest validation report lists files with {@code UNPARSABLE_ROWS}.
+ *
+ * <p>The source of truth is {@code summary.unparsableFiles} in the validation report. Notice
+ * samples are truncated, so they cannot be used to recover the full set of files.
+ */
+public class UnparsableRowsCollector {
+
+  private final TreeMap<String, UnparsableFileFeed> feeds = new TreeMap<>();
+
+  public void addLatestReport(String sourceId, String sourceUrl, Path latestReportPath) {
+    List<String> files = readUnparsableFiles(latestReportPath);
+    if (files.isEmpty()) {
+      feeds.remove(sourceId);
+    } else {
+      feeds.put(sourceId, UnparsableFileFeed.create(sourceId, sourceUrl, files));
+    }
+  }
+
+  public UnparsableRowsSummary toReport() {
+    return UnparsableRowsSummary.create(feeds.size(), new ArrayList<>(feeds.values()));
+  }
+
+  public String generateLogString() {
+    StringBuilder b = new StringBuilder();
+    b.append("### Unparsable rows\n");
+    if (feeds.isEmpty()) {
+      b.append("No feeds had unparsable rows.\n");
+      return b.toString();
+    }
+    b.append(
+        String.format(
+            "<details>\n<summary><strong>%d feed(s) had unparsable rows.</strong></summary>\n\n",
+            feeds.size()));
+    b.append("| Dataset | Files |\n");
+    b.append("|---------|-------|\n");
+    for (UnparsableFileFeed feed : feeds.values()) {
+      b.append("| ")
+          .append(feed.sourceId())
+          .append(" | ")
+          .append(String.join(", ", feed.files()))
+          .append(" |\n");
+    }
+    b.append("\n</details>");
+    return b.toString();
+  }
+
+  static List<String> readUnparsableFiles(Path reportPath) {
+    if (!Files.exists(reportPath)) {
+      return List.of();
+    }
+    try {
+      JsonObject root = JsonParser.parseString(Files.readString(reportPath)).getAsJsonObject();
+      if (!root.has("summary") || !root.get("summary").isJsonObject()) {
+        return List.of();
+      }
+      JsonObject summary = root.getAsJsonObject("summary");
+      if (!summary.has("unparsableFiles") || !summary.get("unparsableFiles").isJsonArray()) {
+        return List.of();
+      }
+      return sortedUnique(jsonStringArray(summary.getAsJsonArray("unparsableFiles")));
+    } catch (IOException | RuntimeException e) {
+      return List.of();
+    }
+  }
+
+  private static List<String> jsonStringArray(JsonArray array) {
+    List<String> values = new ArrayList<>();
+    for (JsonElement element : array) {
+      if (element.isJsonPrimitive()) {
+        values.add(element.getAsString());
+      }
+    }
+    return values;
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
index 0000000..1aff293
--- /dev/null
+++ b/output-comparator/src/main/java/org/mobilitydata/gtfsvalidator/outputcomparator/model/report/UnparsableRowsSummary.java
@@ -0,0 +1,16 @@
+package org.mobilitydata.gtfsvalidator.outputcomparator.model.report;
+
+import com.google.auto.value.AutoValue;
+import java.util.List;
+
+/** Feeds in the latest acceptance-test run that had unparsable rows, grouped by file. */
+@AutoValue
+public abstract class UnparsableRowsSummary {
+  public abstract int feedCount();
+
+  public abstract List<UnparsableFileFeed> feeds();
+
+  public static UnparsableRowsSummary create(int feedCount, List<UnparsableFileFeed> feeds) {
+    return new AutoValue_UnparsableRowsSummary(feedCount, feeds);
+  }
+}
diff --git a/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java
index 38025aa..dacc5ce 100644
--- a/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java
+++ b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/cli/ValidationReportComparatorTest.java
@@ -29,6 +29,7 @@ import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.AcceptanceRe
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.AffectedSource;
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.ChangedNotice;
 import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.CorruptedSources;
+import org.mobilitydata.gtfsvalidator.outputcomparator.model.report.UnparsableFileFeed;
 
 public class ValidationReportComparatorTest {
 
@@ -106,6 +107,53 @@ public class ValidationReportComparatorTest {
     assertThat(corruptedSources.sourceIdCount()).isEqualTo(4);
     assertThat(corruptedSources.corruptedSourcesCount()).isEqualTo(1);
     assertThat(corruptedSources.corruptedSources()).containsExactly("feed-id-c");
+    assertThat(report.unparsableRows().feedCount()).isEqualTo(0);
+    assertThat(report.unparsableRows().feeds()).isEmpty();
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
+    assertThat(result.report().corruptedSources().corruptedSources()).containsExactly("feed-id-c");
   }
 
   @Test
@@ -168,6 +216,8 @@ public class ValidationReportComparatorTest {
                 + "0 out of 2 sources (~0 %) are corrupted.\n\n\n\n"
                 + "### 💾 Out of Memory Check\n"
                 + "No datasets experienced an OutOfMemoryError.\n\n\n"
+                + "### Unparsable rows\n"
+                + "No feeds had unparsable rows.\n\n\n"
                 + "### ⏱️ Performance Assessment\n\n"
                 + "No performance data to compare.\n\n");
   }
@@ -613,4 +663,18 @@ public class ValidationReportComparatorTest {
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
index 0000000..d01cbd5
--- /dev/null
+++ b/output-comparator/src/test/java/org/mobilitydata/gtfsvalidator/outputcomparator/io/UnparsableRowsCollectorTest.java
@@ -0,0 +1,132 @@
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
+    assertThat(result.feeds())
+        .containsExactly(
+            UnparsableFileFeed.create(
+                "mdb-1", "https://example.test/1.zip", List.of("shapes.txt", "stop_times.txt")));
+    assertThat(collector.generateLogString()).contains("mdb-1");
+    assertThat(collector.generateLogString()).contains("shapes.txt, stop_times.txt");
+  }
+
+  @Test
+  public void missingSummaryField_doesNotInferFilesFromNotices() throws IOException {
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
+    assertThat(collector.toReport().feedCount()).isEqualTo(0);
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
+    assertThat(result.feeds())
+        .containsExactly(
+            UnparsableFileFeed.create("mdb-4", "https://example.test/4.zip", List.of("agency.txt")),
+            UnparsableFileFeed.create(
+                "mdb-5", "https://example.test/5.zip", List.of("shapes.txt", "stop_times.txt")))
+        .inOrder();
+  }
+
+  @Test
+  public void missingReport_isOmitted() {
+    UnparsableRowsCollector collector = new UnparsableRowsCollector();
+    collector.addLatestReport(
+        "mdb-6", "https://example.test/6.zip", folder.getRoot().toPath().resolve("missing.json"));
+
+    assertThat(collector.toReport().feedCount()).isEqualTo(0);
+    assertThat(collector.toReport().feeds()).isEmpty();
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
+    assertThat(collector.generateLogString()).contains("No feeds had unparsable rows.");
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
index 0c30014..26d6876 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-droppedNoticeTypes.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-droppedNoticeTypes.json
@@ -36,5 +36,9 @@
     "percentCorruptedSourcesThreshold": 5.0,
     "aboveThreshold": false
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": []
+  }
 }
\ No newline at end of file
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json
index f139596..595b966 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-newNoticeTypes.json
@@ -84,5 +84,9 @@
     "percentCorruptedSourcesThreshold": 5.0,
     "aboveThreshold": false
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": []
+  }
 }
\ No newline at end of file
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json
index e932928..8ba5e75 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-noNewNoticeTypes.json
@@ -12,5 +12,9 @@
     "percentCorruptedSourcesThreshold": 5.0,
     "aboveThreshold": false
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": []
+  }
 }
\ No newline at end of file
diff --git a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json
index 60db175..1507ae8 100644
--- a/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json
+++ b/output-comparator/src/test/resources/org/mobilitydata/gtfsvalidator/outputcomparator/cli/MainTest-tooManyCorruptedSources.json
@@ -15,5 +15,9 @@
     "percentCorruptedSourcesThreshold": 2.0,
     "aboveThreshold": true
   },
-  "validationPerformance": []
+  "validationPerformance": [],
+  "unparsableRows": {
+    "feedCount": 0,
+    "feeds": []
+  }
 }
\ No newline at end of file

```

---

## Issue 1637 — preserved local patch, not ready to open

Issue: https://github.com/MobilityData/gtfs-validator/issues/1637

The issue reports that the validator uses the JVM time zone for “today”, so the same feed can receive different expiration notices depending on where the process runs.

Maintainer-side design question by bradyhunsaker, 2024-01-11T03:21:17Z:

```
As commented in #1636, it's straightforward to supply a timezone (ZoneId) to the function now() that gets the date to use for processing. (Both with the existing code and after PR #1636.)

Since timezone is a required field in the feed, I think the only coding challenges will be reading the agency file before setting this time and identifying invalid timezones. The only design question I see is what to do when the timezone is invalid. Fall back to the system timezone?
```

The local patch uses the agency time zone when `--date` is omitted. When `agency.txt` is missing, unparsable, or lists more than one time zone, the patch currently keeps the JVM date. That fallback is an implementation choice in the local patch. It is not established project policy.

### Reproduction after the patch

Feed: `repro/tz.zip`. Agency timezone `America/Los_Angeles`. `feed_end_date=20261226`. No `--date` unless noted.

On 2026-12-20, `Pacific/Kiritimati` was already 2026-12-20 and `Pacific/Pago_Pago` was still 2026-12-19. `America/Los_Angeles` was 2026-12-19.

| Run | dateForValidation | Notice |
|---|---|---|
| TZ=Pacific/Kiritimati, no `--date` | 2026-12-19 | feed_expiration_date30_days, currentDate=20261219 |
| TZ=Pacific/Pago_Pago, no `--date` | 2026-12-19 | feed_expiration_date30_days, currentDate=20261219 |
| TZ=Pacific/Kiritimati, `--date 2026-12-20` | 2026-12-20 | feed_expiration_date7_days, currentDate=20261220 |

Saved under `repro/tz-fixed/`.

### Tests

```
JAVA_HOME=/tmp/ws-c/jdk/jdk-17.0.21.1+2/Contents/Home ./gradlew test spotlessCheck
```

Result on 2026-12-20 after the 1637 patch: `BUILD SUCCESSFUL in 41s`.

The saved patch is unchanged from the previously tested patch.

### Proposed issue comment

Do not post this comment unless authorized.

```
The issue asks the validator to use the agency time zone for the default validation date.

One remaining design question is the fallback when agency_timezone is missing, invalid, or inconsistent across agencies. Is the existing system time zone the preferred fallback in those cases?
```

### Draft pull request, not for opening until the fallback is agreed

Title:

```
fix: use the agency time zone for the default validation date
```

Body:

```
## Summary
- Use the current date in agency_timezone when --date is omitted.
- Load agency.txt before other files so feed_info expiration checks see that date.
- Keep --date as an explicit override.

Fixes #1637

## Expected behavior
A Los Angeles feed validated at 05:30 UTC uses the previous calendar date in America/Los_Angeles.
The same feed with --date 2026-12-20 uses 2026-12-20 in every JVM time zone.

## Open question
The fallback when agency_timezone is missing, invalid, or inconsistent is not settled on the issue.

## Tests
./gradlew test
```

Maintainer approval required before opening a pull request: yes. Confirm the default date source and the fallback for missing, invalid, or mixed agency time zones.

### Complete preserved diff

```
diff --git a/cli/src/main/java/org/mobilitydata/gtfsvalidator/cli/Arguments.java b/cli/src/main/java/org/mobilitydata/gtfsvalidator/cli/Arguments.java
index 969a862..1af64e3 100644
--- a/cli/src/main/java/org/mobilitydata/gtfsvalidator/cli/Arguments.java
+++ b/cli/src/main/java/org/mobilitydata/gtfsvalidator/cli/Arguments.java
@@ -60,8 +60,9 @@ public class Arguments {
       names = {"-d", "--date"},
       description =
           "The date used to validate the feed for time-based rules, e.g feed_expiration_30_days, "
-              + "in ISO_LOCAL_DATE format like '2001-01-30'. By default, the current date is used. "
-              + "This option can be used to debug rules like feed expiration.")
+              + "in ISO_LOCAL_DATE format like '2001-01-30'. By default, the current date in the "
+              + "agency time zone is used. This option can be used to debug rules like feed "
+              + "expiration.")
   private String dateString;
 
   @Parameter(
@@ -151,6 +152,7 @@ public class Arguments {
     }
     if (dateString != null) {
       builder.setDateForValidation(LocalDate.parse(dateString, DateTimeFormatter.ISO_LOCAL_DATE));
+      builder.setDateForValidationExplicit(true);
     }
     if (validationReportName != null) {
       builder.setValidationReportFileName(validationReportName);
diff --git a/cli/src/test/java/org/mobilitydata/gtfsvalidator/cli/ArgumentsTest.java b/cli/src/test/java/org/mobilitydata/gtfsvalidator/cli/ArgumentsTest.java
index 9f9a1a8..fb2efcb 100644
--- a/cli/src/test/java/org/mobilitydata/gtfsvalidator/cli/ArgumentsTest.java
+++ b/cli/src/test/java/org/mobilitydata/gtfsvalidator/cli/ArgumentsTest.java
@@ -51,6 +51,7 @@ public class ArgumentsTest {
     assertThat(config.validationReportFileName()).matches("report.json");
     assertThat(config.htmlReportFileName()).matches("report.html");
     assertThat(config.systemErrorsReportFileName()).matches("system_errors.json");
+    assertThat(config.dateForValidationExplicit()).isFalse();
   }
 
   @Test
@@ -102,6 +103,7 @@ public class ArgumentsTest {
     assertThat(config.htmlReportFileName()).matches("report.html");
     assertThat(config.systemErrorsReportFileName()).matches("system_errors.json");
     assertThat(config.dateForValidation().toString()).matches("2020-01-02");
+    assertThat(config.dateForValidationExplicit()).isTrue();
   }
 
   @Test
diff --git a/core/src/main/java/org/mobilitydata/gtfsvalidator/input/DateForValidation.java b/core/src/main/java/org/mobilitydata/gtfsvalidator/input/DateForValidation.java
index 9737f38..ccef84d 100644
--- a/core/src/main/java/org/mobilitydata/gtfsvalidator/input/DateForValidation.java
+++ b/core/src/main/java/org/mobilitydata/gtfsvalidator/input/DateForValidation.java
@@ -18,10 +18,15 @@ package org.mobilitydata.gtfsvalidator.input;
 
 import java.time.LocalDate;
 
-/** The date to be used for validation rules. */
+/**
+ * The date to be used for validation rules.
+ *
+ * <p>The date can be replaced after construction so that the runner can switch from the JVM time
+ * zone to the agency time zone once {@code agency.txt} has been loaded.
+ */
 public class DateForValidation {
 
-  private final LocalDate date;
+  private LocalDate date;
 
   public DateForValidation(LocalDate date) {
     this.date = date;
@@ -31,6 +36,10 @@ public class DateForValidation {
     return date;
   }
 
+  public void setDate(LocalDate date) {
+    this.date = date;
+  }
+
   @Override
   public boolean equals(Object other) {
     if (this == other) {
diff --git a/core/src/main/java/org/mobilitydata/gtfsvalidator/table/GtfsFeedLoader.java b/core/src/main/java/org/mobilitydata/gtfsvalidator/table/GtfsFeedLoader.java
index 5f9c9de..d66d49b 100644
--- a/core/src/main/java/org/mobilitydata/gtfsvalidator/table/GtfsFeedLoader.java
+++ b/core/src/main/java/org/mobilitydata/gtfsvalidator/table/GtfsFeedLoader.java
@@ -34,6 +34,7 @@ import java.util.concurrent.ExecutionException;
 import java.util.concurrent.ExecutorService;
 import java.util.concurrent.Executors;
 import java.util.concurrent.Future;
+import java.util.function.Consumer;
 import java.util.stream.Collectors;
 import org.mobilitydata.gtfsvalidator.input.GtfsInput;
 import org.mobilitydata.gtfsvalidator.notice.NoticeContainer;
@@ -58,6 +59,12 @@ public class GtfsFeedLoader {
   private final HashMap<String, GtfsFileDescriptor<?>> tableDescriptors = new HashMap<>();
   private int numThreads = 1;
 
+  /**
+   * Invoked after {@code agency.txt} is loaded and before any other file is loaded, so that
+   * date-based validators can use the agency time zone.
+   */
+  private Consumer<GtfsEntityContainer<?>> afterAgencyLoaded = table -> {};
+
   /**
    * The set of validators that were skipped during validation because their file dependencies had
    * parse errors plus validators that are optional.
@@ -116,6 +123,10 @@ public class GtfsFeedLoader {
     this.numThreads = numThreads;
   }
 
+  public void setAfterAgencyLoaded(Consumer<GtfsEntityContainer<?>> afterAgencyLoaded) {
+    this.afterAgencyLoaded = afterAgencyLoaded;
+  }
+
   @SuppressWarnings("unchecked")
   @MemoryMonitor()
   public GtfsFeedContainer loadAndValidate(
@@ -179,12 +190,13 @@ public class GtfsFeedLoader {
               .getMemoryUsageSnapshot("GtfsFeedLoader.loadTables", null);
       try (var phase =
           performanceTracker.startPhase(ValidationPerformanceMetrics.PHASE_LOAD_TABLES)) {
-        loadTables(
+        loadAgencyThenRemainingTables(
             noticeContainer,
             exec,
-            track(performanceTracker, loaderCallables),
+            loaderCallables,
             loaderFilenames,
-            tableContainers);
+            tableContainers,
+            performanceTracker);
       }
       MemoryUsageRegister.getInstance()
           .registerMemoryUsage("GtfsFeedLoader.loadTables", beforeLoading);
@@ -215,6 +227,73 @@ public class GtfsFeedLoader {
    *     on an {@code OutOfMemoryError} or an {@code IOException}. Validation must not continue,
    *     since the validators depending on that file would get a {@code null} table.
    */
+  /**
+   * Loads {@code agency.txt} first when it is present, notifies {@link #afterAgencyLoaded}, then
+   * loads the remaining files. Date-based validators that run while a file is loaded then see the
+   * agency calendar date.
+   */
+  private void loadAgencyThenRemainingTables(
+      NoticeContainer noticeContainer,
+      ExecutorService exec,
+      List<Callable<TableAndNoticeContainers>> loaderCallables,
+      List<String> loaderFilenames,
+      ArrayList<GtfsEntityContainer<?>> tableContainers,
+      ValidationPerformanceTracker performanceTracker)
+      throws InterruptedException {
+    int agencyIndex = -1;
+    for (int i = 0; i < loaderFilenames.size(); i++) {
+      if (loaderFilenames.get(i).equalsIgnoreCase("agency.txt")) {
+        agencyIndex = i;
+        break;
+      }
+    }
+    if (agencyIndex < 0) {
+      loadTables(
+          noticeContainer,
+          exec,
+          track(performanceTracker, loaderCallables),
+          loaderFilenames,
+          tableContainers);
+      return;
+    }
+
+    List<Callable<TableAndNoticeContainers>> remainingCallables = new ArrayList<>();
+    List<String> remainingFilenames = new ArrayList<>();
+    for (int i = 0; i < loaderCallables.size(); i++) {
+      if (i == agencyIndex) {
+        continue;
+      }
+      remainingCallables.add(loaderCallables.get(i));
+      remainingFilenames.add(loaderFilenames.get(i));
+    }
+
+    ArrayList<GtfsEntityContainer<?>> loadedAgency = new ArrayList<>();
+    loadTables(
+        noticeContainer,
+        exec,
+        track(performanceTracker, List.of(loaderCallables.get(agencyIndex))),
+        List.of(loaderFilenames.get(agencyIndex)),
+        loadedAgency);
+    afterAgencyLoaded.accept(loadedAgency.get(0));
+
+    ArrayList<GtfsEntityContainer<?>> loadedRemaining = new ArrayList<>();
+    loadTables(
+        noticeContainer,
+        exec,
+        track(performanceTracker, remainingCallables),
+        remainingFilenames,
+        loadedRemaining);
+
+    int remainingIndex = 0;
+    for (int i = 0; i < loaderCallables.size(); i++) {
+      if (i == agencyIndex) {
+        tableContainers.add(loadedAgency.get(0));
+      } else {
+        tableContainers.add(loadedRemaining.get(remainingIndex++));
+      }
+    }
+  }
+
   private void loadTables(
       NoticeContainer noticeContainer,
       ExecutorService exec,
diff --git a/core/src/test/java/org/mobilitydata/gtfsvalidator/input/DateForValidationTest.java b/core/src/test/java/org/mobilitydata/gtfsvalidator/input/DateForValidationTest.java
index 0c5bdb8..4a2757d 100644
--- a/core/src/test/java/org/mobilitydata/gtfsvalidator/input/DateForValidationTest.java
+++ b/core/src/test/java/org/mobilitydata/gtfsvalidator/input/DateForValidationTest.java
@@ -37,4 +37,11 @@ public class DateForValidationTest {
     assertThat(new DateForValidation(TEST_NOW).equals(new DateForValidation(OTHER_DATE_TIME)))
         .isFalse();
   }
+
+  @Test
+  public void setDate_replacesTheValidationDate() {
+    DateForValidation dateForValidation = new DateForValidation(TEST_NOW);
+    dateForValidation.setDate(OTHER_DATE_TIME);
+    assertThat(dateForValidation.getDate()).isEqualTo(OTHER_DATE_TIME);
+  }
 }
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java
index 3057cf5..2d1330a 100644
--- a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/JsonReportSummaryGenerator.java
@@ -39,7 +39,9 @@ public class JsonReportSummaryGenerator {
             config != null && !config.stdoutOutput() ? config.validationReportFileName() : null,
             config != null && !config.stdoutOutput() ? config.htmlReportFileName() : null,
             config != null ? config.countryCode().getCountryCode() : null,
-            config != null ? config.dateForValidation().toString() : null,
+            feedMetadata != null && feedMetadata.dateForValidation != null
+                ? feedMetadata.dateForValidation.toString()
+                : config != null ? config.dateForValidation().toString() : null,
             feedMetadata != null && feedMetadata.feedInfo != null
                 ? new JsonReportFeedInfo(feedMetadata.feedInfo)
                 : null,
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java
index 58b8ce6..eb73977 100644
--- a/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/reportsummary/model/FeedMetadata.java
@@ -32,6 +32,9 @@ public class FeedMetadata {
 
   public double validationTimeSeconds;
 
+  /** Date actually used by time-based validators, after applying the agency time zone. */
+  public LocalDate dateForValidation;
+
   /**
    * @deprecated Use {@link #performanceMetrics} instead. Will be removed in the next major version.
    */
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/AgencyValidationDate.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/AgencyValidationDate.java
new file mode 100644
index 0000000..caee145
--- /dev/null
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/AgencyValidationDate.java
@@ -0,0 +1,49 @@
+package org.mobilitydata.gtfsvalidator.runner;
+
+import java.time.Clock;
+import java.time.LocalDate;
+import java.time.ZoneId;
+import java.util.LinkedHashSet;
+import java.util.Set;
+import org.mobilitydata.gtfsvalidator.table.GtfsAgency;
+import org.mobilitydata.gtfsvalidator.table.GtfsAgencyTableContainer;
+import org.mobilitydata.gtfsvalidator.table.GtfsEntityContainer;
+
+/**
+ * Chooses the calendar date used by time-based validators.
+ *
+ * <p>When the caller did not pass an explicit date, the current date is taken in the agency time
+ * zone rather than the JVM time zone. If {@code agency.txt} is missing, unparsable, or lists more
+ * than one time zone, the JVM time zone is kept.
+ */
+public final class AgencyValidationDate {
+  private AgencyValidationDate() {}
+
+  public static LocalDate resolve(
+      boolean explicit, LocalDate configuredDate, GtfsEntityContainer<?> agencyTable, Clock clock) {
+    if (explicit) {
+      return configuredDate;
+    }
+    ZoneId zone = uniqueAgencyZone(agencyTable);
+    if (zone == null) {
+      return LocalDate.now(clock);
+    }
+    return LocalDate.now(clock.withZone(zone));
+  }
+
+  static ZoneId uniqueAgencyZone(GtfsEntityContainer<?> agencyTable) {
+    if (!(agencyTable instanceof GtfsAgencyTableContainer)) {
+      return null;
+    }
+    Set<ZoneId> zones = new LinkedHashSet<>();
+    for (GtfsAgency agency : ((GtfsAgencyTableContainer) agencyTable).getEntities()) {
+      if (agency.hasAgencyTimezone() && agency.agencyTimezone() != null) {
+        zones.add(agency.agencyTimezone());
+      }
+    }
+    if (zones.size() != 1) {
+      return null;
+    }
+    return zones.iterator().next();
+  }
+}
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunner.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunner.java
index 2aadf1c..e8c4ea2 100644
--- a/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunner.java
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunner.java
@@ -149,12 +149,21 @@ public class ValidationRunner {
           return Status.EXCEPTION;
         }
       }
+      DateForValidation dateForValidation = new DateForValidation(config.dateForValidation());
       ValidationContext validationContext =
           ValidationContext.builder()
               .setCountryCode(config.countryCode())
               .set(ServiceIntervalCache.class, new ServiceIntervalCache())
-              .setDateForValidation(new DateForValidation(config.dateForValidation()))
+              .setDateForValidation(dateForValidation)
               .build();
+      feedLoader.setAfterAgencyLoaded(
+          agencyTable ->
+              dateForValidation.setDate(
+                  AgencyValidationDate.resolve(
+                      config.dateForValidationExplicit(),
+                      config.dateForValidation(),
+                      agencyTable,
+                      java.time.Clock.systemDefaultZone())));
       try {
         feedContainer =
             loadAndValidate(
@@ -172,6 +181,7 @@ public class ValidationRunner {
       try (var phase =
           performanceTracker.startPhase(ValidationPerformanceMetrics.PHASE_FEED_METADATA)) {
         feedMetadata = FeedMetadata.from(feedContainer, gtfsInput.getFilenames());
+        feedMetadata.dateForValidation = dateForValidation.getDate();
         closeGtfsInput(gtfsInput, noticeContainer);
       }
 
diff --git a/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunnerConfig.java b/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunnerConfig.java
index 8c0a92b..8f3dd5a 100644
--- a/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunnerConfig.java
+++ b/main/src/main/java/org/mobilitydata/gtfsvalidator/runner/ValidationRunnerConfig.java
@@ -68,6 +68,13 @@ public abstract class ValidationRunnerConfig {
   // The date to use for validation.
   public abstract LocalDate dateForValidation();
 
+  /**
+   * True when the caller supplied {@link #dateForValidation()} explicitly, for example with {@code
+   * --date}. When false, the runner replaces the date with the current date in the agency time zone
+   * after {@code agency.txt} is loaded.
+   */
+  public abstract boolean dateForValidationExplicit();
+
   // If true, any output json will be pretty-printed.
   public abstract boolean prettyJson();
 
@@ -91,6 +98,7 @@ public abstract class ValidationRunnerConfig {
         .setPrettyJson(false)
         .setCountryCode(CountryCode.forStringOrUnknown(CountryCode.ZZ))
         .setDateForValidation(LocalDate.now())
+        .setDateForValidationExplicit(false)
         .setSkipValidatorUpdate(false)
         .setStdoutOutput(false)
         .setHttpHeaders(ImmutableMap.of());
@@ -118,6 +126,8 @@ public abstract class ValidationRunnerConfig {
 
     public abstract Builder setDateForValidation(LocalDate dateForValidation);
 
+    public abstract Builder setDateForValidationExplicit(boolean dateForValidationExplicit);
+
     public abstract Builder setPrettyJson(boolean prettyJson);
 
     public abstract Builder setSkipValidatorUpdate(boolean skipValidatorUpdate);
diff --git a/main/src/test/java/org/mobilitydata/gtfsvalidator/runner/AgencyValidationDateTest.java b/main/src/test/java/org/mobilitydata/gtfsvalidator/runner/AgencyValidationDateTest.java
new file mode 100644
index 0000000..5d8e1c3
--- /dev/null
+++ b/main/src/test/java/org/mobilitydata/gtfsvalidator/runner/AgencyValidationDateTest.java
@@ -0,0 +1,79 @@
+package org.mobilitydata.gtfsvalidator.runner;
+
+import static com.google.common.truth.Truth.assertThat;
+
+import java.time.Clock;
+import java.time.Instant;
+import java.time.LocalDate;
+import java.time.ZoneOffset;
+import org.junit.Test;
+import org.mobilitydata.gtfsvalidator.notice.NoticeContainer;
+import org.mobilitydata.gtfsvalidator.table.GtfsAgency;
+import org.mobilitydata.gtfsvalidator.table.GtfsAgencyTableContainer;
+
+public class AgencyValidationDateTest {
+
+  // 2026-12-20 05:30 UTC is still 2026-12-19 in America/Los_Angeles.
+  private static final Clock CLOCK =
+      Clock.fixed(Instant.parse("2026-12-20T05:30:00Z"), ZoneOffset.UTC);
+
+  @Test
+  public void explicitDate_isKept() {
+    LocalDate configured = LocalDate.of(2020, 1, 2);
+    assertThat(
+            AgencyValidationDate.resolve(
+                true, configured, agencyTable("America/Los_Angeles"), CLOCK))
+        .isEqualTo(configured);
+  }
+
+  @Test
+  public void agencyTimezone_setsTheAgencyCalendarDate() {
+    assertThat(
+            AgencyValidationDate.resolve(
+                false, LocalDate.of(2026, 12, 20), agencyTable("America/Los_Angeles"), CLOCK))
+        .isEqualTo(LocalDate.of(2026, 12, 19));
+  }
+
+  @Test
+  public void missingAgencyTable_fallsBackToClockZone() {
+    assertThat(AgencyValidationDate.resolve(false, LocalDate.of(2026, 12, 20), null, CLOCK))
+        .isEqualTo(LocalDate.of(2026, 12, 20));
+  }
+
+  @Test
+  public void mixedAgencyTimezones_fallBackToClockZone() {
+    GtfsAgency losAngeles =
+        new GtfsAgency.Builder()
+            .setCsvRowNumber(2)
+            .setAgencyName("West")
+            .setAgencyUrl("https://example.org")
+            .setAgencyTimezone(java.time.ZoneId.of("America/Los_Angeles"))
+            .build();
+    GtfsAgency tokyo =
+        new GtfsAgency.Builder()
+            .setCsvRowNumber(3)
+            .setAgencyName("East")
+            .setAgencyUrl("https://example.org")
+            .setAgencyTimezone(java.time.ZoneId.of("Asia/Tokyo"))
+            .build();
+    assertThat(
+            AgencyValidationDate.resolve(
+                false,
+                LocalDate.of(2026, 12, 20),
+                GtfsAgencyTableContainer.forEntities(
+                    java.util.List.of(losAngeles, tokyo), new NoticeContainer()),
+                CLOCK))
+        .isEqualTo(LocalDate.of(2026, 12, 20));
+  }
+
+  private static GtfsAgencyTableContainer agencyTable(String timezone) {
+    GtfsAgency agency =
+        new GtfsAgency.Builder()
+            .setCsvRowNumber(2)
+            .setAgencyName("Test Agency")
+            .setAgencyUrl("https://example.org")
+            .setAgencyTimezone(java.time.ZoneId.of(timezone))
+            .build();
+    return GtfsAgencyTableContainer.forEntities(java.util.List.of(agency), new NoticeContainer());
+  }
+}

```

---

## Issue 1960 — held

Issue: https://github.com/MobilityData/gtfs-validator/issues/1960

On 2026-09-03T18:49:09Z, mackenziereading19 proposed the same two-stage `workflow_run` design and wrote: “I can implement that with the privileged workflow avoiding checkout/execution of fork code.” No later issue comment releases that work. No pull request for #1960 is open. The local fork-comment patch is held and is not a proposed contribution.

Local artifact tests would not prove GitHub’s production permission behavior.

---

## Other issues

- #1701 remains open, Needs discussion, new rule. Current `stop_too_far_from_shape` already warns at 100 m. No patch.
- #1692 remains open. It needs a release-analytics comparison design. No patch.
- #2262 remains open. Exempting GTFS-Realtime `assigned_stop_id` platforms from `stop_without_stop_time` is a policy change. No patch.
- #2325 remains open. Another contributor expressed interest on 2026-12-18. Not duplicated.

## Material technical limitations

- The Mobility Database acceptance workflow was not run. Local comparator input was two feeds.
- `summary.unparsableFiles` is omitted when feed metadata is unavailable, because Gson omits nulls. Consumers that require the key on every report need to treat a missing key as unknown.
- A latest report that lacks `summary.unparsableFiles` contributes no files. That is required for backward compatibility with reports produced before this change, including the current reference validator until the change is released.
- Notice samples remain truncated. The file list comes only from table status.
- HTML report output is unchanged. The maintainer checklist asked for JSON and acceptance-test output.
- #1637 fallback behavior is implemented locally and still needs a maintainer answer.
- #1637 has unit coverage for a missing agency table and mixed time zones. An invalid `agency_timezone` value is handled only insofar as the agency table becomes unparsable or the field is absent.
- #1960 GitHub token and `workflow_run` behavior cannot be verified without a fork pull request.
- California monthly reports currently use validator 8.0.1. Acceptance of either patch would not change those reports until Cal-ITP upgrades the pin.
- No CLA was signed. No Slack message was sent.

## Files

- `execution/agent-8-caltrans-gtfs/FINAL_REVIEW.md`
- `execution/agent-8-caltrans-gtfs/patches/1775-unparsable-rows.patch`
- `execution/agent-8-caltrans-gtfs/patches/1637-agency-timezone-date.patch`
- `execution/agent-8-caltrans-gtfs/repro/1775-unparsable-report.json`
- `execution/agent-8-caltrans-gtfs/repro/1775-master-unparsable-report.json`
- `execution/agent-8-caltrans-gtfs/repro/1775-acceptance-report.json`
- `execution/agent-8-caltrans-gtfs/repro/1775-acceptance-summary.md`
- `execution/agent-8-caltrans-gtfs/repro/tz-fixed/`
