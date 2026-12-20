# Personal-review packet

20 December 2026. Submission phase. Five GitHub pull requests are open. Genesis issues #31 and #32 remain open. The NERSC merge request is not opened. No email was sent.

The single review file, with the exact diffs, titles, descriptions, proposal texts, NERSC merge-request text, and test summary, is [`FINAL_TECHNICAL_REVIEW.md`](FINAL_TECHNICAL_REVIEW.md). Personal-review boxes in that file are unchecked.

Five contributions require human line-by-line review. General approval is not that confirmation. Genesis Skills and Benchmark Builder `CONTRIBUTING.md` require line-by-line review of AI-assisted code. The ALCF docs pull-request template asks the author to confirm the full diff was reviewed.

## Final diffs

1. Genesis ECE last bin  
   [`agent-3-institutional-technical/genesis-skills/0001-ece-last-bin.patch`](agent-3-institutional-technical/genesis-skills/0001-ece-last-bin.patch)  
   Review notes: [`agent-3-institutional-technical/genesis-skills/REVIEW.md`](agent-3-institutional-technical/genesis-skills/REVIEW.md)  
   Phrase after review: `approve genesis-skills pull request`

2. Genesis column-role correction  
   [`sprint2-doe-technical/genesis-column-roles/0001-column-roles.patch`](sprint2-doe-technical/genesis-column-roles/0001-column-roles.patch)  
   Review notes: [`sprint2-doe-technical/genesis-column-roles/REVIEW.md`](sprint2-doe-technical/genesis-column-roles/REVIEW.md)  
   Phrase after review: `approve genesis column-role pull request`

3. Genesis row-limit correction  
   [`sprint2-doe-technical/genesis-max-rows/0001-max-rows.patch`](sprint2-doe-technical/genesis-max-rows/0001-max-rows.patch)  
   Review notes: [`sprint2-doe-technical/genesis-max-rows/REVIEW.md`](sprint2-doe-technical/genesis-max-rows/REVIEW.md)  
   Phrase after review: `approve genesis max-rows pull request`

4. Benchmark Builder empty ECE  
   [`agent-3-institutional-technical/benchmark-builder/0001-ece-empty-input.patch`](agent-3-institutional-technical/benchmark-builder/0001-ece-empty-input.patch)  
   Review notes: [`agent-3-institutional-technical/benchmark-builder/REVIEW.md`](agent-3-institutional-technical/benchmark-builder/REVIEW.md)  
   Phrase after review: `approve benchmark-builder pull request`

5. ALCF coding-agent verification guidance  
   [`agent-3-institutional-technical/alcf-docs/0001-independent-check.patch`](agent-3-institutional-technical/alcf-docs/0001-independent-check.patch)  
   Pull-request text: [`agent-3-institutional-technical/alcf-docs/PULL_REQUEST.md`](agent-3-institutional-technical/alcf-docs/PULL_REQUEST.md)  
   Phrase after review: `approve ALCF docs pull request`

## Column-role prefix check

The earlier collision is fixed in the current column-role diff. Labels are assigned in truth-then-prediction order. If a preferred label is already used by a source role or by `residual`, `abs_residual`, or `pct_diff`, a numeric suffix is added.

Both reproduced counterexamples now pass:

- truth `residual` `[0.0, 1.0]`, prediction `truth:residual` `[1.0, 0.0]` → artifact columns `truth:residual`, `truth:residual:2`, `residual`, `abs_residual`, `pct_diff`
- truth `prediction:residual` `[0.0, 1.0]`, prediction `residual` `[1.0, 0.0]` → artifact columns `prediction:residual`, `prediction:residual:2`, `residual`, `abs_residual`, `pct_diff`

Personal review of the updated diff is still required.

## Submitted feature issues

These are open. They are not reviewed, merged, or adopted. Do not open duplicate issues.

- Confidence-threshold evaluation: https://github.com/AI-ModCon/genesis-skills/issues/31
- Key-based alignment: https://github.com/AI-ModCon/genesis-skills/issues/32

## NERSC

The merge request remains blocked on GitLab authentication and still needs personal review of [`agent-3-institutional-technical/nersc/0001-independent-reference-check.patch`](agent-3-institutional-technical/nersc/0001-independent-reference-check.patch) and [`agent-3-institutional-technical/nersc/MERGE_REQUEST.md`](agent-3-institutional-technical/nersc/MERGE_REQUEST.md). Phrase after review and authentication: `approve NERSC merge request`.
