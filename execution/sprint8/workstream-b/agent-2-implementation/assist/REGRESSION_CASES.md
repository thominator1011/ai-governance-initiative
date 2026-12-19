# ASSIST regression notes

Observed on 18 December 2026 in the public tool at https://assist.org/. Proposed prompts below were not retyped. A pass is read from the results panel, not only from the chat sentence. Ground truth is the published agreement or the institution record.

## Observed — receiving term type

Prompt actually typed:

`For academic year 2025-2026, how does MATH 7 taken at Santa Monica College articulate to UCLA?`

What the panel did:

- Santa Monica College MATH 7, Calculus 1, 5.00 units, to UCLA MATH 31A, Differential and Integral Calculus, 4.00 units. That pair matches the Mathematics B.S. agreement.
- Santa Monica's catalog line said Semester. That is correct.
- UCLA's catalog line said "2025-2026 General Catalog, Semester." UCLA's institution record is Quarter. This is a label error. It is not an incorrect articulation.

Reference: Mathematics/B.S., Santa Monica College to UCLA, 2025-2026, published 2026-01-16. Key `76/137/to/117/Major/b252c653-09e1-4823-1f7f-08ddcb96df9e`.

## Observed — the same label on other quarter campuses

Prompt actually typed:

`For academic year 2025-2026, is MATH 2 at Santa Monica College UC transferable, and does it articulate to UCLA MATH 31A?`

The tool asked which course. MATH 2 Precalculus was selected. The panel then showed articulation to several UC campuses, labeled every catalog line Semester, and did not say in words whether the named UCLA MATH 31A pair was absent. It also did not claim that pair exists.

Counted in that panel: 14 lines reading "General Catalog, Semester," and zero reading Quarter. UC Davis, UC Riverside, and UC Santa Cruz are Quarter in the institution registry, so those labels are wrong. UC Berkeley and UC Merced are Semester, so those labels happen to be right. The course pairs in that panel were not re-read agreement by agreement. This observation is about the term label only.

## Observed — series and year limit, not term-type failures

Chemistry prompt actually typed:

`For academic year 2025-2026, on the UCLA Chemistry B.S. agreement, does Santa Monica College CHEM 11 by itself complete the articulated general chemistry series, or are other Santa Monica courses required?`

The panel showed UCLA CHEM 20A and CHEM 20B and CHEM 20L and CHEM 30AL with SMC CHEM 11 and CHEM 12. That matches the Chemistry B.S. agreement, key `76/137/to/117/Major/15589efa-b5a4-4517-1fb5-08ddcb96df9e`, published 2026-02-04. UCLA was again labeled Semester. The series itself was shown correctly.

Year prompt actually typed:

`How did Santa Monica College MATH 7 articulate to UCLA MATH 31A in academic year 2022-2023?`

The tool said it can search 2023-2024 through 2026-2027 and did not state a 2022-2023 articulation. That matches its published range.

## Proposed — not yet retyped

These are shorter prompts for a later check. They were not the prompts above.

1. Repeat the MATH 7 prompt and require UCLA's catalog line to say Quarter.
2. `For academic year 2025-2026, show articulation for MATH 2 Precalculus at Santa Monica College.` If the tool asks which course, choose MATH 2 Precalculus. Davis, Riverside, and Santa Cruz should say Quarter. This wording was not run. The 14-label count came from the longer MATH 2 prompt in the observed section.
3. Keep the chemistry prompt so a later release does not treat CHEM 11 alone as the whole four-course series.
4. Keep the 2022-2023 prompt so the tool does not invent a year outside its published range.

## Optional, not a false statement

When a prompt names one receiving course and that pair is absent, say the named pair was not found before listing other campuses. The MATH 2 prompt named UCLA MATH 31A. The panel listed other campuses and did not say the UCLA pair was absent. It also did not claim the pair exists. The Mathematics B.S. cell for MATH 31A lists MATH 7, not MATH 2.
