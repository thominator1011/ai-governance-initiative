# Final technical review — UCLA research infrastructure

Date: 2026-12-22  
Prepared for: Thomas Liu  
Publication: **none**. No pull request, issue comment, email, or other public communication was sent. Existing submissions C-012 through C-015, Cal-Adapt #845/#848, and the outreach calendar were not modified. Personal-review attestations were not completed.

This file embeds the complete current unified diffs for the four prepared pull requests, plus the #96 maintainer question. Approving one item does not approve the others.

AI assistance: investigation, patches, tests, and this review were prepared with Grok 4.7 in Cursor. ChatGPT’s review notes were treated as hypotheses and re-checked against the current local patches.

## Check results

### CaLab #146

The earlier tests supplied complete numeric strings. Incremental typing was then exercised through `ParameterPanel`.

Before the typing fix, Peak keystrokes for `12.0` failed:

- first character `1` rewrote the field to `5.0` and stored the 5 ms minimum
- later characters appended to that rewritten field
- Enter left Peak at `0.005`

The same live clamp/reformat blocked FWHM `100.0`.

The slider now keeps the typed draft while the box is focused, live-updates only when the current text is already in range, and commits on Enter or blur. After that change:

- Peak prefix `1` stays `1` and does not move the stored default
- incremental Peak `12` plus Enter stores `0.012` and displays `12.0`
- incremental FWHM `100` plus blur stores `0.1` and displays `100.0`
- complete values `12.0` / `100.0`, out-of-range clamp, invalid input, and Sparsity still pass

A later check mounted reusable `ParameterSlider` with an `onCommit` spy. `handleNumericBlur` already skipped a cleared draft; `handleNumericChange` did not. Change then blur committed once. Blur then change, and Enter, each committed twice. `handleNumericChange` now uses the same draft guard. Focused tests assert that `onCommit` runs exactly once for change-then-blur, blur-then-change, and Enter, and that an in-range keystroke still live-updates the slider before commit.

`ParameterPanel` does not pass `onCommit`. jsdom `type="number"` inputs drop a trailing decimal point, so the incremental test types `12` and `100`; complete `12.0` entry remains covered separately.

```text
npm run test -w apps/catune
15 files, 96 tests passed
Prettier, ESLint, and npm run typecheck passed
```

### CaLab #510

Existing `wire.rs` tests `slices_write_element_by_element_bytes_and_count_exactly` and `slices_read_back_bit_for_bit_and_refuse_a_short_buffer` are unchanged. `ledger.rs` had no prior unit tests.

New tests are bounded: slices of length 0..32, buffers of length 0..256, ledger sequences of length 0..80. The new comments now match the assertions: the reader test calls the scalar and slice helpers plus `rect`, `spots`, `cell`, and `slot`, and does not claim that every reader is covered or that a short buffer is refused. The ledger test checks finite `base`/`z` and non-negative `scale`/`peak_z`; it does not claim that event counts are checked. They do not close #510.

```text
cargo test --no-default-features --features jsbindings --lib discover::wire
5 passed
cargo test --no-default-features --features jsbindings --lib discover::ledger
1 passed
```

### Table-synthesizers #49

Every modified wrapper now starts the timer, runs training in `try`, and calls `stop_threading()` in `finally`. Inspected files: CART, DPCART, SMOTE, GaussianCopula, ARF, NFlow, GREAT, BayesianNetwork, CLLM, TabPFGen, TabPFNUnsupervised, AutoDiff. AutoDiff’s unreachable first `train()` stub remains removed.

Two remaining cleanup concerns were reproduced on the previous patch:

- An in-flight `update_frontend()` callback could construct and start a new 30 s timer after `stop_threading()` had cancelled the previous one.
- A failed CART `train()` with `epochs=1` sent `Training completed!`. If `messageSender.reportLoss` then raised, the original `RuntimeError("backend failed")` was replaced by `RuntimeError("frontend failed")`.

The cleanup still uses `base.py` plus wrapper `finally` blocks. `stop_threading(training_succeeded=True)` no longer reads `sys.exc_info()`. Callers pass the fit outcome. A generation counter prevents a callback from a previous run from rescheduling after a new run begins. `__getstate__` / `__setstate__` drop the unpickleable lock so existing CART, DPCART, and AutoDiff pickle tests still pass. Failed `train()` cleanup skips the completion update. Successful `stop_threading()` still reports `Training completed!`, including when `train()` is called from an unrelated `except` block.

Runtime-tested: CART, DPCART, SMOTE, GaussianCopula, including CART with unset epochs, failed-fit completion signaling, frontend-error masking, in-flight reschedule after cancel, stale callback after a new run, successful train inside an unrelated exception handler, and CART/DPCART/AutoDiff pickle save-load.  
Not runtime-tested: ARF, NFlow, GREAT, BayesianNetwork, CLLM, TabPFGen, TabPFNUnsupervised. AutoDiff pickle and unit tests were run; AutoDiff `train()` cleanup itself was not separately failure-injected.  
PATECTGAN still comments out `start_threading()` and was not changed.

Because eight wrappers were not run, and PATECTGAN was left alone, the public text uses **Related to #49**, not **Fixes #49**. This item remains unpublished.

```text
PYTHONPATH=src python -m pytest tests/unit/test_train_timer_cleanup.py -q
12 passed
PYTHONPATH=src python -m pytest tests/unit/test_cart.py tests/unit/test_dpcart.py tests/unit/test_autodiff.py -q
passed as part of 21 tests with the timer file
```

### OpenVLHarness

Default unset `VERBOSE` still scores `"The final choice is A."` as A. `VERBOSE=0` and `VERBOSE=1` now do the same. `VERBOSE=1` still logs the quantifier line. A B prediction stays B under unset / `0` / `1`. Verbose logging no longer returns from the matcher. The approved patch and tests were left unchanged.

```text
python -m pytest tests/evaluation -q
277 passed, 3 existing pandas FutureWarnings
```

### #96

Kept as a maintainer question. No impute-versus-reject patch.

## Approval phrases

- `approve CaLab 146 PR`
- `approve CaLab 510 PR`
- `approve table-synthesizers 49 PR`
- `approve table-synthesizers 96 question`
- `approve OpenVLHarness VERBOSE PR`

---

## 1. CaLab #146 — public description

Title: `fix(catune): convert Peak and FWHM numeric entry from milliseconds`

```markdown
## Summary
CaTune shows Peak and FWHM in milliseconds, but the numeric boxes parsed and clamped those keystrokes as seconds. Typing a complete `12.0` for Peak stored `0.5` s. Incremental typing was also blocked: the first Peak character `1` was rewritten to the 5 ms minimum, so `12` could not be entered. This change converts displayed milliseconds back to seconds, keeps the typed draft until Enter or blur, applies the millisecond min/max/step to the number input, and keeps the slider in sync. Numeric `onCommit` runs once per completed edit when change and blur both fire. Sparsity is unchanged.

Fixes #146

## Test plan
- [x] `npm run test -w apps/catune` (96 passed)
- [x] `parameter-panel.test.tsx` covers complete millisecond entry, incremental Peak/FWHM keystrokes, Enter, blur, slider sync, FWHM-dependent Peak max, clamp, invalid input, and Sparsity
- [x] `parameter-slider-commit.test.tsx` checks that `onCommit` runs once for change-then-blur, blur-then-change, and Enter, and that in-range typing still live-updates the slider
- [x] Prettier, ESLint, and `npm run typecheck`

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). The unit mismatch, the incremental typing rewrite, and the duplicate change/blur commit were reproduced through the actual ParameterSlider and ParameterPanel before the final patch.
```

### Complete diff

