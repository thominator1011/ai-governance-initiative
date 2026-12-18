# Approval queue — December 18, 2026

Nothing was submitted, emailed, or opened as a pull request. `AGENTS.md` is not in this workspace. No earlier conference-proposal draft was in the workspace, on the Desktop, or in prior chat transcripts, so these texts were written from the live calls and the research record. The shared master tracker was not edited.

The intended activity is a contribution to how the University of California evaluates, deploys, and governs AI systems students use for real decisions. The academic subject is whether confidence supports verification and whether a recommendation silently depends on a person's priorities. It is not a request for a human-oversight rule.

## Decisions only Thomas can make

1. Travel. AI and Health is in person on Friday, February 12, 2027, at UCSF Mission Bay. The attendee pays travel. AI for Learning & Work is in person on Monday, March 1, 2027, at UC Riverside. Both forms accept a submission from someone who cannot attend. The proposals say travel is not confirmed.
2. Learning & Work eligibility. The page does not name undergraduates. The draft email to ai@ucop.edu should go before January 4 if he wants a reply before the January 12 deadline. That is earlier than the January 4 email default and needs its own approval. He can also submit without a reply, under the "researchers studying AI's effects" clause, knowing the clause is not explicit.
3. UCLA email address. It is not written in these drafts.
4. Major or department. Required before a survey "discipline" line or a Tech News bio line.
5. How often he uses AI, and in which of the Learning & Work survey categories. Those boxes are blank on purpose.
6. Whether survey comments may be quoted with his name. Recommended Learning & Work setting, if he completes the survey: "Contact me first."
7. Whether the anonymous preference-study counts may be disclosed. They are in `OPTIONAL_UNPUBLISHED_RESULTS.md` and are not in any paste-ready text.
8. A bio photograph and a main image for UC Tech News. Not created here.

## Ranked queue

### 1. Submit the AI and Health proposal

File: `02-ai-health/PROPOSAL.md` (496 words) and `02-ai-health/FORM_MAP.md`.

- Affiliation. University of California AI Steering Committee, AI and Health Working Group. Co-hosted by UCSF and UC Berkeley. February 12, 2027, Mission Bay Conference Center.
- What is ready. A proposal on evaluating confidence and unstated priorities, filed under Shared Infrastructure, Ethics, Governance, Policy, and Workforce. It says no health-system study was done. Survey experience answer, if used: "None yet."
- How and when. Microsoft Form https://forms.cloud.microsoft/r/WLNP6XVqbS?origin=lprLink by January 5, 2027, 11:59 p.m. PT.
- Result and evidence. The form and the conference page say notifications by January 13, 2027. Slides, if accepted, are due February 1. The same pages say a submission is considered for the Green Paper even without attendance. A form receipt is not acceptance.
- What acceptance would show. The working group selected the talk, or it used the submission in the Green Paper. A receipt shows only that the form was sent.
- Truthful line, only after a selection notice or a published Green Paper citation: "Selected to present at the University of California's 2027 AI and Health Conference on evaluating whether AI confidence supports verification and whether recommendations depend on priorities people have not stated." If the Green Paper quotes the submission and there is no talk, say that, and do not say he presented.

Approve with: `approve health proposal`.

### 2. Submit the AI for Learning & Work proposal

File: `01-learning-work/PROPOSAL.md` (480 words), `FORM_MAP.md`, `ELIGIBILITY.md`.

- Affiliation. Same Steering Committee, AI for Learning & Work Working Group. Co-hosted by UC Riverside and UC San Diego. March 1, 2027, Highlander Union Building. UCnet names HUB 302.
- What is ready. A proposal on assessment and institutional support for student-facing AI. It reports the public workshop paper, withholds the anonymous study's counts, and says the financial-aid questions have not been run.
- How and when. Microsoft Form https://forms.cloud.microsoft/r/LzYebgiAzb?origin=lprLink by January 12, 2027, 11:59 p.m. PT.
- Result and evidence. The conference page says notifications by January 19, 2027, and slides two weeks before the event, which is February 15, 2027. Submissions inform the White Paper even if the author cannot attend. UCnet says a submission does not guarantee a slot.
- What acceptance would show. A place on the program, or use of the text in the White Paper.
- Truthful line after a selection notice: "Selected to present at the University of California's 2027 AI for Learning & Work Conference on how campuses can evaluate AI confidence and unstated priorities in student decisions." Do not use it for a receipt.

