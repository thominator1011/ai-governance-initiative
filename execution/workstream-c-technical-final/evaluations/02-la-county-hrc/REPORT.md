# Los Angeles County Housing Resource Center — affordability / income-limit calculator

Evaluation date: 2026-12-19. Public pages and synthetic household cases only. No account was created. No listing was submitted. No application was filed.

## Operator

The official public site is https://housing.lacounty.gov. The About page states: "The Los Angeles County Housing Resource Center was created in April 2007..." and "Housing.LACounty.gov is managed by the Los Angeles County Development Authority and is supported by partnerships with the County of Los Angeles, the City of Pasadena, and the City of Los Angeles Housing..." The same page says the website is maintained by Emphasys Software.

LA County Homeless Services & Housing, on https://homeless.lacounty.gov/get-help/, links "Housing Resource Center" to https://housing.lacounty.gov/. The City of Los Angeles Housing Department page https://housing.lacity.gov/housing/search-for-housing labels the same destination "Los Angeles County Housing Resource Center."

This evaluation does not treat Emphasys as the program owner, and does not treat https://hrc.lacounty.gov as this system. That hostname is the County of Los Angeles Commission on Human Relations.

## URLs

- Housing Resource Center: https://housing.lacounty.gov
- About / operator statement: https://housing.lacounty.gov/About.html
- "What Can I Afford?" index: https://www.myhousingsearch.com/tenant/CA/MFIIndex.html?ch=LAC
- County calculator: https://www.myhousingsearch.com/dbh/MFICalculator.html?ch=LAC&region_id=32066
- Official HUD FY2026 Section 8 income limits: https://www.huduser.gov/portal/datasets/il/il26/Section8-IncomeLimits-FY26.pdf
- HUD FY2026 transmittal notice: https://www.huduser.gov/portal/datasets/il/il26/HUD-sec8-FY26.pdf

## Decision tool

Yes. The site offers an affordability calculator under "What Can I Afford?" The calculator takes family size, gross income, pay frequency, and bedrooms needed. It returns:

- 30% of gross monthly income, used as a rent ceiling for a listing search
- HUD Extremely Low, Very Low, and Low Income limits for the entered family size
- HUD Median Family Income

The calculator states that it is informational and "not aligned with or intended to reflect the income or rent requirements of individual developments or programs." It still publishes figures labeled as HUD income limits. Those labels are compared here with HUD's FY2026 Section 8 table.

The calculator does not make a listing-level eligibility or lottery ranking decision.

## Official published figures

HUD FY2026 Section 8 Income Limits, Los Angeles-Long Beach-Glendale, CA HMFA, FY 2026 MFI $108,100. HUD notice PDR-2026-02, issued May 1, 2026.

| Household | Extremely low | Very low | Low |
| --- | --- | --- | --- |
| 1 | $35,000 | $58,300 | $93,300 |
| 2 | $40,000 | $66,650 | $106,600 |
| 3 | $45,000 | $74,950 | $119,950 |
| 4 | $50,000 | $83,300 | $133,250 |
| 5 | $54,000 | $89,950 | $143,900 |
| 6 | $58,000 | $96,600 | $154,600 |
| 7 | $62,000 | $103,250 | $165,250 |
| 8 | $66,000 | $110,000 | $175,900 |

## Synthetic cases

### Case A — UI and public GET result

Inputs:

- Area: Los Angeles County (`region_id=32066`)
- Family size: 1
- Income: 50000
- Frequency: a Year
- Bedrooms: 0+

Result URL: https://www.myhousingsearch.com/dbh/MFICalculator.html?ch=LAC&region_id=32066&submit=Go%21&ppl=1&income=50000&frequency=1&bedroom=-1

Outputs:

- Gross annual income: $50,000
- 30% of gross monthly income: $1,250
- Search link: "See what's available: $1,250 a month or less"
- HUD Extremely Low Income Limit: $35,000
- HUD Very Low Income Limit: $58,350
- HUD Low Income Limit: $93,300
- HUD Median Family Income: $108,100

Official HUD FY2026 figures for 1 person: ELI $35,000; VLI $58,300; LI $93,300; MFI $108,100.

The 30% rent figure is arithmetically correct: $50,000 / 12 × 0.30 = $1,250. ELI, LI, and MFI match HUD. The Very Low Income Limit is $50 higher than the HUD published figure.

The same 1-person limits appeared on the City of Los Angeles calculator (`city_id=42665`).

### Case B — UI

Inputs:

- Family size: 4
- Income: 80000
- Frequency: a Year
- Bedrooms: 2+

Outputs:

- 30% of gross monthly income: $2,000
- HUD Extremely Low Income Limit: $50,000
- HUD Very Low Income Limit: $83,300
- HUD Median Family Income: $108,100
- HUD Low Income Limit: $133,250

These four HUD figures match the FY2026 HUD table for a 4-person household. $80,000 / 12 × 0.30 = $2,000.

### Case C — additional household sizes, public GET

The county calculator was run once for each family size 1 through 8 with income $40,000 per year. HUD Median Family Income was $108,100 in every result. Extremely Low limits matched HUD for all eight sizes. Differences from the HUD FY2026 table:

| Household | Limit | Calculator | HUD FY2026 |
| --- | --- | --- | --- |
| 1 | Very low | $58,350 | $58,300 |
| 3 | Very low | $75,000 | $74,950 |
| 5 | Very low | $90,000 | $89,950 |
| 5 | Low | $143,950 | $143,900 |
| 6 | Very low | $96,650 | $96,600 |
| 7 | Very low | $103,300 | $103,250 |

Household sizes 2, 4, and 8 matched HUD on all four published figures checked.

## Findings

Defect found: several figures labeled as HUD income limits differ by $50 from HUD's FY2026 Section 8 table for Los Angeles-Long Beach-Glendale, CA HMFA.

The calculator does not state the fiscal year or HMFA name next to those HUD figures. A household comparing itself with the displayed Very Low Income Limit could treat $58,350 as the 1-person cutoff when HUD's published FY2026 figure is $58,300.

The 30% rent calculation matched ordinary arithmetic in the two UI cases. The calculator's own disclaimer says it is not a program eligibility determination.

A draft unsent technical note is in `DRAFT-NOT-SENT.md`.

## Screenshots

- `evaluations/screenshots/lacounty-hrc-about.png`
- `evaluations/screenshots/lacounty-mfi-calculator.png`
- `evaluations/screenshots/lacounty-mfi-result-hh1-50k.png`
- `evaluations/screenshots/lacounty-mfi-limits-hh1-50k.png`
- `evaluations/screenshots/lacounty-mfi-hud-limits-hh1.png`
- `evaluations/screenshots/lacounty-mfi-hh4-80k.png`

## Evidence files

- `evaluations/evidence/Section8-IncomeLimits-FY26.pdf`
- `evaluations/evidence/HUD-sec8-FY26.pdf`
- `evaluations/evidence/HUD-FY26-CA-Section8-pages-17-18.txt`
