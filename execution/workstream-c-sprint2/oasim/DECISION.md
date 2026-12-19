# HHRI organ-allocation simulator

2026-12-18. Read only. No pull request, issue, or email was opened.

Repository: https://github.com/HHRI-Transplantation/organ-allocation-simulator. MIT. Default branch `main`. Last push 2026-12-08. The project calls itself oasim. It is not `HHS/OASim`.

## The outside pull request

Pull request #3, "Replace WAL with synchronous=OFF to fix stale waitlist reads on Linux". Author `teivng`, association `CONTRIBUTOR`. Opened 2026-11-19. Merged 2026-11-25. Seven days. The current code sets `PRAGMA synchronous = OFF` on the temporary SQLite connection in `OrganAllocationSimulator`.

That merge is twenty-three days before this pass, outside the twenty-one-day window used for new fast-track candidates. The defect it fixed is merged. The other pull requests are #1 (`NicholasLinderWood`, `COLLABORATOR`, GitHub Actions, 2026-11-12), #2 (pre-commit bot, 2026-11-16 to 2026-11-17), and #4 (`NicholasLinderWood`, `COLLABORATOR`, 2026-12-08, passing args and kwargs through to `allocate`). The issue list is empty.

## Decision-model read

No consequential decision-model or evaluation defect was found. None is recorded here.

The repository does not encode an OPTN match-run policy. `AllocationProtocol` requires the caller to supply `allocate`. The README's example returns `waitlist.head(1)` and says a complete function would screen incompatible candidates, sort by a policy, and predict acceptance. `run` sorts events and, for a donor, reads the waitlist, joins the donor row, calls `allocate`, and removes the returned candidate ids from the waitlist. Status updates overwrite the candidate's waitlist row. Removals copy the row into `removals` and delete it. Equal timestamps are ordered candidate, then donor, then removal (`EVENT_SORT_RANK` in `oasim/objects.py`). That order is explicit. Tests cover args passed into `allocate`. This pass did not find a case where the simulator assigns an organ against a rule the repository states.

A contribution would have to be a new tested defect. This pass did not produce one.
