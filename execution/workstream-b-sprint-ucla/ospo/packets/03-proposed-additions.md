# Proposed catalog additions

All seven records are **unreviewed candidates**. They are third-party resources that currently load. They are not adopted modules.

JSON files: `packets/proposed-json/`  
Diffs: `packets/diffs/`

Each URL returned HTTP 200 on 2026-12-22 with a GET request.

## Recommended first PR, if a maintainer wants catalog candidates

Keep the first PR small. The three GitHub Skills labs match the shape of records already added in December.

| Candidate | Gap | Why it fits | Limits |
|---|---|---|---|
| [GitHub Skills: Introduction to Secret Scanning](https://github.com/skills/introduction-to-secret-scanning) | Security response | Hands-on lab, MIT, &lt;15 min, GitHub account. Find secrets, enable scanning and push protection. | Does not teach rotating a leaked credential. |
| [GitHub Skills: Introduction to CodeQL](https://github.com/skills/introduction-to-codeql) | Security response | Hands-on alert review, MIT, &lt;30 min. Audience includes maintainers. | Not dependency-advisory or SBOM practice. |
| [GitHub Skills: Introduction to Repository Management](https://github.com/skills/introduction-to-repository-management) | Governance | Hands-on rulesets, code owners, collaboration rules. MIT, &lt;1 hour. | Not handover or archive. |

## Second batch, only after license and fit review

| Candidate | Gap | Why it fits | Limits |
|---|---|---|---|
| [Choose an open source license](https://choosealicense.com/) | Licensing judgment | Current chooser; CC BY 3.0 content. Non-software page covers data and docs. | INTERSECT already teaches choosing. Not a mixed case. Guide, not a lab. |
| [W3C Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/) | Accessibility beyond markup | First review including keyboard focus. WAI reuse with attribution. | Web pages, not notebooks/PDFs/slides. A draft replacement exists. |
| [How to conduct a usability test](https://digital.gov/resources/how-conduct-usability-test/) | Documentation usability | Script for watching a participant try tasks and think aloud. | Written for government websites. License field left empty pending curator check. |
| [Create Accessible PDFs](https://www.section508.gov/create/pdfs/) | Accessibility beyond markup | PDF creation and testing checklists. | U.S. 508 framing. License field left empty pending curator check. Not a live AT lab. |

## Checked and not proposed

| Resource | Reason |
|---|---|
| Network licensing lesson | Pre-alpha, untaught, already tracked by #83. Not an adopted module. |
| CITATION.cff homepage / tutorials | Overlaps the Network curation lesson already in the catalog. Tutorials page is a short validator note. |
| Software Heritage how-to | Useful, and the Network lesson already mentions SWH. Page license was not confirmed. |
| LFD121 Developing Secure Software | Free 14–18 hour course; content repo `ossf/secure-sw-dev-fundamentals` is CC BY 4.0. Broader secure-coding course, needs account. Better as a later committee item than a rushed candidate. |
| Public License Selector | Landing page loaded, but the tool UI did not present a stable lesson page in this check. |
| Jupyter Accessibility docs | Team compass, not a learner exercise. Nested resource URLs 404'd. |
| GitHub Secure Code Game seasons 3–4 | Maintainers say those seasons are historical or paused. |
| Mozilla Open Leadership Training | URL 404. |
| WebAIM articles | Useful, but lesson-content license was not confirmed as open. |
| Librarians as Open Source Stewards | No lesson site yet (#121). |

## Exact diffs

See `packets/diffs/`. Each diff adds one new file under `src/content/lessons/`. No existing catalog file is edited.