This is the closer narrative match and the weaker eligibility case. Approve the text with `approve learning proposal`. Approve the pre-clearance email separately, and only if it may go before January 4, with `approve learning eligibility email`.

### 3. Send the UC Tech News pitch and draft

Files: `03-uc-tech-news/PITCH_EMAIL.md`, `ARTICLE.md` (876 words; title "NEWS: How UCLA can test student-service AI," 42 characters), `EDITORIAL_REQUIREMENTS.md`.

- Affiliation. UC Tech News, Office of the President. The systemwide IT community publication since 2013.
- What is ready. A how-to on three reproducible checks for student-service AI. It does not claim a live assistant was tested.
- How and when. Email UCTechNews@UCOP.edu from the UCLA account. Prepared for January 4, 2027. Smartsheet forms exist on the projects page and were not opened.
- Result and evidence. The guidelines say editors reply with edits, the author approves, and one month of lead time is ideal. Weekly publication, typically Wednesday. No decision date is published. A piece sent January 4 can be published before February 15 and also can miss that date. It is not a two-week selection.
- What acceptance would show. The article on uctechnews.ucop.edu. An editor's agreement to edit is a weaker, still real, editorial response.
- Truthful line only after the URL exists: "UC Tech News published his account of a reproducible way to evaluate AI systems students use for institutional decisions."

Hold for the photograph, the image, and the department line. Approve the text with `approve tech news pitch`.

### 4. Hold the OATutor patch for a later pull-request approval

Files: `05-oatutor/oatutor-answer-reveal.patch`, the three source files, and `05-oatutor/README.md`.

- Affiliation. Computational Approaches to Human Learning Research Lab, UC Berkeley School of Education. Course-deployed research system, including Berkeley Math 1B and Data 8 materials. Supplementary, not a flagship EC.
- What was done. A tested correction. `Boolean("false")` was `true`, so a judge string of `"false"` counted as "the tutor revealed the answer." A missing judgment was stored as a decision that the answer was not revealed. Node v22.17.0: 6 tests, 6 passed, including a stubbed call to `judgeAnswerReveal`.
- How and when. No open route with a deadline. A pull request to https://github.com/CAHLR/OATutor against commit `66a4ed6`. Historical small external pulls merged in about a week. The default branch's latest commit in this clone is December 2, 2026. There is no contributing guide and no AI policy. Disclose coding assistance in the pull request.
- Result. A merge is the external result. It might arrive before February 15. It is not promised. The patch does not change a live course until they deploy it.
- What a merge would show. Berkeley's tutor maintainers accepted a correction to how a failed or string-valued judge result is recorded.
- Truthful line now: "Prepared and tested a correction to OATutor. Not submitted." After a merge, the sentence in the OATutor readme.

Approve later with `approve oatutor pull request`. Do not treat this item as approved by approving a conference form.

### 5. Do not file a new TritonAI contribution

File: `04-tritonai/CONTRIBUTION_PATH.md`.

The skills library accepts outside pull requests and the maintainer was active on December 17, 2026. Review time for external authors has ranged from one day to about six weeks. No defect in that repository was strong enough to patch, and a new evaluation skill would be a prompt, not a fix. The transcript-matching question remains the unsent December 16 inquiry. BearGPT, SCOUT, and the ANR assistant are the same platform.

No approval phrase. A later skill would need a new reason.

## Not queued

`06-screened/SCREENED.md`. UC Davis and UC Riverside undergraduate conferences require students of those campuses. ZotGPT ClassChat has no public contribution route. OpenMind says it is not a UC project. Three later Steering Committee conferences have no call yet.
