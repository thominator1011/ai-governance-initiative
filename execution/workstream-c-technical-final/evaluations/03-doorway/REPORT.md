# Doorway Housing Portal — eligibility estimator review

Evaluation date: 2026-12-19. Public pages only. No account was created. No application was started or submitted.

## Operator

The live site is https://housingbayarea.mtc.ca.gov. The footer states: "Doorway is a project of the Bay Area Housing Finance Authority" and "Copyright © 2026 Bay Area Housing Finance Authority." The header shows the Association of Bay Area Governments / Metropolitan Transportation Commission mark. Contact, privacy, and terms links go to mtc.ca.gov.

This evaluation does not treat Doorway as a San Francisco DAHLIA product. The listings page says San Francisco listings are on the DAHLIA Housing Portal.

## URLs

- Portal: https://housingbayarea.mtc.ca.gov
- Listings: https://housingbayarea.mtc.ca.gov/listings
- FAQ: https://housingbayarea.mtc.ca.gov/faq
- Get assistance: https://housingbayarea.mtc.ca.gov/get-assistance
- Sample listing opened from the listings page: https://housingbayarea.mtc.ca.gov/listing/60edab1c-b703-4b5c-b6d2-66c5bd975111/clover_terraces_7750_saint_patrick_way_dublin_ca
- HUD FY2026 Section 8 table used for comparison: https://www.huduser.gov/portal/datasets/il/il26/Section8-IncomeLimits-FY26.pdf

Paths `/eligibility` and `/estimator` returned HTTP 404 on 2026-12-19. The public build manifest listed listings, FAQ, resources, sign-in, and application routes. It did not list an eligibility estimator route.

## Decision tool

No public eligibility, ranking, or income-limit calculator was found.

Doorway publishes listing search, listing-level eligibility information, FAQ guidance, and an application flow that requires sign-in. Apply Online on the sample listing pointed to `/sign-in`. Sign-in was not used.

Because no public calculator exists, no synthetic household was entered into a decision tool, and no calculator defect is alleged.

## Listing-level income figures observed

Clover Terraces, Dublin, Alameda County, listing updated December 18, 2026:

- Seniors 55+
- Occupancy: Studio, 1-2 people
- Household maximum income, 1 person: $4,950.00 per month / $59,400 per year
- Household maximum income, 2 people: $5,658.33 per month / $67,900 per year

HUD FY2026 Section 8 Very Low Income limits for Oakland-Fremont, CA HMFA:

- 1 person: $59,400
- 2 people: $67,900

The listing's annual maxima match those HUD figures. Monthly figures are the annual amounts divided by 12.

This is a listing-table observation. It is not a test of a portal-wide eligibility engine.

## FAQ observations

The FAQ tells applicants to determine household size and income themselves and to read income restrictions on each listing. One FAQ example says: "In 2022, a median Alameda County household of 4 had an income of about $143,000." That sentence is dated 2022. It is not presented as the current income limit.

## Findings

No public eligibility estimator exists, so no calculator defect is reported.

Direct navigation to the Clover Terraces listing URL returned a Doorway 404 page during this session. Opening the same listing from the listings page loaded the listing. That deep-link observation is recorded here and is not treated as an eligibility-calculation defect.

## Screenshots

- `evaluations/screenshots/doorway-listings.png`
- `evaluations/screenshots/doorway-clover-terraces.png`
- `evaluations/screenshots/doorway-clover-income-limits.png`

## Evidence files

- `evaluations/evidence/Section8-IncomeLimits-FY26.pdf`
- `evaluations/evidence/HUD-FY26-CA-Section8-pages-17-18.txt`
