# Approval queue — Sprint 2

December 18, 2026. Nothing below has been emailed, posted, or opened. A yes on one row does not approve another. Thomas's name on a public email, and the GitHub account named in a `CONTRIBUTORS.md` line, are his to confirm.

## Approve now

| Item | What a yes authorizes | Evidence | Likely external result |
| --- | --- | --- | --- |
| PolicyEngine #9176 | Open one pull request from `policyengine-9176/0001-ca-mce-published-gross-standard.patch` and `PULL_REQUEST.md`, on a branch of `origin/main` `274ee88f83`. | 76 YAML tests passed on that base. The issue's household is now categorically eligible and the model computes a $24 SNAP benefit for that sparse situation. | A maintainer review. No date is promised. The January 2025 figure is the published $3,408. |
| PolicyEngine #11791 | Open a second pull request, alone, from `policyengine-11791/`. Do not combine it with #9176 or #11038. | The CAPI household stays in a size-4 unit. The grant moves from $10,992 to the $16,992 MAP. Three tests passed. | A separate maintainer review. |
| Riverside email | Send `municipal/EMAIL_RIVERSIDE.txt` to ppitchford@riversideca.gov. | Rivy cited the 2020 COVID eviction moratorium as the current step. The city's orders page says that local order was replaced on August 31, 2020. | A staff reply. Not a measured accuracy rate. |
| Salinas email | Send `municipal/EMAIL_SALINAS.txt` to sophia.rome@salinas.gov. | Keeps the earlier contact and weekend-hours findings. Adds the missing state cap, which the city's FAQ already states and Sali said it could not find. | A staff reply during the pilot. |
| San José email | Send `municipal/EMAIL_SAN_JOSE.txt` to digitalprivacy@sanjoseca.gov. | Ask SJ matched the city ordinance on two wordings and omitted Civil Code 1947.12 for units outside it. | A staff reply. Weaker than Riverside, because the city rule itself was right. |
| GovAI letter | Send `govai/LETTER.txt` to info@govaicoalition.org, with digitalprivacy@sanjoseca.gov if you want the city inbox as well. Attach only `PROPOSED_FIGURE4.txt`. | The September 29, 2026 handbook still uses an unexplained accuracy percent. The three probes are the examples. | A reply, or silence during the site move. |
| HPU inquiry | Send `hpu/LETTER.txt` to ucla@capolicylab.org. Attach the existing card only. | The address is the published Los Angeles lab mailbox. The letter asks whether the talking points exist. It does not say they are missing. | A reply from the lab. Not a county adoption. |
| Dioptra comment | Post `dioptra/DESIGN_COMMENT.md` on issue #1497. Do not open the patch as a pull request in the same step. | The 20-versus-30 failure and the shared-class `isinstance` constraint. | A maintainer answer on which design they want. Open outside pull requests on this repo have been waiting since November. |

## Hold

| Item | Why it waits |
| --- | --- |
| Dioptra pull request | Post the comment first. `CONTRIBUTORS.md` has to name the GitHub account or the project says it cannot accept the change. |
| LAHD procurement mail | Hold through January 12, 2026. Do not write lahd.contractsprocurement@lacity.org. |
| Neighborhood-council mail | Six unsent drafts are in `councils/EMAILS/`. Attach `councils/MODEL_RESOLUTION.txt` only. Sawtelle's January 6 item has to be set before January 3. North Westwood's July 1, 2026 bylaws still limit a written proposal to a stakeholder. The draft asks the president to place a February 3 item and does not claim that status. Westwood's January 13 date is not posted. Venice, Del Rey, and Central Hollywood have posted January dates and copied mailboxes. Central Hollywood's meeting is a legislative committee. Do not email Mar Vista, Palms, South Robertson, East Hollywood, Mid-City, LANCC, or WRAC. |
| JustFix pull request | Both defects are confirmed and 5 regression tests passed, including under UTC and Pacific/Kiritimati. JustFix is a nonprofit, not a city agency. No outside merge in the last year, so a review depends on a member. A yes opens `justfix/PULL_REQUEST.md`. |
| Atlanta Fed email | The age-60 defect matches 7 CFR 271.2 in the packet, and the packet's R script passed after the change. The only address found is `cliff@atl.frb.org` in the README. The Atlanta Fed page linked from the README returned 404. Do not open a pull request on that record. |
| CQL #415 pull request | The packet says 11 message tests passed and the issue is unclaimed. Not re-run here. The repository is not a CMS, ONC, or HL7 property. #414 and #2014 have no patch. |
| ACCESS NYC | The nine-person Fair Fares gap is real in the live Drools rules. Outside accuracy pull requests were closed without merge. The Python tree was not edited. |
| Laurel | One answer matched the city's rent-limits page. No email. |
| CHIP and other Citibot cities | Not opened. |

## Drop for this sprint

| Item | Why |
| --- | --- |
| Fast-track search | No repository met all three tests: a substantive outside merge in about 21 days, a government decision system, and an unclaimed defect. The notes are in `fast-track/CANDIDATES.md`. |
| Organ-allocation simulator | No decision-model defect found. It is not HHS/OASim. |
| Hack for LA and City of Los Angeles repos | The live TDM calculator is real. Recent merges are members and dependency bots. No unclaimed calculation defect was isolated. |
