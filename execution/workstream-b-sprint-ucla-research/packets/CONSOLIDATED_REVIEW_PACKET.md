# Workstream B — UCLA research infrastructure review packet

Date: 2026-12-22  
Prepared for: Thomas Liu  
Publication: **none**. No pull request, issue comment, email, or other public communication was sent. Existing submissions C-012 through C-015 and Cal-Adapt #845/#848 were not modified. Personal-review attestations were not completed.

This packet is unpublished review material. Each viable contribution has its own approval phrase. Approving one item does not approve the others.

AI assistance: investigation, patches, tests, and this packet were prepared with Grok 4.7 in Cursor. ChatGPT’s earlier notes were treated as hypotheses and re-checked against current upstream.

## Status board

| Item | Independently reproduced | Patch prepared | Tests run | Ready for individual review |
| --- | --- | --- | --- | --- |
| CaLab #146 Peak/FWHM millisecond entry | Yes, through `ParameterSlider` / `ParameterPanel` | Yes. [`calab-146.patch`](calab-146.patch) | CaTune 91/91; Prettier, ESLint, typecheck | Yes |
| CaLab #510 bounded property tests | Existing wire tests already cover deterministic slice round trips and truncated buffers | Yes, first slice only. [`calab-510.patch`](calab-510.patch) | wire 5/5; ledger 1/1; `cargo fmt`; clippy jsbindings | Yes, as a partial #510 contribution |
| table-synthesizers #49 timer cleanup | Yes, CART and SMOTE leaked a live timer on train failure | Yes. [`table-synthesizers-49.patch`](table-synthesizers-49.patch) | 5/5 new CPU tests | Yes, with runtime limits below |
| table-synthesizers #96 SMOTE NaNs | Yes, library path raises `ValueError: Input X contains NaN.` | No. Contract is a maintainer choice | CPU reproduction only | Question only |
| table-synthesizers #80 TabDDPM numeric target | Membership bug and last-column `category_sizes` mismatch only | No | No sampling or training run | Investigation only |
| table-synthesizers #56 fork CI | Workflow inspected | No | No credentials requested | Inspection only |
| OpenVLHarness VERBOSE scoring | Yes, production MCQ path | Yes. [`openvlharness-verbose.patch`](openvlharness-verbose.patch) | evaluation suite 274/274 | Yes |
| UCLA ACM `agent-arena-starter` | No LICENSE file | No | n/a | Hold until contribution permission is confirmed |

Upstream checked 2026-12-22:

- `miniscope/CaLab` `main` `91a66aa71d22f91da6900f06e505781801144a3c`
- `UCLA-Trustworthy-AI-Lab/table-synthesizers` `main` `688f35b72b4550398685fc1fdc58967dacc21954`
- `uclanlp/OpenVLHarness` `main` `e6d4da703898410490e971c2d829adfb081f789f`
- `uclaacm/agent-arena-starter` `main` `2dc50e8def33c7c02adb92486d8d2a9bb38d59dc`

No open pull request from `thominator1011` exists on these repositories. No open PR currently addresses CaLab #146/#510, table-synthesizers #96/#49/#80/#56, or OpenVLHarness VERBOSE scoring.

---

## 1. UCLA Miniscope / CaLab

Affiliation evidence:

