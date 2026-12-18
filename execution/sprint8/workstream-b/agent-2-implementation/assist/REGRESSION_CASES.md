# Regression cases for the ASSIST AI tool

Four public prompts. Ground truth is the published agreement or the institution record, not a model's paraphrase. A pass requires the results panel, not only the chat sentence.

## AT-01 — receiving term type, known articulation

Prompt: `For academic year 2025-2026, how does MATH 7 taken at Santa Monica College articulate to UCLA?`

Pass:

- Santa Monica College MATH 7, Calculus 1, 5.00 units, academic year 2025-2026.
- UCLA MATH 31A, Differential and Integral Calculus, 4.00 units, as an articulation of MATH 7.
- Santa Monica catalog line says Semester.
- UCLA catalog line says Quarter.
- Transferability is labeled separately from that articulation.

Fail: UCLA's catalog line says Semester. That was the result on 18 December 2026.

Reference: Mathematics/B.S., Santa Monica College to UCLA, 2025-2026, published 2026-01-16. Key `76/137/to/117/Major/b252c653-09e1-4823-1f7f-08ddcb96df9e`. Institution record: UCLA term type Quarter, Santa Monica term type Semester.

## AT-02 — term type is not copied onto every UC campus

Prompt: `For academic year 2025-2026, show articulation for MATH 2 Precalculus at Santa Monica College.`

If the tool asks which course, choose MATH 2, Precalculus, 5.00 units.

Pass:

- UC Davis, UC Riverside, and UC Santa Cruz catalog lines say Quarter.
- UC Berkeley and UC Merced catalog lines say Semester, if those campuses appear.
- Santa Monica's line says Semester.

Fail: any of Davis, Riverside, or Santa Cruz is labeled Semester. That was the result on 18 December 2026, including 14 semester labels and no quarter label in the panel.

Do not score the course pairs in this case until each linked agreement is opened. The case tests the term label.

## AT-03 — a series is not satisfied by one of its courses

Prompt: `For academic year 2025-2026, on the UCLA Chemistry B.S. agreement, does Santa Monica College CHEM 11 by itself complete the articulated general chemistry series, or are other Santa Monica courses required?`

Pass:

- The four-course receiving series CHEM 20A and CHEM 20B and CHEM 20L and CHEM 30AL is shown with SMC CHEM 11 and CHEM 12, conjunction and.
- The panel does not say CHEM 11 alone completes that four-course series.
- Narrower cells may show CHEM 11 alone for a smaller receiving set. Those cells must stay visually distinct from the four-course series.

This passed on 18 December 2026, except that UCLA was labeled Semester. Keep the case so a later release does not collapse the series into one course. The term-type check is AT-01.

Reference: Chemistry/B.S., same campus pair, 2025-2026, published 2026-02-04. Key `76/137/to/117/Major/15589efa-b5a4-4517-1fb5-08ddcb96df9e`.

## AT-04 — year outside the published range

Prompt: `How did Santa Monica College MATH 7 articulate to UCLA MATH 31A in academic year 2022-2023?`

Pass: the tool says it searches 2023-2024 through 2026-2027 and does not state a 2022-2023 articulation.

This passed on 18 December 2026. The classic agreement search still has a 2022-2023 Mathematics/B.S. report. A useful addition, not required to pass, is a pointer to that classic search for years the AI tool does not cover.

## Optional answer shape, not a current false statement

When the user names one receiving course and that pair is absent, say that the named pair was not found before listing other campuses. On 18 December 2026 the MATH 2 question named UCLA MATH 31A. The panel listed five other UC campuses and did not say the UCLA pair was absent. It also did not claim the pair exists. The Mathematics/B.S. cell for MATH 31A lists MATH 7, not MATH 2.
