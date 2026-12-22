# Gap verification against the catalog

Issue #215 was filed by Tim Dennis (`jt14den`) on 2026-12-13. It lists seven practice gaps and says they are gaps in what was reviewed, not proof that no resource exists. No comments. Still open.

## Related issues

| Issue | Status | Relation to #215 |
|---|---|---|
| #83 Licensing lesson | Open; high priority | Network is writing its own licensing lesson. Live site is pre-alpha. Catalog already has INTERSECT Software Licensing (`keep`) and REUSE (`keepCandidate`). #215 says REUSE teaches declaring, not choosing. |
| #121 Librarians as Open Source Stewards | Open | Proposed Library Carpentry lesson, not started. A 2026-10-12 comment notes the catalog cannot list a lesson before a working URL exists. |
| #193 Learn-by-doing tools | Open | Largely implemented by #212 and #214. Remaining items are licensing/cost decisions. |
| #209 Sloan education report | Open | Report edits. Inventory numbers there are older than the live 58-resource catalog. |

## Gap-by-gap check

### 1. Community participation and moderation

**Verified gap for hands-on practice.**  
Catalog has reading guides: Building Community, Your Code of Conduct, Best Practices for Maintainers. INTERSECT Issue Tracking covers GitHub issues as project tracking, not welcoming a newcomer or handling a conduct report in a simulated case. No active record asks the learner to answer an unclear issue or work a conduct case.

No strong openly licensed simulated-case resource was verified in this pass. Do not invent one for the catalog.

### 2. Governance and stewardship

**Verified gap for handover and archive practice.**  
Leadership and Governance is an 11-minute reading guide. CHAOSS metrics models are assessment guides. No catalog record walks through maintainer handover or archiving an inactive project.

Partial third-party practice exists: GitHub Skills Introduction to Repository Management covers rulesets, code owners, and collaboration ground rules. That is decision-rights practice, not handover or archive.

### 3. Licensing judgment

**Partial coverage; mixed-case practice still missing.**  
INTERSECT Software Licensing (`keep`) is a workshop on choosing and applying licenses. CodeRefinery Social Coding covers licensing, citation, and reuse. REUSE (`keepCandidate`) teaches declaring license tags. The Network licensing lesson exists as pre-alpha and is not in the catalog.

Choose a License is a current public chooser and is not in the catalog. It still does not give a mixed code/data/documentation case. #83 remains the route for a Network-authored lesson.

### 4. Research software curation

**Issue #215 is partly stale.**  
The Network lesson `research-software-citable-discoverable` is already `keep`. The live alpha lesson has learners add a license, a `CITATION.cff` file, a release with a DOI, and metadata. Software Heritage is present as optional or instructor-demo material.

The remaining gap is narrower: independent curation practice outside that workshop, and fuller hands-on archive/SWHID work. Do not add a duplicate CITATION.cff homepage as if the catalog had no curation lesson.

### 5. Documentation usability testing

**Verified gap.**  
Writing Documentation, Technical Writing One, and Read the Docs Tutorial teach writing or publishing. None asks the learner to watch a new user follow install instructions and revise from what fails.

Digital.gov "How to conduct a usability test" is a current method guide with a moderator script. It is not software-documentation specific. License still needs a curator check.

### 6. Accessibility beyond markup

**Verified gap, with partial recent additions.**  
a11yphant is HTML markup challenges. Google Tech Writing for Accessibility covers alt text, contrast, and document problems. Open Source Guides accessibility is a reading guide. None is a notebook, PDF, or slide-deck test with keyboard and assistive technology.

W3C Easy Checks adds keyboard and first-review testing for web pages. Section508.gov PDF guidance covers PDFs. Notebook testing remains thin: Jupyter Accessibility docs are a team compass, not a learner lab. Quarto HTML accessibility checks exist but are product docs.

### 7. Maintainer security response

**Partial coverage.**  
GitHub Skills supply chain (`keepCandidate`) covers dependencies and Dependabot. OpenSSF labs cover fixing insecure code. Bandit and picoCTF are security challenges, not maintainer response. Security Best Practices is a short reading guide.

Still missing as catalog practice: rotating an exposed credential after discovery, and preparing an SBOM. GitHub Skills secret scanning covers finding secrets and push protection, not rotation. CodeQL covers alert triage.

## Bottom line

All seven #215 items remain useful as a practice-gap list. Item 4 is weaker than the issue text because the Network curation workshop is already in the catalog. Items 1 and the handover/archive part of item 2 still lack a verified third-party practice resource suitable for an honest catalog entry.
