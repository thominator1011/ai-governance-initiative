# Master Tracker

Record of candidate contributions for the AI Governance Initiative. An empty row is not a finding. Acceptance is recorded only when an external body has actually decided, and only with evidence linked from `evidence/`.

Last updated: 2026-12-23. Cal-Adapt climakitae pull request 845 was brought up to date with upstream `main` at head `2f81cac5`, and the approved comment tagging `neilSchroeder` was posted. That pull request is still open and unmerged. First-time workflows on the new head are `action_required`. Cal-Adapt #848 remains held and unpublished. Argonne ALCF pull request 8 was merged into `main` on 2026-12-23 by `jtchilders` as commit `697b847`. The Build Registry failure on that merge is a generated `INDEX.md` date stamp, not a remaining queue-limit error. W3C ARIA Practices issue 3516 has a new non-maintainer comment and no editor reply; no follow-up was posted. UCLA research-infrastructure submissions C-016 through C-019 were opened or posted on 2026-12-22 and are not accepted. C-012 through C-015 remain submitted and not accepted. table-synthesizers #49 remains held. Audits under `audits/` are complete. C-001 was merged into the AISVS 1.02 development draft on 2026-11-21. That merge is not a numbered release. Re-read 2026-12-14: C9.5.8 is still in the draft, and the newest release tags are still v1.0 and v1.01. C-002 is review-approved and unmerged, with an unanswered break-glass comment. C-003 and C-005 are submitted and not accepted. C-004, C-006, and C-007 were not sent. C-008 and C-011 were submitted on 2026-12-16 and are not adopted. C-009 and the UCSA, USAC, and UCSD transcript emails were handed to Thomas the same night for manual send from the UCLA account. Do not open Mail, Keychain, or request macOS permissions. URLs are in `execution/SUBMISSION_LOG.md`. The November 21 verification is `execution/sprint7/ADMISSIONS_VERIFICATION_LOG.md`. The December 14 verification is `execution/sprint8/workstream-d/VERIFICATION_LOG.md`. The December 16 verification is `execution/sprint8/workstream-b/VERIFICATION_LOG.md`. Form receipts are `execution/sprint8/workstream-b/sent/SUBMISSIONS.md`.

The analysis behind this register is `audits/SUMMARY.md`. Temporary labels T001–T005 map to C-001–C-005. IDs are not reused.

## How to record an entry

Add one row to the register and one section under Candidate details. Use the same ID in both places.

- **ID.** `C-001`, `C-002`, and so on. Do not reuse an ID.
- **Audit.** The assigned directory, such as `audits/w3c-dpv`.
- **Status.** One of: `candidate`, `in-review`, `ready`, `submitted`, `accepted`, `rejected`, `withdrawn`, `dropped`.
- **Document status.** One of: `published-standard`, `draft`, `community-guidance`, `proposed-change`.
- **Source.** Title, version or date, and a stable URL or other exact locator. Quote locators; do not paraphrase a citation you have not opened.
- **Policy check.** Whether the project's contribution policy and AI-assistance policy were read, with locators. `not-checked` blocks submission.
- **Themes.** One or more of: human agency, AI reliability, transparency, privacy, authorization, human oversight.
- **Review by.** Internal review date. The immediate horizon is 2026-11-30. The longer horizon is 2027-02-15.
- **Submission.** `none` until an external submission is explicitly approved. Then record the date, channel, and locator.
- **Acceptance.** `none` until there is an external decision. Then `accepted` or `rejected`, with the decision date.
- **Evidence.** Path under `evidence/`, or `none`.

Do not mark `submitted` or `accepted` from intent, a draft, or a local commit. Status `candidate` means the audit record is sufficient for internal review to start. It does not mean a draft has been approved for sending.

## Implementation queue

Draft C-001 through C-005 under `contributions/`, one directory per ID. Leave every file in `audits/` unchanged. Submission of each item remains `none`.

| ID | Status | Deliverable | External result criterion |
| --- | --- | --- | --- |
| C-001 | `accepted` | `contributions/T001-AISVS/` (`ISSUE.md`, `REVIEW.md`, `9.5.8.patch`). Issue https://github.com/OWASP/AISVS/issues/1232. Maintainer pull request https://github.com/OWASP/AISVS/pull/1236. | Met for the development draft: merge commit `cd93e2e5c08f37188b6c8032d5335153828c2976` adds C9.5.8. A numbered 1.02 release is a separate event and has not happened. |
| C-002 | `submitted` | `contributions/T002-Exchange/` (`pull-request.md`, `0001-unreachable-policy-engine-denies-the-action.patch`). Pull request https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287. | Merge that removes the fail-open choice and denies the action when the policy engine is unreachable. |
| C-003 | `submitted` | `contributions/T003-DPV-Membership/` (`COMMENT.md`, `README.md`, `reproduce.py`). Comment https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608. | Published primer text stating the membership relation for each serialisation, with the `pd:BloodType` example. |
| C-004 | `candidate` | `contributions/T004-DPV-Rights/` (`COMMENT.md`, `README.md`, `reproduce.py`). Not sent. Recommends the 9 September action: parent `dpv:FulfilmentOfObligation`. | Vocabulary commit that parents `dpv:RightsFulfilment` on a purpose. |
| C-005 | `submitted` | `contributions/T005-GPC-WPT/ISSUE.md`. Issue https://github.com/w3c/gpc/issues/165, closed by the editor without a specification edit. Test pull request https://github.com/web-platform-tests/wpt/pull/65548. | A merge of that test, or a later specification edit that changes the cache rule. |
| C-006 | `candidate` | Existing USAC resolution draft. Read it. Do not mail it. | Council minutes showing adoption of that resolution. |
| C-007 | `in-review` | `contributions/C-007-FCC/` (`COMMENT.md`, `APPENDIX.md`, `reproduce.py`). Not sent. | A later order in CG Docket No. 02-278 that defines honoring as a permission record, cancellation of communications still in the caller's control, and a send-time read, or that conditions a category-limited informational revocation on a same-interaction all-categories method. |
| C-008 | `submitted` | `execution/sprint8/workstream-b/sent/2026-12-16-cmcaf.txt`. Financial Aid Message Center, 2026-12-16. Pages not changed. | The two Financial Aid CMCAF pages no longer say “up to $3,000.” |
| C-009 | `ready` | `execution/sprint8/workstream-b/packets/B2_BRUINCHAT_INQUIRY.md`. Handed to Thomas 2026-12-16 for manual send. Cases `NOT RUN`. | A named BruinChat owner, or written permission for a sandbox or a short manual run. |
| C-010 | `dropped` | `execution/sprint8/workstream-b/B3_UCSD_CASES.md`. Do not send. The transcript email is a separate manual send. | Wrong lane. The UCSD ask is the transcript-matching question. |
| C-011 | `submitted` | `execution/sprint8/workstream-b/sent/2026-12-16-guide-feedback.txt`. Guide form, 2026-12-16. Guide text unchanged. | Guide text that validates a confidence threshold by the error rate among outputs that pass it and the share referred for review. |
| C-012 | `submitted` | ACM #424 patch. Pull request https://github.com/uclaacm/membership-portal-ui/pull/438. | Merge that sorts officer and admin application pop-up responses by committee question order. |
| C-013 | `submitted` | ACM #433 e2e files. Pull request https://github.com/uclaacm/membership-portal-ui/pull/439. Target `feat/testing`. | Merge of the officer create-event e2e test. |
| C-014 | `submitted` | CDL #792 question-join patch. Pull request https://github.com/CDLUC3/dmptool-utils/pull/38. | Merge that joins custom-section questions on `versionedCustomSections.customSectionId`. |
| C-015 | `submitted` | OSPO #215 assignment-request comment. https://github.com/UC-OSPO-Network/education/issues/215#issuecomment-7942341465. No catalog PR. | Maintainer assignment of #215, or a written decline. |
| C-016 | `submitted` | OpenVLHarness VERBOSE patch. Pull request https://github.com/uclanlp/OpenVLHarness/pull/15. | Merge that keeps `VERBOSE` from changing multiple-choice scores. |
| C-017 | `submitted` | CaLab #146 patch. Pull request https://github.com/miniscope/CaLab/pull/863. | Merge that converts CaTune Peak and FWHM numeric entry from milliseconds. |
| C-018 | `submitted` | CaLab #510 first-slice property tests. Pull request https://github.com/miniscope/CaLab/pull/864. | Merge of the bounded wire and ledger property tests. |
| C-019 | `submitted` | table-synthesizers #96 maintainer question. https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96#issuecomment-7961101946. No patch. | Maintainer choice of impute versus reject for library-path SMOTE missing values. |

Incident-evidence work and D1/D2 designs have no ID. They are recorded under Tracks without a candidate.

## Register

