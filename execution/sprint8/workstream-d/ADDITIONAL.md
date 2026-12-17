# Additional contributions — 2026-12-14

Searched after the four open items were read. Nothing here was filed. A candidate is listed only where the current text was re-read and a duplicate was checked. Mapping issues, product-name additions, and unreviewed proposals are not candidates.

## Ranked by technical significance

| Rank | Item | Why it matters | Why it is not next |
| --- | --- | --- | --- |
| 1 | AISVS Level 2 equality between displayed parameters and the parameters that run | `9.2.1` still blocks a privileged or irreversible action until approval is received. `9.2.2` still requires the request to display canonicalized, complete parameters. `9.2.8` is still the Level 3 cryptographic binding. None of those three says a Level 2 runtime must execute the parameters that were displayed. The local issue text is `execution/sprint2/owasp/S2-displayed-parameters/ISSUE.md`. | `9.2.12` is no longer free. On 2026-12-12 the development draft assigned it to a different row: approval requests show earlier attempts at the same tool and target. Open issue 1257 proposes `9.2.13` for standing approvals. Filing the equality row now collides with both. |
| 2 | AISVS `9.5.7`, which instant "current authority" means | The row is unchanged: "authority derived through delegation never exceeds the delegating agent's current authority." Delegation time and execution time still both fit. Local text: `execution/sprint2/owasp/S3-delegation-instant/ISSUE.md`. | The same chapter is being edited. `9.5.8` just landed. C9.2 gained a row this month. A second authorization issue in the same week is the submission the earlier plan held back. |

## Ranked by expected acceptance per hour

Neither item above is the efficient next hour. The four open items are. After those, the equality row is the better of the two, and only once 1257 has a disposition and the next free C9.2 identifier has been re-read. The `9.5.7` wording is a one-sentence clarification with a real ambiguity, and it waits on that C9.2 issue not being refused as one authorization issue too many.

## Checked and not proposed

- AISVS releases. The newest tags are still v1.0 and v1.01, both GitHub-dated 2026-10-16. C9.5.8 is in `1.02-dev` and is not in a numbered release. Watching for the release is not a contribution.
- Exchange issues 328, 329, 330, and 331. Crosswalks and version pins. Not a contradiction in a control.
- Exchange issue 340. Adds a product name to the policy-engine examples. Not a defect.
- Exchange issue 188. Still open. Last comment 2026-08-21. The held S4 comment stays held. A comment now would reopen a thread the August replies did not settle.
- DPV issues other than 484. Not re-opened. The SKOS guide is a stub (issue 220 is embedded in it). Filling that guide would duplicate the primer example this packet already drafts, at much greater length.
- A browser bug for the GPC cache failures. The failures are the evidence the test is for. A bug report before a reviewer looks at the test splits the same finding across two trackers.

## Next action

None of these is approved to send. Re-read C9.2 when issue 1257 closes or merges. If `9.2.1`, `9.2.2`, and `9.2.8` still do not require the executed parameters to equal the displayed parameters, draft the row at the next unused identifier. Do not reuse `9.2.12`.
