# Approval dashboard

19 December 2026. Two technical pull requests are open. No email was sent. Institutional email uses thominator369@g.ucla.edu.

Technical items are listed first. The earlier submission calendar is unchanged.

## Technical contributions

### 1. genesis-skills ECE last bin

- Affiliation: DOE Genesis Mission, ModCon. Development repository `AI-ModCon/genesis-skills`. The README names GitHub as the development repository and `gitlab.osti.gov/genesis/genesis-skills` as a read-only mirror.
- Problem: `_compute_ece_mce` and `_reliability_curve` use an exclusive upper edge on every bin. Probability 1.0 is omitted. Labels `[0, 1]` and probabilities `[1.0, 1.0]` currently report ECE 0 and MCE 0, and the reliability curve is empty. The equal-width values are both 0.5.
- Solution: close only the last bin. Keep earlier bins half-open. Add regression tests.
- Narrative relevance: the skill is the Genesis classification calibration evaluator. A certain wrong probability currently scores as perfect calibration.
- Tests: unfixed CLI reproduced ECE 0 and MCE 0. After the patch, 6 calibration tests passed, including the CLI path, which printed 0.5 and 0.5. Root tests passed with PyYAML. Skill validator: 0 errors. `make lint`, `pre-commit run --all-files`, and `make verify-new-skill` exited 0.
- Recent merges: last push 30 October 2026. Merged pull requests in the sample include #25 and #20 on 30 October 2026. Open pull requests #26–#30 are unrelated skill additions. No issue or pull request discusses this metric.
- Readiness: Held. CONTRIBUTING.md requires line-by-line review. General approval is not that confirmation. Packet: `agent-3-institutional-technical/genesis-skills/`.
- Personal review: CONTRIBUTING.md requires line-by-line review of the whole diff. Use `REVIEW.md`. Read the mask helper, both call sites, and the six tests.
- Phrase: `approve genesis-skills pull request`
- Status: not opened.

### 2. NERSC independent-reference guidance

- Affiliation: NERSC, Lawrence Berkeley National Laboratory, University of California.
- Problem: the coding-agents page treats a finished job, a passing test, and a plausible explanation as the verification list. A test written in the same session can repeat the code's mistake.
- Solution: add one section and a trapezoid example whose same-session comparison passes while both routines miss the known integral.
- Narrative relevance: UC-operated DOE facility guidance for AI coding tools.
- Tests: patch applies to current `main` `886c6f0`. Numerical tests: 3 passed. markdownlint exit 0. `mkdocs build --strict` exit 0. Built page contains the new section. `lychee` not run. Spell check not run.
- Recent merges: merge requests !3285 on 19 December 2026, !3283 and !3282 on 18 December 2026.
- Readiness: Blocked on GitLab credentials. Packet: `agent-3-institutional-technical/nersc/`.
- Personal review: read the new section and the merge-request text. Confirm the overwrite sentence and the two rounded errors.
- Phrase: `approve NERSC merge request`
- Status: not opened. GitLab SSH host-key/public-key authentication failed. HTTPS has no stored credentials.

### 3. OATutor answer-reveal judgment

- Affiliation: Computational Approaches to Human Learning Research Lab, UC Berkeley School of Education.
- Problem: `Boolean("false")` is `true`, so a judge's string `"false"` is recorded as a reveal. A missing judgment is recorded as a completed negative finding.
- Solution: interpret booleans and the strings `true` and `false`. Treat invalid or missing judgments as not judged. Penalize only a boolean `true`.
- Narrative relevance: deployed tutoring system with a model judge in the penalty path.
- Tests: HEAD still `66a4ed6`. Patch applied. 6 Node tests passed. Jest suite not run. No CONTRIBUTING.md and no AI policy found.
- Recent merges: sampled merged pull requests include #146 on 13 November 2026 and #140 on 11 November 2026.
- Readiness: Submitted. Packet: `agent-4-recognition-backups/05-oatutor/`.
- Personal review: read the interpreter, the server call site, the browser stream rule, and the six tests.
- Phrase: `approve OATutor pull request`
- Status: open at https://github.com/CAHLR/OATutor/pull/155. Not reviewed, merged, or adopted.

### 4. ALCF agent-skills queue limits

