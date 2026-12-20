# Additional DOE discovery — 19 December 2026

No additional pull request was prepared. A repository was kept only when affiliation, a reproduced defect or a clearly scoped documentation gap, recent maintainer activity, and a public contribution path were all present.

| Repository | Affiliation | What was found | Decision |
| --- | --- | --- | --- |
| AI-ModCon/genesis-skills `uq-metrics-evaluator` | DOE Genesis Mission / ModCon | Column-name collision and silent `MAX_ROWS` truncation, both reproduced. | Packets prepared. Not opened. |
| AI-ModCon/genesis-skills `card-eval-updater` | Same. Authored in-tree by Fernando Llorente, BNL. Last skill change 20 October 2026, pull request `#21`. | `python -m unittest tests/test_card_eval_run_selection.py`: 6 tests, OK. No new defect reproduced. | Not pursued. |
| AI-ModCon/dsagt | Same organization. `main` still `c4b1bc5` from 15 December 2026. | Issue `#85` remains the known README gap and is already assigned. | No new packet. |
| AI-ModCon/benchmark-builder | Same organization. | Existing empty-ECE packet remains in the earlier queue. `metrics-and-uq.md` documents silent Genesis truncation. | No new packet. |
| AI-ModCon/PRISM | Same organization. Pushed 19 December 2026. | No evaluation defect reproduced in this pass. | Not pursued. |
| AI-ModCon/discovery-local | Same organization. Pull request `#4` merged 17 December 2026. | Local registry/engine stack. No evaluation-correctness defect reproduced. | Not pursued. |
| AI-ModCon/exaserve | Same organization. Last push 11 November 2026. Open pull request `#5` for Frontier. | Inference serving. No local defect reproduced. | Not pursued. |
| AI-ModCon/BaseEval_distribution_perturbation | Same organization. LBNL release pull request merged 2 November 2026. | No new defect reproduced. | Not pursued. |
| LLNL/AMS | LLNL. `#215` merged 18 December 2026. | See `../ams/INVESTIGATION.md`. | No packet. |
| LLNL/interpML | LLNL paper companion. Last push 5 April 2024. | No recent maintainer review. | Not pursued. |
| NERSC/sc26-dl-tutorial | NERSC. Last sampled merge 13 November 2026. | Tutorial repository. No evaluation defect reproduced. | Not pursued. |
| NERSC/nersc.gitlab.io | LBNL / UC. | Existing merge-request packet remains in the earlier queue and is still blocked on GitLab credentials. | No new packet. |

ROR remains excluded. No email was sent. The outreach calendar was not changed.
