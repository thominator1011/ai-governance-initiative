# Workstream A — file index

December 18, 2026. The authoritative send copy is the row marked current. A file in `previous/`, a Sprint 7–9 draft, or an Agent 6 inventory sentence does not override the current row when they disagree.

This index covers Workstream A. It does not make Sprint 8 Workstream B or Workstream D files authoritative for this handoff.

## Consolidation files (this pass)

| File | Role |
| --- | --- |
| `execution/sprint10/agent-7/MASTER_HANDOFF.md` | Account of all six agents, the inventory of 68 leads, the three rankings, and the disagreements. |
| `execution/sprint10/agent-7/APPROVAL_PACKET.md` | Prioritized queue and the verbatim text of each proposed external communication that is ready, plus the held CDT alternative. |
| `execution/sprint10/agent-7/TECHNICAL_PACKET.md` | Patches, tests re-run on December 18, browser-session record, and the Engaged California issue text. The patches are copied in full at the end. |
| `execution/sprint10/agent-7/EXECUTION_QUEUE.md` | What to do next, in order, and what requires a human decision. |
| `execution/sprint10/agent-7/FILE_INDEX.md` | This index. |

## Agent 1 — current and superseded

| Topic | Authoritative | Superseded |
| --- | --- | --- |
| State Bar letter | `execution/sprint10/agent-1/A_STATE_BAR.md` (revised December 18) | `execution/sprint10/agent-1/previous/A_STATE_BAR_2026-12-17.md` |
| ELTAC letter and appendix | `execution/sprint10/agent-1/B_ELTAC.md` (revised December 18) | `execution/sprint10/agent-1/previous/B_ELTAC_2026-12-17.md` |
| Wildfire checklist letter | `execution/sprint10/agent-1/C_CDI.md` (revised December 18) | `execution/sprint10/agent-1/previous/C_CDI_2026-12-17.md` and `execution/sprint9/CDI_WILDFIRE_COMMENT.md` |
| Which to send, and when | `execution/sprint10/agent-1/APPROVAL_QUEUE.md` (revised December 18) | `execution/sprint10/agent-1/previous/APPROVAL_QUEUE_2026-12-17.md` |

The December 18 wildfire queue says to send promptly and not to wait out an extension. The December 17 queue said to hold if a page stated January 15, 2027. The December 18 file controls. Agent 6's inventory still repeats the December 17 hold rule. Ignore that sentence.

## Agent 2 — current, revised in place

No `previous/` directory. Headers say prepared December 17 and revised December 18. These files are the current send copies.

| Topic | Authoritative | Do not send |
| --- | --- | --- |
| CDT question and SAM paragraph | `execution/sprint10/agent-2/CDT_PACKET.md` | `execution/sprint8/CDT_RECOMMENDATION.md`, `execution/sprint7/CDT_SIMM_PACKET.md` |
| OOPS comment | `execution/sprint10/agent-2/CPPA_OOPS_PACKET.md` | `execution/sprint8/CPPA_OOPS_COMMENT.md`, `execution/sprint4/california-ai/CPPA_AMENDMENTS.md` |
| No ADMT petition | `execution/sprint10/agent-2/ADMT_REVIEW.md` | Any new petition drafted from the operative articles |
| CDI already submitted | `execution/sprint10/agent-2/CDI_FOLLOWUP.md` | A second workshop letter |
| Sources | `execution/sprint10/agent-2/SOURCE_VALIDATION.md` | — |
| Rankings | `execution/sprint10/agent-2/RANKING_CDT.md`, `RANKING_CALPRIVACY.md` | — |
| Phrases and dates | `execution/sprint10/agent-2/APPROVAL_QUEUE.md` | — |
| Map | `execution/sprint10/agent-2/INDEX.md` | — |

January 30, 2027, is the assessment-form transition. `CDT_PACKET.md` and `RANKING_CDT.md` say it is not an FAQ publication date. Agent 6's inventory row that calls January 30 the earliest plausible posted question is stale.

## Agent 3 — current, dated December 18

