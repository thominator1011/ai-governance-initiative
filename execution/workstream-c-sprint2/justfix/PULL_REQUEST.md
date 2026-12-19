# Pull request draft

Do not open this until Thomas approves.

Base: `main` at `a9146a0c387464d1855428b1b33809dec6011655` (2026-11-30, "New translations messages.po").
Patch: `0001-fix-coverage-date-and-high-rent.patch`
Suggested branch: `fix-coverage-date-and-high-rent`

JustFix, Inc. is a nonprofit. It is not a New York City agency. This pull request would change the screener at https://goodcausenyc.org. It would not change an HPD or DHCR system.

## Title

Fix Good Cause certificate date and high-rent threshold

## Body

Two coverage checks disagree with the current HPD page and the current DHCR chart.

The certificate cutoff is `new Date(2009, 1, 1)`, which is February 1, 2009 local time. The building API sends a date-only string (`2014-03-16` in the OpenAPI example), and `new Date("YYYY-MM-DD")` is UTC midnight. In America/New_York, a certificate dated 2009-01-15 is treated as covered and displayed as January 14, 2009. A certificate dated 2009-02-01 is also treated as covered, because the UTC parse falls on January 31 at 7:00 p.m. Eastern, which is still before the local February 1 cutoff. HPD says homes built on or after January 1, 2009 are exempt: https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page

The patch compares the `YYYY-MM-DD` calendar date with January 1, 2009, and formats that calendar date. A missing certificate stays covered. HPD also says Good Cause applies again 30 years after the certificate. No certificate issued on or after January 1, 2009 has reached that anniversary, so this patch does not add the 30-year return.

The studio high-rent cutoff is $6,193, and rent equal to the cutoff is not covered (`rent < cutoff`). DHCR's May 4, 2026 notice sets the New York City efficiency amount at 245% of fair market rent at $6,196, and the one- through four-bedroom amounts at $6,505, $7,130, $8,928, and $9,700:

https://hcr.ny.gov/system/files/documents/2026/07/gce-fact-sheet-05.04.26-update.pdf

Those four bedroom amounts already match the code. The efficiency fair-market rent in the notice is $2,529, and `2529 × 2.45` rounds to $6,196. The notice says a unit rented for more than 245% of fair market rent is not covered. HPD's wording is "greater than 245%." Rent equal to $6,196 stays covered.

The August 17, 2026 repost prints the same New York City rows. Its 245% header still says "Effective [Month, Day] 2026", and HPD still cites the May 4, 2026 update, so this change keeps that effective date and does not use a different dollar:

https://hcr.ny.gov/good-cause-eviction-law-notice-august-2026

The results sentence now says the monthly rent must not be more than the published amount, in the English catalog and the Spanish catalog.

Tests: `TZ=America/New_York node --experimental-strip-types --test --test-reporter spec tests/coverage-rules.test.ts`

```text
ℹ tests 5
ℹ pass 5
ℹ fail 0
```

Node v22.17.0. The same 5 tests passed in `Pacific/Kiritimati` and in `UTC`. This repository's `engines` field is still Node 20, which does not strip TypeScript, and there was no test runner to add the cases to.
