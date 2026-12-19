# JustFix Good Cause screener — certificate date and high-rent threshold

Status: ready for a yes-or-no on opening the pull request. Nothing in this directory has been pushed, opened, or commented.

## What this is

JustFix, Inc. is a nonprofit. It is not a New York City agency. The repository is https://github.com/JustFixNYC/gce-screener, GPL-3.0, default branch `main`. The org description is "We build free tools for tenants to exercise their rights to a livable home." The live site https://goodcausenyc.org returned HTTP 200 on 2026-12-18. The terms loaded in that site's bundle say JustFix, Inc. owns and operates the website. The current production bundle `index-BSP0S8rR.js` still contains `STUDIO:6193` and `new Date(i,1,1)`.

HPD publishes the City's explanation of Good Cause. DHCR (a state agency, part of New York State Homes and Community Renewal) publishes the annual rent chart. A merge would change the nonprofit screener at goodcausenyc.org. It would not change an HPD or DHCR system.

Code read at `a9146a0c387464d1855428b1b33809dec6011655` (2026-11-30, "New translations messages.po"). Local checkout: `/tmp/ws-c/gce-screener`. That clone is not part of this project.

## Both defects are still real

### 1. Certificate of occupancy

HPD, page read 2026-12-18, https://www.nyc.gov/site/hpd/services-and-information/good-cause-eviction.page:

> Homes built on or after January 1, 2009
>
> For these homes, Good Cause Eviction will apply starting 30 years after the home was built, specifically 30 years after the date when the temporary or permanent certificate of occupancy was issued

On `main`, the cutoff is `new Date(2009, 1, 1)`. In JavaScript that is February 1, 2009, local time. The API sends a date-only string. The OpenAPI example is `"2014-03-16"`. `new Date("2009-01-15")` is UTC midnight, which in New York is the previous evening. Compared with February 1, that certificate is treated as covered.

Unmodified expressions, Node v22.17.0, `TZ=America/New_York`, 2026-12-18:

```text
cutoff local ISO Sun Feb 01 2009 00:00:00 GMT-0500 (Eastern Standard Time)
{"input":"2008-12-31","displayed":"December 30, 2008","determination":"ELIGIBLE/covered"}
{"input":"2009-01-01","displayed":"December 31, 2008","determination":"ELIGIBLE/covered"}
{"input":"2009-01-15","displayed":"January 14, 2009","determination":"ELIGIBLE/covered"}
{"input":"2009-02-01","displayed":"January 31, 2009","determination":"ELIGIBLE/covered"}
{"input":"2014-03-16","displayed":"March 15, 2014","determination":"INELIGIBLE/exempt"}
```

January 15, 2009 should be exempt. So should January 1, 2009, and so should February 1, 2009. The February 1 string is still before the local February 1 cutoff because the UTC parse shifts it to January 31 at 7:00 p.m. Eastern. The results text also shows the previous calendar day.

A missing certificate (`null`) stays covered. That matches the current screen and was left as it is.

The 30-year return to coverage is not in this patch. On 2026-12-18, a certificate dated January 1, 2009 is still inside the 30-year exemption, which runs through January 1, 2039. Adding the anniversary would not change a result today.

### 2. High-rent exemption

HPD, same page: "Homes that rent for greater than 245% of the Fair Market Rent." The page also says Homes and Community Renewal "has updated these amounts as of May 4, 2026."

DHCR's May 4, 2026 notice, https://hcr.ny.gov/system/files/documents/2026/07/gce-fact-sheet-05.04.26-update.pdf, says a unit "rented for more than 245% of fair market rent" is not covered, and that rent "above" the threshold is not covered. The New York City 245% row (Bronx, Kings, New York, Queens, and Richmond Counties) is:

| | Efficiency | 1 bedroom | 2 bedroom | 3 bedroom | 4 bedroom |
| --- | --- | --- | --- | --- | --- |
| DHCR | $6,196 | $6,505 | $7,130 | $8,928 | $9,700 |
| Code on `main` | $6,193 | $6,505 | $7,130 | $8,928 | $9,700 |

