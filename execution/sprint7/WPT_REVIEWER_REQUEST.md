# WPT pull request 65548 — reviewer request

DRAFT. Do not post until approved. Do not open a second pull request, a `w3c/gpc` pull request, or a browser bug.

## What was re-checked on 2026-11-21

The published Working Draft at https://www.w3.org/TR/gpc/ still says the preference MUST be cached on each top-level navigation, and that a change during or after that navigation is not reflected until the next navigation. `navigator.globalPrivacyControl` MUST be `gpcAtNavigation`. `Sec-GPC: 1` is sent only when that boolean is true, and no `Sec-GPC` header is sent when it is false. Section 8 records the session preference through the WebDriver extension commands and does not say that the set command refreshes an already loaded document. The should-level reload prompt is not a MUST. The test does not assert it, and it does not create a worker.

`gpc/META.yml` on `master` still suggests AramZS, bvandersloot-mozilla, j-br0, pes10k, and SebastianZimmeck. This account cannot request reviews. The only pull-request comment is from `wpt-pr-bot`, pointing to https://app.element.io/#/room/#wpt:matrix.org.

Infrastructure checks, lint, and the results jobs completed. That green check is the job, not a passing assertion. wpt.fyi reports 0 of 1 subtests passing, with harness status OK, for:

- Chrome 160.0.8171.0, run 5174123983273984
- Firefox 163.0a1, run 6297691051786240
- Safari 257 preview, run 5202378744397824

The results API did not return the subtest message. The local Chrome 157 run recorded in `execution/sprint2/w3c/gpc-navigation-cache/RESULTS.md` failed the attribute assertion: expected false, got true. Do not claim the three CI runs failed on that same message.

A merge would add the test to the shared suite. It would not change the specification, make a browser conform, or create a legal duty.

## November 30

A merge by November 30 is unlikely. The pull request has no reviewer, the test fails in the three CI browsers, and November 26 is Thanksgiving. A reviewer comment is the plausible result. The application can say a test was submitted. It cannot say the test was merged or that a W3C Recommendation changed.

## Message, if approved

Post it once, either in `#wpt:matrix.org` or as one comment on the pull request. Do not do both.

```text
Could a GPC reviewer look at https://github.com/web-platform-tests/wpt/pull/65548 ?

It checks that an already loaded top-level document keeps navigator.globalPrivacyControl and Sec-GPC until the next top-level navigation. Working Draft section 3.2 requires that cache. Sections 3.3 and 3.4 bind the header and the attribute to gpcAtNavigation. The set command in section 8 updates the session preference and does not say it refreshes the loaded document.

META.yml lists AramZS, bvandersloot-mozilla, j-br0, pes10k, and SebastianZimmeck. I cannot assign reviewers from this account. Chrome 160, Firefox 163, and Safari 257 preview each report 0 of 1 subtests passing.
```
