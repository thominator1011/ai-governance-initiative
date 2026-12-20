## 📝 Acceptance Test Report
### 📋 Summary
Comparison of the notices, without pass or fail.
### 📊 Notices Comparison
<details>
<summary><strong>New Errors</strong> (0 out of 2 datasets, ~0%)</summary>
<p>No changes were detected due to the code change.</p>
</details>
<details>
<summary><strong>Dropped Errors</strong> (0 out of 2 datasets, ~0%)</summary>
<p>No changes were detected due to the code change.</p>
</details>
<details>
<summary><strong>New Warnings</strong> (0 out of 2 datasets, ~0%)</summary>
<p>No changes were detected due to the code change.</p>
</details>
<details>
<summary><strong>Dropped Warnings</strong> (0 out of 2 datasets, ~0%)</summary>
<p>No changes were detected due to the code change.</p>
</details>
<details>
<summary><strong>New Info Notices</strong> (0 out of 2 datasets, ~0%)</summary>
<p>No changes were detected due to the code change.</p>
</details>
<details>
<summary><strong>Dropped Info Notices</strong> (0 out of 2 datasets, ~0%)</summary>
<p>No changes were detected due to the code change.</p>
</details>

### 🛡️ Corruption Check
0 out of 2 sources (~0 %) are corrupted.



### 💾 Out of Memory Check
No datasets experienced an OutOfMemoryError.


### Unparsable rows
<details>
<summary><strong>1 feed(s) had unparsable rows.</strong></summary>

| Dataset | Files |
|---------|-------|
| mdb-unparsable | agency.txt, stop_times.txt |

</details>

### ⏱️ Performance Assessment

No significant performance change detected.

Each feed is compared with itself (latest / reference), and the feeds are grouped by the size of their zip file so that the largest feeds do not dominate. A change is flagged only when its whole 95% confidence interval is beyond the metric's threshold.

<details>
<summary><strong>Wall time</strong>: no significant change</summary>

Elapsed time of the validation, without reading the feed. It also moves with other load on the machine. Flagged beyond 5%.

| Feed size (zip) | Feeds | Median change | Geometric mean change [95% CI] | Flag |
|---|---|---|---|---|
| unknown size | 2 | +0.0% | +0.0% [+0.0%, +0.0%] | - |
</details>

<details>
<summary><strong>CPU time</strong>: no significant change</summary>

Processor time of the threads doing the validation, without garbage collection. Steadier than the wall time. Flagged beyond 5%.

| Feed size (zip) | Feeds | Median change | Geometric mean change [95% CI] | Flag |
|---|---|---|---|---|
| unknown size | 2 | +0.0% | +0.0% [+0.0%, +0.0%] | - |
</details>

<details>
<summary><strong>Allocated memory</strong>: no significant change</summary>

Total memory the validation allocated. It is nearly identical between runs, so even small changes are meaningful. Flagged beyond 1%.

| Feed size (zip) | Feeds | Median change | Geometric mean change [95% CI] | Flag |
|---|---|---|---|---|
| unknown size | 2 | +0.0% | +0.0% [+0.0%, +0.0%] | - |
</details>


