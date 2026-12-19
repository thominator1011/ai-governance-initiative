# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `db03f11e0d`. Apply this diff on its own branch. Do not combine it with #9176.

Patch: `0001-exclude-capi-recipient-from-calworks.patch`
Issue: https://github.com/PolicyEngine/policyengine-us/issues/11791

This draft is not fully verified. State MPP 82-832.1(d) does not name CAPI. County manuals do.

## Title

Leave a CAPI recipient out of the CalWORKs assistance unit and grant

## Body

### Summary

- MPP 44-133.21, in the official EAS manual at https://cdss.ca.gov/ord/entres/getinfo/pdf/10EAS.pdf, excludes a CAPI recipient's aid payment and income from the assistance unit's income and grant.
- MPP 82-832.1(d), in https://cdss.ca.gov/ord/entres/getinfo/pdf/23EAS.pdf, removes SSI/SSP recipients from the unit and does not list CAPI.
- Santa Clara County's CalWORKs handbook, citing 44-133.2, says a CAPI recipient is not an AU or Non-AU member, and its examples remove the person from the unit and recompute MAP.
- This change drops a person with `ca_capi_person > 0` from the assistance unit and leaves that person's earned, disability-based unearned, and other unearned income out of the grant.

### Household

Region 1, 2025. The elder is 70, a lawful permanent resident, with 39 Social Security quarters, so the model finds CAPI and does not find SSI or the state supplement. Social Security retirement is $6,000 a year. The other three people are citizens.

Before the change, the elder stayed in a size-4 unit, the $6,000 was counted, and the grant was $10,992. After the change, the elder is out of the unit, the unit size is 3, other unearned income is 0, and the grant is the Region 1 three-person MAP of $14,100.

The earlier draft kept the elder in the unit and paid the four-person MAP of $16,992. That composition is not what the county handbook describes.

### Remaining limitation

Issue #11791 asked to keep the CAPI recipient in the unit unless another rule removes them. The state exclusion list does not name CAPI. The county reading does. A reviewer should confirm which composition PolicyEngine should model before this is opened.

### Test plan

- [x] 22 YAML tests passed on `db03f11e0d` with this change, including the new CAPI cases, the assistance-unit membership file, other unearned income, and the CalWORKs integration file.

Fixes #11791