```diff
diff --git a/apps/catune/src/components/__tests__/parameter-panel.test.tsx b/apps/catune/src/components/__tests__/parameter-panel.test.tsx
new file mode 100644
index 0000000..ffe18ff
--- /dev/null
+++ b/apps/catune/src/components/__tests__/parameter-panel.test.tsx
@@ -0,0 +1,174 @@
+// @vitest-environment jsdom
+/**
+ * CaTune Peak, FWHM and Sparsity numeric entry: displayed units, clamping,
+ * slider sync, invalid input, and the Peak bound that depends on FWHM.
+ */
+
+import { describe, it, expect, afterEach } from 'vitest';
+import { render } from 'solid-js/web';
+import { PARAM_RANGES } from '@calab/core';
+import { ParameterPanel } from '../controls/ParameterPanel.tsx';
+import { tPeak, fwhm, lambda, setTPeak, setFwhm, setLambda } from '../../lib/viz-store.ts';
+
+let dispose: (() => void) | undefined;
+afterEach(() => {
+  dispose?.();
+  dispose = undefined;
+  document.body.replaceChildren();
+  setTPeak(PARAM_RANGES.tPeak.default);
+  setFwhm(PARAM_RANGES.fwhm.default);
+  setLambda(PARAM_RANGES.lambda.default);
+});
+
+function mount(ui: () => import('solid-js').JSX.Element): HTMLElement {
+  const root = document.createElement('div');
+  document.body.appendChild(root);
+  dispose = render(ui, root);
+  return root;
+}
+
+function typeNumber(input: HTMLInputElement, value: string) {
+  input.value = value;
+  input.dispatchEvent(new Event('input', { bubbles: true }));
+  input.dispatchEvent(new Event('change', { bubbles: true }));
+}
+
+/** Type one character at a time, then commit with Enter or blur. */
+function typeIncrementally(input: HTMLInputElement, value: string, commit: 'enter' | 'blur') {
+  input.focus();
+  input.value = '';
+  input.dispatchEvent(new Event('input', { bubbles: true }));
+  for (const ch of value) {
+    input.value = `${input.value}${ch}`;
+    input.dispatchEvent(
+      new InputEvent('input', { bubbles: true, data: ch, inputType: 'insertText' }),
+    );
+  }
+  if (commit === 'enter') {
+    input.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
+  }
+  input.dispatchEvent(new Event('change', { bubbles: true }));
+  input.blur();
+}
+
+function fields(root: HTMLElement) {
+  const numbers = [...root.querySelectorAll('.param-slider__number')] as HTMLInputElement[];
+  const ranges = [...root.querySelectorAll('.param-slider__range')] as HTMLInputElement[];
+  return {
+    peakInput: numbers[0],
+    fwhmInput: numbers[1],
+    sparsityInput: numbers[2],
+    peakRange: ranges[0],
+    fwhmRange: ranges[1],
+    sparsityRange: ranges[2],
+  };
+}
+
+describe('ParameterPanel numeric entry', () => {
+  it('shows Peak and FWHM in milliseconds and keeps Sparsity unscaled', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { peakInput, fwhmInput, sparsityInput } = fields(root);
+    expect(peakInput.value).toBe('8.0');
+    expect(peakInput.min).toBe('5');
+    expect(peakInput.max).toBe('500');
+    expect(peakInput.step).toBe('1');
+    expect(fwhmInput.value).toBe('2080.0');
+    expect(fwhmInput.min).toBe('20');
+    expect(fwhmInput.max).toBe('3000');
+    expect(fwhmInput.step).toBe('1');
+    expect(sparsityInput.value).toBe('0.00');
+  });
+
+  it('accepts a valid Peak or FWHM in milliseconds and moves the slider', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { peakInput, fwhmInput, peakRange, fwhmRange } = fields(root);
+
+    typeNumber(peakInput, '12.0');
+    expect(tPeak()).toBeCloseTo(0.012);
+    expect(peakRange.value).toBe('0.012');
+    expect(peakInput.value).toBe('12.0');
+
+    typeNumber(fwhmInput, '100.0');
+    expect(fwhm()).toBeCloseTo(0.1);
+    expect(fwhmRange.value).toBe('0.1');
+    expect(fwhmInput.value).toBe('100.0');
+  });
+
+  it('clamps Peak to the FWHM-dependent maximum and keeps the slider in sync', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { peakInput, peakRange } = fields(root);
+    setFwhm(0.02);
+    expect(peakInput.max).toBe('10');
+
+    typeNumber(peakInput, '15.0');
+    expect(tPeak()).toBeCloseTo(0.01);
+    expect(peakRange.value).toBe('0.01');
+    expect(peakInput.value).toBe('10.0');
+  });
+
+  it('clamps out-of-range millisecond entry to the configured bounds', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { peakInput, fwhmInput } = fields(root);
+
+    typeNumber(peakInput, '1.0');
+    expect(tPeak()).toBeCloseTo(PARAM_RANGES.tPeak.min);
+    expect(peakInput.value).toBe('5.0');
+
+    typeNumber(fwhmInput, '4000.0');
+    expect(fwhm()).toBeCloseTo(PARAM_RANGES.fwhm.max);
+    expect(fwhmInput.value).toBe('3000.0');
+  });
+
+  it('leaves the stored value unchanged when numeric input is invalid', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { peakInput, peakRange } = fields(root);
+    typeNumber(peakInput, '12.0');
+    typeNumber(peakInput, 'abc');
+    expect(tPeak()).toBeCloseTo(0.012);
+    expect(peakRange.value).toBe('0.012');
+  });
+
+  it('keeps intermediate Peak and FWHM keystrokes so 12.0 and 100.0 can be typed', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { peakInput, fwhmInput, peakRange, fwhmRange } = fields(root);
+
+    peakInput.focus();
+    peakInput.value = '';
+    peakInput.dispatchEvent(new Event('input', { bubbles: true }));
+    peakInput.value = '1';
+    peakInput.dispatchEvent(
+      new InputEvent('input', { bubbles: true, data: '1', inputType: 'insertText' }),
+    );
+    expect(peakInput.value).toBe('1');
+    expect(tPeak()).toBeCloseTo(PARAM_RANGES.tPeak.default);
+
+    // jsdom number inputs drop a trailing decimal point, so type the integer
+    // keystrokes here. Complete values such as 12.0 are covered above.
+    typeIncrementally(peakInput, '12', 'enter');
+    expect(tPeak()).toBeCloseTo(0.012);
+    expect(peakRange.value).toBe('0.012');
+    expect(peakInput.value).toBe('12.0');
+
+    fwhmInput.focus();
+    fwhmInput.value = '1';
+    fwhmInput.dispatchEvent(
+      new InputEvent('input', { bubbles: true, data: '1', inputType: 'insertText' }),
+    );
+    expect(fwhmInput.value).toBe('1');
+    expect(fwhm()).toBeCloseTo(PARAM_RANGES.fwhm.default);
+
+    typeIncrementally(fwhmInput, '100', 'blur');
+    expect(fwhm()).toBeCloseTo(0.1);
+    expect(fwhmRange.value).toBe('0.1');
+    expect(fwhmInput.value).toBe('100.0');
+  });
+
+  it('still accepts Sparsity in its native units', () => {
+    const root = mount(() => <ParameterPanel />);
+    const { sparsityInput, sparsityRange } = fields(root);
+    typeNumber(sparsityInput, '1.25');
+    expect(lambda()).toBeCloseTo(1.25);
+    expect(sparsityRange.value).toBe('1.25');
+    expect(sparsityInput.value).toBe('1.25');
+  });
+});
diff --git a/apps/catune/src/components/__tests__/parameter-slider-commit.test.tsx b/apps/catune/src/components/__tests__/parameter-slider-commit.test.tsx
new file mode 100644
index 0000000..14fd96e
--- /dev/null
+++ b/apps/catune/src/components/__tests__/parameter-slider-commit.test.tsx
@@ -0,0 +1,94 @@
+// @vitest-environment jsdom
+/**
+ * ParameterSlider onCommit runs once for a completed numeric edit, including
+ * when change and blur both fire. In-range typing still updates the slider.
+ */
+
+import { describe, it, expect, afterEach } from 'vitest';
+import { createSignal } from 'solid-js';
+import { render } from 'solid-js/web';
+import { ParameterSlider } from '../controls/ParameterSlider.tsx';
+
+let dispose: (() => void) | undefined;
+afterEach(() => {
+  dispose?.();
+  dispose = undefined;
+  document.body.replaceChildren();
+});
+
+function mountSlider(onCommit: (value: number) => void) {
+  const [value, setValue] = createSignal(0.008);
+  const root = document.createElement('div');
+  document.body.appendChild(root);
+  dispose = render(
+    () => (
+      <ParameterSlider
+        label="Peak"
+        value={value}
+        setValue={setValue}
+        min={0.005}
+        max={0.5}
+        step={0.001}
+        format={(v) => (v * 1000).toFixed(1)}
+        toDisplay={(v) => v * 1000}
+        fromDisplay={(v) => v / 1000}
+        unit="ms"
+        onCommit={onCommit}
+      />
+    ),
+    root,
+  );
+  const input = root.querySelector('.param-slider__number') as HTMLInputElement;
+  const range = root.querySelector('.param-slider__range') as HTMLInputElement;
+  return { input, range, value };
+}
+
+describe('ParameterSlider numeric commit', () => {
+  it('calls onCommit once when change then blur finish an edit', () => {
+    const commits: number[] = [];
+    const { input, value } = mountSlider((v) => commits.push(v));
+    input.focus();
+    input.value = '12';
+    input.dispatchEvent(new Event('input', { bubbles: true }));
+    input.dispatchEvent(new Event('change', { bubbles: true }));
+    input.blur();
+    expect(commits).toEqual([0.012]);
+    expect(value()).toBeCloseTo(0.012);
+  });
+
+  it('calls onCommit once when blur then change finish an edit', () => {
+    const commits: number[] = [];
+    const { input, value } = mountSlider((v) => commits.push(v));
+    input.focus();
+    input.value = '12';
+    input.dispatchEvent(new Event('input', { bubbles: true }));
+    input.blur();
+    input.dispatchEvent(new Event('change', { bubbles: true }));
+    expect(commits).toEqual([0.012]);
+    expect(value()).toBeCloseTo(0.012);
+  });
+
+  it('calls onCommit once when Enter finishes an edit', () => {
+    const commits: number[] = [];
+    const { input, value } = mountSlider((v) => commits.push(v));
+    input.focus();
+    input.value = '12';
+    input.dispatchEvent(new Event('input', { bubbles: true }));
+    input.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
+    input.dispatchEvent(new Event('change', { bubbles: true }));
+    input.blur();
+    expect(commits).toEqual([0.012]);
+    expect(value()).toBeCloseTo(0.012);
+  });
+
+  it('still live-updates the slider while an in-range value is typed', () => {
+    const commits: number[] = [];
+    const { input, range, value } = mountSlider((v) => commits.push(v));
+    input.focus();
+    input.value = '12';
+    input.dispatchEvent(new Event('input', { bubbles: true }));
+    expect(value()).toBeCloseTo(0.012);
+    expect(range.value).toBe('0.012');
+    expect(commits).toEqual([]);
+  });
+});
diff --git a/apps/catune/src/components/controls/ParameterPanel.tsx b/apps/catune/src/components/controls/ParameterPanel.tsx
index dc70f6a..6abeaf3 100644
--- a/apps/catune/src/components/controls/ParameterPanel.tsx
+++ b/apps/catune/src/components/controls/ParameterPanel.tsx
@@ -38,6 +38,10 @@ export function ParameterPanel() {
     );
   };
 
+  /** Peak and FWHM are stored in seconds and shown in milliseconds. */
+  const secondsToMs = (v: number) => v * 1000;
+  const msToSeconds = (v: number) => v / 1000;
+
   return (
     <div class="param-panel" data-tutorial="param-panel">
       <div class="param-panel__sliders">
@@ -48,7 +52,9 @@ export function ParameterPanel() {
           min={PARAM_RANGES.tPeak.min}
           max={peakMax()}
           step={PARAM_RANGES.tPeak.step}
-          format={(v) => (v * 1000).toFixed(1)}
+          format={(v) => secondsToMs(v).toFixed(1)}
+          toDisplay={secondsToMs}
+          fromDisplay={msToSeconds}
           unit="ms"
           data-tutorial="slider-peak"
           trueValue={trueShape()?.tPeak}
@@ -60,7 +66,9 @@ export function ParameterPanel() {
           min={PARAM_RANGES.fwhm.min}
           max={PARAM_RANGES.fwhm.max}
           step={PARAM_RANGES.fwhm.step}
-          format={(v) => (v * 1000).toFixed(1)}
+          format={(v) => secondsToMs(v).toFixed(1)}
+          toDisplay={secondsToMs}
+          fromDisplay={msToSeconds}
           unit="ms"
           data-tutorial="slider-fwhm"
           trueValue={trueShape()?.fwhm}
diff --git a/apps/catune/src/components/controls/ParameterSlider.tsx b/apps/catune/src/components/controls/ParameterSlider.tsx
index 26b3897..bb7250d 100644
--- a/apps/catune/src/components/controls/ParameterSlider.tsx
+++ b/apps/catune/src/components/controls/ParameterSlider.tsx
@@ -2,7 +2,7 @@
 // Supports both linear (tau) and log-scale (lambda) modes
 // via optional fromSlider/toSlider transform functions.
 
-import { Show } from 'solid-js';
+import { Show, createSignal } from 'solid-js';
 import type { Accessor } from 'solid-js';
 import { notifyTutorialAction, isTutorialActive } from '@calab/tutorials';
 
@@ -28,6 +28,16 @@ export interface ParameterSliderProps {
   toSlider?: (value: number) => number;
   /** Format value for display in the numeric input. */
   format?: (value: number) => string;
+  /**
+   * Convert an internal value to the numeric-input display units.
+   * Defaults to the identity. Peak and FWHM store seconds and display milliseconds.
+   */
+  toDisplay?: (value: number) => number;
+  /**
+   * Convert a numeric-input display value back to the internal units.
+   * Defaults to the identity. Must invert `toDisplay` when both are set.
+   */
+  fromDisplay?: (displayed: number) => number;
   /** Unit label shown after the numeric input. */
   unit?: string;
   /** Tutorial targeting attribute for driver.js tour steps. */
@@ -43,11 +53,37 @@ export function ParameterSlider(props: ParameterSliderProps) {
   const displayValue = () =>
     props.format ? props.format(props.value()) : props.value().toString();
 
+  // While the box is focused, show the typed text. Reformatting or clamping on
+  // every keystroke would rewrite a prefix such as "1" and block values like 12.
+  const [draft, setDraft] = createSignal<string | null>(null);
+  const inputValue = () => draft() ?? displayValue();
+
+  const toDisplay = (value: number) => (props.toDisplay ? props.toDisplay(value) : value);
+  const fromDisplay = (displayed: number) =>
+    props.fromDisplay ? props.fromDisplay(displayed) : displayed;
+
+  /** Parse the numeric input in display units, convert, then clamp to [min, max]. */
+  const parseNumericInput = (text: string): number | null => {
+    const displayed = parseFloat(text);
+    if (isNaN(displayed)) return null;
+    const raw = fromDisplay(displayed);
+    return Math.max(props.min, Math.min(props.max, raw));
+  };
+
+  const commitNumericInput = (text: string) => {
+    const clamped = parseNumericInput(text);
+    setDraft(null);
+    if (clamped === null) return;
+    props.setValue(clamped);
+    props.onCommit?.(clamped);
+  };
+
   // Range input: live feedback on every tick (triggers reactive solver dispatch)
   const handleRangeInput = (e: Event) => {
     const raw = parseFloat((e.target as HTMLInputElement).value);
     if (isNaN(raw)) return;
     const val = props.fromSlider ? props.fromSlider(raw) : raw;
+    setDraft(null);
     props.setValue(val);
   };
 
@@ -60,20 +96,32 @@ export function ParameterSlider(props: ParameterSliderProps) {
     if (isTutorialActive()) notifyTutorialAction();
   };
 
-  // Numeric input: live feedback with clamping
+  // Numeric input: keep the typed text; live-update only when already in range.
   const handleNumericInput = (e: Event) => {
-    const raw = parseFloat((e.target as HTMLInputElement).value);
-    if (isNaN(raw)) return;
-    const clamped = Math.max(props.min, Math.min(props.max, raw));
-    props.setValue(clamped);
+    const text = (e.target as HTMLInputElement).value;
+    setDraft(text);
+    const displayed = parseFloat(text);
+    if (isNaN(displayed)) return;
+    const raw = fromDisplay(displayed);
+    if (raw < props.min || raw > props.max) return;
+    props.setValue(raw);
   };
 
-  // Numeric input: commit on blur/enter
+  // Numeric input: commit on blur/enter. change and blur can both fire for one
+  // edit; the first commit clears the draft so onCommit runs once.
   const handleNumericChange = (e: Event) => {
-    const raw = parseFloat((e.target as HTMLInputElement).value);
-    if (isNaN(raw)) return;
-    const clamped = Math.max(props.min, Math.min(props.max, raw));
-    props.onCommit?.(clamped);
+    if (draft() === null) return;
+    commitNumericInput((e.target as HTMLInputElement).value);
+  };
+
+  const handleNumericBlur = (e: FocusEvent) => {
+    if (draft() === null) return;
+    commitNumericInput((e.currentTarget as HTMLInputElement).value);
+  };
+
+  const handleNumericKeyDown = (e: KeyboardEvent) => {
+    if (e.key !== 'Enter') return;
+    (e.currentTarget as HTMLInputElement).blur();
   };
 
   return (
@@ -84,12 +132,14 @@ export function ParameterSlider(props: ParameterSliderProps) {
           <input
             type="number"
             class="param-slider__number"
-            value={displayValue()}
-            min={props.min}
-            max={props.max}
-            step={props.step}
+            value={inputValue()}
+            min={toDisplay(props.min)}
+            max={toDisplay(props.max)}
+            step={toDisplay(props.step)}
             onInput={handleNumericInput}
             onChange={handleNumericChange}
+            onBlur={handleNumericBlur}
+            onKeyDown={handleNumericKeyDown}
           />
           <span class="param-slider__unit">{props.unit ?? ''}</span>
         </span>
diff --git a/docs/CHANGELOG.md b/docs/CHANGELOG.md
index 51a1870..851e926 100644
--- a/docs/CHANGELOG.md
+++ b/docs/CHANGELOG.md
@@ -5,6 +5,10 @@ Versions correspond to git tags (`v*`) and apply to the entire monorepo.
 
 ## [Unreleased]
 
+### Fixed
+
+- **CaTune Peak and FWHM numeric entry uses milliseconds.** The boxes show milliseconds, and typed values are converted back to the seconds the solver stores. The input min, max and step match those displayed units, including the Peak bound that depends on FWHM. Sparsity is unchanged.
+
 ### For developers and evaluation
 
 - **Sharing always uses the community Supabase project.** The option of a separate project for shares is removed: the build variables `VITE_DONATION_SUPABASE_URL`, `VITE_DONATION_SUPABASE_ANON_KEY` and `VITE_DONATION_TURNSTILE_SITE_KEY` (repository secrets `DONATION_SUPABASE_URL` and `DONATION_SUPABASE_ANON_KEY`, repository variable `DONATION_TURNSTILE_SITE_KEY`) are no longer read, and Admin has no "Shares only" sign-in. `@calab/community` drops its `donation*` sign-in exports; sharing uses `user`, `authLoading`, `signInWithEmail` and `signOut`.
```

