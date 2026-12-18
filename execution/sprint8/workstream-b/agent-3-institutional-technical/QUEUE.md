# Workstream B, agent 3 — institutional technical queue

Checked 2026-12-18. Nothing in this folder has been opened as an issue, merge request, pull request, or email. `MASTER_TRACKER.md` was not edited.

Local project context is `PROJECT_CONTEXT.md`. There is no `AGENTS.md` in this workspace. The NERSC page and the NERSC `AGENTS.md` template were read from the public repositories named below.

Two contributions are tested and ready to submit after an explicit approval. Three assigned directions were investigated and are not submission-ready.

## Ready

| Rank | Target | Artifact | Why it is this high |
| --- | --- | --- | --- |
| 1 | NERSC documentation, Lawrence Berkeley National Laboratory | `nersc/0001-independent-reference-check.patch` | UC-operated DOE laboratory. Public merge requests. Fork merges in the recent sample landed the same day to about a week. The page already requires human control; the patch adds an independent numerical check. |
| 2 | ROR API single-search matcher | `ror/0001-closer-name-on-overlapping-tie.patch` | Production scholarly infrastructure. A missing comma currently leaves a UC campus unchosen and lists the parent system first at score 1.0. External bugfixes have merged the same day. This one changes which record can be auto-accepted, so review may be slower than a typo. |

## 1. NERSC / Lawrence Berkeley National Laboratory

**Institution.** NERSC is a national computing facility at Lawrence Berkeley National Laboratory. The documentation repository is copyrighted by the Regents of the University of California, through Lawrence Berkeley National Laboratory, under a BSD 3-Clause license (`LICENSE` on `main`). The coding-agents page says the text is practical advice for shared-system use and is not a complete AI policy.

**Source.** `docs/development/coding-agents/index.md` on `NERSC/nersc.gitlab.io`, `main` at `fca34bd3fa750ec3fd710c16ae97642ffad94a72` (merged 2026-12-17). The file itself was last changed in `b19fcc384330f9f46d6355932bcb98d42681dd0e` (2026-08-24). Rendered page: https://docs.nersc.gov/development/coding-agents/

**What is already there.** The page already says models must not run unsupervised, that users remain responsible for validating scientific results, and that trust should follow evidence. "Verification Is the Whole Game" asks whether the job submits, whether it finishes, whether tests pass, whether the output makes sense, whether performance is acceptable, and whether the explanation matches the log. Those sentences stay.

**Contribution.** A new section, "Check a scientific claim against a reference the agent did not write," plus one composite-trapezoid example. A test written in the same session, a zero exit code, and a model statement that it is confident or that the result makes sense are not treated as that check. The reference stays outside the directory the agent can edit, which is the workspace-write practice the same page already recommends.

**Evidence the example is true.** `nersc/test_independent_check.py` extracts the fenced function from `nersc/index.proposed.md` and runs it. On 2026-12-18: 2 tests passed. At `n = 64`, the double factor of `h` has absolute error greater than 1.9 against the integral of sine from 0 to pi. One factor of `h` has absolute error less than 0.0005. The self-comparison `trap(...) == trap(...)` passes. `markdownlint-cli` 0.44.0, using the repository's `.markdownlint.json`, reported no findings on the proposed page. `patch -p1` reproduces `index.proposed.md`. Mkdocs was not run, so the rendered HTML was not opened.

**Acceptance mechanism.** Fork the GitLab project, open a merge request into `main`, and leave it unassigned. `CONTRIBUTING.md` says external contributors cannot create branches on the upstream project and must not add themselves as approvers. CI runs markdownlint, lychee, and `mkdocs build`. Paste-ready text: `nersc/MERGE_REQUEST.md`.

**AI-assistance policy.** `CONTRIBUTING.md` does not state one. The merge-request text discloses that an assistant drafted the wording and that the numerical claims were executed locally.

**Recent review.** Merges into `main` are current: the sampled page of merged requests includes several on 2026-12-15 through 2026-12-17, often by staff within minutes or hours. Fork-sourced requests in a five-page sample include `!3256` (PThomas4, created and merged 2026-12-01, about 16 minutes), `!3187` (lwashington3, 2026-08-06, same day), `!3137` (hrzhao76, vibe-coding page, 2026-05-21 to 2026-05-27), and `!3226` (kosaka90, 2026-10-29 to 2026-11-02). Same-day merges in that sample were small. This addition is one section.

