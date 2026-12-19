# ACCESS NYC — Fair Fares household size past eight

2026-12-18. Read only. The Python repository was not patched. No pull request, issue, or email was opened.

## Confirmed

The City's current Fair Fares page adds $11,360 for each person past eight. The live Drools rule does not. The Python replatform does not either, and its sizes 1–8 are still the older dollar table.

The old path `https://www.nyc.gov/site/fairfares/eligibility/eligibility.page` returned 404. The guidelines are on `https://www.nyc.gov/site/fairfares/index.page`, fetched 2026-12-18. The checker prints:

| Persons | Max income |
| --- | --- |
| 1 | $31,920 |
| 2 | $43,280 |
| 3 | $54,640 |
| 4 | $66,000 |
| 5 | $77,360 |
| 6 | $88,720 |
| 7 | $100,080 |
| 8 | $111,440 |

The note under "Income Guidelines for 2026" says: for each additional household member beyond eight, $11,360 must be added to the 200% FPL income limit. The step from 1 to 8 on that table is $11,360 each time. A nine-person household at the published rule would be screened at $122,800.

`NYCOpportunity/ACCESS-NYC-Rules` `main` is `a406f5e4de85fc93b529c59ccab75fd51b728218`, 2026-12-03, "Merge pull request #27". The repo describes these Drools rules as governing https://access.nyc.gov/eligibility. `accessnyc/rules/S2R034.drl` is commented "FairFares Rule". It matches only `Household(members == 1)` through `members == 8`, at 31920, 43280, 54640, 66000, 77360, 88720, 100080, and 111440. Those eight dollars match the City page. There is no clause for `members` greater than 8, and no rule file in the tree contains 11360. A household of nine does not match `s2_r034` at any income, including zero.

Pull request #27, "1.49 Fair Fares, SCRIE, DRIE income updates", was opened and merged on 2026-12-03 by `JoyLan823`, association `CONTRIBUTOR`, merged by `JoyLan823`. That is the maintainer release that wrote the eight City dollars and left the increment out. It is not an outside contribution.

`NYCOpportunity/benefits-screening-rules` `main`, file `src/rules/thresholds.yaml`, `S2R034.by_size` is still 23940, 32460, 40980, 49500, 58020, 66540, 75060, 83580. Those are three-quarters of the City's eight figures. `src/rules/thresholds.py` `income_at_or_below` uses `limits_for(program).get(household_size)` and returns false when the size is missing. Sizes stop at 8, so a nine-person household is ineligible in this engine as well. The `prod` branch last commit is `c133aa036e`, 2025-07-02. This file was read and not edited.

## Channel

There is a resident contact path, and there is not a demonstrated code-review path.

The Fair Fares contact page, `https://www.nyc.gov/site/fairfares/contact-us/contact-us.page`, tells applicants to call 311, email DSS/HRA, or go to a Fair Fares office. The "email DSS/HRA" link is `https://www.nyc.gov/assets/home/mail/html/mailhra.html`, which redirects to `https://www.nyc.gov/site/hra/about/email-the-commissioner.page` (HTTP 200). nyc.gov also has a website-feedback form at `/main/forms/website-feedback`. Those are applicant and website channels.

On the rules repo: issues are enabled, there is no license file, and there is no `CONTRIBUTING` file. Five issues from `MaxGhenis` are still open and untouched since 2026-05-09 and 2026-05-10 (#14, #16, #17, #19, #20). His pull requests #15 and #18, association `NONE`, were closed on 2026-07-06 without a merge. NYC Opportunity's open-source page invites questions on the GitHub projects and points contributors to job postings. The Screening API docs have a Feedback and Support item whose body is filled in by the browser; the address `products@nycopportunity.nyc.gov` appears as the title attribute of the NYC Opportunity logo link, not as a written instruction to send rule corrections.

A pull request against either rules repo would repeat a path that closed the last outside accuracy patches. The increment is real. This pass does not treat it as a fast-track contribution.