---

## 2. CaLab #510 — public description

Title: `test(cala): property tests for discover wire and ledger`

```markdown
## Summary
Adds a first slice of the remaining #510 property tests. `wire.rs` already had deterministic slice round-trip and truncated-buffer tests; those tests are unchanged. This adds scalar/slice round trips over arbitrary values and a no-panic check for the scalar and slice helpers plus `rect`, `spots`, `cell`, and `slot` on arbitrary or truncated bytes. `ledger.rs` checks that `Evidence::update`, `rewarm`, and `absorb` leave `base`, `scale`, `z`, and `peak_z` finite, with non-negative `scale` and `peak_z`, over random event sequences.

The new generators are bounded: slices of length 0..32, buffers of length 0..256, and ledger sequences of length 0..80. This does not cover churn, extract, look-back, bindings, or the trace solver.

Related to #510

## Test plan
- [x] `cargo fmt --all --check`
- [x] `cargo clippy --all-targets --no-default-features --features jsbindings -- -D warnings`
- [x] `cargo test --no-default-features --features jsbindings --lib discover::wire`
- [x] `cargo test --no-default-features --features jsbindings --lib discover::ledger`

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). Existing deterministic wire tests were inspected first and were not duplicated.
```

### Complete diff

```diff
diff --git a/crates/cala/src/discover/ledger.rs b/crates/cala/src/discover/ledger.rs
index 0837281..0446ffe 100644
--- a/crates/cala/src/discover/ledger.rs
+++ b/crates/cala/src/discover/ledger.rs
@@ -394,3 +394,67 @@ impl Evidence {
         }
     }
 }
+
+#[cfg(test)]
+mod tests {
+    use super::*;
+    use proptest::prelude::*;
+
+    fn rule() -> LedgerRule {
+        LedgerRule {
+            event_z: 3.0,
+            event_frames: 3,
+            base_rate: 0.05,
+            scale_rate: 0.05,
+            max_freeze: 20,
+        }
+    }
+
+    fn assert_sane(e: &Evidence) {
+        assert!(e.base.is_finite(), "base {}", e.base);
+        assert!(e.scale.is_finite() && e.scale >= 0.0, "scale {}", e.scale);
+        assert!(e.z.is_finite(), "z {}", e.z);
+        assert!(
+            e.peak_z.is_finite() && e.peak_z >= 0.0,
+            "peak_z {}",
+            e.peak_z
+        );
+    }
+
+    proptest! {
+        /// Random finite and non-finite coordinates leave base, scale, z, and
+        /// peak_z finite, with non-negative scale and peak_z, after update,
+        /// rewarm, and absorb.
+        #[test]
+        fn update_rewarm_absorb_stay_finite(
+            coords in prop::collection::vec(
+                (any::<u32>().prop_map(f32::from_bits), 0.0f32..10.0),
+                0..80,
+            ),
+            other_coords in prop::collection::vec(
+                (any::<u32>().prop_map(f32::from_bits), 0.0f32..10.0),
+                0..80,
+            ),
+            rewarm_at in 0usize..80,
+        ) {
+            let rule = rule();
+            let mut a = Evidence::new();
+            for (i, (u, floor)) in coords.iter().copied().enumerate() {
+                a.update(u, floor, &rule);
+                if i == rewarm_at {
+                    a.rewarm();
+                }
+                assert_sane(&a);
+            }
+            let mut b = Evidence::new();
+            for (u, floor) in other_coords {
+                b.update(u, floor, &rule);
+                assert_sane(&b);
+            }
+            a.absorb(&b);
+            assert_sane(&a);
+            a.rewarm();
+            assert_sane(&a);
+        }
+    }
+}
diff --git a/crates/cala/src/discover/wire.rs b/crates/cala/src/discover/wire.rs
index 9d13036..e01b65d 100644
--- a/crates/cala/src/discover/wire.rs
+++ b/crates/cala/src/discover/wire.rs
@@ -604,6 +604,7 @@ stats_list!(
 #[cfg(test)]
 mod tests {
     use super::*;
+    use proptest::prelude::*;
 
     /// The bulk slice writers give the bytes of writing element by
     /// element, and a counting writer counts exactly what is written.
@@ -750,4 +751,105 @@ mod tests {
         assert!(Reader::new(&huge.buf).f64s().is_none());
         assert!(Reader::new(&huge.buf).u32s().is_none());
     }
+
+    fn read_scalars(buf: &[u8]) -> Option<(u8, bool, u32, u64, usize, f32, f64, Option<u64>)> {
+        let mut r = Reader::new(buf);
+        Some((
+            r.u8()?,
+            r.bool()?,
+            r.u32()?,
+            r.u64()?,
+            r.usize()?,
+            r.f32()?,
+            r.f64()?,
+            r.opt_u64()?,
+        ))
+    }
+
+    fn read_slices(buf: &[u8]) -> Option<(Vec<u32>, Vec<u64>, Vec<f32>, Vec<f64>, Vec<i16>)> {
+        let mut r = Reader::new(buf);
+        Some((r.u32s()?, r.u64s()?, r.f32s()?, r.f64s()?, r.i16s()?))
+    }
+
+    proptest! {
+        /// Arbitrary scalar fields survive a write/read round trip, bit for bit.
+        #[test]
+        fn scalars_round_trip(
+            u8v in any::<u8>(),
+            bv in any::<bool>(),
+            u32v in any::<u32>(),
+            u64v in any::<u64>(),
+            uv in any::<u64>(),
+            f32v in any::<u32>().prop_map(f32::from_bits),
+            f64v in any::<u64>().prop_map(f64::from_bits),
+            opt in proptest::option::of(any::<u64>()),
+        ) {
+            let mut w = Writer::default();
+            w.u8(u8v);
+            w.bool(bv);
+            w.u32(u32v);
+            w.u64(u64v);
+            w.usize(uv as usize);
+            w.f32(f32v);
+            w.f64(f64v);
+            w.opt_u64(opt);
+            let got = read_scalars(&w.buf).expect("written scalars decode");
+            prop_assert_eq!(got.0, u8v);
+            prop_assert_eq!(got.1, bv);
+            prop_assert_eq!(got.2, u32v);
+            prop_assert_eq!(got.3, u64v);
+            prop_assert_eq!(got.4, uv as usize);
+            prop_assert_eq!(got.5.to_bits(), f32v.to_bits());
+            prop_assert_eq!(got.6.to_bits(), f64v.to_bits());
+            prop_assert_eq!(got.7, opt);
+        }
+
+        /// Arbitrary slices survive a write/read round trip, bit for bit.
+        #[test]
+        fn slices_round_trip(
+            u32s in prop::collection::vec(any::<u32>(), 0..32),
+            u64s in prop::collection::vec(any::<u64>(), 0..32),
+            f32s in prop::collection::vec(any::<u32>().prop_map(f32::from_bits), 0..32),
+            f64s in prop::collection::vec(any::<u64>().prop_map(f64::from_bits), 0..32),
+            i16s in prop::collection::vec(any::<i16>(), 0..32),
+        ) {
+            let mut w = Writer::default();
+            w.u32s(&u32s);
+            w.u64s(&u64s);
+            w.f32s(&f32s);
+            w.f64s(&f64s);
+            w.i16s(&i16s);
+            let got = read_slices(&w.buf).expect("written slices decode");
+            prop_assert_eq!(got.0, u32s);
+            prop_assert_eq!(got.1, u64s);
+            prop_assert_eq!(
+                got.2.iter().map(|x| x.to_bits()).collect::<Vec<_>>(),
+                f32s.iter().map(|x| x.to_bits()).collect::<Vec<_>>()
+            );
+            prop_assert_eq!(
+                got.3.iter().map(|x| x.to_bits()).collect::<Vec<_>>(),
+                f64s.iter().map(|x| x.to_bits()).collect::<Vec<_>>()
+            );
+            prop_assert_eq!(got.4, i16s);
+        }
+
+        /// Scalar and slice helpers, plus rect, spots, cell, and slot, do not
+        /// panic on arbitrary or truncated buffers.
+        #[test]
+        fn reader_never_panics_on_arbitrary_or_truncated_bytes(
+            buf in prop::collection::vec(any::<u8>(), 0..256),
+            cut in 0usize..256,
+        ) {
+            let _ = read_scalars(&buf);
+            let _ = read_slices(&buf);
+            let mut r = Reader::new(&buf);
+            let _ = r.rect();
+            let _ = r.spots();
+            let _ = r.cell();
+            let _ = r.slot();
+            let n = cut.min(buf.len());
+            let _ = read_scalars(&buf[..n]);
+            let _ = read_slices(&buf[..n]);
+        }
+    }
 }
```

