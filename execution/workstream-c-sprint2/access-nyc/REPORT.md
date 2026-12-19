# ACCESS NYC Fair Fares screening — production check

December 18, 2026. No form was submitted. No account was created. The Python repository was not edited.

ACCESS NYC is maintained by the Mayor's Office for Economic Opportunity. The office contact form is https://www.nyc.gov/site/opportunity/about/contact-us.page. On December 18 the form asked for name, optional organization, email, and message, and it is protected by reCAPTCHA. The draft message is `CONTACT_MESSAGE.txt`. Do not submit it without approval.

## Published rule

The English program page https://access.nyc.gov/programs/fair-fares/, last updated December 2, 2026, lists 2026 income limits from $31,920 for one person through $111,440 for eight, and says: "For each additional person | +$11,360." A nine-person household at that rule is screened at $122,800. The same increment is on https://www.nyc.gov/site/fairfares/index.page.

The Spanish page https://access.nyc.gov/es/programs/fair-fares/ and the Traditional Chinese page https://access.nyc.gov/zh-hant/programs/fair-fares/, both marked updated December 2, 2026, still show the older table: $23,475 for one person, $81,225 for eight, and +$8,250 for each additional person.

## Live screener

https://access.nyc.gov/eligibility/ was opened on December 18, 2026. The household-size field is `Household.members`, with `min=1` and `max=8`. The label reads "Number of People (max. 8)." Setting the field to 9 makes it invalid. The browser message is "Value must be less than or equal to 8."

Two synthetic cases were completed. Both used age 30, ZIP 10001, head of household, yearly wages, no expenses, household resources $0, and housing "Prefer not to say." No name, address, or account was entered.

| Case | Household | Yearly wages | Fair Fares on the results page |
| --- | --- | --- | --- |
| At the one-person limit | 1 | $31,920 | Yes. Result URL included program code `S2R034`. |
| One dollar over | 1 | $31,921 | No. Result URL omitted `S2R034`. The page did not name Fair Fares. |

A nine-person case cannot be entered, so the published $122,800 limit cannot be tested on the live form.

## Rule file

`NYCOpportunity/ACCESS-NYC-Rules` `main` was last pushed 2026-12-03. `accessnyc/rules/S2R034.drl` matches household sizes 1 through 8 at the English 2026 dollars, using `<=`. It has no clause for more than eight members. A household of nine would not match even if the form accepted the size.

## Correction to request

1. Raise the screener's household-size maximum above 8, or state on the form that larger households should use another channel, and do not silently cap the household.
2. Extend `S2R034` so each person past eight adds $11,360, and a household at that amount still matches.
3. Replace the Spanish and Traditional Chinese income tables with the December 2, 2026 English figures, including +$11,360.

The earlier outside pull requests on this repository were closed without a merge. This request goes to the office contact form, not to GitHub.
