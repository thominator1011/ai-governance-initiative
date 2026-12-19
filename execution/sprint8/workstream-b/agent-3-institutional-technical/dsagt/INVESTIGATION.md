# dsagt investigation — no new contribution prepared

Repository: https://github.com/AI-ModCon/dsagt
Base checked: `main` at `c4b1bc531a1fbd00bf333b050b5e45a5f527e665` (2026-12-15, "Release 0.4.0 (#117)").
Nothing was opened.

## Affiliation and review speed

DSAgt is an AI-ModCon / Genesis Mission repository for AI-ready data preparation, with execution provenance through `dsagt-run`. Recent merges include #117, #116, #115, and #110 on 2026-12-15, and #114 and #113 on 2026-12-14. Maintainer `ajtritt` merged the 15 December releases the same day.

## What was checked

The current AIDRIN walkthrough README still scores post-condition 4 as "One datacard for the dataset exists." The prose for step 4 says the card is validated. That gap is already filed as open issue #85 by maintainer Jean Luca Bez, assigned to the same person. The headless walkthrough that produced the original evidence was not re-run here: it needs an authenticated Claude or Codex agent. No pull request was prepared for an issue the maintainer already owns.

Open issue #86, updated 2026-12-15, reports that `save_skill` can register a second code for a script that already has a code. Current `skills.py` skips a derived spec when `registry.get_code(spec["name"])` already finds that name. Whether a differently named earlier registration still produces a duplicate was not executed. `dsagt` is not installed in this environment, and the unit suite was not run.

Open issue #90 concerns the headless walkthrough driver and session context. It was not reproduced.

No separate, independently reproduced defect in evaluation, execution verification, provenance, or reliability was established in this pass. A documentation edit that only restates issue #85 was not prepared.

Status: investigated. Not drafted for submission.