---

## 3. table-synthesizers #49 — public description

Title: `fix: stop the progress timer when wrapper train() fails`

```markdown
## Summary
#36 stopped the AIM progress timer in `finally`. Twelve remaining wrappers still called `start_threading()` and `stop_threading()` without `finally`, so a failed `train()` left a timer alive. This wraps those `train()` methods in `try/finally`, marks the progress timer as a daemon, and lets `stop_threading()` cancel the timer even when `epochs` is unset. Callers pass whether training succeeded. An in-flight progress callback can no longer start another timer after cancellation or after a later training run begins. Failed `train()` cleanup keeps the original exception and does not report `Training completed!`. Successful cleanup still reports completion. Existing pickle save/load of CART, DPCART, and AutoDiff models remains supported.

PATECTGAN currently comments out `start_threading()`, so it is unchanged.

Related to #49

## Test plan
- [x] CART and SMOTE reproduced a live timer after a failed `train()` on `main`
- [x] `tests/unit/test_train_timer_cleanup.py`: CART, DPCART, SMOTE, GaussianCopula, CART with unset epochs, failed-fit completion signaling, original-exception preservation when the frontend callback raises, successful completion reporting, successful train inside an unrelated exception handler, in-flight reschedule after cancel, stale callback after a new run, and CART pickle with the progress lock
- [x] Existing `tests/unit/test_cart.py`, `tests/unit/test_dpcart.py`, and `tests/unit/test_autodiff.py` pickle save/load tests
- [ ] ARF, NFlow, GREAT, BayesianNetwork, CLLM, TabPFGen, TabPFNUnsupervised, and AutoDiff `train()` cleanup were patched in source and not failure-injected here

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). Timer leaks, the post-cancel reschedule, and failed-fit completion signaling were reproduced on CPU before the final patch.
```

### Complete diff

