# Pull request draft

Do not open this until Thomas approves.

Base: `main` at `a9146a0c387464d1855428b1b33809dec6011655`.
Patch: `0001-fix-coverage-date-and-high-rent.patch`

JustFix, Inc. is a nonprofit. It is not a New York City agency. This pull request would change the screener at https://goodcausenyc.org. It would not change an HPD or DHCR system.

The repository has no CONTRIBUTING file. `package.json` engines.node is `20.x`. The only CI workflow is a monthly dead-link check.

## Title

Fix Good Cause certificate date and high-rent threshold

## Body

Two coverage checks disagree with New York Real Property Law §214, the current HPD page, and the current DHCR chart.

The certificate cutoff is `new Date(2009, 1, 1)`, which is February 1, 2009 local time. The building API sends a date-only string, and `new Date("YYYY-MM-DD")` is UTC midnight. In America/New_York, a certificate dated 2009-01-15 is treated as covered and displayed as January 14, 2009. A certificate dated 2009-02-01 is also treated as covered, because the UTC parse falls on January 31 at 7:00 p.m. Eastern. Real Property Law §214(8) exempts a housing accommodation for which a temporary or permanent certificate of occupancy was issued on or after January 1, 2009, for thirty years: https://www.nysenate.gov/legislation/laws/RPP/214. HPD says homes built on or after January 1, 2009 are not covered: https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page

The patch compares the `YYYY-MM-DD` calendar date with January 1, 2009, and formats that calendar date. A missing certificate currently stays covered on this individual certificate check. That is the existing behavior of that check. It is not a determination of overall legal coverage. The 30-year return to coverage is not in this patch. No certificate issued on or after January 1, 2009 has reached that anniversary.

The studio high-rent cutoff is $6,193, and rent equal to the cutoff is not covered (`rent < cutoff`). Real Property Law §214(15) exempts a unit where the monthly rent is greater than 245 percent of fair market rent: https://www.nysenate.gov/legislation/laws/RPP/214. DHCR's August 2026 notice, which restates the May 4, 2026 chart, sets the New York City efficiency amount at 245% of fair market rent at $6,196, and the one- through four-bedroom amounts at $6,505, $7,130, $8,928, and $9,700:

https://hcr.ny.gov/system/files/documents/2026/08/gce-fact-sheet-august-2026.pdf

Those four bedroom amounts already match the code. HPD's wording is "greater than 245%." DHCR's wording is "more than 245%." The patch removes the high-rent exemption when rent equals the published amount. Rent equal to $6,196 stays covered on this high-rent check. That change does not determine overall legal coverage. The original reminder that these DHCR thresholds need to be updated annually is retained.

Tests: `TZ=America/New_York npm test` on Node 20.19.6 — all assertions passed. The same tests passed in UTC and Pacific/Kiritimati, and on Node 22.17.0. Node 20 cannot run `--experimental-strip-types`, so the test runner transpiles the TypeScript helpers with the repository's TypeScript dependency.