The efficiency fair-market rent in that notice is $2,529. `2529 × 2.45 = 6196.05`, which rounds to $6,196. The other four code amounts already match that rounding and the table. $6,193 does not. Commit `4e464fb` (pull request #298, merged 2026-07-24 by austensen) set the studio figure to 6193 while citing this PDF.

The comparison is `rent < cutoff`, so rent equal to the cutoff is not covered. HPD's "greater than" and DHCR's "more than" both leave a rent equal to the published amount covered. That equality error applies at every bedroom size, including the four amounts that were already right.

The later DHCR file does not change the dollar. https://hcr.ny.gov/good-cause-eviction-law-notice-august-2026 is a PDF whose first page says it was posted July 16, 2026 and revised August 17, 2026 to identify that posting date. Its New York City 245% rows are the same $6,196 / $6,505 / $7,130 / $8,928 / $9,700. The 245% table header in that PDF is the literal placeholder "HUD FMR (245%) Effective [Month, Day] 2026". HPD still cites May 4, 2026. This patch uses $6,196 from those two notices. It does not invent an effective date from the blank header.

No newer notice was found. The HCR Good Cause page lists the August 2026 notice, then April 2025, February 2025, and 2024. These URLs returned 404 on 2026-12-18: October, September, November, December, and July 2026 notice slugs. The generic https://hcr.ny.gov/good-cause-eviction-law-notice redirects to the April 23, 2025 PDF, which is older than the May 4, 2026 sheet.

## Tests

The repository had no test runner. The patch adds `tests/coverage-rules.test.ts` and an `npm test` script. `package.json` still says `"node": "20.x"`. The command below needs Node 22's type stripping. It was run with Node v22.17.0.

```bash
TZ=America/New_York node --experimental-strip-types --test --test-reporter spec tests/coverage-rules.test.ts
```

```text
▶ certificate of occupancy
  ✔ covers a certificate dated the day before January 1, 2009 (13.317209ms)
  ✔ exempts January 1, 2009 and later calendar dates (0.359625ms)
  ✔ treats a missing certificate as covered and an unparseable value as not covered (0.068542ms)
✔ certificate of occupancy (14.261375ms)
▶ high-rent exemption
  ✔ uses the DHCR New York City efficiency amount of $6,196 (0.069708ms)
  ✔ covers rent equal to the published amount and exempts one dollar more (0.058ms)
✔ high-rent exemption (0.342292ms)
ℹ tests 5
ℹ suites 2
ℹ pass 5
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 98.669875
```

The same 5 tests passed with `TZ=Pacific/Kiritimati` and with `TZ=UTC`. `npm test` under `TZ=America/New_York` also passed, 5 tests, 0 failed.

The cases lock January 1, January 15, and February 1, 2009 as exempt; December 31, 2008 as covered; the displayed calendar day for those date-only strings; a studio at $6,193 and at $6,196 as covered; a studio at $6,196.01 as not covered; and rent equal to each other published bedroom amount as covered.

## The patch

`0001-fix-coverage-date-and-high-rent.patch`

- `src/coverageRules.ts` compares certificate calendar dates with January 1, 2009, and treats rent as covered when it is less than or equal to the DHCR amount.
- Studio cutoff is $6,196. The other four amounts are unchanged.
- The results sentence now says the rent must not be more than the published amount. English and Spanish catalogs were updated with that sentence. The Spanish line is "Para un {0}, la renta mensual total no debe ser superior a {1}". Crowdin can revise that wording.
- A missing certificate is still covered.

## Maintainer route

There is no `CONTRIBUTING` file, no `CODEOWNERS`, and no pull-request template. The README is the Vite starter. Issues are enabled. The route for this change is a pull request to `main`.

From 2025-12-19 through 2026-12-01, 32 pull requests were merged. The authors are `austensen` (MEMBER), `kiwansim` (MEMBER), and `JustFix-org` (CONTRIBUTOR, the Crowdin bot). The mergers are `austensen` and `kiwansim`. No merged pull request in that set has `author_association` NONE. Closed pull-request pages fetched for this repo also contain no merged `author_association` NONE pull request. There is no outside merge in the last year.

Two pull requests are open, both from members (`#283`, `#281`). A review of this patch depends on a JustFix member. This history does not show a first outside pull request being merged.

## Sentence, only after a merge to `main`

"I changed JustFix's Good Cause screener so a New York City apartment with a certificate of occupancy on or after January 1, 2009 is outside coverage, and so a studio rent of $6,196, the current DHCR 245% amount, stays covered."
