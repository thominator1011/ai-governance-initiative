# Draft pull request (not opened)

Repository: https://github.com/PolicyEngine/policyengine-us
Base: `origin/main` at `01c38f1f698491ee037f653eccea1290773c29fd`, fetched 2026-12-19.
Patch: `0001-exclude-undocumented-and-tps-from-capi.patch`
Issue: https://github.com/PolicyEngine/policyengine-us/issues/10482

PolicyEngine is a nonprofit. This changes its model. It does not change a CDSS system.

Do not combine this with #9176 or #11791.

## Title

Exclude undocumented immigrants and TPS holders from California CAPI

## Body

Fixes #10482

California CAPI requires an immigration status that met the SSI/SSP rules in effect on August 21, 1996, or a listed PRUCOL category. WIC 18938(a)(1); MPP 49-020.11–.12 and 49-005.

The model currently treats every aged, blind, or disabled noncitizen who is not an SSI qualified noncitizen as CAPI-eligible. That includes undocumented immigrants and TPS holders. 8 USC 1254a(f)(1) says a person granted TPS shall not be considered permanently residing under color of law. TPS is not on the MPP 49-005 PRUCOL list.

This change excludes only undocumented status and TPS. DACA remains eligible because MPP 49-005 lists deferred action as PRUCOL. A permanent resident without 40 SSI quarters remains eligible. A refugee remains outside CAPI because SSI treats that status as qualified.

axiom: needed

### Reproduction on `01c38f1f`

A 70-year-old disabled California resident with no other income, 2025:

| Status | Unpatched CAPI | Patched CAPI |
| --- | --- | --- |
| Undocumented | 14,483.28 | 0 |
| TPS | 14,483.28 | 0 |
| DACA | 14,483.28 | 14,483.28 |
| Permanent resident, 0 quarters | 14,483.28 | 14,483.28 |
| Permanent resident, 39 quarters | 14,483.28 | 14,483.28 |
| Refugee | 0 | 0 |

### Test plan

- [x] All 10 CAPI YAML files plus `ca_state_supplement_person.yaml`: 132 passed after the change.
- [x] DACA, permanent-resident, refugee, and COFA cases confirm the undocumented and TPS exclusions do not remove those other statuses.

### Remaining limitations

Sponsor deeming and the post-1996 basic versus extended CAPI entry-date rules are not in this change. PolicyEngine's SSI qualified-status list does not include COFA residents, T status, or qualified battered noncitizens, so those statuses remain CAPI-eligible in the model. A person coded undocumented cannot also carry a separate PRUCOL flag. Other PRUCOL categories are not modeled as separate statuses.
