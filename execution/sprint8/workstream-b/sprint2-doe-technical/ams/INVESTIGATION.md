# LLNL/AMS — investigation, no contribution prepared

Repository: https://github.com/LLNL/AMS
Branch required for contributions: `develop`
Base checked: `de4d06091d308ab0a0f7070dd3f3cc79c060086e` (2026-12-18, "Fix RabbitMQ producer rank, tags, and message ownership (#215)")
Affiliation: Lawrence Livermore National Laboratory. README: pull requests target `develop`.

Recent review activity:

- `#215` merged 18 December 2026
- `#211` merged 11 December 2026
- `#202` merged 18 August 2026, per-sample UQ max reduction
- Open pull requests `#210`, `#212`, `#213`, and `#214` concern heat-surrogate infrastructure

## What was inspected

AMS routes a sample to the surrogate when `uncertainty < threshold` in `src/AMSlib/ml/surrogate.cpp`. Samples that fail that test are sent to the physics callback. `#202` already reduces a per-output uncertainty vector by taking the max.

The C++ tests in `tests/AMSlib/wf/evaluate_in_and_outs.cpp` cover thresholds 0.0, 0.5, and 1.0 on synthetic models. Those tests were not run here: Torch is not installed, and no Livermore Computing system was used.

Python tests under `tests/AMSWorkflow` and `tests/AMSlib/db` need the `ams` package or a built C++ codec. They did not complete in this environment.

## Decision

No uncertainty-routing, fallback, or evaluation defect was reproduced with a local synthetic test. No packet was prepared.
