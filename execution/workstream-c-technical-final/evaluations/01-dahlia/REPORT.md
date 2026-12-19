# DAHLIA San Francisco Housing Portal — eligibility estimator

Evaluation date: 2026-12-19. Public pages and synthetic household cases only. No account was created. No application was submitted.

## Operator

DAHLIA is a project of the San Francisco Mayor's Office of Housing and Community Development (MOHCD), in partnership with San Francisco Digital Services and the Mayor's Office of Civic Innovation. The live site footer states: "DAHLIA: San Francisco Housing Portal is a project of the Mayor's Office of Housing and Community Development." The public repository `SFDigitalServices/sf-dahlia-web` describes DAHLIA as the affordable housing portal for the City and County of San Francisco, created by MOHCD.

This evaluation does not treat San Francisco Digital Services as the program owner.

## URLs

- Portal: https://housing.sfgov.org
- Rental eligibility estimator: https://housing.sfgov.org/eligibility-estimator/rental
- Sale eligibility estimator: https://housing.sfgov.org/eligibility-estimator/sale
- Official 2026 MOHCD AMI chart: https://www.sf.gov/find-your-area-median-income-ami-level and https://api.sf.gov/documents/56900/2026_AMI-IncomeLimits-HMFA.pdf
- Listing used for income-table comparison: https://housing.sfgov.org/listings/a0W7y00000LWcPREA1 (1515 South Van Ness - Casa Adelante) and https://housing.sfgov.org/listings/a0W7y00000LJEZREA5 (Turk and Eddy Apartments Waitlist)

## Decision tool

Yes. The rental estimator takes household size, optional children under 6, and gross household income, then labels rental listings as matched or not matched. The sale estimator uses the same input form. This is a computational listing-match / income-and-occupancy screen. It is not a final program determination. The estimator page says the portal will "highlight listings for which you may be eligible."

The sale estimator was opened and confirmed to exist. Synthetic cases below were run on the rental estimator.

## Official published figures used

MOHCD 2026 Maximum Income by Household Size, effective 2026-06-01, derived from HUD 2026 AMI published 2026-05-01:

| Household | 50% AMI | 51% AMI | 100% AMI |
| --- | --- | --- | --- |
| 1 person | $56,750 | $57,850 | $113,450 |
| 4 people | $81,050 | $82,650 | $162,100 |
| 9 people | $113,500 | $115,750 | $226,950 |

The live DAHLIA AMI API, queried with array parameters as the listing pages do, returned the same 2026 MOHCD amounts, including 50% / 1 person = $56,750 and 100% / 1 person = $113,450.

Casa Adelante listing page, observed 2026-12-19: 1 person income $1,456 to $4,820 per month. $4,820 × 12 = $57,840, which is the monthly display of the 51% / 1-person annual limit $57,850 ($57,850 / 12 = $4,820.83, shown as $4,820).

Turk and Eddy listing page: 1 person income $0 to $4,729 per month. 50% / 1-person annual limit $56,750 / 12 = $4,729.17, shown as $4,729.

## Synthetic cases

### Case A — UI

Inputs on https://housing.sfgov.org/eligibility-estimator/rental:

- Household size: 1 person
- Children under 6: not selected
- Household income: 50000
- Timeframe: per year

Output URL: https://housing.sfgov.org/listings/for-rent  
Page heading: "Showing matching units for rent" / "for 1 person at $50,000 per year"

Observed matches included:

- 1515 South Van Ness - Casa Adelante, labeled Matched
- Mosaica Senior Apartments, labeled Matched Senior Building
- Turk and Eddy Apartments Waitlist, labeled Matched Senior Building

$50,000 is below the Casa Adelante 1-person maximum of $57,850 and below the Turk and Eddy 1-person maximum of $56,750. The match labels are consistent with those published listing maxima. The estimator does not ask age. Senior buildings were labeled as senior buildings.

### Case B — UI

Inputs:

- Household size: 1 person
- Household income: 200000
- Timeframe: per year

Output: "NO MATCHES" and "Based on information you entered, you don't match any current listings for rent."

$200,000 is above the 2026 MOHCD 100% / 1-person figure of $113,450 and above the listing maxima inspected. The no-match result is consistent with those figures.

### Boundary checks against the public eligibility API

These API checks record production match flags. They are not a substitute for the two UI cases above.

Casa Adelante (`a0W7y00000LWcPREA1`), household size 1:

| Annual income | Does_Match | Official comparison |
| --- | --- | --- |
| $17,471 | False | Below listing minimum $1,456/month ($17,472/year) |
| $17,472 | True | At listing minimum |
| $57,850 | True | At 2026 MOHCD 51% / 1 person |
| $57,851 | False | $1 over 51% / 1 person |
| $200,000 | False | Far above listing maximum |

Turk and Eddy (`a0W7y00000LJEZREA5`), household size 1:

| Annual income | Does_Match | Official comparison |
| --- | --- | --- |
| $56,750 | True | At 2026 MOHCD 50% / 1 person |
| $56,751 | False | $1 over 50% / 1 person |

## Findings

No eligibility-calculation defect was demonstrated.

The rental estimator performed a listing match from household size and income. For the listings inspected, match cutoffs aligned with the listing income tables and with the 2026 MOHCD AMI chart.

Observations that are not treated as defects:

- The estimator asks only household size, children under 6, and income. It does not collect age, preference, or voucher status. Matched senior buildings were labeled "Matched Senior Building."
- The estimator describes results as listings for which the household "may be eligible."
- On 2026-12-19 the rental estimator banner said an account would be required starting January 4, while other DAHLIA pages said January 3. That is a UI date inconsistency. It is not an income-limit calculation error.
- A GET to `/api/v1/listings/ami` with scalar `chartType`, `percent`, and `year` returned HTTP 503. The same endpoint returned 2026 charts when those parameters were sent as arrays. Listing pages displayed income tables, so this was not shown to break the public estimator.

## Screenshots

- `evaluations/screenshots/dahlia-estimator-rental-start.png`
- `evaluations/screenshots/dahlia-estimator-form-filled.png`
- `evaluations/screenshots/dahlia-estimator-results-hh1-50k.png`
- `evaluations/screenshots/dahlia-estimator-results-hh1-200k-nomatch.png`

## Evidence files

- `evaluations/evidence/2026_AMI-IncomeLimits-HMFA.pdf`
- `evaluations/evidence/2026_AMI-IncomeLimits-HMFA.txt`
- `evaluations/evidence/dahlia-ami-2026-mohcd.json`