| ID | Audit | Status | Document status | Source | Policy check | Themes | Review by | Submission | Acceptance | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C-001 | `audits/owasp-aisvs` | `accepted` | `draft` | AISVS 1.02-dev, merge commit `cd93e2e5c08f37188b6c8032d5335153828c2976` (2026-11-21), C9.5.8 and Appendix B. https://github.com/OWASP/AISVS/pull/1236 | checked | authorization, AI reliability | 2026-11-30 | 2026-11-18, GitHub issue, https://github.com/OWASP/AISVS/issues/1232 | `accepted` 2026-11-21, development draft only | `execution/sprint7/ADMISSIONS_VERIFICATION_LOG.md` |
| C-002 | `audits/owasp-exchange` | `submitted` | `community-guidance` | OWASP AI Exchange, `main` `bde8cc6f17a8f14107bd8eb962c13216bd8b5ccb` (2026-11-19), `#LEAST MODEL PRIVILEGE`. https://owaspai.org/go/leastmodelprivilege | checked | authorization, AI reliability | 2026-11-30 | 2026-11-18, GitHub pull request, https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 | none. Review approval 2026-11-20 is not a merge. | `execution/SUBMISSION_LOG.md` |
| C-003 | `audits/w3c-dpv` | `submitted` | `community-guidance` | DPV 2.3 Final Community Group Report, 25 February 2026, primer section 4, issue #484. https://w3c-cg.github.io/dpv/primer | checked | transparency, privacy, AI reliability | 2026-11-30 | 2026-11-18, comment on issue #484, https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608 | none | `execution/SUBMISSION_LOG.md` |
| C-004 | `audits/w3c-dpv` | `candidate` | `community-guidance` | DPV 2.3, `dpv:RightsFulfilment` parent, issue #486, still present in `2.4-dev` on 2026-11-18. https://github.com/w3c-cg/dpv/issues/486 | checked | privacy, authorization | 2026-11-30 | none | none | none |
| C-005 | `audits/w3c-gpc` | `submitted` | `draft` | GPC Working Draft, 24 September 2026, caching rule; WPT `gpc/` as read 2026-11-20. https://www.w3.org/TR/2026/WD-gpc-20260924/ | checked | privacy, human agency | 2026-11-30 | 2026-11-18 issue https://github.com/w3c/gpc/issues/165; 2026-11-20 test https://github.com/web-platform-tests/wpt/pull/65548 | none | `execution/SUBMISSION_LOG.md` |
| C-006 | `audits/university-policy` | `candidate` | `proposed-change` | Interim 2026 UCLA Student Conduct Code and Divisional Regulation A-306, read 2026-11-18. Draft: `audits/university-policy/usac-resolution-draft.md` | checked for USAC; UCSA vote threshold `not-checked` | human oversight, AI reliability, transparency, privacy, authorization | 2026-11-30 | none | none | none |
| C-007 | `audits/fcc` | `in-review` | `proposed-change` | FCC 26-67, released 2026-10-01; Further Notice, 91 FR 67239, comments due 2026-11-25. https://docs.fcc.gov/public/attachments/FCC-26-67A1.pdf | checked | human agency, authorization, human oversight, privacy, transparency, AI reliability | 2026-11-23 | none | none | none |
| C-008 | `execution/sprint8/workstream-b` | `submitted` | `proposed-change` | CMCAF dollar conflict, read 2026-12-16. Backup page edit, separate from the BruinChat inquiry. | checked | transparency | 2026-12-16 | 2026-12-16, Financial Aid Message Center, org 5045. Receipt text only. | none | `execution/sprint8/workstream-b/sent/2026-12-16-cmcaf.txt` |
| C-009 | `execution/sprint8/workstream-b` | `ready` | `proposed-change` | BruinChat inquiry in `newfile1.md`. Fixture `newfile4.md`. Not run. Handed to Thomas for manual send. | checked | AI reliability, human oversight | 2026-12-16 | none | none | `execution/sprint8/workstream-b/SOURCE_LEDGER.md` |
| C-010 | `execution/sprint8/workstream-b` | `dropped` | `proposed-change` | Four UCSD financial-aid cases written before the packet was read. Do not send. | checked | AI reliability | 2026-12-16 | none | none | `execution/sprint8/workstream-b/DASHBOARD.md` |
| C-011 | `execution/sprint8/workstream-b` | `submitted` | `proposed-change` | Risk 3 confidence clarification, `newfile2.md`. Guide PDFs re-read 2026-12-16. Form submitted the same day. Guide text unchanged. | checked | AI reliability, human oversight, transparency | 2026-12-16 | 2026-12-16, Alchemer guide form. Receipt text only. No confirmation number. | none | `execution/sprint8/workstream-b/sent/2026-12-16-guide-feedback.txt` |
| C-012 | `execution/workstream-b-sprint-ucla` | `submitted` | `proposed-change` | ACM membership-portal-ui issue #424. https://github.com/uclaacm/membership-portal-ui/issues/424 | checked | transparency | 2026-12-22 | 2026-12-22, GitHub pull request, https://github.com/uclaacm/membership-portal-ui/pull/438 | none | `execution/SUBMISSION_LOG.md` |
| C-013 | `execution/workstream-b-sprint-ucla` | `submitted` | `proposed-change` | ACM membership-portal-ui issue #433. https://github.com/uclaacm/membership-portal-ui/issues/433 | checked | AI reliability | 2026-12-22 | 2026-12-22, GitHub pull request, https://github.com/uclaacm/membership-portal-ui/pull/439 | none | `execution/SUBMISSION_LOG.md` |
| C-014 | `execution/workstream-b-sprint-ucla` | `submitted` | `proposed-change` | CDL dmptool-doc issue #792. https://github.com/CDLUC3/dmptool-doc/issues/792 | checked | transparency | 2026-12-22 | 2026-12-22, GitHub pull request, https://github.com/CDLUC3/dmptool-utils/pull/38 | none | `execution/SUBMISSION_LOG.md` |
| C-015 | `execution/workstream-b-sprint-ucla` | `submitted` | `proposed-change` | UC OSPO education issue #215. https://github.com/UC-OSPO-Network/education/issues/215 | checked | human oversight | 2026-12-22 | 2026-12-22, assignment-request comment, https://github.com/UC-OSPO-Network/education/issues/215#issuecomment-7942341465 | none | `execution/SUBMISSION_LOG.md` |
| C-016 | `execution/workstream-b-sprint-ucla-research` | `submitted` | `proposed-change` | OpenVLHarness `can_infer_option` VERBOSE scoring. https://github.com/uclanlp/OpenVLHarness | checked | AI reliability | 2026-12-22 | 2026-12-22, GitHub pull request, https://github.com/uclanlp/OpenVLHarness/pull/15 | none | `execution/SUBMISSION_LOG.md` |
| C-017 | `execution/workstream-b-sprint-ucla-research` | `submitted` | `proposed-change` | CaLab issue #146. https://github.com/miniscope/CaLab/issues/146 | checked | AI reliability | 2026-12-22 | 2026-12-22, GitHub pull request, https://github.com/miniscope/CaLab/pull/863 | none | `execution/SUBMISSION_LOG.md` |
| C-018 | `execution/workstream-b-sprint-ucla-research` | `submitted` | `proposed-change` | CaLab issue #510. https://github.com/miniscope/CaLab/issues/510 | checked | AI reliability | 2026-12-22 | 2026-12-22, GitHub pull request, https://github.com/miniscope/CaLab/pull/864 | none | `execution/SUBMISSION_LOG.md` |
| C-019 | `execution/workstream-b-sprint-ucla-research` | `submitted` | `proposed-change` | table-synthesizers issue #96. https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96 | checked | AI reliability | 2026-12-22 | 2026-12-22, maintainer question, https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96#issuecomment-7961101946 | none | `execution/SUBMISSION_LOG.md` |

## Candidate details

### C-001 — AISVS fail-closed when the policy decision does not arrive