| Topic | Authoritative | Do not send |
| --- | --- | --- |
| Council citations | `execution/sprint10/agent-3/petition-crc-11008-citations.md` | `execution/sprint9/petition-crc-11008-citations.md` and any earlier petition |
| DMV forms | `execution/sprint10/agent-3/petition-dmv-227.md` | `execution/sprint9/petition-dmv-227.md` and `execution/sprint3/california/drafts/petition-dmv-227.02.md`. The Sprint 9 copy also named a second mailing address. The December 18 letter is one original. |
| DROP | `execution/sprint10/agent-3/comment-drop-7614.md` | The DROP text in `execution/sprint5/rapid-filings/CALIFORNIA_QUICK_WINS.md` |
| Early Start | `execution/sprint10/agent-3/comment-dds-early-start.md` | The Early Start text in the same quick-wins file. An earlier draft cited section 52104(h). The current comment cites section 52102(h). |
| Screened leads | `execution/sprint10/agent-3/additional-candidates.md` (December 17) | Its sentence that no bed-capacity letter exists. Agent 6 later wrote one. |
| Map | `execution/sprint10/agent-3/INDEX.md` | — |

The DMV letter is not authoritative as a signed original until the August 4, 2026 text is read. It is authoritative as the draft to use after that read.

## Agent 4 — current

| Topic | Authoritative | Notes |
| --- | --- | --- |
| Delivery note, issue comment, and pull-request text held for later | `execution/sprint10/agent-4/DELIVERY.md` (updated December 18) | The DWR export design in this file replaces the earlier idea of putting test names back in the outlier column. |
| DWR patch | `execution/sprint10/agent-4/0001-dwr-issue-92-clear-multi-test-flags.patch` | Base `eb8eeca9e59103234e035efb4f6980c2096902fa`. Copied into `TECHNICAL_PACKET.md`. |
| Benefits 4395 patch | `execution/sprint10/agent-4/0002-benefits-issue-4395-unique-flow-label.patch` | Unchanged December 18. Do not open while the hold stands. |
| Shiny evidence | `execution/sprint10/agent-4/evidence/issue-92/` | Screenshots, HTML, `synthetic-wide.csv`, `app/exported.csv`. |
| Local clones | `execution/sprint10/agent-4/repos/caldata-dsa-outlier-tool`, `execution/sprint10/agent-4/repos/benefits` | Working trees. The patches are the submission diffs. Do not push these clones. |

Agent 6's sentence that six tests passed and the Shiny session was not clicked is superseded by `DELIVERY.md`.

## Agent 5 — current

| Topic | Authoritative | Earlier sentence to ignore |
| --- | --- | --- |
| Findings narrative | `execution/sprint10/agent-5/FINDINGS.md` | The "8 tests" sentence. The later count is 9. |
| Benefits pull request | `execution/sprint10/agent-5/benefits-recommender/PULL_REQUEST.md` | — |
| Benefits diff | `execution/sprint10/agent-5/benefits-recommender/PATCH.diff` | Copied into `TECHNICAL_PACKET.md`. |
| Benefits test | `execution/sprint10/agent-5/benefits-recommender/language-fallback.test.js` | Imports `current/` and `proposed/`. |
| Engaged California issue | `execution/sprint10/agent-5/engaged-california/ISSUE.md` | A coerce-to-mix patch as the default repair. The issue asks the maintainers to choose. |
| Engaged California trace | `execution/sprint10/agent-5/engaged-california/ANALYSIS.md` | — |
| Prompt note, not a submission | `execution/sprint10/agent-5/engaged-california/proposed_prompt_schema.md` | — |
| SQL candidates, not merge requests | `proposed_sortition_labels.sql`, `proposed_coerce_to_mix.sql` | — |
| Tests | `population_test.py`, `population_fixtures.py`, `label_contract_test.py` | — |
| Source SQL copies | `execution/sprint10/agent-5/engaged-california/source/` | Research copies, not a submission. |
| AskCA prompts, not sent | `execution/sprint10/agent-5/askca/SYNTHETIC_EVAL.md` | — |
| Source hashes | `execution/sprint10/agent-5/SOURCE_SHAS.txt` | — |

## Agent 6 — current, with three stale sentences