**Likely timeline.** A first look within a few days is consistent with that history. A merge inside two weeks is plausible and not promised. The internal evidence deadline remains 2027-02-15.

**EC framing, if it is merged.** Contributed a worked verification procedure to NERSC's public guidance on AI coding tools at Lawrence Berkeley National Laboratory: an AI-generated numerical routine is compared with a reference the generating session cannot edit, rather than treated as correct because the job finished, a self-test passed, or the model said it was confident. This is a documentation merge on a laboratory docs site. It is not a DOE regulation, a NERSC appointment, or a change to the Appropriate Use Policy.

## 2. ROR / California Digital Library

**Institution.** Public API and repository: `ror-community/ror-api`, MIT license. Default branch `master` is at `50a146ec1d776e7d5930356339e056dd17e9023d` (2026-10-05). External pull requests in the sample target `dev`, which is at `af5f8e00ebad8b6eca9c506ddddc967497d12831` (2026-10-19). `rorapi/common/matching_single_search.py` is identical on those two commits. The file attributes the strategy to Crossref's Marple implementation. This pass did not re-read https://ror.org/about/ (HTTP 429). The operating relationship stated for this assignment is California Digital Library, Crossref, and DataCite.

**Operational behavior, retrieved 2026-12-18.** Saved in `ror/live-api-2026-12-18.json`.

| Affiliation string | First result | Chosen |
| --- | --- | --- |
| `University of California, Los Angeles` | UCLA, score 1.0 | true |
| `University of California Los Angeles` | University of California System, score 1.0 | false, and UCLA at 0.97 is also false |
| `University of California Berkeley` | System, score 1.0 | false; Berkeley 0.97, false |
| `University of California, Berkeley` | Berkeley, score 1.0 | true |
| `University of California San Francisco` | System, score 1.0 | false |
| `University of California, San Francisco` | UCSF, score 1.0 | true |
| `University of California Davis` | System, score 1.0 | false |
| `University of California, Davis` | Davis, score 1.0 | true |
| `University of California San Diego` | UC San Diego, score 1.0 | true |
| `University of California` | System, score 1.0 | true |
| `UCLA`, `MIT` | no items | none |

The published affiliation docs already say to use `chosen: true` and not the score or the first row: https://ror.readme.io/docs/api-affiliation (read 2026-12-18). This patch does not repeat that instruction. A client who follows the docs leaves the no-comma campus strings unmatched. The comma form of the same campus is already auto-accepted.

**Mechanism.** In `is_better`, a length difference above 4 and a score above 99 each move the pairwise total by one. For the no-comma strings, the parent name scores 100 because it is contained in the string, and the campus name scores just under 100 because of the missing comma. The two adjustments cancel. The spans overlap, `last_non_overlapping` returns nothing, and no record is chosen. UC San Diego already wins without this change because the record has the alias `University of California San Diego`, which scores 100, so length breaks the tie under the existing rule.

**Contribution.** When that overlapping tie happens, choose the candidate whose name is closer in length to the affiliation by more than 4 characters and whose alignment covers a longer span. A unique rescore winner is unchanged. A non-overlapping tie still uses `last_non_overlapping`. Equal distances, a length gap of exactly 4, and a closer name with a shorter span stay unchosen. `University of California` still resolves to the system, because the longer campus names are excluded by the existing `len(name) >= len(aff) + 4` filter.

**Tests.** `ror/tests_single_search_overlap.py` loads the patched file with import stubs. It does not start Elasticsearch and does not call the network. On 2026-12-18, with rapidfuzz installed in a local virtualenv: 8 tests passed. `patch -p1` applies the matcher and the test onto a checkout. The full ROR affiliation benchmark was not re-run. The indexed `affiliation_match.names` field was not dumped; the unit test uses the public non-acronym names, and those names reproduce the live score pattern (parent 100, campus just under 99, pairwise tie).

