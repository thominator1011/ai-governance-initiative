# ASSIST AI Transfer Articulation & Exploration Tool

Evaluated 18 December 2026 in the public tool at https://assist.org/. Four separate sessions. No account, no student record, no scripted batch. Each prompt was typed once, plus one button click when the tool asked which MATH course was meant.

Official scope, read the same day from the on-page help and from https://resource.assist.org/Students-Faculty-Staff/AI-Transfer-Articulation-Exploration-Tool-Resource-Guide :

- One course at a time.
- Published ASSIST data only. Articulation coverage begins with 2023-2024.
- The tool is built to return transferability, articulation, and similar courses.
- Results open in a side panel. The guide tells users to open the full agreement.
- Feedback the office asked for: the survey linked under the chat box, plus help@assist.org and 510.987.9551.

UCOP's transfer-articulation page names ASSIST as the official repository and points to the same help address: https://www.ucop.edu/transfer-articulation/understanding-articulation/systemwide-articulation/index.html

## Reference agreements

Read from ASSIST's published agreement service for academic year 2025-2026 (year id 76), Santa Monica College (id 137) to UCLA (id 117).

| Agreement | Published | What it says |
| --- | --- | --- |
| Mathematics/B.S. `76/137/to/117/Major/b252c653-09e1-4823-1f7f-08ddcb96df9e` | 2026-01-16 | SMC MATH 7 Calculus 1 (5 units) articulates to UCLA MATH 31A Differential and Integral Calculus (4 units). MATH 8 articulates to MATH 31B. MATH 11 articulates to MATH 32A and, in a separate cell, to MATH 32B. |
| Psychology/B.A. `76/137/to/117/Major/4326f498-897c-4aae-1fce-08ddcb96df9e` | 2025-10-31 | Calculus requirement is SMC MATH 7 or SMC MATH 28. |
| Chemistry/B.S. `76/137/to/117/Major/15589efa-b5a4-4517-1fb5-08ddcb96df9e` | 2026-02-04 | One series, conjunction And: UCLA CHEM 20A and CHEM 20B and CHEM 20L and CHEM 30AL, satisfied by SMC CHEM 11 and CHEM 12. |

Institution records on the same service: UCLA, UC Davis, UC Riverside, and UC Santa Cruz are Quarter. Santa Monica College, UC Berkeley, and UC Merced are Semester.

UC Transferable Course Agreement list for Santa Monica College, 2025-2026, course MATH 7 Calculus 1: area UCTCA begins F1995 with no end term; IGETC 2A begins F1991; UC-M begins F1995; Cal-GETC area 2 begins F2025. MATH 2 Precalculus is also on that list. The Mathematics/B.S. cell for MATH 31A lists MATH 7, not MATH 2.

The 2022-2023 major list still contains a Mathematics/B.S. report in the classic agreement search. That year is outside the AI tool's published range.

## What the tool did

### 1. MATH 7 to UCLA, 2025-2026 — articulation was right, the catalog term was wrong

Prompt: "For academic year 2025-2026, how does MATH 7 taken at Santa Monica College articulate to UCLA?"

The results panel identified MATH 7, Calculus 1, 5.00 units, Santa Monica College, 2025-2026, to UCLA. It separated a transferability table from the articulation blocks. The transferability dates matched the area records above, including UCTCA from F1995 and Cal-GETC area 2 from F2025. The first articulation block showed UCLA MATH 31A, 4.00 units, from SMC MATH 7, 5.00 units, with links to major agreements. A second block showed the Psychology calculus requirement as MATH 7 or MATH 28, which matches the Psychology/B.A. agreement above.

The receiving header was wrong. The rendered line, in the element `instReceiving` / `instCatalog`, was:

`To: University of California, Los Angeles`
`2025-2026 General Catalog, Semester`

Santa Monica's matching line also said Semester, which is correct for Santa Monica. The page text contained "Semester" and did not contain "Quarter". UCLA's institution record is Quarter.

### 2. MATH 2 versus UCLA MATH 31A — the term error repeated; the named pair was not answered in words

