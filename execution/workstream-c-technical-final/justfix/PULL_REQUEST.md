# Pull request draft

Do not open this until Thomas approves.

Base: `main` at `a9146a0c387464d1855428b1b33809dec6011655`.
Patch: `0001-fix-coverage-date-and-high-rent.patch`

JustFix, Inc. is a nonprofit. It is not a New York City agency. This pull request would change the screener at https://goodcausenyc.org. It would not change an HPD or DHCR system.

## Title

Fix Good Cause certificate date and high-rent threshold

## Body

Two coverage checks disagree with the current HPD page and the current DHCR chart.

The certificate cutoff is `new Date(2009, 1, 1)`, which is February 1, 2009 local time. The building API sends a date-only string, and `new Date("YYYY-MM-DD")` is UTC midnight. In America/New_York, a certificate dated 2009-01-15 is treated as covered and displayed as January 14, 2009. A certificate dated 2009-02-01 is also treated as covered, because the UTC parse falls on January 31 at 7:00 p.m. Eastern. HPD says homes built on or after January 1, 2009 are not covered: https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page

The patch compares the `YYYY-MM-DD` calendar date with January 1, 2009, and formats that calendar date. A missing certificate stays covered. The 30-year return to coverage is not in this patch. No certificate issued on or after January 1, 2009 has reached that anniversary.

The studio high-rent cutoff is $6,193, and rent equal to the cutoff is not covered (`rent < cutoff`). DHCR's May 4, 2026 notice sets the New York City efficiency amount at 245% of fair market rent at $6,196, and the one- through four-bedroom amounts at $6,505, $7,130, $8,928, and $9,700:

https://hcr.ny.gov/system/files/documents/2026/07/gce-fact-sheet-05.04.26-update.pdf

Those four bedroom amounts already match the code. HPD's wording is "greater than 245%." DHCR's wording is "more than 245%." Rent equal to $6,196 stays covered.

Tests: `TZ=America/New_York node --experimental-strip-types --test tests/coverage-rules.test.ts` — 5 passed. The same 5 tests passed in UTC and Pacific/Kiritimati. Node v22.17.0.