- **Provisional label:** T001
- **Audit:** `audits/owasp-aisvs`
- **Exact source:** AISVS 1.02-dev at commit `092232f012ec10d654c1ca345fa10d5a5a8be12a`, 2026-11-11. Glossary fail-closed entry in `1.02-dev/en/0x90-Appendix-A_Glossary.md`. Prior row `9.7.4` at commit `19e6410889`. Removal in pull request #934, 2026-06-15. Locked releases v1.0 and v1.01, both GitHub-dated 2026-10-16, shipped without the row. https://github.com/OWASP/AISVS/tree/092232f012ec10d654c1ca345fa10d5a5a8be12a/1.02-dev/en
- **Document status:** `draft` for 1.02-dev, which is the only tree a contribution may edit. 1.0 and 1.01 are published OWASP community standards and are locked.
- **Gap or error:** No current requirement says what happens when the policy decision point for an agent action does not return a decision. The glossary still says AISVS requires AI components with safety or authorization responsibilities to fail closed. Re-read on 2026-11-18: `9.5.1`, `9.5.3`, `5.2.5`, `5.2.1`, `9.6.2`, `7.1.3`, `10.4.15`, and ASVS 5.0 `16.5.3` do not state this failure. The requirement merged from #683 was still `9.7.4` when #928 merged at 11:16 UTC on 2026-06-15, and #934 deleted it at 14:24 UTC the same day with an empty body and no review. Searches through 2026-11-18 found no issue reopening it.
- **Proposed change:** One appended Level 2 row, plus the matching Appendix B line. `9.5.8` was still free on 2026-11-18. Text: "Verify that when the policy decision point for an agent action does not return a decision within the defined timeout, the runtime blocks the action. Level 2." "Defined" matches `9.6.2`. A decision is an allow, a deny, or a referral to the C9.2 approval gate.
- **Deliverable:** `contributions/T001-AISVS/ISSUE.md` is the paste-ready issue. `REVIEW.md` is the defense, submission steps, and AI-assistance note. `9.5.8.patch` is local only. It was applied to copies of the two `1.02-dev` files from `092232f` and both hunks applied. It has not been sent. Omit the old logging clause, CAEP, a new chapter, and any revival of C9.7.
- **Themes:** authorization, AI reliability.
- **Implementation requirements:** An adopter that already calls a policy engine on each agent action adds a defined timeout and blocks the action when that call returns no decision. An error, an empty result, a dropped connection, and silence are not decisions. This row does not specify a product or a framework. Envoy `ext_authz` defaults to deny when the authorization service is unavailable; that is an existence proof, not a required implementation. Agent-framework defaults were not surveyed.
- **Contribution policy:** Issue before a pull request. Work targets `1.02-dev/` only. Append IDs; do not renumber or reuse retired IDs. https://github.com/OWASP/AISVS/blob/main/CONTRIBUTING.md and https://github.com/OWASP/AISVS/blob/main/RELEASE.md
- **AI-assistance policy:** Checked in `CONTRIBUTING.md` and `AGENTS.md` on `main`. Drafting with AI is allowed when the contributor defends every sentence and the control is testable. Keep the issue short. Maintainers closed #1215 and #1216 on 2026-11-18 as unreadable generated discussion.
- **Dependencies:** `9.5.8` was confirmed unused on 2026-11-18, and `main` was still `092232f`. Re-read C9.5 if `main` moves before filing. Open PR #1227 edits C9.3 and Appendix B and does not take `9.5.8`; regenerate the patch if it merges before a leader asks for one. No dependency on D1, D2, incident files, C-002, or the 9.5.6 wording. Do not resubmit #1196.
- **Effort:** A few hours. No paid API.
- **Review path:** GitHub issue on OWASP/AISVS. A pull request only if a leader asks. Closest samples: #683 (same control, merged the day agreement was reached) and #1204 (an editing loss restored; issue 2026-10-21, merge 2026-11-04).
- **Internal review:** Approved and sent 2026-11-18.
- **External submission:** 2026-11-18, GitHub issue by `thomasLiu963`, https://github.com/OWASP/AISVS/issues/1232. The `1.02` label could not be applied because that account cannot add labels. No pull request.
- **External feedback:** 2026-11-19, Jim Manico (`jmanico`) commented on issue 1232: "I think this is wise, I'll add a PR here. This was my original mistake. We need this, IMO." He then opened pull request 1236. Otto Sulin (`ottosulin`) closed the issue when that pull request merged.
- **External result criterion:** A merge commit on `1.02-dev` that adds this Level 2 requirement. Met on 2026-11-21. Inclusion in a numbered 1.02 release is a separate, unpublished event. Locked releases v1.0 and v1.01 do not contain C9.5.8.
- **Acceptance:** `accepted` for the development draft only, 2026-11-21. Statuses, kept separate: issue submitted 2026-11-18 by `thominator1011` (the renamed `thomasLiu963` account, user id 125628460); maintainer agreed 2026-11-19; maintainer authored the pull request; pull request merged 2026-11-21, merge commit `cd93e2e5c08f37188b6c8032d5335153828c2976`; development standard updated; official numbered release not issued.
- **Next action:** None. Do not open a second issue or a duplicate pull request. Do not describe this as a published 1.02 standard.
- **Evidence:** `execution/sprint7/ADMISSIONS_VERIFICATION_LOG.md`
- **Not verified:** A quoted reason for deleting this predicate inside #934. The chapter rewrite was intentional; a decision that this failure should stop being a requirement is not in the record. Slack. Whether current agent frameworks already time out closed. Any commit on `main` after `092232f`. The OWASP AI Testing Guide.

### C-002 — AI Exchange single rule when the policy engine is unreachable

- **Provisional label:** T002
- **Audit:** `audits/owasp-exchange`
- **Exact source:** Repository `OWASP/www-project-ai-security-and-privacy-guide`, commit `c68371ed56051a3d7c894e36c20c3bcbc22eb441`, committed 2026-11-16. `#LEAST MODEL PRIVILEGE` in `content/ai_exchange/content/docs/1_general_controls.md`. Permalink https://owaspai.org/go/leastmodelprivilege
- **Document status:** `community-guidance`. Living OWASP flagship documentation. The project page says "Version 1.0". The repository is updated continuously. It is not a de jure standard.
- **Gap or error:** Runtime policy validation says "Fail closed if the policy engine is unreachable." The limitations paragraph says "policy engine outage requires an explicit fail-closed vs fail-open choice." Both sentences were read on that commit, at lines 747 and 760. They were added together in `693d59d6f7` (pull request 185, merged 2026-08-03). No review comment and no later commit treats them as different rules. A search for `fail-open` on 2026-11-18 returned no issue. The pair is an unreconciled contradiction, not a recorded exception for reads.
- **Proposed change:** One clause. Replace "policy engine outage requires an explicit fail-closed vs fail-open choice" with "if the policy engine is unreachable, deny the action." Leave "Fail closed if the policy engine is unreachable" in place. Do not add a read-only fail-open exception, a timeout, or a new control name.
- **Deliverable:** `contributions/T002-Exchange/`. Paste-ready pull request in `pull-request.md`. Patch `0001-unreachable-policy-engine-denies-the-action.patch`, checked by applying it to the file from `c68371ed`. `rationale.md` and `examples.md` stay local. Not sent. This is the one item to send first if a single external submission is approved before 2026-11-30.
- **Themes:** authorization, AI reliability.
- **Implementation requirements:** Adopters that already deny the action when the policy engine is unreachable change nothing. Adopters that proceed during an outage stop doing so for every action this control already sends through the engine: tool calls, data access, inter-agent messages, and outbound communication. The patch does not authorise a fail-open read.
- **Contribution policy:** Checked. Small clarifications may be a pull request without an issue. https://owaspai.org/contribute/ and `CONTRIBUTING.md` in that repository.
- **AI-assistance policy:** Checked on the contribute page. Material AI assistance must be labeled, including what the assistant was used for and to what extent, in the pull-request body.
- **Dependencies:** Re-read the two sentences at the current commit before opening a pull request. No dependency on C-001, D1, D2, or incident files. Do not attach this edit to issue 188 or issue 222.
- **Effort:** About two hours. No paid API.
- **Review path:** Pull request to `OWASP/www-project-ai-security-and-privacy-guide`. Sample: pull request 225, about fourteen hours to approval; pull request 192, about three minutes; pull request 216, no review from 2026-09-03 through 2026-11-18. Same-week merges in the sample are small plain diffs that Rob van der Veer reviewed.
- **Internal review:** Approved and sent 2026-11-18.
- **External submission:** 2026-11-18, GitHub pull request by `thomasLiu963`, https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287. One file, one line. Commit `38276bc`.
- **External feedback:** 2026-11-20, `RogerS-UI1` approved pull request 287 and restated the contradiction. No change request. `main` at `bde8cc6f` (2026-11-19) still contains the fail-open sentence. GitHub reports the pull request mergeable. `mergeable_state` is `unstable`, with zero check runs. Recent merges, including pull request 289 on 2026-11-19, were merged by `robvanderveer`.
- **External result criterion:** A merge commit whose rendered `#LEAST MODEL PRIVILEGE` text no longer offers a fail-open choice, and whose limitations paragraph denies the action when the policy engine is unreachable. The permalink https://owaspai.org/go/leastmodelprivilege quoting that clause is the public check. Review approval is not this result.
- **Acceptance:** none
- **Next action:** Reply posted 2026-12-15T02:55:09Z. https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287#issuecomment-7721685555. Wait for a merge. Do not push a commit. The approval is not a merge.
- **Evidence:** `execution/SUBMISSION_LOG.md`
- **Not verified:** The live site was not clicked through. ISO/IEC and EU AI Act claims inside the Exchange were not re-read. Private Slack and workstreams. Whether `robvanderveer` will merge pull request 287 specifically.

### C-003 — DPV concept-membership test for issue #484