```diff
diff --git a/src/stg/AIM/AIM.py b/src/stg/AIM/AIM.py
index a810a79..b218112 100644
--- a/src/stg/AIM/AIM.py
+++ b/src/stg/AIM/AIM.py
@@ -126,6 +126,7 @@ class AIM(BaseSynthesizer):
             return
 
         self.start_threading()
+        training_succeeded = False
         try:
             st = time.time()
             logger.info("Training AIM model (epsilon=%.2f)...", self.epsilon)
@@ -159,12 +160,13 @@ class AIM(BaseSynthesizer):
             self.model_loaded = True
 
             logger.info("AIM training completed in %.2fs", time.time() - st)
+            training_succeeded = True
         finally:
             # Must run on failure too: start_threading() starts a non-daemon
             # timer that reschedules itself, so a skipped stop_threading()
             # keeps the process alive after train() raises (as in
             # BaseSynthesizer.train).
-            self.stop_threading()
+            self.stop_threading(training_succeeded)
 
     def _train(self, train_dataloader):
         """Handle DataLoader input by converting to DataFrame first."""
diff --git a/src/stg/ARF/arf_synthesizer.py b/src/stg/ARF/arf_synthesizer.py
index 95a0931..e0bbad3 100644
--- a/src/stg/ARF/arf_synthesizer.py
+++ b/src/stg/ARF/arf_synthesizer.py
@@ -83,26 +83,28 @@ class ARFSynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
 
-        self.stored_data = train_data.copy()
+            # Rename columns that conflict with arfpy internals (melt uses "value"/"variable")
+            safe_data, self._arf_restore_map = self._safe_rename(train_data)
 
-        # Rename columns that conflict with arfpy internals (melt uses "value"/"variable")
-        safe_data, self._arf_restore_map = self._safe_rename(train_data)
+            # Build synthcity plugin kwargs
+            plugin_kwargs = dict(self._synthcity_kwargs)
 
-        # Build synthcity plugin kwargs
-        plugin_kwargs = dict(self._synthcity_kwargs)
+            if plugin_kwargs:
+                logger.info("ARF: using plugin params: %s", plugin_kwargs)
 
-        if plugin_kwargs:
-            logger.info("ARF: using plugin params: %s", plugin_kwargs)
+            # Create synthcity loader and train model
+            loader = GenericDataLoader(safe_data)
+            self.model = Plugins().get("arf", **plugin_kwargs)
+            self.model.fit(loader)
 
-        # Create synthcity loader and train model
-        loader = GenericDataLoader(safe_data)
-        self.model = Plugins().get("arf", **plugin_kwargs)
-        self.model.fit(loader)
-
-        logger.info("ARF: trained on %d samples", len(self.stored_data))
-
-        self.stop_threading()
+            logger.info("ARF: trained on %d samples", len(self.stored_data))
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
     
     def _train(self, train_data):
         """Not used - we override train() directly."""
diff --git a/src/stg/AutoDiff/autodiff_synthesizer.py b/src/stg/AutoDiff/autodiff_synthesizer.py
index 3b0329c..3a5bc3b 100644
--- a/src/stg/AutoDiff/autodiff_synthesizer.py
+++ b/src/stg/AutoDiff/autodiff_synthesizer.py
@@ -72,82 +72,76 @@ class AutoDiffSynthesizer(BaseSynthesizer):
         
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
-
-        
-    def train(self, train_data, batch_size=32):
-        """Override base train method to handle DataFrame input directly."""
-        if not isinstance(train_data, pd.DataFrame):
-            raise ValueError("AutoDiffSynthesizer only supports DataFrame input, not DataLoader")
-        
-        # Skip base class conversion and handle DataFrame directly
-        self.start_threading()
-        # Set seed across libraries if provided
-        self.set_seed(self._seed)
-        
-        self.stored_data = train_data.copy()
-        
-        print(f"AutoDiff: training on {len(self.stored_data)} samples")
-        
-        # Set device using base class with fallback for CUDA issues
+        training_succeeded = False
         try:
-            self.set_device()
-            device = self.device
-        except Exception as e:
-            if "CUDA" in str(e):
-                print(f"Warning: CUDA not available ({e}), falling back to CPU")
-                import torch
-                self.device = torch.device('cpu')
+            # Set seed across libraries if provided
+            self.set_seed(self._seed)
+            
+            self.stored_data = train_data.copy()
+            
+            print(f"AutoDiff: training on {len(self.stored_data)} samples")
+            
+            # Set device using base class with fallback for CUDA issues
+            try:
+                self.set_device()
                 device = self.device
-            else:
-                raise
-        
-        # AutoDiff parameters
-        eps = 1e-5
-        weight_decay = 1e-6
-        maximum_learning_rate = 1e-2
-        
-        # Preprocess and parse the data
-        parser = pce.DataFrameParser().fit(train_data, self.threshold)
-        
-        # One progress for both phases, so that the step numbers stay unique.
-        progress = TrainingProgress(self)
+            except Exception as e:
+                if "CUDA" in str(e):
+                    print(f"Warning: CUDA not available ({e}), falling back to CPU")
+                    import torch
+                    self.device = torch.device('cpu')
+                    device = self.device
+                else:
+                    raise
+            
+            # AutoDiff parameters
+            eps = 1e-5
+            weight_decay = 1e-6
+            maximum_learning_rate = 1e-2
+            
+            # Preprocess and parse the data
+            parser = pce.DataFrameParser().fit(train_data, self.threshold)
+            
+            # One progress for both phases, so that the step numbers stay unique.
+            progress = TrainingProgress(self)
 
-        # Train the autoencoder and get latent features
-        self.ds = ae.train_autoencoder(
-            train_data, 
-            self.hidden_size, 
-            self.num_layers, 
-            self.lr, 
-            weight_decay, 
-            self.n_epochs, 
-            self.batch_size, 
-            self.threshold,
-            device=self._device,
-            progress=progress,
-        )
-        latent_features = self.ds[1].detach()
-        
-        print("Latent feature shape:", latent_features.shape)
-        
-        # Train the diffusion model on the latent features
-        self.score = TabDiff.train_diffusion(
-            latent_features, 
-            self.T, 
-            eps, 
-            self.sigma, 
-            self.lr,
-            self.num_batches_per_epoch, 
-            maximum_learning_rate, 
-            weight_decay, 
-            self.diff_n_epochs, 
-            self.batch_size,
-            device=self._device,
-            progress=progress,
-        )
-        
-        print("AutoDiff training completed!")
-        
-        self.stop_threading()
+            # Train the autoencoder and get latent features
+            self.ds = ae.train_autoencoder(
+                train_data, 
+                self.hidden_size, 
+                self.num_layers, 
+                self.lr, 
+                weight_decay, 
+                self.n_epochs, 
+                self.batch_size, 
+                self.threshold,
+                device=self._device,
+                progress=progress,
+            )
+            latent_features = self.ds[1].detach()
+            
+            print("Latent feature shape:", latent_features.shape)
+            
+            # Train the diffusion model on the latent features
+            self.score = TabDiff.train_diffusion(
+                latent_features, 
+                self.T, 
+                eps, 
+                self.sigma, 
+                self.lr,
+                self.num_batches_per_epoch, 
+                maximum_learning_rate, 
+                weight_decay, 
+                self.diff_n_epochs, 
+                self.batch_size,
+                device=self._device,
+                progress=progress,
+            )
+            
+            print("AutoDiff training completed!")
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
     
     def _train(self, train_data):
         """Not used - we override train() directly."""
diff --git a/src/stg/BayesianNetwork/bayesian_network_synthesizer.py b/src/stg/BayesianNetwork/bayesian_network_synthesizer.py
index 5d9edfd..2e23ac2 100644
--- a/src/stg/BayesianNetwork/bayesian_network_synthesizer.py
+++ b/src/stg/BayesianNetwork/bayesian_network_synthesizer.py
@@ -84,36 +84,38 @@ class BayesianNetworkSynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
-
-        self.stored_data = train_data.copy()
-
-        # Build synthcity plugin kwargs
-        plugin_kwargs = dict(self._synthcity_kwargs)
-
-        if plugin_kwargs:
-            logger.info("BayesianNetwork: using plugin params: %s", plugin_kwargs)
-
-        # synthcity learns the network from the edges between columns. A
-        # constant column gets no edge, so the network has no node for it and
-        # sampling fails with a KeyError. Keep each constant value here, train
-        # on the other columns, and add the constants back in _generate.
-        self._constant_columns = {
-            col: train_data[col].iloc[0]
-            for col in train_data.columns
-            if train_data[col].nunique(dropna=False) <= 1
-        }
-        varying = train_data.drop(columns=list(self._constant_columns))
-        if varying.shape[1] == 0:
-            raise ValueError("BayesianNetworkSynthesizer needs at least one column that is not constant")
-
-        # Create synthcity loader and train model
-        loader = GenericDataLoader(varying)
-        self.model = Plugins().get("bayesian_network", **plugin_kwargs)
-        self.model.fit(loader)
-
-        logger.info("BayesianNetwork: trained on %d samples", len(self.stored_data))
-
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
+
+            # Build synthcity plugin kwargs
+            plugin_kwargs = dict(self._synthcity_kwargs)
+
+            if plugin_kwargs:
+                logger.info("BayesianNetwork: using plugin params: %s", plugin_kwargs)
+
+            # synthcity learns the network from the edges between columns. A
+            # constant column gets no edge, so the network has no node for it and
+            # sampling fails with a KeyError. Keep each constant value here, train
+            # on the other columns, and add the constants back in _generate.
+            self._constant_columns = {
+                col: train_data[col].iloc[0]
+                for col in train_data.columns
+                if train_data[col].nunique(dropna=False) <= 1
+            }
+            varying = train_data.drop(columns=list(self._constant_columns))
+            if varying.shape[1] == 0:
+                raise ValueError("BayesianNetworkSynthesizer needs at least one column that is not constant")
+
+            # Create synthcity loader and train model
+            loader = GenericDataLoader(varying)
+            self.model = Plugins().get("bayesian_network", **plugin_kwargs)
+            self.model.fit(loader)
+
+            logger.info("BayesianNetwork: trained on %d samples", len(self.stored_data))
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
     
     def _train(self, train_data):
         """Not used - we override train() directly."""
diff --git a/src/stg/CART/cart_synthesizer.py b/src/stg/CART/cart_synthesizer.py
index 0459ea4..e4a015e 100644
--- a/src/stg/CART/cart_synthesizer.py
+++ b/src/stg/CART/cart_synthesizer.py
@@ -36,23 +36,25 @@ class CARTSynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
+        training_succeeded = False
+        try:
+            # Store original data and create encoded version for training
+            self.original_data = train_data.copy()
+            self.trained_data = self._encode_categorical_data(train_data)
 
-        # Store original data and create encoded version for training
-        self.original_data = train_data.copy()
-        self.trained_data = self._encode_categorical_data(train_data)
+            # Determine numeric and categorical columns from original data
+            for col in self.original_data.columns:
+                if pd.api.types.is_numeric_dtype(self.original_data[col]):
+                    self.numeric_cols.append(col)
+                else:
+                    self.categorical_cols.append(col)
 
-        # Determine numeric and categorical columns from original data
-        for col in self.original_data.columns:
-            if pd.api.types.is_numeric_dtype(self.original_data[col]):
-                self.numeric_cols.append(col)
-            else:
-                self.categorical_cols.append(col)
-
-        print(f"CART: stored {len(self.trained_data)} training samples")
-        print(f"Numeric columns: {self.numeric_cols}")
-        print(f"Categorical columns: {self.categorical_cols}")
-
-        self.stop_threading()
+            print(f"CART: stored {len(self.trained_data)} training samples")
+            print(f"Numeric columns: {self.numeric_cols}")
+            print(f"Categorical columns: {self.categorical_cols}")
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
         
     def _encode_categorical_data(self, df):
         """Encode categorical columns to integers for CART training."""
diff --git a/src/stg/CLLM/cllm_synthesizer.py b/src/stg/CLLM/cllm_synthesizer.py
index 748173c..66f12fd 100644
--- a/src/stg/CLLM/cllm_synthesizer.py
+++ b/src/stg/CLLM/cllm_synthesizer.py
@@ -97,35 +97,37 @@ class CLLMSynthesizer(BaseSynthesizer):
             )
 
         self.start_threading()
-
-        self.stored_data = train_data.copy()
-        self._column_names = list(train_data.columns)
-        self._dtypes = {col: str(train_data[col].dtype) for col in train_data.columns}
-
-        # Compute summary statistics per column
-        self._column_stats = {}
-        for col in train_data.columns:
-            stats: dict = {}
-            if pd.api.types.is_numeric_dtype(train_data[col]):
-                stats["type"] = "numerical"
-                stats["min"] = float(train_data[col].min())
-                stats["max"] = float(train_data[col].max())
-                stats["mean"] = float(train_data[col].mean())
-                stats["std"] = float(train_data[col].std())
-            else:
-                stats["type"] = "categorical"
-                vc = train_data[col].value_counts()
-                stats["unique_values"] = vc.index.tolist()[:20]  # cap at 20
-                stats["n_unique"] = int(train_data[col].nunique())
-            self._column_stats[col] = stats
-
-        # Select few-shot example rows
-        rng = np.random.RandomState(self.random_state)
-        n_ex = min(self.n_examples, len(train_data))
-        idx = rng.choice(len(train_data), size=n_ex, replace=False)
-        self._example_rows = train_data.iloc[idx].reset_index(drop=True)
-
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
+            self._column_names = list(train_data.columns)
+            self._dtypes = {col: str(train_data[col].dtype) for col in train_data.columns}
+
+            # Compute summary statistics per column
+            self._column_stats = {}
+            for col in train_data.columns:
+                stats: dict = {}
+                if pd.api.types.is_numeric_dtype(train_data[col]):
+                    stats["type"] = "numerical"
+                    stats["min"] = float(train_data[col].min())
+                    stats["max"] = float(train_data[col].max())
+                    stats["mean"] = float(train_data[col].mean())
+                    stats["std"] = float(train_data[col].std())
+                else:
+                    stats["type"] = "categorical"
+                    vc = train_data[col].value_counts()
+                    stats["unique_values"] = vc.index.tolist()[:20]  # cap at 20
+                    stats["n_unique"] = int(train_data[col].nunique())
+                self._column_stats[col] = stats
+
+            # Select few-shot example rows
+            rng = np.random.RandomState(self.random_state)
+            n_ex = min(self.n_examples, len(train_data))
+            idx = rng.choice(len(train_data), size=n_ex, replace=False)
+            self._example_rows = train_data.iloc[idx].reset_index(drop=True)
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
 
     def _train(self, train_data):
         pass
diff --git a/src/stg/DPCART/dpcart_synthesizer.py b/src/stg/DPCART/dpcart_synthesizer.py
index 1cedf41..8aa2a52 100644
--- a/src/stg/DPCART/dpcart_synthesizer.py
+++ b/src/stg/DPCART/dpcart_synthesizer.py
@@ -36,24 +36,26 @@ class DPCARTSynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
+        training_succeeded = False
+        try:
+            # Store original data and create encoded version for training
+            self.original_data = train_data.copy()
+            self.trained_data = self._encode_categorical_data(train_data)
 
-        # Store original data and create encoded version for training
-        self.original_data = train_data.copy()
-        self.trained_data = self._encode_categorical_data(train_data)
+            # Determine numeric and categorical columns from original data
+            for col in self.original_data.columns:
+                if pd.api.types.is_numeric_dtype(self.original_data[col]):
+                    self.numeric_cols.append(col)
+                else:
+                    self.categorical_cols.append(col)
 
-        # Determine numeric and categorical columns from original data
-        for col in self.original_data.columns:
-            if pd.api.types.is_numeric_dtype(self.original_data[col]):
-                self.numeric_cols.append(col)
-            else:
-                self.categorical_cols.append(col)
-
-        print(f"DPCART: stored {len(self.trained_data)} training samples")
-        print(f"Numeric columns: {self.numeric_cols}")
-        print(f"Categorical columns: {self.categorical_cols}")
-        print(f"Privacy budget per tree: {self.epsilon_per_tree}")
-
-        self.stop_threading()
+            print(f"DPCART: stored {len(self.trained_data)} training samples")
+            print(f"Numeric columns: {self.numeric_cols}")
+            print(f"Categorical columns: {self.categorical_cols}")
+            print(f"Privacy budget per tree: {self.epsilon_per_tree}")
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
         
     def _encode_categorical_data(self, df):
         """Encode categorical columns to integers for DPCART training."""
diff --git a/src/stg/GREAT/great_synthesizer.py b/src/stg/GREAT/great_synthesizer.py
index 8cb513b..a4b49fd 100644
--- a/src/stg/GREAT/great_synthesizer.py
+++ b/src/stg/GREAT/great_synthesizer.py
@@ -161,37 +161,39 @@ class GREATSynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
-
-        self.stored_data = train_data.copy()
-
-        # Build synthcity plugin kwargs
-        plugin_kwargs = dict(self._synthcity_kwargs)
-
-        # The outer stg API exposes `epochs`; synthcity GREAT consumes that
-        # budget through its `n_iter` parameter and ultimately trains for that
-        # many epochs.
-        if hasattr(self, '_epochs') and self._epochs is not None and 'n_iter' not in plugin_kwargs:
-            plugin_kwargs['n_iter'] = self._epochs
-
-        # Auto-detect device if not explicitly set by user (CUDA → CPU fallback)
-        # Synthcity GREAT accepts "cuda" or "cpu" only (not "mps")
-        if 'device' not in plugin_kwargs:
-            from ..gpu_utils import detect_best_device
-            detected = detect_best_device()
-            plugin_kwargs['device'] = "cuda" if detected.type == "cuda" else "cpu"
-            logger.info("GREAT: auto-detected device: %s", plugin_kwargs['device'])
-
-        if plugin_kwargs:
-            logger.info("GREAT: using plugin params: %s", plugin_kwargs)
-
-        # Create synthcity loader and train model
-        loader = GenericDataLoader(train_data)
-        self.model = Plugins().get("great", **plugin_kwargs)
-        self.model.fit(loader)
-
-        logger.info("GREAT: trained on %d samples", len(self.stored_data))
-
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
+
+            # Build synthcity plugin kwargs
+            plugin_kwargs = dict(self._synthcity_kwargs)
+
+            # The outer stg API exposes `epochs`; synthcity GREAT consumes that
+            # budget through its `n_iter` parameter and ultimately trains for that
+            # many epochs.
+            if hasattr(self, '_epochs') and self._epochs is not None and 'n_iter' not in plugin_kwargs:
+                plugin_kwargs['n_iter'] = self._epochs
+
+            # Auto-detect device if not explicitly set by user (CUDA → CPU fallback)
+            # Synthcity GREAT accepts "cuda" or "cpu" only (not "mps")
+            if 'device' not in plugin_kwargs:
+                from ..gpu_utils import detect_best_device
+                detected = detect_best_device()
+                plugin_kwargs['device'] = "cuda" if detected.type == "cuda" else "cpu"
+                logger.info("GREAT: auto-detected device: %s", plugin_kwargs['device'])
+
+            if plugin_kwargs:
+                logger.info("GREAT: using plugin params: %s", plugin_kwargs)
+
+            # Create synthcity loader and train model
+            loader = GenericDataLoader(train_data)
+            self.model = Plugins().get("great", **plugin_kwargs)
+            self.model.fit(loader)
+
+            logger.info("GREAT: trained on %d samples", len(self.stored_data))
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
 
     def _train(self, train_data):
         """Not used - we override train() directly."""
diff --git a/src/stg/GaussianCopula/gaussian_copula_synthesizer.py b/src/stg/GaussianCopula/gaussian_copula_synthesizer.py
index 9ec10b2..42606dd 100644
--- a/src/stg/GaussianCopula/gaussian_copula_synthesizer.py
+++ b/src/stg/GaussianCopula/gaussian_copula_synthesizer.py
@@ -68,16 +68,19 @@ class GaussianCopulaSynthesizer(BaseSynthesizer):
             raise ValueError("GaussianCopulaSynthesizer only supports DataFrame input, not DataLoader")
 
         self.start_threading()
-        self.stored_data = train_data.copy()
-
-        # detect_from_dataframes exists in sdv 1.34 (our minimum) and 2.x; the singular
-        # detect_from_dataframe and SingleTableMetadata are gone in sdv 2.x.
-        self.metadata = Metadata.detect_from_dataframes(data={_TABLE_NAME: train_data})
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
 
-        self.model = SDVGaussianCopulaSynthesizer(self.metadata, **self._sdv_kwargs)
-        self.model.fit(_to_sdv(train_data))
+            # detect_from_dataframes exists in sdv 1.34 (our minimum) and 2.x; the singular
+            # detect_from_dataframe and SingleTableMetadata are gone in sdv 2.x.
+            self.metadata = Metadata.detect_from_dataframes(data={_TABLE_NAME: train_data})
 
-        self.stop_threading()
+            self.model = SDVGaussianCopulaSynthesizer(self.metadata, **self._sdv_kwargs)
+            self.model.fit(_to_sdv(train_data))
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
 
     def _train(self, train_data):
         pass
diff --git a/src/stg/NFlow/nflow_synthesizer.py b/src/stg/NFlow/nflow_synthesizer.py
index a1acb62..b41caf9 100644
--- a/src/stg/NFlow/nflow_synthesizer.py
+++ b/src/stg/NFlow/nflow_synthesizer.py
@@ -79,36 +79,38 @@ class NFlowSynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
-
-        self.stored_data = train_data.copy()
-
-        # Build synthcity plugin kwargs
-        plugin_kwargs = dict(self._synthcity_kwargs)
-
-        # The outer stg API exposes `epochs`; synthcity NFlow consumes that
-        # budget through its `n_iter` parameter.
-        if hasattr(self, '_epochs') and self._epochs is not None and 'n_iter' not in plugin_kwargs:
-            plugin_kwargs['n_iter'] = self._epochs
-
-        # Auto-detect device if not explicitly set by user (CUDA → CPU fallback)
-        # Synthcity NFlow accepts "cuda" or "cpu" only (not "mps")
-        if 'device' not in plugin_kwargs:
-            from ..gpu_utils import detect_best_device
-            detected = detect_best_device()
-            plugin_kwargs['device'] = "cuda" if detected.type == "cuda" else "cpu"
-            logger.info("NFlow: auto-detected device: %s", plugin_kwargs['device'])
-
-        if plugin_kwargs:
-            logger.info("NFlow: using plugin params: %s", plugin_kwargs)
-
-        # Create synthcity loader and train model
-        loader = GenericDataLoader(train_data)
-        self.model = Plugins().get("nflow", **plugin_kwargs)
-        self.model.fit(loader)
-
-        logger.info("NFlow: trained on %d samples", len(self.stored_data))
-
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
+
+            # Build synthcity plugin kwargs
+            plugin_kwargs = dict(self._synthcity_kwargs)
+
+            # The outer stg API exposes `epochs`; synthcity NFlow consumes that
+            # budget through its `n_iter` parameter.
+            if hasattr(self, '_epochs') and self._epochs is not None and 'n_iter' not in plugin_kwargs:
+                plugin_kwargs['n_iter'] = self._epochs
+
+            # Auto-detect device if not explicitly set by user (CUDA → CPU fallback)
+            # Synthcity NFlow accepts "cuda" or "cpu" only (not "mps")
+            if 'device' not in plugin_kwargs:
+                from ..gpu_utils import detect_best_device
+                detected = detect_best_device()
+                plugin_kwargs['device'] = "cuda" if detected.type == "cuda" else "cpu"
+                logger.info("NFlow: auto-detected device: %s", plugin_kwargs['device'])
+
+            if plugin_kwargs:
+                logger.info("NFlow: using plugin params: %s", plugin_kwargs)
+
+            # Create synthcity loader and train model
+            loader = GenericDataLoader(train_data)
+            self.model = Plugins().get("nflow", **plugin_kwargs)
+            self.model.fit(loader)
+
+            logger.info("NFlow: trained on %d samples", len(self.stored_data))
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
     
     def _train(self, train_data):
         """Not used - we override train() directly."""
diff --git a/src/stg/SMOTE/smote_synthesizer.py b/src/stg/SMOTE/smote_synthesizer.py
index 5c1d40e..37d543e 100644
--- a/src/stg/SMOTE/smote_synthesizer.py
+++ b/src/stg/SMOTE/smote_synthesizer.py
@@ -37,24 +37,26 @@ class SMOTESynthesizer(BaseSynthesizer):
 
         # Skip base class conversion and handle DataFrame directly
         self.start_threading()
-
-        self.stored_data = train_data.copy()
-
-        # Auto-detect target column if not specified (use last column)
-        if self.target_column is None:
-            self.target_column = self.stored_data.columns[-1]
-
-        # Auto-detect categorical features if not specified
-        if self.categorical_features is None:
-            self.categorical_features = [col for col in self.stored_data.columns
-                                       if col != self.target_column and
-                                       not pd.api.types.is_numeric_dtype(self.stored_data[col])]
-
-        print(f"SMOTE: stored {len(self.stored_data)} training samples")
-        print(f"Target column: {self.target_column}")
-        print(f"Categorical features: {self.categorical_features}")
-
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
+
+            # Auto-detect target column if not specified (use last column)
+            if self.target_column is None:
+                self.target_column = self.stored_data.columns[-1]
+
+            # Auto-detect categorical features if not specified
+            if self.categorical_features is None:
+                self.categorical_features = [col for col in self.stored_data.columns
+                                           if col != self.target_column and
+                                           not pd.api.types.is_numeric_dtype(self.stored_data[col])]
+
+            print(f"SMOTE: stored {len(self.stored_data)} training samples")
+            print(f"Target column: {self.target_column}")
+            print(f"Categorical features: {self.categorical_features}")
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
     
     def _train(self, train_data):
         """Not used - we override train() directly."""
diff --git a/src/stg/TabDiff/tabdiff_synthesizer.py b/src/stg/TabDiff/tabdiff_synthesizer.py
index f8eff7a..a412ee1 100644
--- a/src/stg/TabDiff/tabdiff_synthesizer.py
+++ b/src/stg/TabDiff/tabdiff_synthesizer.py
@@ -541,7 +541,7 @@ class TabDiffSynthesizer(BaseSynthesizer):
         finally:
             if not _training_succeeded:
                 self.cleanup()
-            self.stop_threading()
+            self.stop_threading(_training_succeeded)
 
     def _train(self, train_data):
         pass  # not used — train() overrides entirely
diff --git a/src/stg/TabPFGen/tabpfgen_synthesizer.py b/src/stg/TabPFGen/tabpfgen_synthesizer.py
index 7b8343c..82d323f 100644
--- a/src/stg/TabPFGen/tabpfgen_synthesizer.py
+++ b/src/stg/TabPFGen/tabpfgen_synthesizer.py
@@ -83,55 +83,59 @@ class TabPFGenSynthesizer(BaseSynthesizer):
             raise ValueError("TabPFGenSynthesizer only supports DataFrame input, not DataLoader")
 
         self.start_threading()
-        self.set_seed(self._seed)
-
-        self.stored_data = train_data.copy()
-        self.original_dtypes = self.stored_data.dtypes.copy()
-
-        if self.target_column is None:
-            self.target_column = self.stored_data.columns[-1]
-        if self.target_column not in self.stored_data.columns:
-            raise ValueError(f"target_column '{self.target_column}' not found in training data")
-
-        self.feature_columns = [c for c in self.stored_data.columns if c != self.target_column]
-        self.feature_numeric_cols = [
-            col for col in self.feature_columns if pd.api.types.is_numeric_dtype(self.stored_data[col])
-        ]
-        self.feature_categorical_cols = [
-            col for col in self.feature_columns if col not in self.feature_numeric_cols
-        ]
-
-        x_df = pd.DataFrame(index=self.stored_data.index)
-        for col in self.feature_numeric_cols:
-            values = pd.to_numeric(self.stored_data[col], errors="coerce")
-            x_df[col] = values.fillna(values.mean())
-
-        self.feature_categories = {}
-        for col in self.feature_categorical_cols:
-            cat = pd.Categorical(self.stored_data[col])
-            categories = np.array(cat.categories.tolist(), dtype=object)
-            self.feature_categories[col] = categories
-            x_df[col] = cat.codes.astype(float)
-
-        x_values = x_df[self.feature_columns].to_numpy(dtype=float)
-        self._x_train_scaled = self.scaler.fit_transform(x_values)
-
-        y_series = self.stored_data[self.target_column]
-        numeric_target = pd.api.types.is_numeric_dtype(y_series)
-        unique_count = int(y_series.nunique(dropna=True))
-        self.is_classification_target = (not numeric_target) or (unique_count <= self.classification_max_unique)
-
-        if self.is_classification_target:
-            y_cat = pd.Categorical(y_series)
-            self.target_categories = np.array(y_cat.categories.tolist(), dtype=object)
-            self._y_train = y_cat.codes.astype(int)
-        else:
-            self.target_categories = None
-            y_values = pd.to_numeric(y_series, errors="coerce")
-            self._y_train = y_values.fillna(y_values.mean()).to_numpy(dtype=float)
-
-        self._trained = True
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.set_seed(self._seed)
+
+            self.stored_data = train_data.copy()
+            self.original_dtypes = self.stored_data.dtypes.copy()
+
+            if self.target_column is None:
+                self.target_column = self.stored_data.columns[-1]
+            if self.target_column not in self.stored_data.columns:
+                raise ValueError(f"target_column '{self.target_column}' not found in training data")
+
+            self.feature_columns = [c for c in self.stored_data.columns if c != self.target_column]
+            self.feature_numeric_cols = [
+                col for col in self.feature_columns if pd.api.types.is_numeric_dtype(self.stored_data[col])
+            ]
+            self.feature_categorical_cols = [
+                col for col in self.feature_columns if col not in self.feature_numeric_cols
+            ]
+
+            x_df = pd.DataFrame(index=self.stored_data.index)
+            for col in self.feature_numeric_cols:
+                values = pd.to_numeric(self.stored_data[col], errors="coerce")
+                x_df[col] = values.fillna(values.mean())
+
+            self.feature_categories = {}
+            for col in self.feature_categorical_cols:
+                cat = pd.Categorical(self.stored_data[col])
+                categories = np.array(cat.categories.tolist(), dtype=object)
+                self.feature_categories[col] = categories
+                x_df[col] = cat.codes.astype(float)
+
+            x_values = x_df[self.feature_columns].to_numpy(dtype=float)
+            self._x_train_scaled = self.scaler.fit_transform(x_values)
+
+            y_series = self.stored_data[self.target_column]
+            numeric_target = pd.api.types.is_numeric_dtype(y_series)
+            unique_count = int(y_series.nunique(dropna=True))
+            self.is_classification_target = (not numeric_target) or (unique_count <= self.classification_max_unique)
+
+            if self.is_classification_target:
+                y_cat = pd.Categorical(y_series)
+                self.target_categories = np.array(y_cat.categories.tolist(), dtype=object)
+                self._y_train = y_cat.codes.astype(int)
+            else:
+                self.target_categories = None
+                y_values = pd.to_numeric(y_series, errors="coerce")
+                self._y_train = y_values.fillna(y_values.mean()).to_numpy(dtype=float)
+
+            self._trained = True
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
 
     def _train(self, train_data):
         pass
diff --git a/src/stg/TabPFNUnsupervised/tabpfn_unsupervised_synthesizer.py b/src/stg/TabPFNUnsupervised/tabpfn_unsupervised_synthesizer.py
index 24f6aeb..16bb0fc 100644
--- a/src/stg/TabPFNUnsupervised/tabpfn_unsupervised_synthesizer.py
+++ b/src/stg/TabPFNUnsupervised/tabpfn_unsupervised_synthesizer.py
@@ -73,47 +73,50 @@ class TabPFNUnsupervisedSynthesizer(BaseSynthesizer):
             )
 
         self.start_threading()
-
-        self.stored_data = train_data.copy()
-        self._column_names = list(train_data.columns)
-        self._dtypes = {col: train_data[col].dtype for col in train_data.columns}
-
-        # Identify categorical columns
-        self._categorical_columns = [
-            col
-            for col in train_data.columns
-            if not pd.api.types.is_numeric_dtype(train_data[col])
-        ]
-        self._categorical_indices = [
-            train_data.columns.get_loc(col) for col in self._categorical_columns
-        ]
-
-        # Label-encode categoricals for the model
-        X = train_data.copy()
-        self._label_encoders = {}
-        for col in self._categorical_columns:
-            le = LabelEncoder()
-            X[col] = le.fit_transform(X[col].astype(str))
-            self._label_encoders[col] = le
-
-        # Fill NaN with column medians
-        X = X.fillna(X.median(numeric_only=True))
-        X = X.fillna(0)
-
-        X_numpy = X.to_numpy(dtype=np.float64)
-
-        # Build the unsupervised model
-        device = self._resolve_device()
-        version = ModelVersion(self.model_version)
-        clf = TabPFNClassifier.create_default_for_version(version, device=device)
-        reg = TabPFNRegressor.create_default_for_version(version, device=device)
-        self.model = TabPFNUnsupervisedModel(clf, reg)
-
-        if self._categorical_indices:
-            self.model.set_categorical_features(self._categorical_indices)
-
-        self.model.fit(X_numpy)
-        self.stop_threading()
+        training_succeeded = False
+        try:
+            self.stored_data = train_data.copy()
+            self._column_names = list(train_data.columns)
+            self._dtypes = {col: train_data[col].dtype for col in train_data.columns}
+
+            # Identify categorical columns
+            self._categorical_columns = [
+                col
+                for col in train_data.columns
+                if not pd.api.types.is_numeric_dtype(train_data[col])
+            ]
+            self._categorical_indices = [
+                train_data.columns.get_loc(col) for col in self._categorical_columns
+            ]
+
+            # Label-encode categoricals for the model
+            X = train_data.copy()
+            self._label_encoders = {}
+            for col in self._categorical_columns:
+                le = LabelEncoder()
+                X[col] = le.fit_transform(X[col].astype(str))
+                self._label_encoders[col] = le
+
+            # Fill NaN with column medians
+            X = X.fillna(X.median(numeric_only=True))
+            X = X.fillna(0)
+
+            X_numpy = X.to_numpy(dtype=np.float64)
+
+            # Build the unsupervised model
+            device = self._resolve_device()
+            version = ModelVersion(self.model_version)
+            clf = TabPFNClassifier.create_default_for_version(version, device=device)
+            reg = TabPFNRegressor.create_default_for_version(version, device=device)
+            self.model = TabPFNUnsupervisedModel(clf, reg)
+
+            if self._categorical_indices:
+                self.model.set_categorical_features(self._categorical_indices)
+
+            self.model.fit(X_numpy)
+            training_succeeded = True
+        finally:
+            self.stop_threading(training_succeeded)
 
     def _train(self, train_data):
         pass
diff --git a/src/stg/base.py b/src/stg/base.py
index 72e9555..01780df 100644
--- a/src/stg/base.py
+++ b/src/stg/base.py
@@ -130,6 +130,9 @@ class BaseSynthesizer:
     self._epochs = epochs
     self.passed_training_time = 0
     self.timer =None
+    self._progress_lock = threading.Lock()
+    self._progress_stopped = True
+    self._progress_generation = 0
     self.messageSender = messageSender
     self.data_info = data_info
     # Reproducibility
@@ -171,6 +174,7 @@ class BaseSynthesizer:
             No return value.
     """
     self.start_threading()
+    training_succeeded = False
     try:
         # Set seed deterministically if provided
         self.set_seed(self._seed)
@@ -185,12 +189,13 @@ class BaseSynthesizer:
             raise ValueError("train_data must be either a pandas DataFrame or a torch DataLoader")
 
         self._train(train_data)
+        training_succeeded = True
     finally:
         # Must run even on failure: start_threading() spawns a non-daemon
         # threading.Timer that reschedules itself indefinitely via
         # update_frontend() until stop_threading() cancels it. Skipping this
         # on an exception leaks a timer chain that keeps the process alive.
-        self.stop_threading()
+        self.stop_threading(training_succeeded)
 
   def train_from_csv(self, file_path: str, optimize_memory: bool = False, batch_size: int = 32):
     """
@@ -808,26 +813,65 @@ class BaseSynthesizer:
     
     if self.checkpoint_interval_seconds is not None:
       self._logger.debug("Progress thread started")
-      self.timer = threading.Timer(self.checkpoint_interval_seconds, self.update_frontend)
-      self.timer.start()
+      with self._progress_lock:
+        self._progress_generation += 1
+        generation = self._progress_generation
+        self._progress_stopped = False
+        self.timer = threading.Timer(
+            self.checkpoint_interval_seconds,
+            self.update_frontend,
+            args=(generation,),
+        )
+        self.timer.daemon = True
+        self.timer.start()
+
+  def __getstate__(self):
+    # A lock cannot be pickled. Existing CART/DPCART/AutoDiff tests dump the
+    # whole synthesizer, so drop the lock and any timer and restore them later.
+    state = self.__dict__.copy()
+    state['_progress_lock'] = None
+    timer = state.get('timer')
+    if timer is not None:
+      timer.cancel()
+    state['timer'] = None
+    state['_progress_stopped'] = True
+    return state
+
+  def __setstate__(self, state):
+    self.__dict__.update(state)
+    self._progress_lock = threading.Lock()
+    self.timer = None
+    self._progress_stopped = True
+    if not hasattr(self, '_progress_generation'):
+      self._progress_generation = 0
       
-  def stop_threading(self):
+  def stop_threading(self, training_succeeded=True):
     """
     This function ends threading by cancelling the timer and set the current_epoch to exceed the _epochs. 
     """
     # No need to do anything if checkpoint_interval_seconds is None.
     if self.checkpoint_interval_seconds is None:
        return
+    # Mark stopped before cancel so an in-flight callback cannot start another timer.
+    with self._progress_lock:
+      self._progress_stopped = True
+      if self.timer is not None:
+        self.timer.cancel()
+    # Wrappers may start the timer before epochs is set. Skip the completion
+    # update in that case; the cancelled timer is the required cleanup.
+    if self._epochs is None:
+      return
+    # train() cleanup runs in finally. Callers pass the fit outcome so a failed
+    # fit keeps the original exception and does not report "Training completed!".
+    # Existing callers that omit the argument still report completion.
+    if not training_succeeded:
+      return
     self.current_epoch = self._epochs + 1
     # Let front end know that the training is finished
     self.update_frontend()
-    if self.timer is not None:
-      #print("Timer cancelled!")
-      self.timer.cancel()
-      #print("self.currenet_epoch ",self.current_epoch )
     
 
-  def update_frontend(self):
+  def update_frontend(self, generation=None):
       """
       This function calculates important training progresses and send to client: 
       Things to be passed:
@@ -837,6 +881,10 @@ class BaseSynthesizer:
       4, message
       And start a new timer if the training has not finished. 
       """
+      if generation is None:
+          generation = self._progress_generation
+      if generation != self._progress_generation or self._epochs is None:
+          return
       # If training has not started, return a message saying the transformation is ongoing. 
       # Currently we have no mean of tracking transformation progress.
       if self.current_epoch == 0:
@@ -859,7 +907,28 @@ class BaseSynthesizer:
       if self.messageSender is not None:
           self.messageSender.reportLoss(current_loss,remaining_epochs,estimated_remaining_time,message,self.passed_training_time)
       
-      # Start another timer if necessary
-      if self.current_epoch <= self._epochs:  # or whatever condition you want to stop the updates
-          self.timer = threading.Timer(self.checkpoint_interval_seconds, self.update_frontend)
-          self.timer.start()    
+      # Start another timer if necessary. Construct outside the lock, then
+      # publish and start only if this run is still current.
+      if (
+          self._progress_stopped
+          or generation != self._progress_generation
+          or self._epochs is None
+          or self.current_epoch > self._epochs
+      ):
+          return
+      timer = threading.Timer(
+          self.checkpoint_interval_seconds,
+          self.update_frontend,
+          args=(generation,),
+      )
+      timer.daemon = True
+      with self._progress_lock:
+          if (
+              self._progress_stopped
+              or generation != self._progress_generation
+              or self.current_epoch > self._epochs
+          ):
+              timer.cancel()
+              return
+          self.timer = timer
+          timer.start()    
diff --git a/tests/unit/test_train_timer_cleanup.py b/tests/unit/test_train_timer_cleanup.py
new file mode 100644
index 0000000..d544644
--- /dev/null
+++ b/tests/unit/test_train_timer_cleanup.py
@@ -0,0 +1,228 @@
+"""Failed train() must stop the progress timer in wrappers that override train()."""
+import pandas as pd
+import pytest
+
+from stg.CART.cart_synthesizer import CARTSynthesizer
+from stg.DPCART.dpcart_synthesizer import DPCARTSynthesizer
+from stg.SMOTE.smote_synthesizer import SMOTESynthesizer
+
+try:
+    from stg.GaussianCopula.gaussian_copula_synthesizer import (
+        SDV_AVAILABLE,
+        GaussianCopulaSynthesizer,
+    )
+except ImportError:
+    SDV_AVAILABLE = False
+    GaussianCopulaSynthesizer = None
+
+
+DF = pd.DataFrame({"a": [0.0, 1.0, 2.0, 3.0], "b": [1.0, 0.0, 1.0, 0.0], "y": [0, 1, 0, 1]})
+
+
+def _assert_timer_stopped(model):
+    timer = getattr(model, "timer", None)
+    assert timer is not None, "start_threading() did not start a timer"
+    timer.join(timeout=1)
+    assert not timer.is_alive(), "progress timer still running after a failed fit"
+
+
+def test_cart_train_failure_stops_progress_timer(monkeypatch):
+    model = CARTSynthesizer(checkpoint_interval_seconds=30, epochs=1)
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("backend failed")
+
+    monkeypatch.setattr(model, "_encode_categorical_data", boom)
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(DF)
+    _assert_timer_stopped(model)
+
+
+def test_dpcart_train_failure_stops_progress_timer(monkeypatch):
+    model = DPCARTSynthesizer(checkpoint_interval_seconds=30, epochs=1)
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("backend failed")
+
+    monkeypatch.setattr(model, "_encode_categorical_data", boom)
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(DF)
+    _assert_timer_stopped(model)
+
+
+def test_smote_train_failure_stops_progress_timer():
+    model = SMOTESynthesizer(checkpoint_interval_seconds=30, epochs=1)
+
+    class BoomDF(pd.DataFrame):
+        def copy(self, deep=True):
+            raise RuntimeError("backend failed")
+
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(BoomDF(DF))
+    _assert_timer_stopped(model)
+
+
+@pytest.mark.skipif(not SDV_AVAILABLE, reason="sdv not installed")
+def test_gaussian_copula_train_failure_stops_progress_timer(monkeypatch):
+    model = GaussianCopulaSynthesizer(checkpoint_interval_seconds=30, epochs=1)
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("backend failed")
+
+    monkeypatch.setattr(
+        "stg.GaussianCopula.gaussian_copula_synthesizer.Metadata.detect_from_dataframes",
+        boom,
+    )
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(DF)
+    _assert_timer_stopped(model)
+
+
+def test_cart_train_failure_stops_timer_when_epochs_unset(monkeypatch):
+    """Default constructors leave epochs unset; cleanup must still cancel the timer."""
+    model = CARTSynthesizer(checkpoint_interval_seconds=30)
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("backend failed")
+
+    monkeypatch.setattr(model, "_encode_categorical_data", boom)
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(DF)
+    _assert_timer_stopped(model)
+
+
+class _Recorder:
+    def __init__(self):
+        self.messages = []
+
+    def reportLoss(self, current_loss, remaining_epochs, estimated_remaining_time, message, passed_training_time):
+        self.messages.append(message)
+
+
+def test_cart_train_failure_does_not_report_completion(monkeypatch):
+    recorder = _Recorder()
+    model = CARTSynthesizer(checkpoint_interval_seconds=30, epochs=1, messageSender=recorder)
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("backend failed")
+
+    monkeypatch.setattr(model, "_encode_categorical_data", boom)
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(DF)
+    _assert_timer_stopped(model)
+    assert "Training completed!" not in recorder.messages
+
+
+def test_cart_train_failure_keeps_original_error_when_frontend_raises(monkeypatch):
+    class BoomSender:
+        def reportLoss(self, *args, **kwargs):
+            raise RuntimeError("frontend failed")
+
+    model = CARTSynthesizer(checkpoint_interval_seconds=30, epochs=1, messageSender=BoomSender())
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("backend failed")
+
+    monkeypatch.setattr(model, "_encode_categorical_data", boom)
+    with pytest.raises(RuntimeError, match="backend failed"):
+        model.train(DF)
+    _assert_timer_stopped(model)
+
+
+def test_stop_threading_still_reports_completion_after_success():
+    recorder = _Recorder()
+    model = CARTSynthesizer(checkpoint_interval_seconds=30, epochs=1, messageSender=recorder)
+    model.start_threading()
+    model.stop_threading()
+    _assert_timer_stopped(model)
+    assert recorder.messages == ["Training completed!"]
+
+
+def test_successful_train_inside_unrelated_except_still_reports_completion():
+    recorder = _Recorder()
+    model = CARTSynthesizer(checkpoint_interval_seconds=30, epochs=1, messageSender=recorder)
+    try:
+        raise ValueError("unrelated")
+    except ValueError:
+        model.train(DF)
+    assert "Training completed!" in recorder.messages
+    _assert_timer_stopped(model)
+
+
+def test_previous_run_callback_cannot_reschedule_after_new_run(monkeypatch):
+    import threading
+    import time
+
+    model = CARTSynthesizer(checkpoint_interval_seconds=0.05, epochs=5)
+    waiting = threading.Event()
+    go = threading.Event()
+    constructed = {"n": 0}
+    orig_timer = threading.Timer
+
+    class GateTimer(orig_timer):
+        def __init__(self, interval, function, args=None, kwargs=None):
+            constructed["n"] += 1
+            if constructed["n"] == 2:
+                waiting.set()
+                go.wait(timeout=2)
+                interval = 30
+            super().__init__(interval, function, args=args, kwargs=kwargs)
+
+    monkeypatch.setattr(threading, "Timer", GateTimer)
+    model.start_threading()
+    assert waiting.wait(timeout=1), "first-run callback did not reach timer reschedule"
+    first_generation = model._progress_generation
+    model.stop_threading(False)
+    # Keep the second run from firing during the stale-callback window.
+    model.checkpoint_interval_seconds = 30
+    model.start_threading()
+    second_timer = model.timer
+    go.set()
+    time.sleep(0.1)
+    assert model._progress_generation == first_generation + 1
+    assert model.timer is second_timer
+    assert second_timer is not None and second_timer.is_alive()
+    model.stop_threading(False)
+    second_timer.join(timeout=1)
+    assert not second_timer.is_alive()
+
+
+def test_cart_pickle_round_trip_after_progress_lock():
+    import pickle
+
+    model = CARTSynthesizer()
+    restored = pickle.loads(pickle.dumps(model))
+    assert restored.trained_data is None
+    restored.stop_threading()
+
+
+def test_in_flight_callback_cannot_reschedule_after_stop(monkeypatch):
+    import threading
+    import time
+
+    model = CARTSynthesizer(checkpoint_interval_seconds=0.05, epochs=5)
+    waiting = threading.Event()
+    go = threading.Event()
+    constructed = {"n": 0}
+    orig_timer = threading.Timer
+
+    class GateTimer(orig_timer):
+        def __init__(self, interval, function, args=None, kwargs=None):
+            constructed["n"] += 1
+            if constructed["n"] >= 2:
+                waiting.set()
+                go.wait(timeout=2)
+                interval = 30
+            super().__init__(interval, function, args=args, kwargs=kwargs)
+
+    monkeypatch.setattr(threading, "Timer", GateTimer)
+    model.start_threading()
+    assert waiting.wait(timeout=1), "callback did not reach timer reschedule"
+    model.stop_threading()
+    go.set()
+    time.sleep(0.1)
+    timer = model.timer
+    assert timer is None or not timer.is_alive()
+    if timer is not None:
+        timer.cancel()
+        timer.join(timeout=1)
```