- Affiliation: Argonne Leadership Computing Facility, Argonne National Laboratory.
- Problem: Aurora, Crux, and Polaris skill tables disagree with the published queue pages.
- Solution: update the three overview tables to the published limits. Leave `last_verified` unchanged.
- Narrative relevance: agents read these skills before submitting jobs.
- Tests: patch applies to `cb8bf9f`. Registry rebuild succeeded. Published pages were re-read on 19 December 2026. Live scheduler was not queried. `qstat -Qf` was not run.
- Recent merges: pull request #7 merged 9 December 2026, itself a queue-limit correction.
- Readiness: Submitted as a published-docs correction, not as a live-scheduler audit.
- Personal review: compare each changed table cell with the three published pages named in the pull-request text.
- Phrase: `approve ALCF skills pull request`
- Status: open at https://github.com/argonne-lcf/alcf-agent-skillset/pull/8. Not reviewed, merged, or adopted.

### 5. ALCF coding-agent verification guidance

- Affiliation: ALCF / Argonne. Documentation repository `argonne-lcf/user-guides`.
- Problem: the coding-agents page covers IRI limits, SSH review, login-node limits, and model backends. It does not say that a finished PBS job can still be scientifically wrong.
- Solution: add a short section tied to those ALCF checks, the allocation charge, and writable home and project file systems. The NERSC trapezoid example is not copied.
- Narrative relevance: ALCF-specific operating path for agents that submit charged jobs.
- Tests: Vale 0/0/0. After Git 2.56.1, `mkdocs build --strict` exited 0 on the unpatched and patched trees. Inbound-link check: 13 valid, 0 invalid. The built page contains the new section. Earlier strict failures came from Apple Git 2.39.5, a shallow clone, and missing submodules.
- Recent merges: pull requests #1448 on 16 December 2026 and #1447 on 14 December 2026.
- Readiness: Held. The pull-request template asks the author to confirm the full diff was reviewed. General approval is not that confirmation. Packet: `agent-3-institutional-technical/alcf-docs/`.
- Personal review: read the eight added lines. Confirm they refer to IRI, PBS, allocation, and ALCF file systems, and that the overwrite sentence is present. The pull-request template also asks the author to confirm the full diff was reviewed.
- Phrase: `approve ALCF docs pull request`
- Status: not opened.

### 6. benchmark-builder empty ECE

- Affiliation: DOE Genesis Mission, ModCon. `AI-ModCon/benchmark-builder`.
- Problem: `expected_calibration_error([], [])` returns ECE 0 and MCE 0. There is no evaluation evidence. `brier_score` returns nan on empty input.
- Solution: raise `ValueError` for empty arrays and for mismatched lengths. Keep the existing closed last bin.
- Narrative relevance: the skill tells benchmark authors to implement calibration from this function.
- Tests: unfixed empty call reproduced. After the patch, 4 tests passed. py_compile and bash -n passed. Both Codabench bundles validated at tiers 1–3. Skill validator: 0 errors.
- Callers: no in-repository caller. Consequence depends on an author copying the function into a scorer.
- Recent merges: pull request #8 merged 23 November 2026. Last push 23 November 2026.
- Readiness: Held. CONTRIBUTING.md requires line-by-line review. General approval is not that confirmation. Packet: `agent-3-institutional-technical/benchmark-builder/`.
- Personal review: CONTRIBUTING.md requires line-by-line review. Use `REVIEW.md`.
- Phrase: `approve benchmark-builder pull request`
- Status: not opened.

### Not prepared

- dsagt: issue #85 is present in the current README and already assigned. No new independently reproduced defect. See `agent-3-institutional-technical/dsagt/INVESTIGATION.md`.
- Additional search: `agent-3-institutional-technical/search/SCREENED.md`.

## Immediate, separate approval — unchanged calendar

1. UCSA AIR form and `agent-1-governance/01-ucsa-air/RESOLUTION_AND_CHECKLIST.pdf`. Phrase: `approve UCSA AIR form`. The form does not say Cecilia has been contacted. The chair email stays unsent.
2. NERSC merge request. Phrase: `approve NERSC merge request`.
3. UC AI & Health conference form. Phrase: `approve health form`. Deadline confirmed 19 December: 5 January 2027, 11:59 p.m. PT.

## Monday, 21 December, separate approval — unchanged

- ASSIST, `approve December 21 ASSIST`
- Essential Needs Navigator, `approve December 21 Navigator`
- BruinChat, `approve December 21 BruinChat`
- UCSD transcript question, `approve December 21 UCSD`
- Learning & Work eligibility, `approve December 21 learning eligibility`

## 4 January — unchanged

- Cecilia Choy, `approve January 4 Cecilia`
- USAC, Corea Kim, `approve January 4 USAC Kim`
- USAC President and the AI Committee memo, `approve January 4 USAC President`

`approve January 4 emails` covers those three only.

## Still held

Toolkit until 6 January. Learning conference form until eligibility is answered, unless separately approved. StAR. Chair email. ROR.