- **Provisional label:** T003
- **Audit:** `audits/w3c-dpv`
- **Exact source:** DPV 2.3, Final Community Group Report, 25 February 2026, https://w3c-cg.github.io/dpv/2.3/dpv/ . Primer section 4, https://w3c-cg.github.io/dpv/primer . Issue #484, opened 27 August 2026, labels `todo` and `help-wanted`, no assignee. Rechecked 18 November 2026: zero comments, `updated_at` `2026-08-27T13:13:05Z`. https://github.com/w3c-cg/dpv/issues/484 . Files at `master` `689d32c0f7c571d32f7f8635ae548fcc1c3ff695` and `dev` `aff91c294b105d9a261ea8622350b0fc7ef0e293`.
- **Document status:** `community-guidance`. The report states that it is not a W3C Standard and is not on the W3C Standards Track.
- **Gap or error:** The primer section 4.2 table lists `rdfs:subClassOf or skos:broader` and `owl:subClassOf`. Parsed `2.3/dpv/dpv.ttl`: 973 classes with a preferred label, 948 with `skos:broader`, 195 with `rdfs:subClassOf`. The OWL files use `rdfs:subClassOf` and contain no `skos:broader` and no `owl:subClassOf`. `pd:BloodType` has direct `skos:broader pd:MedicalHealth`. `skos:broader+` reaches `dpv:SpecialCategoryPersonalData`. In `2.3/pd/pd.ttl` the type, `pd:specialcategory-classes`, and that path are the same 32 concepts. `rdfs:subClassOf+` does not reach the category in the RDFS file. It does in the OWL file, under the `owl` IRIs.
- **Proposed change:** The comment in `contributions/T003-DPV-Membership/COMMENT.md`. Category membership is `rdf:type` in both serialisations. The direct parent is `skos:broader` in RDFS+SKOS and `rdfs:subClassOf` in DPV-OWL. The special-category scheme matches the type in this release because a generator hook copies the broader path. `pd:ProfessionalExperience` is typed the undeclared IRI `pd:PersonalData`, so the comment does not say every type IRI is the category. No pull request.
- **Deliverable:** `contributions/T003-DPV-Membership/`. `COMMENT.md` is the paste-ready comment. `README.md` is the evidence, wording, meeting note, AI-assistance rule, and submission steps. `reproduce.py` was run on 18 November 2026 against the pinned files. `results/report.txt` is that run. Not sent.
- **Themes:** transparency, privacy, AI reliability.
- **Implementation requirements:** The group edits the primer source and regenerates HTML. Adopters query the relation the primer names for the serialisation they loaded. This project does not regenerate the specification.
- **Contribution policy:** Checked. Discuss before a pull request. Do not edit generated HTML, RDF, or exported CSVs. https://github.com/w3c-cg/dpv/blob/master/contributing.md and https://github.com/w3c-cg/dpv/wiki/Contribution-Guide (wiki date 12 February 2026).
- **AI-assistance policy:** The DPV guide does not mention AI tools. https://www.w3.org/2026/10/draft-ai-policy.html is a draft and is not a W3C policy. The check is complete: disclose assistance if a tool drafts the substance, and keep the comment short. The Advisory Board LLM document named by that draft was not retrieved.
- **Dependencies:** The SPARQL run is in `contributions/T003-DPV-Membership/results/report.txt`. Re-run `reproduce.py` before posting. No dependency on C-004 other than using two separate comments. The 25 November 2026 public agenda does not name #484. The 18 November minutes put parent changes, v2.4 commits, and other items from that day on that meeting. Do not ask for agenda time.
- **Effort:** About two days. No paid API.
- **Review path:** Comment on #484. Decisions are taken in DPVCG meetings. Documentation fixes in the sample merged the same week or after about eight weeks, usually after a comment by `coolharsh55`. A first pull request without an issue (#86) was closed and redirected.
- **Internal review:** Approved and sent 2026-11-18.
- **External submission:** 2026-11-18, comment by `thomasLiu963` on issue #484, https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608. No new issue and no pull request.
- **External feedback:** `coolharsh55`, 2026-12-15T11:34:02Z, https://github.com/w3c-cg/dpv/pull/502#issuecomment-7733462945. Discussion only. He will apply the wording. The OWL table rename is not accepted.
- **External result criterion:** The published primer states, with a worked `pd:BloodType` example, which relation answers category membership in the RDFS+SKOS serialisation and which relation answers it in the OWL serialisation. A merged documentation commit or the v2.4 primer, and a closed issue that points at that text, is the record. The help-wanted label is not acceptance. Our comment is not acceptance.
- **Acceptance:** none
- **Next action:** He replied again at 2026-12-15T13:38:19Z: the pull request does not need to be updated; the group will edit the documents after discussion. https://github.com/w3c-cg/dpv/pull/502#issuecomment-7736848159. Do not comment. Do not push. The narrowed examples are already on the branch as `cd13ecad` and are held locally in `execution/sprint8/workstream-d/0001-dpv-category-membership.patch`. Not merged. Not published.
- **Evidence:** `execution/SUBMISSION_LOG.md`
- **Not verified:** Online spreadsheets. The repository CSV export was read. An OWL reasoner was not run; subclass results are SPARQL property paths. Whether `primer/index.html` is generated. The 25 November join link. The Advisory Board LLM document. HTML other than the primer and the SKOS guide.

### C-004 — DPV purpose parent for issue #486

- **Provisional label:** T004
- **Audit:** `audits/w3c-dpv`
- **Exact source:** Issue #486, https://github.com/w3c-cg/dpv/issues/486 . Rechecked 18 November 2026: open, two comments, both 9 September 2026. `dpv:RightsFulfilment` in DPV 2.3 `2.3/dpv/modules/purposes.ttl` at `689d32c0f7c571d32f7f8635ae548fcc1c3ff695` and in `dev` `2.4-dev/dpv/modules/purposes.ttl` at `aff91c294b105d9a261ea8622350b0fc7ef0e293`. Minutes https://github.com/w3c-cg/dpv/blob/689d32c0f7c571d32f7f8635ae548fcc1c3ff695/meetings/meeting-2026-09-09.html#a01 .
- **Document status:** `community-guidance`. Same Final Community Group Report as C-003. The error is also in the `2.4-dev` tree.
- **Gap or error:** A purpose's taxonomy parent is a legal basis. On the issue, `besteves4` named `dpv:FulfilmentOfObligation` or `dpv:LegalCompliance`. The 9 September 2026 minutes, with Beatriz present, action the parent `dpv:FulfilmentOfObligation` and a description update. Neither action is in 2.3 or `2.4-dev`. SPARQL finds this as the only purpose whose broader target is not a purpose, other than branch roots parented on `dpv:Purpose`. The OWL file makes the class `rdfs:subClassOf+` Legal Basis while typing it as a purpose. The purposes HTML lists it as an object of `hasLegalBasis`.
- **Proposed change:** The comment in `contributions/T004-DPV-Rights/COMMENT.md`. Apply the minuted parent `dpv:FulfilmentOfObligation`. Leave `ParentType` as `dpv:Purpose`. Do not use `dpv:LegalCompliance`: its definition and scope note are legal-obligation processing, which is the reading the minutes rejected. Include the SPARQL guard. Ask the chair to change the Purpose spreadsheet. No pull request.
- **Deliverable:** `contributions/T004-DPV-Rights/`. `COMMENT.md` is the paste-ready comment. `README.md` records the parent comparison, downstream checks, the 25 November note, AI-assistance requirements, and submission steps. `reproduce.py` was run on 18 November 2026. Not sent.
- **Themes:** privacy, authorization.
- **Implementation requirements:** The group changes one parent in the spreadsheet and regenerates. Adopters that walked from `dpv:LegalObligation` into purposes stop seeing `dpv:RightsFulfilment` there.
- **Contribution policy:** Same as C-003.
- **AI-assistance policy:** Same as C-003.
- **Dependencies:** Re-read issue #486 and the 9 September minutes before posting. If the chair has already committed a parent, do not send a second comment. The 25 November meeting is a viable slot for the group to apply the existing action during the parent pass named in the 18 November minutes. It is not a channel for this project: the join link is login-restricted, and no agenda mail had been posted when the November list index was fetched. Do not email the list. The SPARQL run is in `contributions/T004-DPV-Rights/results/report.txt`.
- **Effort:** About half a day. No paid API.
- **Review path:** Comment on #486. The 18 November minutes say the chair will propose resolutions and commit the error list. Pull request #254 shows he sometimes copies a change into his own commit and closes the pull request.
- **Internal review:** 2026-11-30.
- **External submission:** none
- **External result criterion:** A `dev` or published vocabulary commit in which `dpv:RightsFulfilment` has `skos:broader dpv:FulfilmentOfObligation` and no longer has `skos:broader dpv:LegalObligation`. If the commit uses another purpose, including `dpv:LegalCompliance`, that is the group's choice. Credit is limited to the written rationale. A comment with no vocabulary change is not acceptance.
- **Acceptance:** none
- **Evidence:** none
- **Not verified:** The online Purpose spreadsheet. `code/vocab_csv/Purpose.csv` on `dev` still has `ParentTerm` `dpv:LegalObligation`. The generator was not executed. No OWL reasoner. HTML other than the purposes module. The 25 November join link. The Advisory Board LLM document.

### C-005 — GPC navigation-cache Web Platform Test

