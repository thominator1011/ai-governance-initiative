# Catalog inventory

Source: clone of `UC-OSPO-Network/education` at `06587e0` (2026-12-13, Tim Dennis).  
Live site checked 2026-12-22: https://ucospo.net/education/ reports **58 curated resources**.

## Counts

| Set | Count |
|---|---|
| JSON records in `src/content/lessons/` | 81 |
| `keep` | 41 |
| `keepCandidate` | 17 |
| Active (`keep` + `keepCandidate`) | 58 |
| `drop` | 23 |

The live homepage count of 58 matches the active set. Issue #209 still says "43 curated lessons, 66 reviewed"; that figure is stale relative to the December 13 catalog work.

`getActiveLessons()` publishes both `keep` and `keepCandidate`. Candidate cards and pages show a **Not yet reviewed** badge. A candidate is not an adopted curriculum module.

## Provenance

- **Network-authored and in the catalog:** `research-software-citable-discoverable` (`keep`, workshop). Live lesson site marks it **Alpha**. Catalog notes still say pre-alpha/early development as of 2026-05-26; the live site is the better status source.
- **Network-authored and not in the catalog:** `oss-license-workshop`, live at https://ucospo.net/oss-license-workshop/, marked **Pre-Alpha**, not yet taught. Issue #209 lists software licensing as pre-alpha. Do not catalog it as an adopted module.
- **Curated third-party:** every other active record. Providers include Open Source Guides, INTERSECT, CodeRefinery, Carpentries, Turing Way, GitHub Skills, and others.

No `AGENTS.md` and no pull-request template are in the education repository. Catalog rules live in `CONTRIBUTING.md`, `docs/schema.md`, `src/content/config.ts`, and the issue templates.

## Active catalog by topic (records can have more than one topic)

| Topic | Active records |
|---|---|
| Version Control & Collaborative Development | 15 |
| Open Science, FAIR & Research Software Metadata | 11 |
| Getting Started with Open Source | 11 |
| Project Planning, Maintenance & Sustainability | 9 |
| Quality, Testing, Review & Automation | 9 |
| Licensing, Copyright & Reuse | 7 |
| Software Design & Engineering Practices | 6 |
| Packaging, Release & Distribution | 6 |
| Community, Governance & Conduct | 5 |
| Documentation & Technical Writing | 5 |
| Reproducibility, Environments & Workflows | 5 |
| Project Health, Metrics & Assessment | 5 |
| Security & Supply Chain | 5 |
| Accessibility & Inclusive Design | 3 |

## Active records

### keep (41)

Open Source Guides and similar reading: What is Open Source?; Starting an Open Source Project; Finding and Evaluating Projects; Building Community; Your Code of Conduct; Leadership and Governance; Best Practices for Maintainers; Maintaining Balance; Finding Users; Getting Paid; Metrics; The Legal Side of Open Source; Accessibility Best Practices; Security Best Practices.

Workshops and courses: INTERSECT and CodeRefinery Git, review, testing, CI, packaging, documentation, issue tracking, and Software Licensing; Carpentries / incubator research-software courses; HSF Docker and GitLab CI; MolSSI Python packaging; Good Enough Practices; CodeRefinery Social Coding.

Network workshop: Sharing Research Software: Citable, Discoverable, and Reproducible.

### keepCandidate (17)

Practice or recently added, not yet reviewed: a11yphant; Exercism; GitHub Skills Introduction to GitHub; GitHub Skills Secure Your Repository's Supply Chain; Tech Writing for Accessibility; Technical Writing One; Learn Git Branching; CHAOSS starter and viability metrics models; Node.js First Contributions Guide; Oh My Git!; OpenSSF Developing Secure Software Labs; OverTheWire Bandit; picoCTF / CyLab; Read the Docs Tutorial; REUSE: How to Become Compliant; Version Control with Git.

Issue #193 asked for learn-by-doing tools and a new resource type. PRs #212 and #214 already added the types and a first batch. #193 remains open for leftover licensing/cost questions.

## Drop records (23)

Mostly older DataLab / GIS / statistics lessons, retained but not shown: Coordinate Reference Systems; GIS and SQL introductions; R and Python basics and intermediate lessons; Julia Basics; Responsible Data Science; Reproducible Research for Teams with GitHub; and related drop files.

## Contribution rules that affect additions

- Comment on an issue and wait for assignment before a PR (`CONTRIBUTING.md`).
- Practice resources enter as `keepCandidate`.
- Catalog one named unit, not a whole platform.
- Self-paced types take no `timeRequired` and cannot list the Educator audience.
- Lesson URLs must be reachable.
- Suggest-lesson template: the catalog lists openly licensed lessons hosted elsewhere; the committee reviews every submission.
- The catalog does not host new lesson content.

## Recent human maintainer activity

Tim Dennis (`jt14den`) merged the 13 December 2026 catalog PRs, including practice-resource additions and the candidate badge. No open PRs on education as of this check. Open issues include #215, #209, #193, #186, #182, #121, #120, and #83.
