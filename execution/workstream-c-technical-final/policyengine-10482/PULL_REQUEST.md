# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `db03f11e0d`, fetched 2026-12-19.
Patch: `0001-exclude-undocumented-and-tps-from-capi.patch`
Issue: https://github.com/PolicyEngine/policyengine-us/issues/10482

PolicyEngine is a nonprofit. This changes its model. It does not change a CDSS system.

Do not combine this with #9176 or #11791.

## Title

Exclude undocumented immigrants and TPS holders from California CAPI

## Body

### Summary

- California CAPI requires an immigration status that met the SSI/SSP rules in effect on August 21, 1996, or a listed PRUCOL category. WIC 18938(a)(1); MPP 49-020.11–.12 and 49-005.
- The model currently treats every aged, blind, or disabled noncitizen who is not an SSI qualified noncitizen as CAPI-eligible. That includes undocumented immigrants and TPS holders.
- 8 USC 1254a(f)(1) says a person granted TPS shall not be considered permanently residing under color of law. TPS is not on the MPP 49-005 PRUCOL list.
- DACA remains eligible. MPP 49-005 lists a noncitizen in deferred action status as PRUCOL.
- A permanent resident without 40 SSI quarters remains eligible.

### Reproduction on `db03f11e0d`

A 70-year-old disabled California resident with no other income, 2025:

| Status | Unpatched CAPI-eligible | Unpatched annual CAPI | Patched CAPI |
| --- | --- | --- | --- |
| Undocumented | true | 14,483.28 | 0 |
| TPS | true | 14,483.28 | 0 |
| DACA | true | 14,483.28 | 14,483.28 |
| Permanent resident, 0 quarters | true | 14,483.28 | 14,483.28 |

### Test plan

- [x] CAPI eligibility, payment, countable-income, and resource YAML files: 87 passed after the change, including new undocumented, TPS, and DACA cases.
- [x] California state supplement person and household files passed after two mixed-couple cases were moved from an undocumented spouse to a permanent resident with 39 quarters.
- [x] San Francisco CAAP, Orange County General Relief, San Bernardino General Relief, SNAP state cash assistance, and SPM benefits files listed in the run passed.

Fixes #10482

### Remaining limitations

Sponsor deeming and the basic versus extended CAPI entry-date rules in WIC 18938(a)(2)–(3) are not in this change. Other immigration statuses that are neither SSI-qualified nor on the 1996/PRUCOL lists were not reclassified here.