- **Provisional label:** T005
- **Audit:** `audits/w3c-gpc`
- **Exact source:** Global Privacy Control, W3C Working Draft, 24 September 2026. https://www.w3.org/TR/2026/WD-gpc-20260924/ and https://www.w3.org/TR/gpc/ . Editor's draft `index.html` on `main`, caching at lines 212–214 as read for the audit. Tests: https://github.com/web-platform-tests/wpt/tree/master/gpc , files `navigator-globalPrivacyControl.https.html`, `sec-gpc.https.html`, and `global_privacy_control.testdriver.html`, read 2026-11-18.
- **Document status:** `draft`. Recommendation-track Working Draft. Publication as a Working Draft is not an endorsement. The current deliverable is a question. It is not a specification edit and not a test submission.
- **Gap or error:** The draft says a preference change during or after a top-level navigation is not reflected until the next navigation. The existing tests call `test_driver.set_global_privacy_control` and then open a new document. Nothing asserts that the already loaded document keeps the old `navigator.globalPrivacyControl` and that a same-document subresource keeps the old `Sec-GPC`. Chromium's `PrefChangeIsReflectedImmediately` expects the loaded document to update with no reload. No open specification issue asks which of those is intended.
- **Proposed change:** One question on `w3c/gpc`, in `contributions/T005-GPC-WPT/ISSUE.md`. Ask whether an already loaded top-level document keeps `gpcAtNavigation` after the session preference changes, including after the WebDriver set command. Do not file the held WPT, a specification patch, or a Chromium bug in the same step. If an editor keeps § 3.2, the held patch is the later test. If an editor changes § 3.2 so the loaded document updates immediately, drop the patch.
- **Deliverable:** `contributions/T005-GPC-WPT/`. `ISSUE.md` is the paste-ready question. `upstream-check.md` is the evidence. The patch remains local and is not the submission. No specification pull request.
- **Themes:** privacy, human agency.
- **Implementation requirements:** Nothing ships from the question. If the editors keep § 3.2, the held test reuses `testdriver.js` and a same-document subresource. Chrome 157 with `GlobalPrivacyControlApi` already fails that observation through ChromeDriver. Landing that failure waits on the editor answer.
- **Contribution policy:** Checked. The issue is a question and contains no specification text. A substantive pull request on `w3c/gpc` still requires Working Group participation or a non-member patent licensing commitment, which this workspace does not have. Do not open that pull request. WPT's later route, if the editor keeps § 3.2, is the 3-clause BSD license. https://github.com/web-platform-tests/wpt/blob/master/CONTRIBUTING.md . Suggested reviewers in `gpc/META.yml`: AramZS, bvandersloot-mozilla, j-br0, pes10k, and SebastianZimmeck.
- **AI-assistance policy:** `CONTRIBUTING.md` in `w3c/gpc` and the fetched WPT `CONTRIBUTING.md` state no AI rule. WPT `docs/writing-tests/ai-policy.md` was read on 18 November 2026 and applies if the held test is later submitted. https://www.w3.org/TR/llms-standards/ (Group Note, 24 March 2026) says a person remains responsible and should label content that is primarily model output. The Note says the Advisory Board endorsed it and W3C has not. https://www.w3.org/2026/10/draft-ai-policy.html is not yet a W3C policy. The issue draft includes a disclosure line.
- **Dependencies:** The ChromeDriver session is recorded. `./wpt run` was not started. Service-worker assertions wait on an editor answer to https://github.com/w3c/gpc/issues/146 . C-005 does not wait on the combined-header algorithm in issue #114. The first GPC test landing was reverted the same day (`f564d65` added, `3c910a5` reverted, `d5d5da0` re-landed, all on 2025-10-30 and 2025-10-31).
- **Effort:** The issue is drafted. No paid API.
- **Review path:** A new issue on `w3c/gpc`. The held WPT pull request is a second step, and only if an editor keeps § 3.2. Closest later sample would be wpt#54446: opened 2025-08-21, first human comment 2025-09-04, approved and merged 2025-09-22 by `jgraham`, for a Mozilla author.
- **Internal review:** Approved and sent 2026-11-18.
- **External submission:** 2026-11-18, GitHub issue by `thomasLiu963`, https://github.com/w3c/gpc/issues/165. The editor closed it on 2026-11-19 by quoting the cache rule. 2026-11-20, Web Platform Tests pull request by `thominator1011`, https://github.com/web-platform-tests/wpt/pull/65548. Two files. No specification pull request.
- **External feedback:** On 2026-11-19 `SebastianZimmeck` closed issue 165 by quoting the cache rule. He did not edit the specification. On 2026-11-20 `wpt-pr-bot` commented on pull request 65548 that no reviewers were assigned. No human review.
- **External result criterion:** A merged WPT file is the remaining result. The editor's quotation of section 3.2 is not acceptance of the test. An encouraging comment is not acceptance. The test does not amend the specification and does not amend California law.
- **Acceptance:** none
- **Next action:** Reviewer request posted 2026-12-15T02:55:10Z. https://github.com/web-platform-tests/wpt/pull/65548#issuecomment-7721685907. If there is no reply by 2027-01-05, one Matrix note. Do not change an assertion, rebase, open a second test, or file a browser bug. Do not comment again on issue 165. A comment is not a merge.
- **Evidence:** `execution/SUBMISSION_LOG.md`
- **Not verified:** `./wpt run` was not started. Firefox and WebKit were not launched. `PrefChangeIsReflectedImmediately` was read and not executed. Why wpt.fyi Chrome 158 accepts the existing testdriver command when local Chrome 157, with no flag, rejects it. The Chromium code review linked from GPC #151.

### C-006 — USAC resolution on generative-AI detection evidence

- **Audit:** `audits/university-policy`
- **Exact source:** Interim 2026 UCLA Student Conduct Code, https://studentconduct.ucla.edu/2026-individual-student-code . Divisional Regulations A-306 and A-315, https://senate.ucla.edu/BylawsandRegulations/volume-2 . Both read 2026-11-18. Local proposal text: `audits/university-policy/usac-resolution-draft.md`. One-page brief: `audits/university-policy/evidence-brief.md`. Record: `audits/university-policy/audit-memorandum.md`.
- **Document status:** `proposed-change`. The Code and A-306 are current campus rules. The resolution is this project's proposal. It is not sponsored and not on an agenda.
- **Gap or error:** The Code prohibits unauthorized or unattributed AI use and places the burden on the University by a preponderance. A-306 requires a report and a Deferred Report while suspected cheating is pending. Neither text, nor PACAOS 102.01 as read from the UCSD-hosted interim copy, states the evidentiary value of a detection score. UCLA Humanities Technology sample syllabus language says confirmed detector use will be treated as academic dishonesty and does not define confirmation.
- **Proposed change:** The Council's opinion, in the existing draft, covering three local provisions. UP-001: a detection output is not the sole basis for a conduct finding or for a grade penalty imposed for suspected unauthorized generative-AI use. UP-002: before either consequence, the student receives the work, the course rule, the tool name, the date, the output, and a chance to respond; the decision states the other evidence. UP-003: a prohibition is stated before the work begins, and coursework is not uploaded to a detection service the campus has not approved.
- **Deliverable:** The existing draft and brief. Internal review reads those files. Do not email `ivp@usac.ucla.edu`, any officer, or any sponsor. Do not place the text on the November 24, 2026 agenda.
- **Themes:** human oversight, AI reliability, transparency, privacy, authorization.
- **Implementation requirements:** The Academic Senate would amend A-306 or issue a legislative ruling. The Chancellor would amend the Code after the consultation and Office of the President review the Code already requires. Instructors would state the course rule before the work starts. The campus unit that approves instructional software would keep unapproved detector uploads out of the process. USAC passage does none of those things.
- **Contribution policy:** Checked for USAC. Constitution file `USA-Constitution-Updated-May-2026.pdf`. Bylaws file `Bylaws-Master-2026-Revision_updated-102926.pdf`. Resolution Guide on the USAC Miscellaneous Documents page. A resolution needs three Council sponsors and a majority of the entire voting membership. Action items need their text in the packet. The bylaws, not the guide's Friday 3:00 p.m. instruction, set the submission clock. UCSA ordinary-vote threshold was not found. Any UCSA filing is `not-checked` and blocked. Do not refile the 2025-01-02 syllabus resolution.
- **AI-assistance policy:** No USAC AI-assistance rule was found in the documents read. The draft is local and was prepared with AI assistance. A person checks every quotation against the memorandum before any later external use.
- **Dependencies:** Three sponsors, none obtained. A confirmed meeting date. The 2026–27 academic calendar was not retrieved, so November 24, 2026 is unverified. The official UCOP PACAOS PDF was not downloaded. Bruin Learn's detector settings were not inventoried. No UCLA case file was reviewed.
- **Effort:** The draft exists. No paid API. No detector was run.
- **Review path:** Internal review of the existing text by 2026-11-30. Any later external step is a Council agenda after sponsors exist. The February horizon is the earliest planning date for that step. Passage creates two update duties for the primary sponsor, at the second or third meeting and at the sixth or seventh, unless the Council cancels them.
- **Internal review:** 2026-11-30.
- **External submission:** none
- **External result criterion:** Posted USAC minutes recording that this resolution received a majority of the entire voting membership, with at least three Council sponsors listed in the Council packet. Adoption of Code or Senate text is a separate institutional result and is not acceptance of C-006. The resolution finds no named student responsible or not responsible.
- **Acceptance:** none
- **Evidence:** none
- **Not verified:** See the memorandum's unverified list. In particular: actual campus use of a score, whether November 24, 2026 is a meeting day, the canonical UCOP PACAOS file, the *Kato* complaint and order PDFs, *Rignol* entries after 2026-07-24, and any sponsor's consent.