| Topic | Authoritative for its own item | Do not use it to override |
| --- | --- | --- |
| Bed-capacity letter | `execution/sprint10/agent-6/dhcs-bcds-comment.md` (revised December 18) | — |
| Why the letter changed | `execution/sprint10/agent-6/NEWLY_VERIFIED.md` | — |
| Inventory | `execution/sprint10/agent-6/MASTER_INVENTORY.md` | The wildfire hold-if-extended rule, the January 30 CDT date, and the "six tests / Shiny not clicked" sentence. |
| Rejected and deferred | `execution/sprint10/agent-6/REJECTED_DEFERRED.md` | The sentence that the wildfire send copy is the Sprint 9 file. Agent 1 rewrote it. Also the sentence that Early Start stays in the quick-wins file. Agent 3 rewrote it. |
| Labels | `execution/sprint10/agent-6/TRANSFER_FRAMING.md` | The sentence that no Workstream A item is technically tested. The December 18 confirmation that the insurance comment was submitted is current. |
| Calendar | `execution/sprint10/agent-6/JANUARY_CALENDAR.md` | The same wildfire hold rule and the same CDT date. |

## Earlier inventories and send copies

| File | What it still is | What it is not |
| --- | --- | --- |
| `execution/sprint9/WORKSTREAM_A_2026-12-17.md` | The December 17 research record, including leads that were not defects. | The send queue. DHCS had no letter then. POST and SAM were still drafted as possible sends. |
| `execution/sprint9/guidance-post-sam.md` | The unsent POST and SAM letters. | A recommended send. |
| `execution/sprint9/CDI_WILDFIRE_COMMENT.md` | The December 17 three-finding draft. | The letter to email. |
| `execution/sprint9/petition-crc-11008-citations.md` | Superseded petition. | The letter to mail. |
| `execution/sprint9/petition-dmv-227.md` | Superseded petition, including a copy-mailing address the December 18 letter dropped. | The letter to mail. |
| `execution/sprint8/WORKSTREAM_A_2026-12-13.md` | The December 13 queue. | The send queue. It still names the Sprint 8 CDT and OOPS files. |
| `execution/sprint8/CDT_RECOMMENDATION.md` | Preserved. | Do not send. |
| `execution/sprint8/CPPA_OOPS_COMMENT.md` | Preserved. It dropped the Sprint 4 forwarding duty and kept a browser limit. | Do not send. Agent 2's December 18 comment also withdraws the combined-value rule. |
| `execution/sprint8/CDI_WORKSHOP_STATEMENT.md` | The oral statement. | A new submission. |
| `execution/sprint7/DEADLINE_TRACKER.md` | The November 21 California queue. | A current deadline list. Pregnancy and OAL dates have passed. The insurance comment has been submitted. |
| `execution/sprint7/CDT_SIMM_PACKET.md` | Preserved, including the model-version sentence and a request to restore a removed checklist. | Do not send. |
| `execution/sprint7/LAUSD_PACKET.md` | A November draft. The December 9 window has passed. | A current send. Sprint 10 did not revive it. |
| `execution/sprint5/california-ai/CDI_FINAL_APPROVAL.md` | The insurance workshop letter that was submitted. | A letter to send again. The file header still says "DRAFT — NOT FILED." That header is stale. The user's December 18 confirmation controls. |
| `execution/sprint5/california-ai/REGULATORY_PETITION_CANDIDATES.md` | The held hiring-record petition. | A petition to mail with the citation petition. |
| `execution/sprint5/rapid-filings/CALIFORNIA_QUICK_WINS.md` | Earlier DROP and Early Start texts. | The texts to send. |
| `execution/sprint4/california-ai/CPPA_AMENDMENTS.md` | The Sprint 4 forwarding-duty draft. | A comment to send. The direction was reversed. |
| `execution/sprint4/california-ai/GOVOPS_FEASIBILITY.md` | The held five-part reproducibility criterion. | A letter to email. |
| `execution/sprint3/california/government-technology/packets/02-oal-file-and-print-comment.md` | A closed comment. The date was December 9, 2026. No sent copy was found. | A comment to revive. |
| `execution/SUBMISSION_LOG.md` | A GitHub register. It has no CDI row. | Evidence that the insurance comment was not submitted. The user's confirmation is the evidence that it was. The missing row is a documentation gap. |

## Evidence that is not a file in this index

The DWR browser session is the PNG and CSV files under `execution/sprint10/agent-4/evidence/issue-92/`. The benefits-recommender production response is described in `FINDINGS.md` and was not saved as a raw HTTP transcript in the agent-5 directory. The insurance sent email is not in the repository.