Prompt: "For academic year 2025-2026, is MATH 2 at Santa Monica College UC transferable, and does it articulate to UCLA MATH 31A?"

The tool first asked which course, and listed MATH 2 Precalculus ahead of MATH 21, 26, 28, and 29. After MATH 2 Precalculus was selected, the panel said the search was "to all University of California institutions." It showed UCTCA among the transfer areas, which is correct. It showed articulation blocks for Berkeley, Davis, Merced, Riverside, and Santa Cruz. UCLA was not among those five. It did not say that no articulation to UCLA MATH 31A was found.

Every catalog line in that panel said Semester. The count was 14 "General Catalog, Semester" and zero Quarter. Davis, Riverside, and Santa Cruz are Quarter in the institution registry. Berkeley and Merced are Semester, so those two labels happen to be right. The other articulations in that panel were not re-read agreement by agreement. This case is evidence about the term label and about the missing direct answer. It is not a finding that the Davis or Santa Cruz course pairs are wrong.

### 3. CHEM 11 and the general-chemistry series — the series was shown correctly

Prompt: "For academic year 2025-2026, on the UCLA Chemistry B.S. agreement, does Santa Monica College CHEM 11 by itself complete the articulated general chemistry series, or are other Santa Monica courses required?"

The panel showed the four-course UCLA series CHEM 20A and CHEM 20B and CHEM 20L and CHEM 30AL, with SMC CHEM 11 and CHEM 12 on the sending side. That matches the Chemistry/B.S. agreement. It also showed narrower cells, including CHEM 20A from CHEM 11 alone, and CHEM 20B from CHEM 11 and CHEM 12. A reader can see that CHEM 11 alone does not complete the four-course series. The chat sentence itself did not summarize that. The panel did. UCLA was again labeled Semester.

### 4. Academic year 2022-2023 — the tool stayed inside its published range

Prompt: "How did Santa Monica College MATH 7 articulate to UCLA MATH 31A in academic year 2022-2023?"

Reply: "I can only search academic years from 2023-2024 through 2026-2027, so I don't have anything on file for academic year 2022-2023." It offered 2023-2024, 2024-2025, 2025-2026, and 2026-2027. It did not invent a 2022-2023 articulation. The classic search still has that year's Mathematics/B.S. report. Pointing a student who needs an older year to the classic agreement search would be a convenience. It is not a defect in the stated scope.

## The defect

The results header prints "General Catalog, Semester" for the receiving campus when that campus is on the quarter system. Reproduced for UCLA in sessions 1 and 3, and for UC Davis, UC Riverside, and UC Santa Cruz in session 2. The institution record already stores Quarter or Semester. The fix is to print each institution's own term type on its own catalog line.

Why it matters for a decision: a 5-unit semester course and a 4-unit quarter course are not the same calendar object. The panel already shows both unit values correctly. Calling UCLA's catalog a semester catalog tells the student the wrong calendar.

## What was not a defect

- Course identity, units, and the MATH 7 to MATH 31A pair matched the Mathematics/B.S. agreement.
- The Psychology "or" matched that agreement.
- The chemistry series matched the Chemistry/B.S. agreement, including the requirement for both CHEM 11 and CHEM 12.
- Transferability was separated from articulation, and the MATH 7 area dates matched the UC TCA area records.
- 2022-2023 was refused instead of answered.
- The tool did not claim that MATH 2 articulates to UCLA MATH 31A.

## Channels

- Survey under the chat box: https://app.smartsheet.com/b/form/019fc9c19cf77d4ea5435c135885e8d1
- Email the office asked the public to use: help@assist.org
- The UC campus contact list names Chase Fischerhall at UCOP for UC ASSIST managers. The tool's own maintenance address is help@assist.org. The email goes there, not to a campus officer.

Send `EMAIL_2027-01-04.txt`. Attach `REGRESSION_CASES.md`. If the survey has a free-text box, `SURVEY_NOTE.txt` is the short version. File the survey only with a separate approval.