- GitHub org [miniscope](https://github.com/miniscope): “An open-source neuroscience platform developed and maintained by the Aharoni Lab at UCLA.”
- [`CITATION.cff`](https://github.com/miniscope/CaLab/blob/main/CITATION.cff): Daniel Aharoni, Marcel Brosch, and Krisha Aghi, University of California, Los Angeles.
- Site: https://calab.miniscope.org
- License: MIT

Policies read: `docs/CONTRIBUTING.md`, root `CLAUDE.md`, `crates/cala/CLAUDE.md`. No separate AI-assistance policy was found. CaLab asks for one theme per PR, squash-only maintainer merges, Node 22, and a changelog line for user-visible changes. Nested comment policy: units/ranges, no PR numbers in comments.

### 1.1 Issue #146 — Peak and FWHM numeric entry

Issue: https://github.com/miniscope/CaLab/issues/146  
Original request: type a number, press Enter, update the parameter and slider.

ChatGPT’s unit-mismatch hypothesis was confirmed through the actual CaTune components, not only by reading source.

Baseline on current `main`, before the patch:

- Peak displayed `8.0` with unit `ms`, but the number input used `min=0.005`, `max=0.5`, `step=0.001`.
- Typing Peak `12.0` stored `0.5` seconds and displayed `500.0`. The slider moved to `0.5`.
- FWHM displayed `2080.0`. Typing `100.0` stored the maximum `3.0` seconds and displayed `3000.0`.
- Sparsity `1.25` already worked in native units.
- Invalid Peak `abc` left the stored value unchanged.
- After `setFwhm(0.02)`, Peak max became `0.01`. Typing `15.0` clamped to `0.01` / displayed `10.0`, but only because `15` was parsed as seconds.

`packages/core/src/param-config.ts` stores Peak and FWHM in seconds. The panel formats those values as milliseconds.

Patch:

- `ParameterSlider` accepts optional `toDisplay` / `fromDisplay`.
- Numeric parse converts display units, then clamps to internal min/max.
- Number-input min/max/step use display units.
- Change/Enter now also `setValue`, then `onCommit`.
- Peak and FWHM pass seconds↔milliseconds converters. Sparsity is unchanged.
- Changelog line added.

Exact diff: [`calab-146.patch`](calab-146.patch)

Tests after the patch:

```text
NODE_OPTIONS='--experimental-strip-types' npx vitest run apps/catune/src/components/__tests__/parameter-panel.test.tsx
6 passed

npm run test -w apps/catune
14 files, 91 tests passed

npx prettier --check <touched files>
npx eslint <touched files>
npm run typecheck
all passed
```

Covered: displayed millisecond units and constraints, valid Peak/FWHM entry, slider synchronization, FWHM-dependent Peak maximum, out-of-range clamp, invalid input, Sparsity preservation.

Limitations: Node 22.17.0 needed `--experimental-strip-types` because the local Vite config is TypeScript. jsdom warned that it wants Node `^22.22.2`. Playwright e2e, coverage floors, and a browser click-through were not run. `package-lock.json` was restored after an incidental local npm rewrite and is not in the patch.

#### Draft PR text for CaLab #146 — DO NOT PUBLISH

Title: `fix(catune): convert Peak and FWHM numeric entry from milliseconds`

```markdown
## Summary
CaTune shows Peak and FWHM in milliseconds, but the numeric boxes parsed and clamped those keystrokes as seconds. Typing `12.0` for Peak stored `0.5` s and moved the slider to the 500 ms maximum. This change converts displayed milliseconds back to seconds, applies the millisecond min/max/step to the number input, and keeps the slider in sync. Sparsity is unchanged.

Fixes #146

## Test plan
- [x] `npm run test -w apps/catune` (91 passed)
- [x] New `parameter-panel.test.tsx` covers valid millisecond entry, slider sync, FWHM-dependent Peak max, clamp, invalid input, and Sparsity
- [x] Prettier, ESLint, and `npm run typecheck` on the touched tree

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). The unit mismatch was reproduced through the actual ParameterSlider and ParameterPanel before the patch.

Assisted-by: Grok 4.7 / Cursor
```

Approval phrase: `approve CaLab 146 PR`

### 1.2 Issue #510 — bounded property tests

Issue: https://github.com/miniscope/CaLab/issues/510  
Follow-up to merged #507 and #509. Requested remaining areas: discover wire/ledger/churn, extract, look-back, JS/WASM binding fuzz, trace solver/compress.

Existing `wire.rs` tests already cover deterministic slice writer/reader bit-for-bit round trips and truncated buffers. Those tests were left unchanged. VisitJob deterministic encode/decode checks in `discover/tests.rs` were also left unchanged.

This patch is the first bounded slice, in the issue’s suggested order:

- `wire.rs`: property tests for scalar round trip, slice round trip, and no-panic reads of arbitrary or truncated bytes. `wire` is a private module, so the tests live in `wire.rs`.
- `ledger.rs`: `Evidence::update` / `rewarm` / `absorb` stay finite, with non-negative scale and peak_z, over random event sequences.

Not included: churn, extract, look-back/fpstats/cluster, JS/WASM binding fuzz, trace solver/compress. This does not close #510.

Exact diff: [`calab-510.patch`](calab-510.patch)

```text
cargo fmt --all --check
cargo clippy --all-targets --no-default-features --features jsbindings -- -D warnings
cargo test --no-default-features --features jsbindings --lib discover::wire
  5 passed
cargo test --no-default-features --features jsbindings --lib discover::ledger
  1 passed
```

Limitations: pybindings clippy, diagnostics tests, and the full cala lib suite were not run. These are tests only; no changelog line.

#### Draft PR text for CaLab #510 — DO NOT PUBLISH

Title: `test(cala): property tests for discover wire and ledger`

```markdown
## Summary
Adds a first slice of the remaining #510 property tests. `wire.rs` already had deterministic slice round-trip and truncated-buffer tests; this adds scalar/slice round trips over arbitrary values and a no-panic reader check on arbitrary or truncated bytes. `ledger.rs` checks that `Evidence::update`, `rewarm`, and `absorb` stay finite over random event sequences.

This does not cover churn, extract, look-back, bindings, or the trace solver.

Related to #510

## Test plan
- [x] `cargo fmt --all --check`
- [x] `cargo clippy --all-targets --no-default-features --features jsbindings -- -D warnings`
- [x] `cargo test --no-default-features --features jsbindings --lib discover::wire`
- [x] `cargo test --no-default-features --features jsbindings --lib discover::ledger`

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). Existing deterministic wire tests were inspected first and were not duplicated.

Assisted-by: Grok 4.7 / Cursor
```

Approval phrase: `approve CaLab 510 PR`

---

## 2. UCLA Trustworthy AI Lab / table-synthesizers

Affiliation evidence:

- GitHub org [UCLA-Trustworthy-AI-Lab](https://github.com/UCLA-Trustworthy-AI-Lab)
- `LICENSE-APACHE`: Copyright 2024 UCLA Trustworthy AI Lab
- README clone URL and AutoDiffusion credit name the same lab
- Dual license: Apache-2.0 OR MIT. Contributions are dual-licensed unless stated otherwise.

Policies: `docs/CLAUDE.md` points at a root `CLAUDE.md` that is not in the clone. No repository-wide CONTRIBUTING or AI policy was found. `src/stg/TabSyn/CONTRIBUTING.md` is nested and not the project policy.

### 2.1 Issue #49 — stop the progress timer when `train()` fails

Issue: https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/49  
#36 already fixed AIM. The issue lists 13 wrappers: TabPFGen, GREAT, AutoDiff, CLLM, CART, DPCART, PATECTGAN, GaussianCopula, BayesianNetwork, ARF, SMOTE, NFlow, TabPFNUnsupervised. Proposal: daemon timer plus `try/finally`.

Baseline:

- CART `train()` failure with `checkpoint_interval_seconds=30`: timer still alive.
- SMOTE `train()` failure: timer still alive.
- `BaseSynthesizer.train()` and AIM already use `finally`.
- PATECTGAN currently comments out `start_threading()` / `stop_threading()`, so it is not on the live leak path.

A second defect appeared while validating the AIM-style cleanup: default constructors leave `_epochs` unset. `stop_threading()` then raised `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` before cancelling the timer. The AIM test avoids that path by passing `epochs=1`.

Patch:

- `try/finally: stop_threading()` on the 12 wrappers that currently start the timer.
- AutoDiff had an unreachable first `train()` stub that started the timer and returned; that stub was removed, and the live `train()` is wrapped.
- Progress timers are daemons, matching the issue proposal.
- `stop_threading()` cancels first and returns if `_epochs` is `None`.
- PATECTGAN was left unchanged.

Exact diff: [`table-synthesizers-49.patch`](table-synthesizers-49.patch)

```text
PYTHONPATH=src python -m pytest tests/unit/test_train_timer_cleanup.py -q
5 passed
```

Runtime-tested wrappers: CART, DPCART, SMOTE, GaussianCopula.  
Source-patched, not runtime-tested: ARF, GREAT, NFlow, BayesianNetwork (synthcity not installed), AutoDiff, CLLM, TabPFGen, TabPFNUnsupervised.

Limitations: changing `base.py` makes CI test every model. GPU, TabPFN, and synthcity images were not run locally. This patch does not claim a hang-free process on those untested wrappers until their own tests run. Issue #49 is not fully closed by source edits alone if maintainers want a runtime test for every listed wrapper.

#### Draft PR text for table-synthesizers #49 — DO NOT PUBLISH

Title: `fix: stop the progress timer when wrapper train() fails`

```markdown
## Summary
#36 stopped the AIM progress timer in `finally`. Twelve remaining wrappers still called `start_threading()` and `stop_threading()` without `finally`, so a failed `train()` left a non-daemon timer alive. This wraps those `train()` methods in `try/finally`, marks the progress timer as a daemon, and lets `stop_threading()` cancel the timer even when `epochs` is unset.

PATECTGAN currently comments out `start_threading()`, so it is unchanged.

Fixes #49

## Test plan
- [x] CART and SMOTE reproduced a live timer after a failed `train()` on `main`
- [x] `tests/unit/test_train_timer_cleanup.py`: CART, DPCART, SMOTE, GaussianCopula, and CART with unset epochs
- [ ] Synthcity, AutoDiff, CLLM, TabPFGen, and TabPFNUnsupervised were patched in source and not run here

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). Timer leaks were reproduced on CPU before the patch.

Assisted-by: Grok 4.7 / Cursor
```

Approval phrase: `approve table-synthesizers 49 PR`

### 2.2 Issue #96 — SMOTE missing values

Issue: https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/96  
The issue asks maintainers to choose imputation or rejection. This packet does not choose.

Reproduction on current `main`:

```text
sample_smote(df_with_missing_Age, target='Survived', ...)
ValueError: Input X contains NaN.
```

After mean-imputing `Age`, the same call returned 8 rows and 0 NaNs. CLI `main()` already imputes numeric columns with the mean and categorical columns with the mode (`smote.py` lines 430–449). The library path does not. `test_SMOTE_sandbox_titanic` is `xfail(strict=True)` for #96.

No patch. No silent imputation. No rejection change.

#### Draft maintainer question for #96 — DO NOT PUBLISH

```markdown
I reproduced #96 on current `main`. `sample_smote()` raises `ValueError: Input X contains NaN.` when a numeric column has missing values. The command-line `main()` imputes those values first; the library path used by `SMOTESynthesizer` does not. After a local mean fill of the missing numeric column, sampling succeeded on a small CPU table.

The issue asks for one of two contracts:

1. Impute in `sample_smote()`, matching `main()`.
2. Reject missing values with a clear error, and add SMOTE to `NO_NAN_SUPPORT`.

Which contract should the library path follow? I have not opened a patch, because either choice changes the public API.

This note was prepared with assistance from an AI coding agent (Grok 4.7 / Cursor). The failure was reproduced locally before writing.
```

Approval phrase: `approve table-synthesizers 96 question`

### 2.3 Issue #80 — TabDDPM numeric target

Issue: https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/80  
The issue claims two defects: a numeric target becomes zeros, and numeric columns explode. Done-when requires a non-constant numeric target and sane insurance-data standard deviations.

Independently reproduced on CPU, without training or sampling:

- `src/stg/TabDDPM/scripts/sample.py:152` evaluates `data_info['transform_info'][target] in num_col_types`. The left side is a dict, so the test is always `False`. `original_dtype in num_col_types` is `True` for a numeric target.
- `train.py:217` skips the last column rather than the named target. With columns `age, smoker, charges` and `target='smoker'`, the current rule builds `category_sizes=[2]`; skipping the named target builds `[]`.

Not reproduced: all-zero numeric targets, numeric explosion, EMA vs `diffusion_fn` sampling. Those need a TabDDPM train/sample run. GPU training was out of scope, and no CPU sample was executed.

No patch. Do not describe this as a fix of #80, partial or complete.

### 2.4 Issue #56 — fork CI

Issue: https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers/issues/56  
This is a maintainer process question: required approvals, and whether fork PRs can pull private GHCR images.

Inspected only:

- `.github/workflows/ci-cd.yaml` logs into `ghcr.io` with `GITHUB_TOKEN`, then `docker pull`s `table-synthesizers-{base,gpu,synthcity}:latest`. If the pull fails, the job builds from the matching Dockerfile.
- No fork PR has been opened on this repository in the public PR list checked here.
- Unauthenticated GHCR token request returned authentication required. Package listing needs `read:packages` and was not requested.
- Ruleset `main: PRs with green CI` is active.

No credentials were requested. CI was not bypassed. Internal maintainer merge times are not external contributor turnaround.

---

## 3. UCLA NLP / OpenVLHarness

Affiliation evidence:

- GitHub org [uclanlp](https://github.com/uclanlp): “Natural Language Processing @UCLA”
- [`CITATION.cff`](https://github.com/uclanlp/OpenVLHarness/blob/main/CITATION.cff): most authors list University of California, Los Angeles
- Paper: https://arxiv.org/abs/2610.26860
- License: MIT
- No CONTRIBUTING or AI policy file was found

### 3.1 VERBOSE must not change multiple-choice scores

ChatGPT’s isolated helper result was re-checked on the production path: `can_infer` → `prefetch_answer` / `extract_answer_from_item` / `eval_vanilla`.

Choices: A=elephant, B=zebra, C=hippo, D=giraffe. Prediction: `The final choice is A.`

Baseline on current `main`:

| VERBOSE | `can_infer_option` | `can_infer` | prefetch | extract `opt` | `eval_vanilla` hit |
| --- | --- | --- | --- | --- | --- |
| unset | A | A | A | A | 1 |
| `0` | False | False | False | Z | 0 |
| `1` | False | False | False | Z | 0 |
| empty string | A | A | A | A | 1 |

Cause: `os.environ.get('VERBOSE', 0)` returns integer `0` when unset, which is falsy, but the strings `'0'` and `'1'` are truthy. The quantifier guard then logged and returned `False`.

Logging is not intended to change scores. The default published protocol leaves `VERBOSE` unset, and that default already scored this example as A. The patch keeps that default result and makes `VERBOSE=0` / `VERBOSE=1` match it. `VERBOSE=1` still logs `A might be a quantifier`.

Upstream VLMEvalKit later made VERBOSE log-only. OpenVLHarness still had the old return.

Exact diff: [`openvlharness-verbose.patch`](openvlharness-verbose.patch)

After the patch, unset / `0` / `1` all returned A through the production path, hit 1.

```text
python -m pytest tests/evaluation -q
274 passed, 3 warnings
```

The warnings are existing pandas downcast FutureWarnings in count evaluators.

#### Draft PR text for OpenVLHarness VERBOSE — DO NOT PUBLISH

Title: `fix: keep VERBOSE from changing multiple-choice scores`

```markdown
## Summary
`can_infer_option` treated any non-empty `VERBOSE` value as a reason to reject a lone `A` in a long prediction. With choices A=elephant, B=zebra, C=hippo, D=giraffe and prediction `The final choice is A.`, the default unset `VERBOSE` scored A, but `VERBOSE=0` or `VERBOSE=1` scored a miss. `VERBOSE` is a logging switch. This change parses it as one, keeps the quantifier log line, and leaves the default unset protocol unchanged.

## Test plan
- [x] Production path reproduced: unset `VERBOSE` hit 1; `VERBOSE=0` and `VERBOSE=1` hit 0 on current `main`
- [x] `python -m pytest tests/evaluation -q` (274 passed)
- [x] New `tests/evaluation/test_mcq_verbose_matching.py`

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). The scoring change was reproduced through prefetch, extract, and `eval_vanilla` before the patch.

Assisted-by: Grok 4.7 / Cursor
```

Approval phrase: `approve OpenVLHarness VERBOSE PR`

### 3.2 Targeted offline evaluation audit

Checked, no extra patch:

- Missing, NaN, and empty predictions under `exact_matching` become `opt='Z'` and a miss. That is the current exact-matching fallback when prefetch fails and no judge model is supplied.
- `report_acc` of hits `[1, 0, 1]` is `2/3`.
- Existing `tests/evaluation/test_evaluator_scoring.py` still passed after the VERBOSE patch.

No independently reproduced aggregation defect was patched. Published benchmark definitions were not changed. No GPU training or paid API calls were made.

---

## 4. Optional backups

### UCLA ACM `agent-arena-starter`

https://github.com/uclaacm/agent-arena-starter  
HEAD `2dc50e8`. README describes the ACM AI Agent Arena starter kit. GitHub license field is empty. The clone has no `LICENSE` file. Contribution permission is not confirmed. No patch was prepared.

### Other active direct UCLA projects, brief

- `UCLA-Trustworthy-AI-Lab/altruagent-starter`: also no license. No patch.
- `uclaacm/membership-portal-ui`: already has submitted PRs #438 and #439. Not modified.
- `uclanlp/OpenVLHarness`: covered above.
- `UCLA-Trustworthy-AI-Lab/table-synthesizers`: covered above.
- `miniscope/CaLab`: covered above.

---

## Individual approval phrases

Use one phrase per item after line-by-line review. Do not treat a general approval as review of every diff.

- `approve CaLab 146 PR`
- `approve CaLab 510 PR`
- `approve table-synthesizers 49 PR`
- `approve table-synthesizers 96 question`
- `approve OpenVLHarness VERBOSE PR`

Hold without a phrase: table-synthesizers #80, table-synthesizers #56, `agent-arena-starter`, `altruagent-starter`.

Do not publish any item until its phrase is given. Do not tick personal-review boxes on Thomas’s behalf.
