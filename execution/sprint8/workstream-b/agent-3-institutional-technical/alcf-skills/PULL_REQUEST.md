# ALCF agent skills — opened

Repository: https://github.com/argonne-lcf/alcf-agent-skillset
Base checked 19 December 2026: `main` at `cb8bf9f37312ccd7597157c94571253c4a799ed0`, last push 9 December 2026. Merged pull request #7 on 9 December 2026, "Correct queue limits, add scheduler polling etiquette."
Patch: `0001-queue-limits.patch`
Opened 19 December 2026: https://github.com/argonne-lcf/alcf-agent-skillset/pull/8. Merged 23 December 2026 by `jtchilders` as commit `697b84722d3583aa8e62cfab0264ce6476cfd899`. Build Registry failed on a generated `INDEX.md` date stamp. No follow-up commit was made.

## Published pages versus the live scheduler

The corrections below were checked on 19 December 2026 against the published ALCF pages:

- https://docs.alcf.anl.gov/aurora/running-jobs-aurora/
- https://docs.alcf.anl.gov/crux/queueing-and-running-jobs/running-jobs/ (page last updated 2026-10-08)
- https://docs.alcf.anl.gov/polaris/running-jobs/ (page last updated 2026-12-01)

The live scheduler was not queried. No `qstat -Qf` output was collected. The Aurora skill already says the live scheduler is authoritative and shows how to read a queue with `qstat -Qf`. `last_verified` was left unchanged because this check used the published pages, not a run on the systems.

Published values that the current skills do not match:

- Aurora debug-scaling starts at 2 nodes, not 1. Debug and debug-scaling allow one job per user across running, accruing, and queued.
- Aurora medium is 1025–1999 nodes. Large starts at 2000. The published 10,624-node maximum is theoretical; the stable maximum may vary.
- Crux debug is 1–4 nodes. The workq cap is 176 nodes. The separate `workq-route` limit of 100 jobs per project is already in the skill and matches the published page, so it is unchanged.
- Polaris preemptable is capped at 20 jobs per project. Capacity allows 2 jobs queued or running, with 1 running per user.

## Checks

- `git apply --check` on current `main`: applied.
- `python3 scripts/build_registry.py` after the patch: registry rebuilt. It updated the generated date in `INDEX.md` and `skills.yaml`. The script warned that several `last_verified` dates are older than its freshness window. Those dates were not changed.

## Title

```text
Match Aurora, Crux, and Polaris queue limits to the current ALCF docs
```

## Description

```text
The system overview skills are what an agent reads before it submits a job. Several published limits in those skills no longer match the current ALCF queue pages.

Checked 19 December 2026 against the published pages:

- https://docs.alcf.anl.gov/aurora/running-jobs-aurora/
- https://docs.alcf.anl.gov/crux/queueing-and-running-jobs/running-jobs/
- https://docs.alcf.anl.gov/polaris/running-jobs/

Aurora: debug-scaling starts at 2 nodes, not 1. Debug and debug-scaling allow one job per user across running, accruing, and queued, not one running plus one queued. The medium queue is 1025-1999 nodes and the large queue starts at 2000, not 1920. The published 10,624-node maximum is theoretical; the stable maximum may vary.

Crux: debug is 1-4 nodes, not 1-8. The workq cap is 176 nodes, not 184. The routing queue's separate 100-job per-project limit was already in the skill and is unchanged.

Polaris: preemptable is capped at 20 jobs per project. Capacity allows 2 jobs queued or running, with 1 running per user.

The live scheduler was not queried. The Aurora skill already says qstat -Qf is authoritative when a limit has changed. last_verified was left unchanged because this check used the published pages, not a run on the systems.

python3 scripts/build_registry.py was run. It updated only the generated date in INDEX.md and skills.yaml.

Prepared with coding assistance.
```