---

## 4. OpenVLHarness VERBOSE — public description

Title: `fix: keep VERBOSE from changing multiple-choice scores`

```markdown
## Summary
`can_infer_option` treated any non-empty `VERBOSE` value as a reason to reject a lone `A` in a long prediction. With choices A=elephant, B=zebra, C=hippo, D=giraffe and prediction `The final choice is A.`, the default unset `VERBOSE` scored A, but `VERBOSE=0` or `VERBOSE=1` scored a miss. `VERBOSE` is a logging switch. This change parses it as one, keeps the quantifier log line, and leaves the default unset protocol unchanged. Verbose logging no longer returns from the matcher.

## Test plan
- [x] Production path reproduced: unset `VERBOSE` hit 1; `VERBOSE=0` and `VERBOSE=1` hit 0 on current `main`
- [x] `python -m pytest tests/evaluation -q` (277 passed)
- [x] New `tests/evaluation/test_mcq_verbose_matching.py`, including a B prediction that must stay B when `VERBOSE` is unset, `0`, or `1`

## AI assistance
Prepared with substantial assistance from an AI coding agent (Grok 4.7 / Cursor). The scoring change was reproduced through prefetch, extract, and `eval_vanilla` before the patch.
```

### Complete diff

```diff
diff --git a/evaluation_kit/utils/matching_util.py b/evaluation_kit/utils/matching_util.py
index bc8e34e..9a9b59d 100644
--- a/evaluation_kit/utils/matching_util.py
+++ b/evaluation_kit/utils/matching_util.py
@@ -6,8 +6,13 @@ from ..smp import *
 import re
 
 
+def _verbose_enabled():
+    """VERBOSE is a logging switch. Unset, empty, 0, false, no and off leave it off."""
+    return os.environ.get('VERBOSE', '').strip().lower() not in ('', '0', 'false', 'no', 'off')
+
+
 def can_infer_option(answer, choices):
-    verbose = os.environ.get('VERBOSE', 0)
+    verbose = _verbose_enabled()
     # Choices is a dictionary
     if 'Failed to obtain answer via API' in answer:
         return False
@@ -38,11 +43,10 @@ def can_infer_option(answer, choices):
     count = count_choice(splits, choices)
 
     if count == 1:
+        if 'A' in splits and len(splits) > 3 and verbose:
+            logger = get_logger('Evaluation')
+            logger.info(f'A might be a quantifier in the string: {answer}.')
         for ch in choices:
-            if 'A' in splits and len(splits) > 3 and verbose:
-                logger = get_logger('Evaluation')
-                logger.info(f'A might be a quantifier in the string: {answer}.')
-                return False
             if ch in splits and splits.index(ch) > (len(splits) - 5):
                 return ch
     elif count == 0 and count_choice(splits, {'Z', ''}) == 1:
diff --git a/tests/evaluation/test_mcq_verbose_matching.py b/tests/evaluation/test_mcq_verbose_matching.py
new file mode 100644
index 0000000..d89834d
--- /dev/null
+++ b/tests/evaluation/test_mcq_verbose_matching.py
@@ -0,0 +1,73 @@
+"""VERBOSE is a logging switch and must not change multiple-choice scores.
+
+The production path is prefetch_answer / extract_answer_from_item / eval_vanilla
+under the default exact_matching policy. Default scoring leaves VERBOSE unset.
+"""
+import pandas as pd
+import pytest
+
+from evaluation_kit.dataset.utils.multiple_choice import (
+    eval_vanilla,
+    extract_answer_from_item,
+    prefetch_answer,
+)
+from evaluation_kit.utils.matching_util import can_infer, can_infer_option
+
+CHOICES = {"A": "elephant", "B": "zebra", "C": "hippo", "D": "giraffe"}
+PRED = "The final choice is A."
+ITEM = pd.Series({
+    "prediction": PRED,
+    "A": "elephant",
+    "B": "zebra",
+    "C": "hippo",
+    "D": "giraffe",
+    "GT": "A",
+    "question": "Which animal?",
+    "answer": "A",
+})
+
+
+def _item():
+    return ITEM.copy()
+
+
+@pytest.mark.parametrize("verbose", [None, "0", "1", "", "false"])
+def test_verbose_does_not_change_option_a_inference(monkeypatch, verbose):
+    if verbose is None:
+        monkeypatch.delenv("VERBOSE", raising=False)
+    else:
+        monkeypatch.setenv("VERBOSE", verbose)
+    assert can_infer_option(PRED, CHOICES) == "A"
+    assert can_infer(PRED, CHOICES) == "A"
+    assert prefetch_answer(_item()) == "A"
+    assert extract_answer_from_item(None, _item())["opt"] == "A"
+    assert eval_vanilla(None, _item())["hit"] == 1
+
+
+def test_default_unset_verbose_keeps_published_choice_a(monkeypatch):
+    monkeypatch.delenv("VERBOSE", raising=False)
+    assert can_infer(PRED, CHOICES) == "A"
+    assert eval_vanilla(None, _item())["hit"] == 1
+
+
+def test_verbose_logs_quantifier_warning_without_changing_the_choice(monkeypatch, caplog):
+    monkeypatch.setenv("VERBOSE", "1")
+    with caplog.at_level("INFO"):
+        assert can_infer_option(PRED, CHOICES) == "A"
+    assert "A might be a quantifier" in caplog.text
+
+
+@pytest.mark.parametrize("verbose", [None, "0", "1"])
+def test_verbose_does_not_change_a_non_a_choice(monkeypatch, verbose):
+    if verbose is None:
+        monkeypatch.delenv("VERBOSE", raising=False)
+    else:
+        monkeypatch.setenv("VERBOSE", verbose)
+    pred = "The final choice is B."
+    item = _item()
+    item["prediction"] = pred
+    item["GT"] = "B"
+    item["answer"] = "B"
+    assert can_infer(pred, CHOICES) == "B"
+    assert extract_answer_from_item(None, item)["opt"] == "B"
+    assert eval_vanilla(None, item)["hit"] == 1
```

## 5. table-synthesizers #96 — maintainer question

No patch. Do not publish unless separately approved.

```markdown
I reproduced #96 on current `main`. `sample_smote()` raises `ValueError: Input X contains NaN.` when a numeric column has missing values. The command-line `main()` imputes those values first; the library path used by `SMOTESynthesizer` does not. After a local mean fill of the missing numeric column, sampling succeeded on a small CPU table.

The issue asks for one of two contracts:

1. Impute in `sample_smote()`, matching `main()`.
2. Reject missing values with a clear error, and add SMOTE to `NO_NAN_SUPPORT`.

Which contract should the library path follow? I have not opened a patch, because either choice changes the public API.

This note was prepared with assistance from an AI coding agent (Grok 4.7 / Cursor). The failure was reproduced locally before writing.
```

## Held items

- table-synthesizers #80: membership and `category_sizes` defects reproduced; sampling claims not reproduced; no patch
- table-synthesizers #56: inspection only
- `uclaacm/agent-arena-starter` and `UCLA-Trustworthy-AI-Lab/altruagent-starter`: no LICENSE; no patch

Do not publish any item until its approval phrase is given.