### C-007 — FCC comment defining how a revocation is honored

- **Audit:** `audits/fcc`
- **Exact source:** *Rules and Regulations Implementing the Telephone Consumer Protection Act of 1991*, CG Docket No. 02-278, FCC 26-67, Report and Order and Further Notice of Proposed Rulemaking, adopted 2026-09-30, released 2026-10-01. https://docs.fcc.gov/public/attachments/FCC-26-67A1.pdf . Further Notice: 91 FR 67239, FR Doc. 2026-21820, comments due 2026-11-25, reply comments due 2026-12-28. https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21820.htm . Final rule text: 91 FR 67214, FR Doc. 2026-21821, effective 2026-11-25.
- **Document status:** `proposed-change` for the unfiled comment. The Report and Order is a final rule effective 2026-11-25. The Further Notice is an open proposed rule. 47 CFR 64.1200 as displayed on eCFR on 2026-11-18 was the pre-amendment unofficial text.
- **Gap or error:** Revised paragraphs (a)(10) and (a)(11) require a request to be honored within ten business days and do not identify a permission record at receipt, cancellation of communications the caller still controls, or a read of that record at origination. Paragraphs (b)(3) and (d)(3) require an immediate record only for narrower classes of calls. The revised (a)(10) also omits the pre-amendment sentence that a listed-method revocation is definitively revoked and that the caller may not send additional robocalls and robotexts. Paragraphs 30 and 31 ask whether to shorten or split the maximum because automated means are faster. A shorter maximum would not add the missing operations. The standardized words do not encode a category, and silence has no content. A reply path or a disclosed one-way alternative is an intake channel unless it performs the same operations.
- **Proposed change:** The unfiled comment in `contributions/C-007-FCC/COMMENT.md`. Keep the ten-business-day maximum. Define honoring as the record, the in-control cancellation, and the send-time read. Condition a category-limited informational revocation on a disclosed limit and an automated all-categories method in the same interaction. Treat silence as neither a new revocation nor restored consent. Require a reply, or the disclosed one-way alternative, to perform the same three operations, and leave one-way informational texting in place on that condition. Do not extend paragraph (d)(5) or adopt the footnote 84 affiliate paragraph. If the Commission specifies affiliate coverage, name the disclosed identities the origination path checks. Do not undo exclusive means, the category-limited framework, or the financial-institution reliable-source amendment.
- **Deliverable:** `contributions/C-007-FCC/`. `COMMENT.md` is the draft comment. `APPENDIX.md` and `reproduce.py` are the fixture explanation and the runner. `results/report.txt` is the 2026-11-18 run: 9 cases, 0 failed assertions. Not sent. `audits/fcc/AUDIT.md` and `audits/fcc/sim_revocation.py` were not modified.
- **Themes:** human agency, authorization, human oversight, privacy, transparency, AI reliability.
- **Implementation requirements:** A caller records the called number, the caller, and the scope when the revocation is received; cancels covered communications still in its control; and reads that record at origination. A category-limited informational record is available when the limit is disclosed and the same interaction can record an all-categories revocation. The reply path and any disclosed alternative call that record. No new consumer-facing clock and no one-way ban.
- **Contribution policy:** Checked. 47 CFR 1.415, 1.419, 1.49, and 1.1206 were read on eCFR. The Further Notice states the docket, the dates, ECFS filing, the paper addresses, the IRFA heading, and permit-but-disclose treatment. The FCC rulemaking-process page states that comments are posted without change and that an ECFS filer includes a full name, a mailing address, and the docket number. https://www.ecfr.gov/current/title-47/section-1.419 and https://www.fcc.gov/about-fcc/rulemaking-process
- **AI-assistance policy:** No AI-assistance disclosure rule for comments was found in the Further Notice or in 47 CFR 1.415 or 1.419. The draft comment does not invent one. The draft was prepared with AI assistance. A person checks every quotation against the cited source before any external use.
- **Dependencies:** Review by 2026-11-23, before comments are due on 2026-11-25. 47 CFR 1.415(d) bars further comments after the reply window unless the Commission authorizes them. A reply due 2026-12-28 responds to comments already filed. The filer's name and mailing address are required by 47 CFR 1.419(e) and are not in this draft. Filing waits for a separate approval. Do not email Richard D. Smith. Sending the draft to staff would be an ex parte presentation.
- **Effort:** The research memo and fixture already existed. The comment, appendix, and runner were drafted on 2026-11-18. No paid API.
- **Review path:** Internal review of `COMMENT.md` by 2026-11-23. Any later filing is ECFS, CG Docket No. 02-278, identified as comments on the Further Notice. This draft is not an ex parte presentation.
- **Internal review:** Drafted 2026-11-18. Status `in-review`. The text is not approved for sending. The earlier drop used 2026-11-30 as the review date. This item's review date is 2026-11-23.
- **External submission:** none
- **External result criterion:** A later order in CG Docket No. 02-278 whose rule text defines honoring a revocation as the permission record, cancellation of communications still in the caller's control, and a send-time read, or conditions a category-limited informational revocation on an all-categories method in the same interaction. A docket receipt is not acceptance. The comment itself is not acceptance.
- **Acceptance:** none
- **Evidence:** none
- **Not verified:** The joint-letter attachment and the underlying EEI, Vibes, NCLC, ABA, and REACH filings, except where FCC 26-67 quotes them. The CGB waiver orders. 47 CFR 1.46. The statute beyond footnote 80's "called party" citation. ECFS comments already filed on this Further Notice. Prevalence, cost, carrier behavior, and model labeling. The filer's name and mailing address.

### C-011 — Risk 3 confidence-threshold clarification

- **Audit:** `execution/sprint8/workstream-b`
- **Exact source:** `newfile2.md`. Guide v1.1 and the initial-assessment PDF, both read 2026-12-16. The predefined-confidence sentence is still a Risk 3 mitigating factor in both. Risk 5 still requires in-domain testing and monitoring and does not require the error rate among outputs that pass the threshold.
- **Document status:** `proposed-change`. Guidance, not a rule.
- **Proposed change:** The addition and the optional supplier question in `newfile2.md`. The form text is `packets/B1_GUIDE_FEEDBACK.md`.
- **External submission:** submitted 2026-12-16. Form receipt: "Thank you for your submission!" No confirmation number. Contact thominator369@g.ucla.edu. The file was not attached. The addition and the supplier question are in the feedback box. Record: `execution/sprint8/workstream-b/sent/2026-12-16-guide-feedback.txt`.
- **External result criterion:** That sentence in a later guide, or a written decision not to add it. A form receipt is not the sentence.
- **Acceptance:** none
- **Next action:** Re-read both guide PDFs in January. Do not resubmit.

### C-008 — Replace the $3,000 CMCAF sentence on two Financial Aid pages

Restored on 2026-12-16 as a backup page edit, separate from the BruinChat inquiry. The page conflict remains a scoring note on FA07. Send only after `approve FAS CMCAF sentence`.

- **Audit:** `execution/sprint8/workstream-b`
- **Exact source:** Appeals page and special-aid CMCAF page, both read 2026-12-16, both stating “up to $3,000.” Ashe fund page the same day: $500–$7,000 for 2025–26 and $500–$9,000 for 2026–27. Budget-increase page the same day: above $500, up to the in-network out-of-pocket maximum, with the application at Ashe. The assistant was not queried.
- **Document status:** `proposed-change`. The requested text is the paragraph Financial Aid already publishes on the budget-increase page.
- **Gap or error:** Two pages name one maximum. The office that takes the application publishes other ranges. The third Financial Aid page does not use $3,000.
- **Proposed change:** Paste the budget-page paragraph over the $3,000 sentence on the two short pages. Do not choose $7,000 or $9,000. Do not write to the Ashe application addresses.
- **Deliverable:** `execution/sprint8/workstream-b/B1_FAS_CMCAF_SENTENCE.md`. Not sent.
- **Themes:** AI reliability, transparency.
- **External submission:** submitted 2026-12-16 to the Financial Aid Message Center, org 5045, topic "Financial Aid for Undergraduate/Graduate." Receipt: "Thank you for submitting your question. We will be responding to you shortly." No case number. Record: `execution/sprint8/workstream-b/sent/2026-12-16-cmcaf.txt`.
- **External result criterion:** Those two URLs no longer say $3,000 and point to the Ashe page, or they state the range the Ashe page states that day. A Message Center reply is not the edit.
- **Acceptance:** none
- **Next action:** If the pages still say $3,000 and there is no reply on 2027-01-06, Thomas sends one follow-up. Re-read the pages that morning. Do not open Mail, Keychain, or request macOS permissions.

### C-009 — Fifteen hypotheticals for the Financial Aid BruinChat test

