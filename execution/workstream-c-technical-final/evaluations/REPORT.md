# Public housing eligibility estimators — technical evaluation

Date: 2026-12-19. Public pages and synthetic cases only. No accounts, applications, emails, comments, or GitHub issues were created.

Independent rechecks of DAHLIA, the LA County calculator, Seattle CiviForm, Pacifica Municode, and the JustFix sources are in `INDEPENDENT_QC.md`.

## 1. San Francisco DAHLIA

- Operator: San Francisco Mayor's Office of Housing and Community Development, with San Francisco Digital Services and the Mayor's Office of Civic Innovation. City and County of San Francisco.
- URL: https://housing.sfgov.org
- Decision tool: Yes. Rental estimator at https://housing.sfgov.org/eligibility-estimator/rental. Sale estimator at https://housing.sfgov.org/eligibility-estimator/sale.
- Defects found: none demonstrated.
- Evidence: UI cases for 1 person at $50,000/year and $200,000/year; listing income tables; 2026 MOHCD AMI chart; DAHLIA AMI API.
- Report: `evaluations/01-dahlia/REPORT.md`

## 2. LA County Housing Resource Center

- Operator: Los Angeles County Development Authority manages Housing.LACounty.gov. Emphasys Software maintains the site. Partners named on the About page include the County of Los Angeles, City of Pasadena, and City of Los Angeles Housing Department.
- URL: https://housing.lacounty.gov
- Decision tool: Yes. "What Can I Afford?" calculator at https://www.myhousingsearch.com/dbh/MFICalculator.html?ch=LAC&region_id=32066. It computes a 30% rent ceiling and displays HUD income limits. It is not a listing-level eligibility determination.
- Defects found: yes. Several figures labeled as HUD income limits differ by $50 from HUD FY2026 Section 8 limits for Los Angeles-Long Beach-Glendale, CA HMFA. Example: 1-person Very Low Income Limit displayed as $58,350; HUD published $58,300.
- Evidence: UI/public calculator results for household sizes 1 and 4, plus household sizes 1-8; HUD FY2026 PDF.
- Report: `evaluations/02-la-county-hrc/REPORT.md`
- Unsent draft: `evaluations/02-la-county-hrc/DRAFT-NOT-SENT.md`

## 3. Doorway Housing Portal

- Operator: Bay Area Housing Finance Authority. Site branding also shows ABAG / MTC.
- URL: https://housingbayarea.mtc.ca.gov
- Decision tool: No public eligibility estimator or income-limit calculator found.
- Defects found: none alleged. No calculator exists to test.
- Evidence: homepage, listings, FAQ, and one listing income table that matched HUD FY2026 Oakland-Fremont very-low limits.
- Report: `evaluations/03-doorway/REPORT.md`

## Method notes

Testing stayed on public pages. Calculator submissions used GET or ordinary form use with synthetic incomes. HUD and MOHCD figures were taken from official published tables dated 2026. UI observations are distinguished from API match flags in the system reports.