**Not included.** `UCLA` and `MIT` return zero affiliation hits. The single-search loop skips a one-word name unless the affiliation equals that name, and issue 345 was a decision to stop acronyms from leaking into other match types. No acronym patch is proposed.

**Acceptance mechanism.** Pull request to `ror-community/ror-api`, base `dev`. There is no `CONTRIBUTING.md`. Recent external merges: #523 by adambuttrick, opened 2026-02-18T06:30:42Z and merged 2026-02-18T08:49:07Z into `dev`; #509, 2025-12-16 to 2026-01-08. Staff matching fixes such as #600 merged the next morning. No AI-assistance rule was found in the README or `.github/`. The pull-request text discloses assistance. Paste-ready text: `ror/PULL_REQUEST.md`.

**Likely timeline.** A one-line external fix has merged in a little over two hours. This changes `chosen: true` on strings that today choose nothing. Staff may want their own benchmark before merging. A merge inside two weeks is possible and less sure than the NERSC documentation edit. Production rollout would still be their dev, then staging, then prod path. A merge to `dev` is not a production release.

**EC framing, if `dev` accepts it.** Patched the Research Organization Registry's single-search affiliation matcher so that a campus name missing a comma is selected over the shorter parent-system name when the current score and length rules cancel. The same comma form was already selected. The registry is shared scholarly infrastructure used to identify research organizations. Acceptance would be a reviewed code change, not an appointment and not a statement that every affiliation string is now correct.

## Not submission-ready

### 3. UC Open Source Program Office Network

`UC-OSPO-Network/repofinder` is the upstream tool that classifies university repositories, including with an LLM probability in `repofinder/filtering/ai_classifier.py`. The prompt asks the model for a probability between 0 and 1. Later code says a threshold is applied after the predictions. The numeric threshold and any calibration of errors among accepted predictions were not fully traced.

Maintenance does not show a path to a two-week review. Last commit on `main`: `17b849eb`, 2026-07-15, Juanita Gomez. Open pull requests include #3, #4, and #5, updated 2025-12-23, and #6, #10, and #11, open since April and May 2026. No patch was written. A fork of this repository was not used.

`ucospo.net` was pushed 2026-12-11 and is the network website. No defect aligned with this narrative was identified there, and a cosmetic site edit was not prepared.

### 4. UCSF BioRouter / Academic Research Services

`BaranziniLab/biorouter` is Apache-2.0, homepage https://biorouter.ucsf.edu. Academic Research Services lists it as a tool. The about page names Wanjun Gu in the Baranzini Lab as the lead developer, with ARS staff as collaborators. The git history is the lab repository, not an ARS-operated remote.

GitHub reports the repository size as 731,030 KB. It was not cloned. Recent merged pull requests on 2026-12-16 through 2026-12-18 are maintainer changes: interface and icons, marketplace listings, panel and path fixes. #723, a name correction from an external account, was still open on 2026-12-18 after being opened 2026-12-17. Same-day maintainer merges show the project is active. No verification or confidence defect was identified in those requests, and none is proposed.

### 5. Other DOE or UCOP infrastructure

`NERSC/coding-agents` on GitHub holds the Perlmutter `AGENTS.md` and `CLAUDE.md` templates. It was created 2026-08-21, last pushed 2026-08-22, and had no pull requests. The five commits are Adam Rupe's. The docs site, which links to that repository, is the maintained surface, so the template repository is not the submission target.

No other directly operated DOE or UCOP repository, found while reading the NERSC documentation and the ROR API, had a verified gap, an open external-contribution path, and a recent acceptance pattern that beat the two patches above. The UC AI Council guide and the campus student-service lanes are already tracked under Workstream B and were not reopened here.

## What approval would send

| Phrase | Action |
| --- | --- |
| `approve NERSC docs MR` | Open the GitLab merge request from `nersc/MERGE_REQUEST.md` and `nersc/0001-independent-reference-check.patch`. |
| `approve ROR tie-break PR` | Open the GitHub pull request against `dev` from `ror/PULL_REQUEST.md` and `ror/0001-closer-name-on-overlapping-tie.patch`. |

Either approval is only for that item.