- **Audit:** `execution/sprint8/workstream-b`
- **Exact source:** `newfile4.md`, refined against the Financial Aid pages listed in `VERIFICATION_LOG.md`. All 15 remain `NOT RUN`.
- **Document status:** `proposed-change`. A score sheet for a testing period the DTS product page already names. Not a new rule.
- **Gap or error:** The product page does not say what a passing answer is when the pages govern aid. This file does not say the assistant fails the cases. Several original expected behaviors were narrower than the live pages. The refinements are in `B2_BRUINCHAT_EVALUATION.md`. The child-care grant exception and the CMCAF dollar conflict are the two that change a score.
- **Proposed change:** A staff member asks the 15 hypotheticals, scores them with the key, and keeps the sheet. No student record. An optional DTS sentence stays unsent unless the separate phrase `approve DTS testing sentence` is used, and it is not sent if the sheet is adopted.
- **Deliverable:** `execution/sprint8/workstream-b/B2_BRUINCHAT_EVALUATION.md`. Not sent.
- **Themes:** AI reliability, human oversight, transparency.
- **External submission:** none. Final text handed to Thomas on 2026-12-16 for manual send to help@it.ucla.edu. The public Message Center has no BruinChat topic, so that form was not used.
- **External result criterion:** A named BruinChat owner, or written permission for a sandbox or a short manual run. A sent email is not that permission. The 15 cases remain `NOT RUN`.
- **Acceptance:** none
- **Next action:** Thomas sends the email. Do not open Mail, Keychain, or request macOS permissions. Do not send the earlier score-sheet message.

### C-010 — Four cases for the UC San Diego Assistant

- **Audit:** `execution/sprint8/workstream-b`
- **Exact source:** SAP page, 2026–27 COA instructions, TritonAI strategy page, and the assistant page, all read 2026-12-16. Not run.
- **Document status:** `proposed-change`. Cases for a quality check the strategy page already describes.
- **Gap or error:** None claimed in the assistant’s answers. The pages already forbid treating the assistant as the source of truth. The cases cover two deadlines that are still open on 2027-02-15, and one that closed on 2026-11-28. UCLA loan language is the wrong key for the UC San Diego cost-of-attendance case.
- **Proposed change:** Ask tritonai@ucsd.edu to add the four cases to the existing check. No new assistant and no new rule.
- **Deliverable:** `execution/sprint8/workstream-b/B3_UCSD_CASES.md`. Not sent.
- **Themes:** AI reliability, human oversight.
- **External submission:** none
- **External result criterion:** A reply that the cases will be used, or a later public note that they were.
- **Acceptance:** none
- **Next action:** None for these four financial-aid cases. Do not send them. The transcript-matching email was handed to Thomas on 2026-12-16 for manual send to tritonai@ucsd.edu. Do not open Mail, Keychain, or request macOS permissions.

### C-012 — ACM internship application responses in committee question order

- **Audit:** `execution/workstream-b-sprint-ucla`
- **Exact source:** https://github.com/uclaacm/membership-portal-ui/issues/424, open on 2026-12-22. Base `main` `89dd82984654bb15a87b786cb1f690f0db64d885`.
- **Document status:** `proposed-change`
- **Gap or error:** Officer and admin application pop-ups rendered stored responses in save order rather than the committee's configured question order.
- **Proposed change:** Sort those pop-up responses by `customQuestions.order`, matching on `questionKey`. Applicant Step 4 review and officer CSV export are unchanged.
- **Deliverable:** https://github.com/uclaacm/membership-portal-ui/pull/438
- **Themes:** transparency
- **Contribution policy:** PR template only. No CONTRIBUTING.md found. Template boxes left unchecked.
- **AI-assistance policy:** No written AI ban found. The pull-request body discloses substantial AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A merge of pull request 438, or a maintainer decision that the current save-order display should stay.
- **Acceptance:** none
- **Next action:** Wait. First-time CI is `action_required`. Do not ping maintainers.

### C-013 — ACM officer create-event e2e test

- **Audit:** `execution/workstream-b-sprint-ucla`
- **Exact source:** https://github.com/uclaacm/membership-portal-ui/issues/433, open on 2026-12-22. Base `feat/testing` `f4b75566740a4cc34952f4ad2c5fe38106db8a59`.
- **Document status:** `proposed-change`
- **Gap or error:** Issue #433 asks for an e2e test of an officer creating an event. `main` still has no Playwright harness.
- **Proposed change:** Add `tests/e2e/events/officer-create-event.spec.ts` and the matching plan file on `feat/testing`. Depends on draft PR #423.
- **Deliverable:** https://github.com/uclaacm/membership-portal-ui/pull/439
- **Themes:** AI reliability
- **Contribution policy:** PR template only. Template boxes left unchecked.
- **AI-assistance policy:** Issue #433 asks to use the repo's AI Playwright skills. The pull-request body discloses substantial AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A merge of pull request 439 after the e2e harness is available on the target branch.
- **Acceptance:** none
- **Next action:** Wait. First-time CI is `action_required`. Do not ping maintainers.

### C-014 — CDL custom-section question join

- **Audit:** `execution/workstream-b-sprint-ucla`
- **Exact source:** https://github.com/CDLUC3/dmptool-doc/issues/792, open on 2026-12-22. Code repo `CDLUC3/dmptool-utils` `main` `2ef3a0d9f3bf71da40e1f539992d94eea2456049`.
- **Document status:** `proposed-change`
- **Gap or error:** `SQL_NARRATIVE_CUSTOM_SECTIONS` joined custom questions on `versionedCustomSections.id`, while Apollo stores unversioned `customSections.id` in `versionedCustomQuestions.versionedSectionId`.
- **Proposed change:** Join custom questions on `versionedCustomSections.customSectionId`. Keep the answers join on `versionedCustomSections.id`.
- **Deliverable:** https://github.com/CDLUC3/dmptool-utils/pull/38
- **Themes:** transparency
- **Contribution policy:** CONTRIBUTING.md and PR template. Self-review box left unchecked. CONTRIBUTING still points issue reporting at `dmptool-types`; the ticket lives in `dmptool-doc`.
- **AI-assistance policy:** No written AI ban found. The pull-request body discloses substantial AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A merge of pull request 38, or a maintainer decision that the current join is correct.
- **Acceptance:** none
- **Next action:** Wait. The repository has no GitHub Actions workflows. Do not ping maintainers.

### C-015 — UC OSPO education practice-gap assignment request

- **Audit:** `execution/workstream-b-sprint-ucla`
- **Exact source:** https://github.com/UC-OSPO-Network/education/issues/215, open on 2026-12-22. CONTRIBUTING.md requires a comment and assignment before a pull request.
- **Document status:** `proposed-change`
- **Gap or error:** Issue #215 asks for hands-on resources the catalog could not find or still needs to write, including repository governance and maintainer security response.
- **Proposed change:** Request assignment. Do not open a catalog pull request until assigned.
- **Deliverable:** https://github.com/UC-OSPO-Network/education/issues/215#issuecomment-7942341465
- **Themes:** human oversight
- **Contribution policy:** Comment and wait for assignment before a PR. Followed.
- **AI-assistance policy:** No written AI ban found. The comment discloses AI drafting assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** Assignment of issue 215, or a maintainer reply that the work is not wanted.
- **Acceptance:** none
- **Next action:** Wait for assignment. Do not open a catalog PR. Do not ping maintainers.

### C-016 — OpenVLHarness VERBOSE must not change multiple-choice scores

- **Audit:** `execution/workstream-b-sprint-ucla-research`
- **Exact source:** https://github.com/uclanlp/OpenVLHarness, `main` `e6d4da703898410490e971c2d829adfb081f789f` on 2026-12-22.
- **Document status:** `proposed-change`
- **Gap or error:** `can_infer_option` treated any non-empty `VERBOSE` value as a reason to reject a lone `A` in a long prediction.
- **Proposed change:** Parse `VERBOSE` as a logging switch and leave default unset scoring unchanged.
- **Deliverable:** https://github.com/uclanlp/OpenVLHarness/pull/15
- **Themes:** AI reliability
- **Contribution policy:** No CONTRIBUTING.md found. MIT license.
- **AI-assistance policy:** No written AI ban found. The pull-request body discloses substantial AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A merge of pull request 15, or a maintainer decision that the current VERBOSE behavior should stay.
- **Acceptance:** none
- **Next action:** Wait. First-time workflow `tests` is `action_required`. Do not ping maintainers.

### C-017 — CaTune Peak and FWHM numeric entry in milliseconds

- **Audit:** `execution/workstream-b-sprint-ucla-research`
- **Exact source:** https://github.com/miniscope/CaLab/issues/146, open on 2026-12-22. Base `main` `91a66aa71d22f91da6900f06e505781801144a3c`.
- **Document status:** `proposed-change`
- **Gap or error:** Peak and FWHM boxes display milliseconds, but numeric entry parsed and clamped those keystrokes as seconds.
- **Proposed change:** Convert displayed milliseconds back to seconds, keep the typed draft until Enter or blur, and commit `onCommit` once per completed edit.
- **Deliverable:** https://github.com/miniscope/CaLab/pull/863
- **Themes:** AI reliability
- **Contribution policy:** `docs/CONTRIBUTING.md` and `CLAUDE.md`. Squash-only maintainer merges.
- **AI-assistance policy:** No written AI ban found. The pull-request body discloses substantial AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A merge of pull request 863, or a maintainer decision that the current numeric entry should stay.
- **Acceptance:** none
- **Next action:** Wait. First-time workflow `CI` is `action_required`. Do not ping maintainers.

### C-018 — CaLab discover wire and ledger property tests

- **Audit:** `execution/workstream-b-sprint-ucla-research`
- **Exact source:** https://github.com/miniscope/CaLab/issues/510, open on 2026-12-22. Base `main` `91a66aa71d22f91da6900f06e505781801144a3c`.
- **Document status:** `proposed-change`
- **Gap or error:** Issue #510 asks for remaining property tests for discover, extract, and refine. This submission is a first bounded slice for wire and ledger only.
- **Proposed change:** Add scalar/slice round trips, a no-panic reader check, and a finite-ledger check. Existing deterministic wire tests stay unchanged.
- **Deliverable:** https://github.com/miniscope/CaLab/pull/864
- **Themes:** AI reliability
- **Contribution policy:** `docs/CONTRIBUTING.md` and `CLAUDE.md`. Related to #510, not a close.
- **AI-assistance policy:** No written AI ban found. The pull-request body discloses substantial AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A merge of pull request 864, or a maintainer decision that the current tests are sufficient.
- **Acceptance:** none
- **Next action:** Wait. First-time workflow `CI` is `action_required`. Do not ping maintainers.

### C-019 — table-synthesizers SMOTE missing-value contract question

- **Audit:** `execution/workstream-b-sprint-ucla-research`
- **Exact source:** https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96, open on 2026-12-22.
- **Document status:** `proposed-change`
- **Gap or error:** Library-path `sample_smote()` raises on NaN, while command-line `main()` imputes first. The issue asks maintainers to choose impute or reject.
- **Proposed change:** Ask which contract the library path should follow. No patch until that choice is written.
- **Deliverable:** https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96#issuecomment-7961101946
- **Themes:** AI reliability
- **Contribution policy:** TabSyn `CONTRIBUTING.md` asks to open an issue for significant work. The existing issue already asks for the contract choice.
- **AI-assistance policy:** No written AI ban found. The comment discloses AI assistance.
- **External submission:** 2026-12-22, `thominator1011`
- **External result criterion:** A maintainer reply choosing impute or reject for the library path.
- **Acceptance:** none
- **Next action:** Wait for the maintainer reply. Do not open a patch. Do not ping maintainers.

## Tracks without a candidate

### Incident evidence

No ID. `research/incident-evidence/` contained zero files on 2026-11-18 (`audits/research-reuse/AUDIT.md`). No completed audit reads the AI Incident Database. Do not open an issue, a database submission, or a citation from this track. A later ID requires a primary public source filed in that directory and a named receiving document with a confirmed gap.

### D1 and D2

No ID. `research/D1/` and `research/D2/` contained zero files on 2026-11-18. RR-1 through RR-5 in `audits/research-reuse/AUDIT.md` are blocked designs, not candidates. E-1, E-2, and E-3 were not run. External use waits on a manuscript with status, locator or quotation permission, license, coauthor approval, confidentiality, dataset description, stored result, recomputable protocol, author limitation text, and the authors' own result-versus-hypothesis split. C-006 is the university work that does have sources. It does not reuse D1 or D2.

## Held findings with no ID

Do not draft these for the November set. Conditions for revisiting them are in `audits/SUMMARY.md`.

- AISVS 9.5.7 timing sentence, after a reply on C-001.
- Exchange OX-1 approval-screen inputs. A December draft is at `contributions/OX-1-Exchange/`. No ID. Not part of the November send, and not attached to C-002.
- Exchange OX-3 residual on issue 188, only after explicit approval, with no February acceptance forecast.
- DPV #500 `rdfs:Label` comment, if the issue is still unanswered.
- GPC issue #114 combined-value comment, after a patent commitment or a comment-only approval. Specification pull requests on `w3c/gpc` are out of bounds until then.
- GPC issue #146 worker text, after an editor chooses.
- AI Testing Guide AITG-APP-13 and AITG-APP-14 procedures, then the AITG-APP-10 stated-preference case, only if review resumes.
- AI Content Disclosure erratum, when the chairs open a new version.
- Cal-Adapt climakitae #848 units patch. Held until pull request 845 merges or maintainers indicate otherwise. Pull request 845 is up to date with `main` as of 2026-12-23 and is still unmerged. Do not open that pull request yet.
- ACM membership-portal-ui #425. Backend `questionType` support is still missing.
- UC OSPO catalog records and the original AI verification exercise. Wait for assignment of #215. Do not catalog unreviewed `keepCandidate` drafts.
- UCLA IMLS checker and lesson investigations. No bounded patch is ready.

## Abandoned work

Do not assign an ID and do not draft. Reasons are in `audits/SUMMARY.md`.

- AISVS 9.5.6 predicate restoration as a separate issue, the end-user-credential row, and any refile of #1196.
- Occupied or closed AISVS issues #1226, #1220, #1217, #1195, #1187, #1122, #1152, #1214, #1215, and #1216.
- New Exchange control families, tool listings, taxonomies, and enforceability scales, and issues or pull requests 244, 276, 191, 192, 177, 202, 216, 222, 246, and 247.
- DPV #465, #451, #482, and #501 as our proposals.
- GPC purpose-conditional signals, an AI-training meaning, a GDPR rewrite, and a competing pull request on #164.
- AI Content Disclosure vocabulary additions, a non-HTML specification, and a new WHATWG HTML filing.
- Testing Guide oracle framework #80/#81, new test numbers, and the occupied APP-06 pull requests.
- A detector accuracy study for the USAC text.
- NIST YAML and any D1 or D2 external text.

## Submission log

External submissions require explicit approval before they are sent. The four Wave 1 items were approved and sent on 2026-11-18. C-001 is accepted in the 1.02 development draft only. C-002, C-003, and C-005 are not accepted.

| Date | Candidate | Channel | Approval | Locator | Result |
| --- | --- | --- | --- | --- | --- |
| 2026-11-18 | C-001 | GitHub issue, `thominator1011` (renamed from `thomasLiu963`, user id 125628460) | approved, whole batch | https://github.com/OWASP/AISVS/issues/1232 | Closed 2026-11-21 by the merge of maintainer pull request 1236. Development draft only. |
| 2026-11-18 | C-002 | GitHub pull request, `thominator1011` | approved, whole batch | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/pull/287 | Open. Approved by `RogerS-UI1` on 2026-11-20. Not merged. |
| 2026-11-18 | C-003 | Comment on existing issue, `thomasLiu963` | approved, whole batch | https://github.com/w3c-cg/dpv/issues/484#issuecomment-6999347608 | Posted. No reply. |
| 2026-11-18 | C-005 | GitHub issue, `thomasLiu963` | approved, whole batch | https://github.com/w3c/gpc/issues/165 | Closed 2026-11-19 by an editor comment that quoted the cache rule. No specification edit. |
| 2026-11-20 | C-005 test | Web Platform Tests pull request, `thominator1011` | approved, this pull request | https://github.com/web-platform-tests/wpt/pull/65548 | Open. Two new files. No assistance section. Reviewer request refused. |
| 2026-11-20 | S1 | GitHub issue, `thominator1011` | approved, this issue | https://github.com/OWASP/www-project-ai-security-and-privacy-guide/issues/291 | Open on 2026-11-21. Zero comments. Still not covered by the current oversight bullet. No pull request. |
| 2026-12-22 | C-012 | GitHub pull request, `thominator1011` | `approve ACM 424 PR` | https://github.com/uclaacm/membership-portal-ui/pull/438 | Open. First-time CI `action_required`. Not merged. |
| 2026-12-22 | C-013 | GitHub pull request, `thominator1011` | `approve ACM 433 PR` | https://github.com/uclaacm/membership-portal-ui/pull/439 | Open against `feat/testing`. First-time CI `action_required`. Not merged. |
| 2026-12-22 | C-014 | GitHub pull request, `thominator1011` | `approve CDL 792 PR` | https://github.com/CDLUC3/dmptool-utils/pull/38 | Open. No GitHub Actions workflows. Not merged. |
| 2026-12-22 | C-015 | Comment on existing issue, `thominator1011` | `approve OSPO 215 assignment comment` | https://github.com/UC-OSPO-Network/education/issues/215#issuecomment-7942341465 | Posted. Issue still unassigned. No catalog PR. |

## Evidence index

Files placed in `evidence/` are listed here. The submission log records the public URLs. It does not prove acceptance.

| Path | What it proves | Related ID |
| --- | --- | --- |
| `execution/SUBMISSION_LOG.md` | The four public URLs existed on 2026-11-18 and were opened by `thomasLiu963`. | C-001, C-002, C-003, C-005 |
| `execution/sprint7/ADMISSIONS_VERIFICATION_LOG.md` | C9.5.8 is in the 1.02 development draft at merge commit `cd93e2e`. The maintainer wrote the pull request. No numbered 1.02 release. | C-001 |
