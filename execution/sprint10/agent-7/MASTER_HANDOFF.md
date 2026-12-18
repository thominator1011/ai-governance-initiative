# Workstream A — master handoff for external review

Prepared December 18, 2026, by the consolidation pass (Agent 7). Nothing in this directory is approved for sending, mailing, posting, filing, or opening as a pull request or GitHub issue. An approval of one item does not approve another. Do not resubmit the Department of Insurance workshop comment.

This file is the account of what the six Sprint 10 agents actually produced, including the December 18 revisions. The words that would leave the project are in `APPROVAL_PACKET.md`. The patches, tests, and repository texts are in `TECHNICAL_PACKET.md`. Which file is authoritative is in `FILE_INDEX.md`. What to do next is in `EXECUTION_QUEUE.md`.

Read those four files with this one. This file does not repeat every send-ready paragraph, because copying them twice is how a stale sentence gets used. Where this file and an agent's latest send copy disagree, the send copy named in `FILE_INDEX.md` controls.

## What this pass did, and what it did not do

Agent 7 read the Sprint 10 directories, the superseded drafts in `execution/sprint10/agent-1/previous/`, the Sprint 7 California queue, the December 13 and December 17 Workstream A inventories, and the earlier send copies those inventories name. It re-ran four local test commands on December 18, 2026. It did not re-drive the DWR Shiny session, did not re-open the benefits-recommender browser fixture, did not re-fetch agency PDFs, and did not contact anyone.

## How to tell a current file from a superseded one

| Topic | Authoritative send copy | Do not send |
| --- | --- | --- |
| State Bar comment | `execution/sprint10/agent-1/A_STATE_BAR.md`, letter below the line, revised December 18 | `execution/sprint10/agent-1/previous/A_STATE_BAR_2026-12-17.md` |
| ELTAC recommendation | `execution/sprint10/agent-1/B_ELTAC.md`, letter and appendix, revised December 18 | `previous/B_ELTAC_2026-12-17.md` |
| Wildfire scoring checklist | `execution/sprint10/agent-1/C_CDI.md`, letter below the line, revised December 18 | `previous/C_CDI_2026-12-17.md` and `execution/sprint9/CDI_WILDFIRE_COMMENT.md` |
| CDT question or SAM paragraph | `execution/sprint10/agent-2/CDT_PACKET.md`, one alternative only, revised December 18 | `execution/sprint8/CDT_RECOMMENDATION.md` and `execution/sprint7/CDT_SIMM_PACKET.md` |
| CalPrivacy opt-out comment | `execution/sprint10/agent-2/CPPA_OOPS_PACKET.md`, revised December 18 | `execution/sprint8/CPPA_OOPS_COMMENT.md` and `execution/sprint4/california-ai/CPPA_AMENDMENTS.md` |
| Council citations, DMV forms, DROP, Early Start | The four files in `execution/sprint10/agent-3/`, dated December 18 | Sprint 9 petition copies, and the DROP and Early Start texts in `execution/sprint5/rapid-filings/CALIFORNIA_QUICK_WINS.md` |
| Bed-capacity comment | `execution/sprint10/agent-6/dhcs-bcds-comment.md`, revised December 18 | Any earlier bed-capacity wording. Sprint 9 had no letter. |
| DWR issue 92 | `execution/sprint10/agent-4/DELIVERY.md` comment block, and `0001-dwr-issue-92-clear-multi-test-flags.patch`, both updated December 18 | A pull request, until the issue filer asks for one |
| Cal-ITP Benefits issue 4395 | The patch exists. Do not open it while the December 14 hold stands. | The pull-request text in `DELIVERY.md` |
| Benefits recommender | `execution/sprint10/agent-5/benefits-recommender/PULL_REQUEST.md` and `PATCH.diff`. The December 18 pull-request note (9 tests, local browser check) is later than the "8 tests" sentence in `FINDINGS.md`. | Opening the pull request before approval |
| Engaged California | `execution/sprint10/agent-5/engaged-california/ISSUE.md`, December 18. It asks a question. It is not a merge request. | `proposed_sortition_labels.sql` and `proposed_coerce_to_mix.sql` as pull requests |
| POST glossary and SAM 4940.3 | No send. Letters remain in `execution/sprint9/guidance-post-sam.md` | Those letters |
| Insurance workshop, REG-2026-00007 | Already submitted. Text remains `execution/sprint5/california-ai/CDI_FINAL_APPROVAL.md` | Any resend |

Agents 2, 3, 4, 5, and 6 revised in place. Only Agent 1 kept a `previous/` directory. Agent 6's `MASTER_INVENTORY.md`, `JANUARY_CALENDAR.md`, and `TRANSFER_FRAMING.md` were updated December 18 and are still behind Agents 1, 2, and 4 on three facts, which are stated under "Disagreements" below. Do not treat Agent 6's inventory as the send instruction when it conflicts with the owning agent's December 18 send copy.

## Status words

Use the furthest label that the evidence supports. Do not promote an item because a deadline is near.

| Label | Evidence that exists today |
| --- | --- |
| Submitted | The Department of Insurance workshop comment only. The user confirmed the send on December 18, 2026. The sent message is not in the repository. |
| Tested | DWR issue 92 (pytest re-run by Agent 7: 10 passed; Shiny session recorded by Agent 4, not re-driven here). Benefits recommender (Agent 7 re-ran `node --test`: 9 passed; Agent 5's local shadow-root check was not repeated). Engaged California (Agent 7 re-ran `population_test.py`: 10 passed; `label_contract_test.py`: 8 passed; no warehouse). Cal-ITP Benefits issue 4395 (Agent 4 recorded 1 new test and 17 admin tests on December 17; Agent 7 did not re-run them; the Django admin was never clicked). |
| Awaiting approval | The external texts listed in `APPROVAL_PACKET.md`. Approval is not submission. |
| Drafted and held | CDT SAM alternative, CDT model-version sentence, Civil Rights Council hiring record, GovOps criterion, POST letter, SAM 4940.3 letter, Cal-ITP 4395 pull request. |
| Blocked | DMV petition, until the current title 13 text or file 2026-0629-02 is read. DROP comment, on the morning it is sent, if the express-terms PDF still will not open. Engaged California SQL, until a maintainer picks a population rule. |
| Not a result | A form receipt, a section 11340.7 denial, a section 11346.9 response, a hearing notice, a beta thumbs-down, or an ordinary "thanks." |

No Workstream A item is acknowledged, favorably considered, accepted, adopted, merged, published, released, or operationally deployed as a result of this project.

---

# 1. Agent-by-agent account

## Agent 1 — State Bar, ELTAC, wildfire checklist

Directory: `execution/sprint10/agent-1/`. Superseded drafts: `previous/`, dated December 17.

### Tasks assigned

Three comments: State Bar rules of professional conduct on artificial intelligence; the Environmental Laboratory Technical Advisory Committee subcommittee worksheet; the Department of Insurance wildfire risk-scoring checklist. Do not resubmit the insurance consultation.

### What was completed

Three send-ready letters, each with a cover that is not part of the submission, a source list, a statement of what adoption would be, and a reason the institution might reject the request. Nothing has been uploaded, emailed, or mailed.

### What changed on December 18

**State Bar.** The December 17 letter said too much about Business and Professions Code section 6068(d): it said that subdivision does not govern advice to a client. The revision keeps 6068(d) as a duty to use means consistent with truth, and it puts section 6068.1 on the client-citation sentence, which is where the staff edit failed to put it. The verification sentence now separates existence, an accurate statement, and context, and it requires comparison with the authority or with a copy from a source other than the generating system. It does not name a database. The rule 5.1 request no longer says "lawyers and nonlawyers," because rule 5.3 already covers nonlawyers, and it no longer asks the firm to name a reviewer. The re-review trigger is a change in the model, the instructions, or the connected tools, and only when that change can alter the legal output. The timing sentence no longer covers "another act of representation." It covers a filing submitted to a tribunal and a communication of legal advice, and it excludes transmitting a filing or advice the lawyer has already reviewed.

**ELTAC.** The revision stops treating the two July 29 drafts as a single rule a laboratory cannot satisfy. They are separate drafts in one file, and they use different words for proposing an integration and for interpreting raw instrument data. The letter asks the subcommittee to say which draft applies. It does not say the two passages are impossible to follow together. The calendar sentence is also tighter: a sentence can enter the working draft on December 23 only if the members edit that day and staff posts the revision. If they do not, the next occasion is the first meeting of the new series, after its notice is posted. The meetings page announced January 20, 2027. That notice was not posted on December 17. Accreditation-program guidance has no publication date. A regulation cannot be finished by February 15, 2027.

**Wildfire checklist.** The three findings are the same. The version sentence is not. The December 17 sentence would have required a new version whenever any California property's score, tier, or segment changed, including when only that property's own data changed. The December 18 sentence attaches the new version to a change in methodology, fitted parameters, or segmentation rules, shown on one fixed reference set specified before the comparison. The set has to include the inputs the change operates on and each segment the model can assign. A set drawn to miss the change does not count. Knowledge that the change can alter an assignment outside the set still requires a new version. A routine update of property-level inputs does not. The feature sentence now asks for an as-of date or as-of rule, and it allows a group of features only when every feature in the group shares that rule. The held-out tier-mean sentence is unchanged.

The send instruction also changed, and Agent 6's inventory did not absorb it. See "Disagreements."

### New or corrected findings

- The State Bar public-comment page describes both a 45-day period on staff edits and a recirculation of all proposed amendments. The letter stays inside rules 1.1 and 5.1. It does not ask to amend rules 1.4, 1.6, or 5.3.
- Rule 1.1, Comment [2], cites section 6068.1 on the tribunal sentence and only section 6068(d) on the client sentence. Rule 3.3, Comment [3], already requires that a cited authority not be fabricated, misstated, or misleadingly taken out of context. The client sentence does not.
- The wildfire deadline bracket on the procedure page and in the December 3 PDF says comments are due December 23, 2026, and then "comment deadline extended to January 15th, 2026." January 15, 2026, is before the November 25, 2026 cover date. It cannot extend December 23. The November 24 draft states December 23 and does not mention an extension. No Department release found on December 17 said the deadline is January 15, 2027. Agent 1 did not re-check that page on December 18. Re-read it the morning of the send.
- Guideline CI-7 of this checklist copies the catastrophe-model trigger (loss cost or probable maximum loss). A score, tier, or loss-cost relativity is not that output. The next sentence permits a new version. It does not require one. Guideline CI-4 and Disclosure CI-5 have the same copied output.
- Disclosure G-2, item 3.D, sends tier detail to Guideline M-5 (deep learning). Guideline M-6 and Disclosure M-6 are where breakpoints and tier outcomes are reported.
- Guideline M-6 and Disclosure M-6 can report tier means on the same observations that chose the breakpoints.

### Ready for review

All three letters. Approval phrases, from Agent 1's December 18 queue: `approve CDI scoring comment`, `approve ELTAC recommendation`, `approve State Bar comment`.

### Blocked

None of the three is blocked. Each has a morning-of re-read. ELTAC is time-sensitive: the email has to reach Christopher Hand in time for him to circulate it before 10:00 a.m. Pacific Time on December 23, if that meeting is still the target. The email itself does not put the writing in the meeting record. After sending, ask him to confirm the members received it. If he does not confirm, circulation has not been shown.

### Rejected or not proposed

| Idea | Why it is not in the letter |
| --- | --- |
| Rewrite rule 1.6 on "substantial risk" | Section 6068.1(a)(3)(A) already states the limit. |
| A new client-disclosure duty | Section 6068.1(a)(3)(C) and rule 1.4, Comment [5], already speak to disclosure and communication. |
| Change the Government Code section 11549.64 citation in Comment [1] | That citation defines artificial intelligence for the competence comment. Section 6068.1 defines generative artificial intelligence for its own duties. |
| A named reviewer, a log, or a form | Duplicates the personal verification duty or adds a record the statute does not require. |
| A human review of each wildfire score | The checklist already requires machine-learning partitions, out-of-sample metrics, permutation importance, partial dependence, sensitivity, uncertainty, and version-control software. |
| A new ELTAC risk tier, fairness review, confidentiality rule, or ban | The drafts already discuss those. |
| A numeric tolerance for every laboratory method | The laboratory writes the criteria for its method before the comparison. |

### Files

- `execution/sprint10/agent-1/A_STATE_BAR.md`
- `execution/sprint10/agent-1/B_ELTAC.md`
- `execution/sprint10/agent-1/C_CDI.md`
- `execution/sprint10/agent-1/APPROVAL_QUEUE.md`
- `execution/sprint10/agent-1/previous/` (superseded)

### Uncertainties

- The Board calendar Agent 1 read puts the earliest realistic Board adoption on February 18–19, 2027, after February 15. Supreme Court approval is later. A material change can be recirculated, which pushes a petition toward the May 20–21, 2027 meeting.
- ELTAC circulation depends on staff. The chair decides whether the writing is discussed. Full committee meetings are listed for January 5, March 17, July 7, and November 3, 2027, with times not announced. The subcommittee's work goes to the full committee later. March 17, 2027, is the next listed full meeting after the announced January 20 date. No January 5 agenda was posted on December 17.
- The wildfire checklist is not a notice of proposed regulatory action. Title 10, section 2644.9, already governs mitigation in rating plans and wildfire risk models. Publication of a final checklist before February 15 is possible and is not scheduled.
- Agent 1 ranks standout value, if adopted, as State Bar, then the checklist, then ELTAC. It ranks a text change by February 15 as ELTAC, then the checklist, then the State Bar.

## Agent 2 — CDT, CalPrivacy opt-out, operative automated-decision rules, CDI follow-up

Directory: `execution/sprint10/agent-2/`. No `previous/` folder. The packet headers say prepared December 17 and revised December 18.

### Tasks assigned

A. A CDT consequential-decision record, as a SAM paragraph and as a SIMM question, with a February 15 recommendation. B. A CalPrivacy opt-out-preference-signal comment. C. A review of the automated-decision and risk-assessment rules that took effect January 1, 2026, for a petition-grade defect. D. Whether anything further is pending on the insurance consultation.

### What was completed

Two alternative CDT emails, one OOPS comment, a written close of the automated-decision petition lead, a CDI follow-up note, source-validation tables, and two rankings. Nothing has been emailed.

### What changed on December 18

- Technology Alert 26-13 and SIMM 5305-F.3 question 18 were re-read. January 30, 2027, is the date a new assessment must use the updated form. It is not a date on which the FAQ will be reissued. No CDT page found on that pass schedules an update of SIMM 5305-F.3 on or about January 30. The FAQ is still the shorter mechanism, because the Office of Information Security can post the PDF without a Department of General Services package. Shorter is not scheduled.
- W3C Global Privacy Control issue 114 was read on December 18. It is open. The editors have not adopted a combined-value parser, and the issue does not say whether the characters `1, 1` are the signal. The December 17 comment treated that combined string as the signal. That sentence is withdrawn.
- The OOPS comment now asks for the published field-line test where the lines are still available. A combined value of `1, 1` does not by itself establish presence or absence. A comma-split that honors any item equal to `1` is not requested, because it treats one nonconforming line the same as two lawful lines.
- The browser request stays in the Sprint 8 direction, not the Sprint 4 direction. Keep the noticed sentence of section 7025(h). Do not add a forwarding duty. A narrower duty, limited to a feature request that transmits interaction contents or an interaction identifier, was considered and is not in the comment.
- On December 18 the Office of Administrative Law December register page listed Notice Registers 49-Z and 50-Z. Register 51-Z was not on that page. No insurance artificial-intelligence notice of proposed action was found in the registers that page lists.
- The automated-decision review did not adopt a plain-text extraction of underline and strikeout as a new defect. The December 4 OOPS notice already amends sections 7157, 7221, and 7222 as clarity revisions. A parallel petition is not filed.

### New or corrected findings

The four-element record is not already required.

| Element | What the December 2026 texts actually do |
| --- | --- |
| Who reviewed a particular output | SAM 4986.12 requires human verification of GenAI output used for decision making. Assessment signatures are not that reviewer. SIMM 5305-F.1 section 4 says an agency signature is not independent verification of the assessment. |
| Independent evidence | Verification "to ensure accuracy and factuality" does not require evidence other than the model's explanation. Appendix A examples "do not establish additional requirements," and they apply "when appropriate." |
| Authority to accept, change, or reject | Section 3.4(b) is a risk score about capability at assessment time. It is not a record kept with the decision. |
| The action taken | "When necessary" and "when appropriate" do not require the file to state whether the employee accepted, changed, or rejected the output. |

The recommended question excludes, by name, the model's draft, the model's explanation, a source named only by the model, and another answer from the same model. The example is one eligibility decision and the income record the worker already opens. The note stores a locator. It does not paste the pay record. Uses that are not a basis for a consequential decision stay under the verification sentence SAM 4986.12 already has. Grammar and summarization are not given a new review.

OOPS, four separable requests:

1. In section 7025(c)(7)(F), replace "whenever it receives a GPC signal" with "whenever it receives an opt-out preference signal." The first sentence and the Initial Statement of Reasons already use the broader term. The configuration sentence does not.
2. In section 7026(g), replace the citation "section 7025, subsection (b)(6)" with "section 7025, subsection (c)(6)." Subsection (b) has paragraphs (1) and (2). The display is (c)(6), which (c)(3) and (c)(4) already cite.
3. Add a field-line rule for `Sec-GPC`. A line that is exactly `1` is the signal. One line of `1, 1` is not. The combined string is left undecided. A local Node.js v22.17.0 loopback test on December 17 showed that two lines of `1` and one line of `1, 1` are both exposed as the combined value `1, 1`, and are distinguishable only while the field lines remain separate.
4. Keep section 7025(h) as noticed, and add a sentence that the subsection does not require a feature to create a request, to add a signal to a request that would not otherwise carry one, or to disable a feature that avoids a disclosure. The statement of reasons describes forwarding. The operative sentence does not say "forward."

Items 1 and 2 can be adopted if items 3 and 4 are declined.

The operative automated-decision text was checked against the approved PDF and the compilation headed effective January 1, 2026. The human-involvement test requires knowledge, review of the output and other relevant information, and authority to change the decision. It does not require a file that names the reviewer and the evidence. That omission is consistent. A petition would ask for a new duty. Section 7221(b)(1)'s "must review" and "may consider" can be applied together. The risk-assessment report definition omits subsections (a)(4) and (a)(5) because those subsections say "identify," not "document in a risk assessment report." The plural "subsections (b)(3)" in section 7152(a)(3)(G) lands on the one paragraph that exists. The Civil Code citations in section 7157(b)(4) match the statute as read December 17. Compliance dates are sequential, not circular. No petition was drafted.

CDI: the workshop page still lists only the November 13 invitation. No transcript, no request for a supplemental comment, and no notice of proposed action. Insurer survey responses are due December 30, 2026. That date is not a request to the author of the workshop comment. A workshop comment enters a later rulemaking file only if it is resubmitted after a future notice, and only with a new approval. There is no noticed text, so no resubmission is prepared.

### Ready for review

- Alternative 2, the SIMM 5305-F.3 question. Phrase: `approve CDT guideline`. To: security@state.ca.gov. Subject: `SIMM 5305-F.3 — what verification of a consequential GenAI decision consists of`.
- The OOPS comment. Phrase: `approve OOPS comment`. To: regulations@cppa.ca.gov. Subject: `Public Comment on Opt-out Preference Signals (OOPS) Regulations`. Written comments must be received by 5:00 p.m. Pacific Time on January 20, 2027. The hearing the same day at 10:00 a.m. does not replace the writing.

### Held, and not the recommended send

Alternative 1, the SAM 4986.12 paragraph. Phrase: `approve CDT SAM amendment`. If both CDT phrases are written, send neither email until one is withdrawn. Publication by February 15 is not realistic: two 10-business-day reviews, State CIO signature, and DGS director approval sit in front of the two-business-day posting in SAM 0020. The two days run from DGS approval, not from the email.

The model-version sentence from `execution/sprint7/CDT_SIMM_PACKET.md` is preserved in the packet and is not in either email. Section 2.2 already says when a changed use needs a new assessment. A version log does not strengthen the decision record.

### Blocked

Nothing in the two recommended emails is blocked. Morning-of checks are in Agent 2's approval queue: SIMM 5305-F.3 still ends at question 20; security@state.ca.gov is still the address; the colored OOPS PDF still contains the four defects the comment names, or the comment is edited to drop a defect the Agency has already fixed. SAM 0030 lists a named DGS contact and a telephone number. Do not send the recommendation there. Do not send it to DGSPolicyUnit@dgs.ca.gov.

### Rejected

A petition on articles 10 and 11. A denylist of `true`, `yes`, and `?1`. A California-specific GPC token. A correction of Civil Code section 1798.135(b)(1), which cites paragraph (19) for technical specifications. The rulemaking cannot amend the Civil Code. The words "tracking party tracking" in the statement of reasons are not regulatory text. Hyphenation of "cross context" was not treated as a defect. A second insurance letter.

### Files

- `CDT_PACKET.md`, `CPPA_OOPS_PACKET.md`, `ADMT_REVIEW.md`, `CDI_FOLLOWUP.md`, `SOURCE_VALIDATION.md`, `RANKING_CDT.md`, `RANKING_CALPRIVACY.md`, `APPROVAL_QUEUE.md`, `INDEX.md`

### Uncertainties

Agent 2's own ranking: a posted question by February 15 exists only if the Office chooses to revise the PDF. Nothing makes that choice likely. The question may be treated as a policy change wearing a clarification label, because it specifies contents SAM 4986.12 does not state. A FAQ is not a duty. The claim, if only the FAQ is posted, is the posted question. It is not a claim that SAM was amended.

For OOPS, a modified text could be inside a 15-day comment period in early February if the Agency issues one immediately after January 20. That text is not adoption. A filed regulation by February 15 is not established. Item 3 is the item most likely to be deferred, because many stacks never see the field lines. Item 4 leaves a real gap: a feature-originated request can still disclose page contents without the signal the person's own navigation would have sent. The comment accepts that gap rather than impose a duty triggered by any personal information, including an IP address.

## Agent 3 — two petitions and two comments

Directory: `execution/sprint10/agent-3/`. Index dated December 18. No `previous/` folder. These files replace the Sprint 9 petition copies and the Sprint 5 quick-win texts. Send one of each, not both generations.

### Tasks assigned

Civil Rights Council citation petition. DMV autonomous-vehicle form petition. CalPrivacy DROP comment. Department of Developmental Services Early Start comment. Screen additional candidates. Do not enclose the hiring-record petition.

### What was completed

Four documents. Each has a cover that is not part of the submission, then the text to print or send. Nothing has been mailed or emailed.

### What changed relative to Sprint 9

The Sprint 9 DMV instructions included a copy mailed to 2415 First Avenue. The December 18 letter is one signed paper original to the Regulations Branch post office box. It does not ask for a copy mailing.

The DMV letter now tells the Department to disregard any request the August 4, 2026 section 100 filing (file 2026-0629-02) has already corrected. That filing amended section 227.02 and section 227.28 "to correct typographical errors and references to forms." The Department's autonomous-vehicle page, read December 18, still links the April 28, 2026 order and does not post the August 4 text. The free Barclays display of section 227.02 still shows the pre-2026 article. The filed text of 2026-0629-02 was not available in that display. Subsection (w) is the phrase that filing is most likely to have corrected.

The Council petition was re-checked on Barclays on December 18. Section 11008.1(a) still cites section 11008(i) for an employment benefit, current through Register 2026, No. 49. Section 11075(e) still begins by citing section 11008(g). The search display truncated the rest of 11075(e). The July 1, 2020 text completes it. Read the full sentence before mailing.

The Early Start comment uses section 52102(h) for the seven-day meeting notice. An earlier draft cited section 52104(h). The express terms put the sentence in 52102(h).

The DROP express-terms PDF returned a server error on December 18. The defect was verified December 17 in `data_broker_updates_and_drop_audits_topr.pdf`. Re-open the PDF before sending.

The additional-candidates memo is December 17. It did not draft a bed-capacity letter. Agent 6 later did. Do not treat Agent 3's "no letter" sentence as current.

### The four requests, in substance

**Council.** In section 11008.1(a), replace "section 11008(i)" with "section 11008(h)." In section 11075(e), replace "section 11008(g)" with "section 11008(h)." Section 11008(g) is "Employment Agency." Section 11008(h) is "Employment Benefit." Section 11008(i) is "Employment Practice." No new record, notice, human-review duty, or prohibition. Paper original only, to 651 Bannon Street, Suite 200, Sacramento, CA 95811. Not email. Not the old Oakland address. Not with the hiring-record petition.

**DMV.** Four phrases in the April 28, 2026 order, each conditional on the current text still containing it: (a) section 227.02(v) says the drivered renewal, form OL 311, is used "to renew the Driverless Testing Permit"; (b) and (c) sections 227.02(w) and (x) call form OL 318 a Driverless Testing Permit rather than the application; (d) section 227.28(d) assigns the original driverless application, which is where the safety case including the artificial-intelligence safety description is required, to form OL 311 rather than OL 318. The letter asks for a partial grant if the Office treats (d) as regulatory. It does not change miles, fees, remote-driver duties, or vehicle classes. Paper original only, to Department of Motor Vehicles, Legal Affairs Division, Regulations Branch, C-128, P.O. Box 932382, Sacramento, CA 94232-3820. Do not email LADRegulations@dmv.ca.gov. Do not call the contact named on the August 14 notice.

**DROP.** Proposed section 7614(b)(2)(B) cites "section 7613(b)(2)(B)" for the multiple-consumer opt-out status a consumer later reads. Section 7613(b) is the deletion rule and has no paragraph (2). The multiple-consumer opt-out is section 7613(a)(2)(B), which section 7632 already cites. Also change "data of birth" to "date of birth" in the hashing example at section 7613(a)(1)(C). Email regulations@cppa.ca.gov, or mail the Legal Division, once, by 5:00 p.m. Pacific Time on January 6, 2027. Not a petition.

**Early Start.** Keep "a reasonable time before" in section 52161(a). Do not adopt "by certified mail at least 30 days prior to" as the definition of prior written notice. Certified mail may remain one method. The 30 days would no longer be a mandatory wait. Keep consent, content, and translation. Update stale Code of Federal Regulations citations, including the note that still cites 34 CFR 303.403 for parent notice. The parent-notice rule is 34 CFR 303.421. Sections 303.231 and 303.234 are the Secretary of Education's notice to a state, which the initial statement of reasons cites for certified mail. Also: section 52102(h) "from the scheduled IFSP meeting" to "before"; keep the deletion of the 34 CFR 300.132 sentence in section 52112(b)(2); drop "303.148" from the note to section 52112; in section 52160(c)(3), replace "sections 300.572 through 300.573" with "sections 303.415 and 303.416." Web form or mail, once, by the close of the January 7, 2027 hearing, file 2026-1027-01. Do not use the December 17, 2026 date in `NoticeOfProposedRulemakingAction.pdf`. That PDF is not the noticed proceeding.

### Ready for review

Council petition, DROP comment, and Early Start comment, each after its morning-of read. Phrases: `approve CRC citation petition`, `approve DROP citation`, `approve DDS comment`.

### Blocked

The DMV petition is drafted and is not ready to sign. Agent 3's own cover says: before signing, read the current Barclays text of the named sections, or the filed text of file 2026-0629-02. Delete any request the current text already satisfies. If all four have been corrected, do not mail the letter. Phrase, only after that read: `approve DMV form petition`.

DROP is drafted. The December 18 fetch of the express-terms PDF failed. Do not send until the PDF is open and the two defects are still in the text the Agency has not struck.

### Rejected or not advanced

Recorded in `additional-candidates.md` and carried in the inventory below. The hiring-record petition stays in `execution/sprint5/california-ai/REGULATORY_PETITION_CANDIDATES.md`. Agent 3's judgment, which is Agent 3's and is not a measured probability for this handoff to repeat as a forecast: a favorable grant is unlikely, and a grant would open an Article 5 proceeding that does not finish by February 15. Mail it only under its own approval, in its own envelope. A denial of the record must not decide the citation petition.

The opt-out typo "the consumer's ability to performance at work" in proposed section 7221(b)(2)(A) was judged too small for its own filing. It is not in Agent 2's OOPS comment. If that comment is approved, one sentence asking for "ability to perform" can be added. It has not been added.

### Personal information

Petitions: sign in ink. Name will be public because Government Code section 11340.7(d) requires the Notice Register decision to identify the party. The Register need not print the street address, but the agency may include it, and any interested person may obtain the petition itself, including the address and signature. A post office box where mail is actually received may be used. Do not add a telephone number, an email address, a student identification number, or a campus affiliation.

DROP: the notice says the comment and associated contact information, including address, phone, and email, are posted. Use a name and one email or one mailing address only if that posting is acceptable. No telephone.

Early Start: written comments become part of the public rulemaking file. No telephone, child's name, diagnosis, or regional-center record.

### Uncertainties

A section 11340.7 writing is a denial with reasons, or a decision to schedule an Article 5 hearing. It is not adoption. The clock runs from receipt, not the postmark. A title 1, section 100 filing is the only path that can publish a citation or form correction without an Article 5 hearing. The Office of Administrative Law has 30 working days after the agency submits that package. Publication of amended code by February 15 is unlikely even if the Council or the Department agrees promptly. If the Office treats DMV request (d) as regulatory, that sentence requires Article 5 and cannot be completed by February 15. The letter asks the Department not to hold requests (a) through (c) for that sentence.

Early Start is a notice-timing and citation comment. It is not an artificial-intelligence evaluation. Agent 6 ranks it accordingly. Do not describe it as one.

## Agent 4 — DWR outlier tool and Cal-ITP Benefits

Directory: `execution/sprint10/agent-4/`. The delivery note and the DWR patch were updated December 18. The Benefits 4395 patch was not changed on December 18.

### Tasks assigned

Concrete defects in California government software where a patch can be tested locally: the Department of Water Resources outlier tool, and Cal-ITP Benefits. Record other named issues so they are not reopened by accident.

### What was completed

Two local branches and two patch files. No push, no pull request, no issue comment.

Local checkouts:

- `repos/caldata-dsa-outlier-tool`, branch `local/issue-92-clear-multi-test-flags`, base `eb8eeca9e59103234e035efb4f6980c2096902fa` (main, October 21, 2026).
- `repos/benefits`, branch `local/issue-4395-unique-flow-admin-label`, base `ecc150ce1e8ef3790d182c8caf23c3908792f6ab` (main, December 17, 2026).

### What changed on December 18

The first DWR export draft wrote `Cleared by reviewer: Plausible limits; Extreme values` into `{analyte}_outlier`. That cell is the list a Hydstra reviewer scans. On main, a cleared point is already blank there, and an unresolved failure is the test names. Putting the names back into the same cell would make a cleared point match a search for those names. The December 18 patch keeps `{analyte}_outlier` on the main contract: test names while the failure is open, `Manually flagged` for a point the tests passed, and blank when a person has cleared it. Two new columns carry the rest. `{analyte}_automated_tests` is the stored test names, including on a cleared row. `{analyte}_reviewer` is the word `Cleared` and does not repeat the names. A long file uses `outlier`, `automated_tests`, and `reviewer`.

Agent 4 also drove the Shiny app in Chromium on December 18. Agent 6's inventory still says the session was not clicked and that six tests passed on December 17. That inventory row is stale. The December 18 delivery note says 10 tests passed, and the screenshots are in `evidence/issue-92/app/`. Agent 7 re-ran `uv run pytest tests/test_flag_review.py -q` from `dwr/` on December 18: `10 passed` in 1.79 seconds. Agent 7 did not repeat the browser session and did not re-run ruff.

### What the DWR patch does

Issue 92, open, P0, filed by perryg83 on October 26, 2026, no comments, no assignee. https://github.com/DWR-QA-Program/caldata-dsa-outlier-tool/issues/92

On main, one toggle of a point that fails two tests stores an override, leaves the automated series true, draws the point as Pass with hover `None`, and writes an empty outlier cell. If a manual flag is also stored on that point, the plot drops both test names and draws only `Manually flagged`. The machine series stay true. Passing points on a large file are sampled, so a cleared point painted as Pass can disappear from the plot. The review sidebar counts stored failures and does not say a person cleared them.

The patch draws a point with stored automated failures and an override as `Cleared by reviewer`. The hover says that first, then names the automated tests. The category is always drawn. Toggle on a machine failure records the override and drops any manual flag on that same point. A second toggle restores the machine display. A manual flag is added only on a point the tests passed. `Clear flags` records the same clearance and stays cleared if used again. Undo and redo restore the previous sets. Rerunning a test overwrites that test's series and leaves the clearance in place while the new series still fails the point. If the new series no longer fails it, the plot and the export stop calling it cleared. `od_results` is not deleted by a review action.

The Shiny session used `evidence/issue-92/synthetic-wide.csv`: twelve hourly rows, pH and temperature. pH 9.5 fails only the range test. pH 14.0 and pH 0.2 fail that test and a z-score. Temperature 55 fails both of its tests. Clear flags on the two multi-test points drew open circles, legend `Cleared by reviewer`, and the sidebar moved to counts with a cleared tally. Clearing the selection again left the same counts. Toggle on pH 9.5 cleared it. Toggle on a passing point added `Manually flagged`. Undo and redo worked, and the cleared points stayed cleared. Rerunning tests left the clearances and the manual flag on the plot. The downloaded CSV is `evidence/issue-92/app/exported.csv`. Cleared pH rows have a blank `pH_outlier`, the test names only in `pH_automated_tests`, and `pH_reviewer` = `Cleared`. Temperature 55 was not cleared and still shows both test names in `Temp_outlier`.

`tests/test_statistical_functions.py` has two failures on this base without these edits: `test_spike` expects 44 flagged points and gets 71, and `test_rate_of_change` calls `threshold_value`, which `rate_of_change_test` does not accept. Those tests were not changed. They are not evidence for or against this patch.

### What the Benefits 4395 patch does

https://github.com/cal-itp/benefits/issues/4395. Opened by jgravois on December 14, 2026. The agency admin lists enrollment flows by `EnrollmentFlow.__str__`, which returns the public badge. "CalFresh cardholder" appears on more than one flow. `system_name` is not unique either. Attaching the wrong flow attaches the wrong eligibility configuration. That is a staff mistake at configuration time. It is not the rider-facing failure in issue 4376.

The patch labels the agency widget `{system_name} - {public label} (#{pk})`. `EnrollmentFlow.__str__` is unchanged, so the rider-facing badge stays as it is. Agent 4 recorded `1 passed` on the new test and `17 passed` on the admin module, SQLite, Django admin not clicked in a browser.

Scotchester, a member, wrote on December 14 that the idea is good and that it may be unnecessary if the CalWORKs badge has to change. He said to hold. Two people marked the comment with a thumbs-up. On December 18 the hold still stood. The patch does not edit the public label, so a later badge decision does not invalidate the diff. It becomes unnecessary only if the data is then edited so every public label is unique.

### Ready for review

The DWR GitHub comment in `DELIVERY.md`. Not the pull request. The proposed public text is reproduced in `APPROVAL_PACKET.md` and `TECHNICAL_PACKET.md`. Open a pull request only if perryg83 asks for one. The comment says the extra columns can be dropped and the plot change can stand alone.

### Blocked

The Cal-ITP 4395 pull request is tested and is not awaiting approval. Do not open it while the December 14 hold stands.

### Stopped, and why

| Issue | Why there is no patch from this project |
| --- | --- |
| State Web Template issues 281, 289, 290 | Pull request 292 was merged October 27, 2026. The code is on main. Latest GitHub release is still v6.6.0, August 3, 2026, so an agency that installs the released package does not have the fix until a release is cut. That release is not this project's patch. |
| Benefits issue 4376 | Rider-facing. When tokenization succeeds and INIT returns no TransitAccount, `enroll` raises `AttributeError` on `None.Id` and the rider gets the generic exception path. Reproduced December 17 against main. Pull request 4378 is an open draft by the issue author, updated December 17. No second implementation. |
| Benefits issue 4400 | Safari stops animating an in-person loading bar. The author has a branch and said to wait for the next slush. The submit still proceeds. Not treated as the enrollment failure. |
| Benefits issue 3728 | Failure to prove identity shown as ineligibility. The maintainers opened it as an epic on May 12, 2026, with acceptance criteria, and issue 4175 specifies the access-denied page. Not drafted, because it would duplicate specified work, and because the only Benefits patch this project holds is on hold. |
| DWR issue 97 | A view of only the outliers, for a scientist sitting beside Hydstra. After the issue 92 patch, a non-empty outlier cell is the unresolved list, and the clearance is in the reviewer column. No second screen was added. |
| DWR issue 22 | A JSON Schema for data-dictionary files. `schema.py` still says this validation does not exist. It does not fix a decision on a file that already loaded. Not written. |
| `cal-itp/data-infra` issues 5455 and 5900 | 5455 is assigned. 5900 is a validator upgrade. Left alone. |

### Maintainers, merge, and deploy

DWR: MIT. No CONTRIBUTING file. Commits and merged pull requests are from JamesSLogan, perryg83, mbobra, and OneGneissGuy. `pyproject.toml` lists Monica Bobra at innovation.ca.gov. No merged pull request from anyone else was found. Main last moved October 21, 2026. A merge to main deploys staging (`.github/workflows/deploy-staging.yml`). The Azure workflow deploys branch `dwr-deployment-testing`, which is `a151593e`, February 19, 2026. Main is 27 commits ahead of the merge base; that branch is 6 commits ahead of the same base. There are no GitHub releases. A merge to main would not move the February deployment branch and would not be a release.

Agent 4's forecast, labeled as the optimistic case and not a likely one: earliest merge the week of January 12, 2027, about four weeks out, and only if a comment goes up now and perryg83 accepts the plot and the two new columns without a rewrite. There is no record of an outside patch landing.

Benefits 4395: AGPL-3.0. CODEOWNERS assigns the tree to `@cal-itp/benefits-admin`. The project merges several times a week, including outside the core group for documentation. No recent merged pull request from outside that group was found that changes enrollment behavior. A merge to main is not production. Production deploys from an annotated tag `YYYY.0M.R`. Latest tag `2026.11.1`, November 20, 2026. No next tag is scheduled. While the hold stands, there is no merge date.

### Remaining technical risk on the DWR patch

The export is wider. A reader that takes the last column as the outlier column would now read the reviewer column. A reader that selects `{analyte}_outlier` by name is unchanged. The tool does not import this file back into Hydstra. Issue 97 says scientists compare it beside Hydstra.

A clearance is remembered by row index. Replacing the file, or a rerun that stops failing that row and later fails it again, applies the old clearance without a new click. That matches the existing rule that a rerun must not throw away a reviewer's decision.

### Files

- `DELIVERY.md`
- `0001-dwr-issue-92-clear-multi-test-flags.patch`
- `0002-benefits-issue-4395-unique-flow-label.patch`
- `evidence/issue-92/` (CSV, HTML, PNG, export)
- The two local clones under `repos/`. Do not treat the clones as the submission. The patches are the submission diffs.

## Agent 5 — benefits recommender, Engaged California, and the systems that do not take a patch

Directory: `execution/sprint10/agent-5/`. `FINDINGS.md` covers December 17 and the December 18 continuation. The later documents are `benefits-recommender/PULL_REQUEST.md` and `engaged-california/ISSUE.md`, `ANALYSIS.md`, and `proposed_prompt_schema.md`.

### Tasks assigned

California public-service systems that use automated output in front of a person: the benefits recommender, Engaged California sortition labels, AskCA, CalHR skills matching, the data.ca.gov assistant, the 2023 drinking-water shortage repository, and the named civic-technology partners.

### What was completed

A benefits-recommender patch and test, checked against a local fixture and not sent back to the production API. An Engaged California issue draft that asks the maintainers which population the sortition denominators use. A synthetic evaluation design for AskCA that was not run. Read-only notes on CalHR, data.ca.gov, the drought repository, and U.S. Digital Response. No pull request and no issue has been opened.

### What changed on December 18

The December 17 Engaged California note treated a coerce-to-mix repair, matching the SQL comment, as the direction of a patch. The December 18 issue does not. It shows three treatments on a 12-person synthetic fixture and asks the maintainers to pick one. Neither SQL candidate is proposed for merge. The prompt-vocabulary edit is separated on purpose, because it does not answer the population question and does not relabel rows the incremental model has already stored.

The benefits pull-request note records 9 tests, passed December 18, and a local browser check inside a shadow root. `FINDINGS.md` still says 8 tests passed on December 17. Agent 7 re-ran `node --test language-fallback.test.js` on December 18: 9 passed, 0 failed. The ninth test documents a pre-existing repository test defect. It is not a production incident: `tests/http-test.js` compares `link.id` with `"CALFRESH"` while the sample and the live API use lowercase ids, and it passes an already-parsed `json()` result to `JSON.parse`. The GitHub workflow deploys pull requests and does not run that test. The patch does not fix that test file.

### Benefits recommender

Repository: `cagov/benefits-recommender`, MIT, main `8f52fc34c33eef6a6e38114a4dc5b1195054953f`, commit time December 18, 2026 at 01:11 UTC. Operating system: `https://cdn.innovation.ca.gov/br/cagov-benefits-recs.js` and `https://br.api.innovation.ca.gov`. Office of Data and Innovation. Visible history is `xjensen`, `zakiya`, `javier-avitiavelazquez`, and `jbum`. December 2026 merges are by Javier Avitia-Velazquez. No CONTRIBUTING file. No outside contributor in the visible history. Acceptance is plausible and not established.

On December 17, a public `GET` with `language=es` returned `language.selection` = `es`, a Spanish header, Spanish CalEITC and WIC cards, an English tagline ("You might be able to get:"), and a Los Angeles fires card whose lead and catalyst were English while the link's language field was `es`. The HTML put that English card under the Spanish heading and set no `lang` attribute. The same shape is in `assembleLinks` on main: missing translations are filled from English, and the requested language is then stored on the link.

The patch keeps `language` as the language the caller asked for. It adds `contentLanguage`, `leadLanguage`, `catalystLanguage`, and `urlLanguage`. The HTML sets `lang` on the heading and on the lead and catalyst when the code is a short token, sets `hreflang` on the link, and shows the language name when the text is not in the requested language. A Spanish card does not get the note. A Spanish lead with an English URL is `mixed`, and the HTML does not emit `lang="mixed"`. A missing English object no longer throws and fails the whole response. The shuffle in `rules.js` is untouched. The id, lead, catalyst, and URL of each card are unchanged when the English fields exist. The patch does not translate the fires card. The widget beacon still records the page language, not the language of each card. That is a follow-on, not this patch. The HTML still does not render the tagline, so an English tagline is not newly shown.

The browser check, recorded by Agent 5 and not repeated by Agent 7, used a local page in a shadow root. The accessibility tree showed the Spanish heading with language `es`, the fires lead with language `en` and a visible name ending in "English," and the CalEITC lead with language `es` and no English note. It did not request the production API.

Five English `GET` requests the same evening returned four different sets of three links. The host selection was null. The header says "Check if you are eligible for even more benefits." The API does not collect the facts eligibility would require. That is a limit of the product. The patch does not change it. A matched host does remove the self-link; that was checked once and is not a full catalog audit. `getThrottles` returns an empty list if the throttle lookup throws, which means a `limit: 0` kill switch does not apply. That path was read and not executed. It is not in the patch.

Merging the repository does not update the API or the CDN. Those change when the production deploy runs. Agent 5's calendar, counted from December 17 and only if a pull request is opened: two weeks, the pull request can be open (feedback, not a review); three weeks, a review is possible because the repository took a dependency pull request on December 17; four weeks, a merge is possible because the diff does not change which links appear. This packet does not estimate the production deploy inside four weeks.

### Engaged California

Repository: `cagov/caldata-engaged-california`. Main `eb56998838b8b5e7f42d5dd267283a76fd39853e`, November 19, 2026. A scheduled pipeline run succeeded November 21, 2026. Practical acceptance authority, from the commit history and from the review on pull request 179: `summer-mothwood`, `carlhollingsworth`, `mmarks13`, `haaspt`, `ian-r-rose`. No documented path for an outside pull request. No warehouse query was run. Nothing in the issue is a count from the AI-impact survey, and it is not a claim that a published chart or the discussion group was wrong.

`int_govocal_sortition_candidates.sql` maps the exact strings `pro`, `anti`, and `neutral` to `pos`, `neg`, and `mix`, then keeps a candidate only when the mapped value is one of those three. The `coalesce(..., 'mix')` in the select list does not run for rows the `where` removes. A left join plus that `where` also removes candidates who have no label row. The strings that do not survive include `POS`, a blank, a null, and any other word. The prompt uses three vocabularies at once: headings `POS` / `NEG` / `MIX`, JSON schema `pro|anti|neutral`, exemplar seed and column description `pos` / `neg` / `mix`.

The targets model counts age, gender, race and ethnicity, region, field of work, and the AI label from the same rows. A person dropped for the label is dropped from the age count. For age, gender, race, and field of work, the same model already turns a missing answer into `Non-response` and keeps the person. The label does the opposite. The comment above the label join says unexpected values are converted to `mix`. The `where` deletes them. Converting them to `mix` would also be the wrong repair if the published definition of Mixed is ambivalence or conditional support: a missing classifier output is not that. The published method page treats a skipped demographic answer as its own Non-response group and scales the other targets. It does not say that a missing stance label removes the person from the demographic quotas. Using that paragraph as proof that missing labels must stay in the pool would stretch it. The issue asks the maintainers which rule they want.

On the 12-person fixture, all of whom pass eligibility: the current `where` keeps 8 (age 18–24 is 3; age 45–64 is 0; stance pos 3, neg 3, mix 2). Coerce-to-mix keeps 12 and moves mix from 2 to 6. Case-fold plus Non-response keeps 12, case-folds `POS` to `pos`, and leaves 3 as Non-response. With 3 Non-response rows out of 12, the existing target formula sets that share to 0.25 and multiplies every other stance target by 0.75. The 0.25/0.25/0.50 numbers used to check the arithmetic are an assumption. The method page says the sentiment target was a 25/25/50 split, and the extracted text does not say which label receives 50.

Downstream effects of the Non-response reading, which need a yes before anyone builds it: demographic shares of the pool change; the stance quota gains a fourth value and the other stance targets scale; the notebook reads every row of the targets table, so new people and old targets would hand the library a value it has not been given a quota for; a speaker who newly matches gets a sortition field-of-work rollup, and the stance display stays "None specified" because the speaker model does not map Non-response to Mixed.

Other findings that are not the count defect:

- Issue 180 asks both copies of the respondent filter to reference the mart. The predicates are not the same. The label model requires `publication_status = 'published'` and at least one non-empty open-text field. The exemplar model does not apply the text filter. The mart keeps `publication_status <> 'draft'`. Substituting the mart would not preserve the non-empty-text rule. Leave issue 180 open as a cleanup.
- A null age is removed by `age <> 'Under 18'` before the CASE that would have mapped it to Non-response. A null gender is not removed there and becomes Non-response. The label proposal does not change that split.
- The JSON extractor `REGEXP_SUBSTR` with `\{[^}]+\}` returns null when a rationale contains `}`. Under the current filter, that respondent is removed from every stratum.
- The human taxonomy in `phase2_transcript_curated_theme_tags.sql` was read and no defect was asserted. Renaming a concept changes its id. Rewording only the description does not, and the model comment says a full refresh is required. That limitation is documented.
- `govocal_user_counts.sql` left-joins the same mapper and does not drop the row. A survey-wide count and the sortition denominator are not the same query.
- The published method page describes 2,702 published responses and 2,194 people interested in a discussion, then poses the lottery as 2,170 interested people. The trace does not explain the difference of 24.

Agent 5's four-week calendar: the issue can be open in two weeks; a reply is possible in three and is not incorporation; the prompt-only edit could be merged in four weeks if they want one vocabulary for labels not yet written; the sortition change should not be treated as likely inside four weeks.

Agent 7 re-ran both Python files on December 18. Both passed. They do not connect to Snowflake.

### AskCA, CalHR, data.ca.gov, drought, partners

**AskCA.** Eight prompts were written and not sent. The gap they target is an official source that is not a step the person can take: wrong government, closed program, wrong language, conflicting dates, or a strength label on a classification whose minimum qualifications are unmet. The published U.S. Digital Response method, as described in the September 9, 2026 Governor's Office release, checks legitimate government sources and accurate answers. It does not say this case was tested. Registration requires age 18 or older and California residency. This review did not try to register. A Los Angeles TACO item dated October 22, 2026 said the prototype was open until November 1. On December 17 the homepage still showed a chat box. That does not settle whether new signups are open. The feedback controls are a thumbs-down and a survey. Stanford RegLab and U.S. Digital Response own the method. There is no public repository. The prompts are in `askca/SYNTHETIC_EVAL.md`. Do not send them as a contribution.

**CalHR skills matching.** Pilot at `https://calcareers.ca.gov/Core/search/classification/`. The page says results do not determine minimum qualifications, examination eligibility, or a hiring decision. No resume was submitted. No in-page feedback form and no public repository were found. The Sacramento Bee reported on October 19, 2026 that a law-professor curriculum vitae returned "Attorney III, Political Practices Commission" and "Tax Counsel III." The class specification for Attorney III, Fair Political Practices Commission, class code 6204, requires five years of legal experience in the practice of law, and State Bar membership before appointment. Teaching is not on that list. This review did not re-run the tool, so it does not confirm the Bee's result. Prompt 7 in the AskCA file is the unsent check. Do not upload a resume to create a test.

**data.ca.gov.** The documented MCP server is the public CKAN API at `https://mcp.data.ca.gov/mcp`. No official source repository was found. Three public reads: a `benefits` search returned 85 datasets, the first being Hospital Community Benefit Plans; a count of Drinking Water Watch public water system facilities returned 7603; one of those names had a leading space. Those are properties of search and of one published table. They are not a patch.

**Drinking water.** `CAWaterBoardDataCenter/ODA-Drought-RA-2023` was last pushed January 30, 2025. No license and no issues. The State Water Board's 2025 needs-assessment appendix scores drought shortage with the Department of Water Resources Drought and Water Shortage Risk Scoring Tool, not with this repository. DWR's September 16, 2026 update is the Water Shortage Vulnerability Explorer. No code change is proposed.

**Partners.** U.S. Digital Response, Stanford RegLab, Anthropic, the Department of Technology, and 211 are named on AskCA. They are not intakes for an outside code contribution. A U.S. Digital Response volunteer is matched when a project fits, a match is not guaranteed, a government partner's request is staffed starting within two to four weeks, and engagements typically run two to four months. From December 17, that route does not land a California system change by February 15, 2027.

### Ready for review

The benefits-recommender pull request, as a yes-or-no on opening it. The Engaged California issue, as a yes-or-no on posting the question. Do not open the sortition pull request from this packet.

### Blocked

AskCA, CalHR, data.ca.gov, and the drought repository have no patch path that can be approved. The Engaged California SQL change is blocked on a maintainer's choice. The issue that asks for that choice is not blocked.

### Files

- `FINDINGS.md`, `SOURCE_SHAS.txt`
- `benefits-recommender/PULL_REQUEST.md`, `PATCH.diff`, `language-fallback.test.js`, `current/`, `proposed/`, `preview/`
- `engaged-california/ISSUE.md`, `ANALYSIS.md`, `proposed_prompt_schema.md`, `proposed_sortition_labels.sql`, `proposed_coerce_to_mix.sql`, `population_test.py`, `population_fixtures.py`, `label_contract_test.py`, `source/`
- `askca/SYNTHETIC_EVAL.md`

## Agent 6 — bed-capacity comment, inventory, and the decision not to send two letters

Directory: `execution/sprint10/agent-6/`.

### Tasks assigned

A master inventory that keeps every earlier candidate, including rejected ones. A search for one further fast, written, remote contribution about how a system is evaluated or how a person uses its output. A decision on the December 17 POST and SAM letters. Transfer-application labels. A calendar through February 15, 2027.

### What was completed

The bed-capacity comment, revised December 18. The inventory, the rejected-and-deferred list, the calendar, the framing note, and `NEWLY_VERIFIED.md`. Agent 6 does not send another agent's copy.

### What changed on December 18

The bed-capacity letter no longer asks a hospital to report a psychiatric-unit count to only one system. It asks the notice to name, for each displayed count, the authoritative source, the rule for a conflicting update, how the displays stay synchronized, and the time of the count. Crisis-stabilization capacity stays distinct from a physical bed. Any total has to say whether it adds beds, service slots, or both, and a combined total is not labeled as a count of beds. The draft's definition of an available bed is left as written. The staffing point is limited to recording a staffing change in the source system, showing freshness, and not leaving a stale available count. It does not ask for a staffing audit. Gender, if kept, is unrestricted, restricted, or unknown or unavailable. No clinical categories are proposed. The citation correction is unchanged: section 131405(b)(1) has no subdivision (d); the prohibition on personal information and personal health information is the last sentence of section 131405(b)(2); section 131405(d) is the authority to use an information notice.

The user confirmed on December 18 that the insurance consultation was submitted. Agent 6 records that, and records that `execution/SUBMISSION_LOG.md` has no row for it. Agent 7 confirmed the log still has no CDI match. That gap is a documentation task. It is not a reason to resend.

No other new packet was verified on December 18. Register 51-Z was scheduled for that day. The OAL December index, checked that day, still ended at No. 50-Z, December 11.

### The bed-capacity comment

Draft Behavioral Health Information Notice 26-0XX, December 8, 2026. To: BH-CONNECT@dhcs.ca.gov. Subject: `Feedback on BCDS BHIN 26-0XX`. Deadline: December 23, 2026. No hour is stated. Send during the business day. Phrase: `approve DHCS bed-capacity comment`.

This is not a Government Code section 11340.6 petition. Health and Safety Code section 131405(d) lets the Department implement the chapter by an information notice. Section 131405(c) exempts lists and instructions from the Administrative Procedure Act only if they are filed with the Secretary of State and published in Title 17. The comment asks for sentences in the notice. It does not ask for a regulation or a penalty.

On the morning of any send, the draft PDF must still contain all four of these: footnote 2's 15-minute source-system clock, footnote 4's crisis-stabilization definition, the phrase "stated gender as appropriate," and the citation "subdivision (d) of Health and Safety Code Section 131405(b)(1)." If any of the four is gone, delete the point that depended on it.

No separate data dictionary or transmission specification was posted. Footnote 6 is marked in the data-element paragraph and its text was not recovered from the PDF extraction. The comment does not depend on it. The Department of Public Health's HBEDS page, updated August 28, 2026, says DHCS will ask specified behavioral health facilities to submit data to HBEDS. The December draft describes a separate solution and names Juvare LLC. The comment does not assert that those descriptions cannot both be true. It says they do not tell a hospital or a placement user which count controls. Do not write a separate comment to HBEDS@cdph.ca.gov.

Early-adopter onboarding is "no sooner than January 2027." Full participation is "no sooner than July 2028." Those are implementation floors, not dates by which a sentence will be adopted. The Department did not promise a written answer.

### POST and SAM — do not send

The October 8, 2026 POST guidelines glossary defines an automated decision system as technology that makes, assists, or informs decisions, "often with little or no human intervention." Title 2, section 11008.1(a), and Labor Code section 1520, are broader. The glossary says that if the law provides a definition, that definition supersedes the glossary. Sections 2.1, 4.1, and 4.3 already tell an agency to evaluate a system that influences an employment, investigative, or disciplinary decision, including a system a person facilitates. A different definition, by itself, does not change that evaluation. The December 17 letter in `execution/sprint9/guidance-post-sam.md` stays in that file. Do not send it.

SAM 4940.3, live page headed "Revised: 11/2026," still attributes verification and validation sentences to "[IEEE-STD-610]" and then says IEEE-STD-1012 will guide the activities. The one-vendor limit appears in two consecutive bullets. PS-034, December 7, 2026, says the update provides flexibility in IV&V reporting for differences in entity size and structure. The July 2026 track-changes PDF does not show that size-based exception, and it still cites IEEE Std 610. The live section already tells agencies to use IEEE 1012. Deleting a duplicate sentence does not change a test. A request to add a consequential-decision record to IV&V would repeat the CDT letter. Do not send the December 17 SAM letter. Do not draft a second CDT letter about IV&V.

Agent 6's December 17 decision not to draft a State Bar comment is superseded by Agent 1. Do not write a second State Bar comment from Agent 6's directory.

### Where Agent 6 is behind the other agents

These are not small wording differences. Use the owning agent's December 18 file.

1. Wildfire deadline. Agent 6's inventory and calendar say: if a same-day page states January 15, 2027, do not send on December 23; hold and ask again. Agent 1's December 18 letter says the bracket on the page is January 15, **2026**, which is not a functioning extension, and that a later published date is not a reason to hold the letter. Send promptly after approval. Re-read the deadline that morning so the comment is not sent after the period has closed.
2. CDT date. Agent 6's inventory says the earliest plausible posted question Agent 2 records is January 30, 2027. Agent 2's December 18 packet says January 30 is the form-transition date and is not an FAQ publication date, and that nothing makes a posting by February 15 likely.
3. DWR tests. Agent 6 says six tests passed on December 17 and the Shiny session was not clicked. Agent 4's December 18 note says 10 tests passed and the session was driven. Agent 7 re-ran the 10 tests successfully. Agent 6's `TRANSFER_FRAMING.md` also says no Workstream A item has the label "technically tested." That sentence is stale. The same file correctly records the user's December 18 confirmation that the insurance comment was submitted.

Agent 6's rankings remain useful as a qualitative order. They are not probabilities. Where a rank depends on the January 30 date or on the wildfire hold rule, ignore that dependency and use Agent 2 and Agent 1.

### Files

- `dhcs-bcds-comment.md`
- `MASTER_INVENTORY.md`
- `NEWLY_VERIFIED.md`
- `REJECTED_DEFERRED.md`
- `TRANSFER_FRAMING.md`
- `JANUARY_CALENDAR.md`

---

# 2. Disagreements, uncertainties, and limitations

| Point | Current instruction |
| --- | --- |
| Which wildfire letter, and whether to wait if the Department extends the period | `execution/sprint10/agent-1/C_CDI.md`. Do not wait out an extension. Do not send the Sprint 9 letter. |
| Whether January 30, 2027, is a CDT publication date | It is not. `execution/sprint10/agent-2/CDT_PACKET.md`. |
| Whether any technical contribution has been tested | Four have. Agent 6's framing sentence that none has is stale. |
| Whether the DWR patch should be a pull request | No. Comment on issue 92 first. The export columns are a design choice the Hydstra reviewer has not accepted. |
| Whether Engaged California has a merge-ready patch | No. The issue asks which of three populations is intended. Both SQL files are local candidates. |
| Whether the August 2026 DMV section 100 filing already fixed the form names | Unknown. The free display Agent 3 could read does not contain the operative article. Do not mail until it is read. |
| Whether Register 51-Z, scheduled for December 18, contains a new proceeding | Not on the OAL December index when Agents 2, 3, and 6 checked on December 18. Agent 7 did not repeat the check. Read the index again before mailing a petition or treating "no new rulemaking" as current. |
| Whether the insurance comment was submitted | Yes, by the user's confirmation on December 18. The sent copy is missing from the repository and from `execution/SUBMISSION_LOG.md`. Do not resend to create the copy. |
| Benefits-recommender test count | 9 tests in the file Agent 7 ran. The "8 tests" sentence in `FINDINGS.md` is the December 17 run. |
| Agent 3's "10 to 15 percent" for the hiring-record petition | Agent 3's judgment. It is not a probability this handoff adopts. The disposition is: do not mail it with the citation petition; a grant is not the expected result; Article 5 would not finish by February 15. |
| Early Start and the citation petitions as human–AI work | The citations make the employment automated-decision definition point at the subsection that defines "employment benefit." They add no duty. Early Start is prior-written-notice timing. Do not describe either as an evaluation method. |
| Personal information | Every public comment and petition below exposes at least a name. Several expose an email or a mailing address by statute or by the agency's notice. No telephone number is required on any of them, and none should be added. |

Estimates in the inventory are the agents' reading of published schedules and of how an office edits its own document. They are not acceptance probabilities. Where no date is published, the inventory says so.

---

# 3. Master inventory

Sixty-eight opportunities and screened leads are recorded below, numbered 1 through 68. Twenty-seven have a current draft, a held sentence, a submission, or a tested patch. The other forty-one were rejected, deferred, closed, already done by someone else, or not advanced. The missing insurance sent-email is a documentation task. It is not a sixty-ninth opportunity.

"Two-week outlook" means about January 1, 2027. "Three-to-four-week outlook" means about January 8 to January 15, 2027. "February 15 outlook" means February 15, 2027. "Meaningful result" means official text, a maintainer merge, or a deploy that contains the change. A filing, a receipt, a mandatory answer, and a comment period are not that result.

Narrative connection means the connection between the specific change and work on human–AI systems: reliable automated analysis, human judgment, verification, uncertainty, and consequential decisions. A connection to the agency's name is not enough.

## Active, submitted, or held

### 1. Department of Health Care Services — bed-capacity notice

| Field | Record |
| --- | --- |
| Institution | California Department of Health Care Services |
| Contribution | Four sentences in draft BHIN 26-0XX: name the authoritative count and the conflict rule; show bed versus service slot and do not label a mixed total as beds; record a staffing change in the source system and do not leave a stale available count; if gender is kept, define unrestricted, restricted, and unknown or unavailable, and cite section 131405(b)(2) rather than a subdivision that does not exist. |
| Owner | Agent 6. `execution/sprint10/agent-6/dhcs-bcds-comment.md` |
| Status | Drafted. Revised December 18. Awaiting approval. Not submitted. |
| Final file | Same path. Verbatim text in `APPROVAL_PACKET.md`. |
| Submission mechanism | Email to BH-CONNECT@dhcs.ca.gov. Subject: `Feedback on BCDS BHIN 26-0XX`. |
| Submission deadline | December 23, 2026. No hour stated. Documented on the Department's December 8 draft-notice index. |
| Earliest plausible meaningful result | A later notice or posted specification that contains the sentences. No date. Early-adopter onboarding "no sooner than January 2027" is not this result. |
| Two-week outlook | The comment can have been received. The notice can have been edited only if the Department chooses to use the sentences while it is still writing. That is possible and not promised. |
| Three-to-four-week outlook | Same. A posted notice in January would be early-adopter timing, not evidence these sentences were adopted. |
| February 15 outlook | Still the least obstructed path to official text in this window, because the Department edits the notice itself and asked for comments. Acceptance is not the expected result. Full participation is no sooner than July 2028. |
| External validation | The later BHIN or the posted data-element specification contains the sentence. An email is not that notice. Do not claim the comment caused the sentence unless the Department's writing says so. |
| Community impact | A person searching for a placement can tell which count is current, whether it is a bed or a service slot, and whether gender was reported. |
| Narrative connection | The display is already described as supporting a placement decision. The comment is about whether a person can verify the unit, the freshness, and the source of an automated or compiled count before using it. |
| Remaining blocker | Morning-of PDF check of the four quoted strings. |

### 2. Department of Insurance — wildfire risk-scoring checklist

| Field | Record |
| --- | --- |
| Institution | California Department of Insurance, Model Advisor / PRID checklist |
| Contribution | Point tier detail at Guideline M-6 rather than M-5. Require a new version when methodology, fitted parameters, or segmentation rules change the score on a fixed reference set, or when the organization knows the change can do so outside that set. A routine property-data refresh does not, by itself, create a version. Name the score or tier in the component table and the repeatability disclosure. Require an as-of date or as-of rule for features, grouped only when they share one rule. Where breakpoints were fit to an observed outcome, report tier means on observations that were not used to choose the breakpoints. |
| Owner | Agent 1. `execution/sprint10/agent-1/C_CDI.md` |
| Status | Drafted. Revised December 18. Awaiting approval. Not submitted. |
| Final file | Same path. Sprint 9 draft is superseded. |
| Submission mechanism | One email to CDIModelAdvisor@insurance.ca.gov. Subject: `Wildfire Risk Scoring and Segmentation Model Checklist Public Comment`. Do not also mail it. |
| Submission deadline | The page and the current PDF say close of business, December 23, 2026, and then a bracket naming January 15, 2026. That bracket is not a functioning extension. Re-read the page the morning of the send. If a later date has been published, send after approval anyway. Do not wait because the period was lengthened. Do not send after the period has closed. |
| Earliest plausible meaningful result | A final checklist posted by the Department that contains one of the sentences. The Department has said it may revise the draft and publish a final checklist. No publication date is stated. |
| Two-week outlook | The comment can have been received. A final checklist is not a two-week event on any published schedule. |
| Three-to-four-week outlook | Staff review could be underway. Publication is possible and not scheduled. |
| February 15 outlook | Publication before February 15 is possible and not scheduled. The checklist is not a title 10 regulation. |
| External validation | The final checklist on the Department's page contains the sentence. |
| Community impact | A scoring model used in residential wildfire rating or underwriting would version a real methodology change, disclose features that already contain the outcome, and not treat in-sample tier means as validation. |
| Narrative connection | Direct. The request is about what counts as a new model, what a feature knew at the time of the score, and whether a tier result was computed on data held out from the choice of the tiers. |
| Remaining blocker | Morning-of re-read of the deadline sentence and the current PDF. |

### 3. State Water Resources Control Board — ELTAC laboratory worksheet

| Field | Record |
| --- | --- |
| Institution | Environmental Laboratory Technical Advisory Committee, advising the Environmental Laboratory Accreditation Program of the State Water Resources Control Board |
| Contribution | Clarify whether a tool that proposes an integration is the Tier 5 example, the prohibited interpretation of raw instrument data, or a third case. Where the use is permitted, require a comparison with results the accredited method has already established, on a set that includes four challenge categories and is sized to the method, before a reported result depends on the tool. A reading for plausibility does not meet it. A failed comparison is corrected and run again before reportable use. |
| Owner | Agent 1. `execution/sprint10/agent-1/B_ELTAC.md` |
| Status | Drafted. Revised December 18. Awaiting approval. Not submitted. |
| Final file | Same path. Letter and appendix. |
| Submission mechanism | One email to Christopher.Hand@Waterboards.ca.gov, asking him to circulate the writing and to confirm the members received it. Not the Zoom registration. Not elapca@waterboards.ca.gov. Not a Government Code section 11340.6 petition. |
| Submission deadline | In time to be circulated before 10:00 a.m. Pacific Time on December 23, 2026, if that meeting is still listed that morning. If it is not listed, hold the letter for the next noticed meeting. The December 23 phrase does not automatically cover a later meeting. |
| Earliest plausible meaningful result | A posted worksheet or framework that contains the comparison or the clarification, if the members edit on December 23 and staff posts the revision. Otherwise the first meeting of the new series after its notice is posted. |
| Two-week outlook | The email can have been sent. Circulation is Mr. Hand's act. A discussion is not a revised worksheet. |
| Three-to-four-week outlook | If December 23 does not edit the draft, the announced January 20, 2027 series date is the next occasion, and that notice was not posted as of December 17. |
| February 15 outlook | A posted draft is possible because the subcommittee is still writing. It is not promised. A regulation is not available by this date. Full ELTAC vote is a later step. The next listed full meeting after January 20 is March 17, 2027. |
| External validation | The revised worksheet or framework on the ELTAC meetings page, or minutes of a full ELTAC vote, containing the comparison or the clarification, with this writing in the circulated materials. |
| Community impact | A laboratory would not treat an artificial-intelligence integration, concentration, or quality-control call as an analytical result on the basis of a plausibility reading. |
| Narrative connection | Direct. The appendix is a verification procedure: independent established results, pre-written criteria, a failed comparison that blocks reportable use, and a new comparison after the model or the data path changes. |
| Remaining blocker | Morning-of check that December 23 is still listed. Circulation is not guaranteed by the email. |

### 4. State Bar of California — rules 1.1 and 5.1

| Field | Record |
| --- | --- |
| Institution | State Bar of California, Committee on Professional Responsibility and Conduct, then the Board of Trustees, then the California Supreme Court |
| Contribution | Three sentences inside the recirculated comments. A citation to a client or another party is verified for existence, accuracy, and context by comparison with the authority, not by the generating system's assurance, and the comment cites section 6068.1 on that sentence. Firm policies address lawyers' use, and a review does not carry forward after a change in the model, the instructions, or the connected tools that can alter the legal output. A filing or legal advice is reviewed before the system submits or sends it. |
| Owner | Agent 1. `execution/sprint10/agent-1/A_STATE_BAR.md` |
| Status | Drafted. Revised December 18. Awaiting approval. Not submitted. Agent 6's earlier decision not to draft is superseded. |
| Final file | Same path. |
| Submission mechanism | Once, through the public-comment form: https://fs16.formsite.com/SB_RRC/uh7dlum2mc/index. Upload the letter. Email coprac@calbar.ca.gov only if the form will not take the upload. Do not do both. |
| Submission deadline | January 12, 2027, 11:59 p.m. Documented on the public-comment page read December 17. Re-read the clean PDF that morning. |
| Earliest plausible meaningful result | A Board recommendation adopted February 18–19, 2027, if the Board does not recirculate again. Supreme Court approval is later. That Board date is after February 15. |
| Two-week outlook | The comment need not have been filed. Filing early does not move the Board date. |
| Three-to-four-week outlook | The comment can be on file. COPRAC has no posted meeting after January 12. Consideration is not adoption. |
| February 15 outlook | A filed comment can exist. Board adoption on the calendar Agent 1 read does not. Court approval does not. A further recirculation moves a petition toward May 20–21, 2027. |
| External validation | A Supreme Court order approving a comment that contains the sentence, with the Board record showing the sentence came from this comment. A form receipt is a submission. A COPRAC agenda is consideration. A Board vote to transmit is an intermediate act. |
| Community impact | A lawyer citing authority to a client, or transmitting a filing the system prepared, would have a stated verification step and a stated time. A firm's old review would not survive a model change that can alter the legal output. |
| Narrative connection | Direct, if the Court approves the sentence. The contribution is the verification method and the time of human judgment, not the fact that the State Bar regulates lawyers. |
| Remaining blocker | Morning-of re-read of Comment [2] to rule 1.1 and Comment [1] to rule 5.1. Comments become public. |

### 5. California Department of Technology — SIMM 5305-F.3 question

| Field | Record |
| --- | --- |
| Institution | California Department of Technology, Office of Information Security |
| Contribution | A new question 21 stating what verification of a consequential generative-AI decision consists of: the employee examines a source the employee can inspect without using the model to describe it; the decision note names the employee, points to evidence the program already retains, and states whether the employee accepted, changed, or rejected the output; if the employee cannot examine that evidence, the output is not a basis for the decision. |
| Owner | Agent 2, Alternative 2. `execution/sprint10/agent-2/CDT_PACKET.md` |
| Status | Drafted. Revised December 18. Awaiting approval. Not submitted. Recommended over the SAM paragraph. |
| Final file | Same path, Alternative 2 only. |
| Submission mechanism | Email to security@state.ca.gov. Subject: `SIMM 5305-F.3 — what verification of a consequential GenAI decision consists of`. |
| Submission deadline | No statutory clock. Send when no dated comment is waiting, so it does not compete with December 23. |
| Earliest plausible meaningful result | The next SIMM 5305-F.3 PDF the Office chooses to post. Nothing dates that revision. |
| Two-week outlook | The email can have been sent. A reply is not required. A posted question is not a two-week event on any document. |
| Three-to-four-week outlook | Same. January 30, 2027, is the assessment-form transition. It is not this outlook. |
| February 15 outlook | A posted question is possible only if the Office chooses to revise the PDF. Agent 2 found nothing that makes that choice likely. A sent email is not the question. |
| External validation | The posted SIMM 5305-F.3 PDF contains question 21. The claim is the posted question. It is not a claim that SAM 4986.12 was amended. |
| Community impact | A state employee using generative AI as a basis for a consequential decision would have a stated record of independent evidence and of the disposition, instead of a note that someone looked at the draft. |
| Narrative connection | The strongest policy fit in the portfolio. The question is about what verification consists of, what does not count as evidence, and what is kept with the decision. |
| Remaining blocker | Morning-of check that question 20 is still the last question and that security@state.ca.gov is still the address. Do not also send Alternative 1. |

### 6. California Department of Technology — SAM 4986.12 paragraph

| Field | Record |
| --- | --- |
| Institution | California Department of Technology, then the Department of General Services as publisher of the State Administrative Manual |
| Contribution | The same four-element record, written as a manual duty after the existing verification sentence, limited to output that is a basis for a consequential decision. |
| Owner | Agent 2, Alternative 1. Same packet. |
| Status | Drafted. Not the recommended February route. Mutually exclusive with item 5. |
| Final file | `CDT_PACKET.md`, Alternative 1. Do not send `execution/sprint8/CDT_RECOMMENDATION.md`. |
| Submission mechanism | Same mailbox, different subject: `SAM 4986.12 — what verification of a consequential GenAI decision requires`. DGS does not receive the email. |
| Submission deadline | None. |
| Earliest plausible meaningful result | A SAM page after CDT review, State CIO signature, a SAM 0020 package, and DGS director approval. |
| Two-week outlook | Not a published section. |
| Three-to-four-week outlook | Not a published section. The ordinary path includes two 10-business-day reviews before signature. |
| February 15 outlook | Not a realistic published section. |
| External validation | The posted SAM 4986.12 page contains the paragraph. |
| Community impact | The decision file must contain the record. This is the binding form of item 5. |
| Narrative connection | Same as item 5, and it would be a duty rather than a FAQ. |
| Remaining blocker | Do not approve it together with item 5. If both phrases are written, send neither until one is withdrawn. |

### 7. California Privacy Protection Agency — opt-out preference signals

| Field | Record |
| --- | --- |
| Institution | California Privacy Protection Agency |
| Contribution | Four separable edits to the December 4, 2026 proposed text, file Z2026-1123-01. Extend the cookie-sync configuration sentence from "GPC signal" to "opt-out preference signal." Correct the section 7026(g) citation from 7025(b)(6) to 7025(c)(6). Where Sec-GPC field lines are still available, honor a line that is exactly `1` and do not decide the combined string `1, 1`. Keep section 7025(h) as noticed and do not add a forwarding duty. |
| Owner | Agent 2. `execution/sprint10/agent-2/CPPA_OOPS_PACKET.md` |
| Status | Drafted. Revised December 18. Awaiting approval. Not submitted. |
| Final file | Same path. Sprint 8 and Sprint 4 copies are superseded. |
| Submission mechanism | Email to regulations@cppa.ca.gov. Subject: `Public Comment on Opt-out Preference Signals (OOPS) Regulations`. The first line of the comment must be `Opt-out Preference Signals (OOPS) Regulations.` Mail only if email cannot be sent, to 400 R Street, Suite 350, Sacramento, CA 95811. |
| Submission deadline | Written comments received by 5:00 p.m. Pacific Time, January 20, 2027. Documented in the notice. Hearing the same day at 10:00 a.m. does not replace the writing. Accommodation requests, if any, are due January 13 at 5:00 p.m. This queue does not include one. |
| Earliest plausible meaningful result | A 15-day modified text that contains one of the changes. If that text is made available January 21, the 15-day period would still be open on about February 5. That text is not adoption. |
| Two-week outlook | Nothing is due. Do not file early in a way that skips the morning-of PDF check. |
| Three-to-four-week outlook | The comment can be in preparation. The deadline is January 20, which is just outside four weeks from December 18. |
| February 15 outlook | A filed comment can exist. Board adoption, Office of Administrative Law review, and Secretary of State filing are not established. A final statement of reasons is not due on this date. |
| External validation | A modified or adopted regulation containing the change. A posted comment is a submission. |
| Community impact | A person using a conforming signal other than GPC would get the cookie-sync configuration the first sentence already describes. The confirmation example would cite the display the person uses. A business that can still read field lines would not drop a lawful `Sec-GPC: 1` because a combined getter returned `1, 1`. A privacy feature would not be read as required to announce the signal on a request that would not have carried it. |
| Narrative connection | Items 1 and 2 are about whether an automated profile-matching system follows the person's instruction and whether the person can see that it did. Item 3 is about not inventing a parser the specification has not adopted. Item 4 is about not putting a privacy tool and an opt-out instruction in conflict. None of them adds a human-approval step. The withdrawn combined-value rule was the piece that most directly concerned ambiguous automated signals. It was withdrawn because the evidence did not support choosing it. |
| Remaining blocker | Morning-of read of the colored PDF. Delete any item a modified text has already fixed. Confirm the W3C server rule for repeated field lines is unchanged, or the comment already defers to the changed rule. |

### 8. California Privacy Protection Agency — DROP section 7614

| Field | Record |
| --- | --- |
| Institution | California Privacy Protection Agency |
| Contribution | The status a consumer reads for a multiple-consumer match should cite section 7613(a)(2)(B), which is the opt-out the auditor already tests, not section 7613(b)(2)(B), which the proposal does not contain. Use "date of birth" consistently in the hashing example. |
| Owner | Agent 3. `execution/sprint10/agent-3/comment-drop-7614.md` |
| Status | Verified December 17. Drafted. Awaiting approval. Not submitted. The December 18 PDF request returned a server error, so the defect was not re-seen that day. |
| Final file | Same path. Do not send the Sprint 5 quick-win copy. |
| Submission mechanism | Email regulations@cppa.ca.gov with "Data Broker Updates and DROP Audits" at the top, or mail the Legal Division. Once. |
| Submission deadline | 5:00 p.m. Pacific Time, January 6, 2027. Notice Register 2026, No. 46-Z. |
| Earliest plausible meaningful result | A 15-day modified text after January 6. Not adoption. |
| Two-week outlook | The comment can be filed if the PDF still shows the defect. Adopted text cannot. |
| Three-to-four-week outlook | The comment can be in the file. The statement-of-reasons answer is later. |
| February 15 outlook | A filed regulation is unlikely. Agreement in the final text is realistic and not assured, because the cited paragraph does not exist and the Agency's own audit section names the paragraph that does. |
| External validation | Adopted text in which the status cites the multiple-consumer subsection, with the register number and operative date. |
| Community impact | The status a consumer later reads would point at the duty the broker is supposed to have performed. |
| Narrative connection | Weak. This is a broken cross-reference in a deletion-status report. It is not an evaluation of an automated decision. Do not describe it as one. |
| Remaining blocker | Open the express-terms PDF the morning of the send. If the citation or the "data of birth" example has been fixed or struck, delete that request. |

### 9. Department of Developmental Services — Early Start section 52161

| Field | Record |
| --- | --- |
| Institution | California Department of Developmental Services |
| Contribution | Keep prior written notice "a reasonable time before" the program acts. Do not replace that timing rule with certified mail at least 30 days prior. Keep consent, content, and translation. Correct stale federal citations. Change "from the scheduled IFSP meeting" to "before." |
| Owner | Agent 3. `execution/sprint10/agent-3/comment-dds-early-start.md` |
| Status | Verified in the express terms on December 17. Drafted. Awaiting approval. Not submitted. |
| Final file | Same path. |
| Submission mechanism | Web form at https://www.dds.ca.gov/submit-comments-on-early-intervention-regulations/ or mail to Legislation and Regulations Branch, 1215 O Street, M.S. 9-10, Sacramento, CA 95814. Once. Not both. |
| Submission deadline | Close of the January 7, 2027 hearing. File 2026-1027-01. Notices 45-Z and 46-Z. |
| Earliest plausible meaningful result | Adopted section 52161(a). Not the expected result by February 15. The Department proposed the 30-day rule as an additional state standard and explained it. |
| Two-week outlook | The comment need not have been filed. The hearing is January 7. |
| Three-to-four-week outlook | The comment can be in the rulemaking file if it is sent at the hearing. That is a filing. |
| February 15 outlook | A filed section 52161 is not the expected result. The notice has a one-year life under Government Code section 11346.4(b). |
| External validation | The filed text of section 52161(a) keeps "a reasonable time before." |
| Community impact | A parent who cannot sign for certified mail could still receive the notice, and a mandatory 30-day wait would not consume most of the 45-day evaluation and plan clocks. |
| Narrative connection | None to automated analysis. It is a procedural-timing conflict inside a human-services rule. Keep it in the inventory. Do not rank it as human–AI work. |
| Remaining blocker | Morning-of read of the express terms. If "a reasonable time before" is no longer being replaced, delete that request. |

### 10. Civil Rights Council — sections 11008.1(a) and 11075(e)

| Field | Record |
| --- | --- |
| Institution | Civil Rights Council, Civil Rights Department |
| Contribution | Two cross-reference substitutions so the employment-benefit sentences cite section 11008(h), which defines employment benefit, rather than section 11008(i) (employment practice) and section 11008(g) (employment agency). No new duty. |
| Owner | Agent 3. `execution/sprint10/agent-3/petition-crc-11008-citations.md` |
| Status | Verified on the Barclays currentness display December 18 for 11008.1(a), and for the opening of 11075(e). Drafted. Awaiting approval after the full 11075(e) sentence is read. Not submitted. |
| Final file | Same path. Sprint 9 copy is not the send text. |
| Submission mechanism | One signed paper original to 651 Bannon Street, Suite 200, Sacramento, CA 95811. Not email. Government Code sections 11340.6 and 11340.7. |
| Submission deadline | No comment deadline. The 30-day writing runs from receipt. |
| Earliest plausible meaningful result | A writing that agrees to the two substitutions and commits to a title 1, section 100 filing, or an Article 5 hearing on those words. The 30-day writing can arrive in late January if the letter is received in late December. That writing is not acceptance unless it agrees. |
| Two-week outlook | The petition can have been received if it is mailed the week of December 21. The statutory answer would not yet be due. |
| Three-to-four-week outlook | Still inside or just reaching the 30-day clock, depending on receipt. A denial is not a result. |
| February 15 outlook | Publication of amended code is unlikely even if the Council agrees promptly. An Article 5 proceeding opened by this petition cannot be heard, approved, and filed by this date. |
| External validation | The filed text, or the Barclays section, containing "section 11008(h)" in both places, with the register number and operative date. |
| Community impact | A reader of the automated-decision definition would be pointed at the subsection that defines the term the sentence uses. The correction adds no duty and removes none. |
| Narrative connection | Indirect. The definition is the gateway for the title 2 automated-decision duties. The contribution itself is a citation, not a verification rule. Agent 1's State Bar sentences and Agent 2's decision record are the verification work. Do not describe this petition as a human-review standard. |
| Remaining blocker | Read the full Barclays text of sections 11008(g), (h), (i), 11008.1(a), and 11075(e), and any Notice Register after December 11, before signing. If a citation already says 11008(h), delete that request. |

### 11. Department of Motor Vehicles — autonomous-vehicle form names

| Field | Record |
| --- | --- |
| Institution | California Department of Motor Vehicles |
| Contribution | Align four phrases in title 13, Article 3.7, with the form roles the article already states: the drivered renewal renews the drivered permit; form OL 318 is the driverless application, not the issued permit; the original driverless application that must carry the safety case is form OL 318, not form OL 311. Conditional on the August 4, 2026 filing not having already made each change. |
| Owner | Agent 3. `execution/sprint10/agent-3/petition-dmv-227.md` |
| Status | Verified in the April 28, 2026 Order to Adopt. Not verified against the current code. Drafted. Blocked. Not submitted. |
| Final file | Same path. |
| Submission mechanism | One signed paper original to Regulations Branch, C-128, P.O. Box 932382, Sacramento, CA 94232-3820. Not email. |
| Submission deadline | No comment deadline. Same 30-day statute as the Council petition. |
| Earliest plausible meaningful result | A section 100 filing of the definition phrases that are still wrong. Request (d) may be treated as regulatory and then require Article 5. |
| Two-week outlook | Cannot be described, because the letter should not be mailed until the current text is read. |
| Three-to-four-week outlook | If the phrases survive that read and the letter is mailed in late December, the 30-day writing could be due in late January. The writing is not acceptance. |
| February 15 outlook | Publication is unlikely. The Department has used section 100 for form references in this article, which makes another such filing a familiar path. It does not make one likely. |
| External validation | Filed text, or the current Barclays section, containing the substitutions that were actually requested, with the register number and operative date. |
| Community impact | A manufacturer reading the code would not be told to renew a driverless permit on the drivered form, or to put the safety case on the drivered application. The article already contains the consistent instructions in sections 227.20 and 227.42. The defect is that the code states both. |
| Narrative connection | Narrow. The safety-case form is where the artificial-intelligence safety description is required. The contribution is a form identification, not a safety test. |
| Remaining blocker | The free Barclays display is the pre-2026 article. File 2026-0629-02 was not available there. Read it before signing. If all four phrases are already corrected, do not mail. |

### 12. Department of Insurance — artificial-intelligence consultation

| Field | Record |
| --- | --- |
| Institution | California Department of Insurance |
| Contribution | Three examination records for a future notice of proposed action: a human-review record on an adverse underwriting decision or a claim denial that names the person, the data reviewed, the authority to change the action, and whether the person adopted, changed, or did not use the output; a version record before that version is used as a basis for the action, including a comparison to an outcome that is not the system's output; an insurer-held third-party packet, and a new review of the adverse decision after a correction. No disparity ratio. Medical-necessity determinations stay under Insurance Code section 10123.135. Rate-application exhibits under title 10, sections 2648.4 and 2648.5, do not satisfy the consumer-file record. |
| Owner | The submitted text is `execution/sprint5/california-ai/CDI_FINAL_APPROVAL.md`. The oral statement is `execution/sprint8/CDI_WORKSHOP_STATEMENT.md`. The follow-up note is `execution/sprint10/agent-2/CDI_FOLLOWUP.md`. |
| Status | Submitted. The user confirmed the send on December 18, 2026. Not favorably considered. Not adopted. Not a regulation. |
| Final file | The November 20 letter. Do not edit it into a new send. |
| Submission mechanism | Already sent to CDIRegulations@insurance.ca.gov. Subject used in the draft: `REG-2026-00007 — Written comment, Responsible Use of Artificial Intelligence in Insurance`. Written window closed December 12, 2026. Workshop was December 15, 2026. |
| Submission deadline | Closed. |
| Earliest plausible meaningful result | A later notice of proposed action that contains one of the three records. No notice is published. The workshop comment is considered in a later proceeding only if it is resubmitted after that notice, and only with a new approval. |
| Two-week outlook | Insurer survey responses are due December 30. That is not a response to this comment and not a request for another letter. |
| Three-to-four-week outlook | No published next step for the author of the comment. |
| February 15 outlook | A filed title 10 regulation is not scheduled. The truthful statement on February 15, if nothing else happens, is that a workshop comment was submitted. That is not an accepted institutional improvement. |
| External validation | A notice of proposed action, and later a filed regulation, containing the record. The invitation said the Department need not respond. |
| Community impact | An examiner could check who reviewed a consumer-specific output, whether the version in use had been compared with an outcome, and whether a corrected item was reviewed again. |
| Narrative connection | Direct, and it is the contribution already in front of the Department. It is not yet an accomplishment. |
| Remaining blocker | None for a new send. Do not send one. The sent-email copy is missing. Locate it. See the documentation task under "Evidence." |

### 13. Department of Water Resources — outlier tool, issue 92

| Field | Record |
| --- | --- |
| Institution | Department of Water Resources QA Program. Repository `DWR-QA-Program/caldata-dsa-outlier-tool`. Public. Maintainer contact in `pyproject.toml` is at innovation.ca.gov. |
| Contribution | A reviewer's clearance of a point that failed more than one automated test stays visible as "Cleared by reviewer," the automated results remain stored, a second clear does not undo the first, and the outlier column stays blank for an accepted point so a Hydstra scan does not read it as an open failure. New columns carry the stored test names and the word "Cleared." |
| Owner | Agent 4. Patch `0001-dwr-issue-92-clear-multi-test-flags.patch`. Comment text in `DELIVERY.md`. |
| Status | Tested. Awaiting approval of the issue comment. Not submitted. The pull request is not awaiting approval. |
| Final file | The patch and the comment block. Base commit `eb8eeca9e59103234e035efb4f6980c2096902fa`. |
| Submission mechanism | A comment on issue 92. A pull request only if perryg83 asks. |
| Submission deadline | None. Issue 92 has had no reply since October 26, 2026. Main has not moved since October 21, 2026. |
| Earliest plausible meaningful result | A merge to main. Agent 4's optimistic case, not a likely one, is the week of January 12, 2027. There is no record of an outside pull request being merged. |
| Two-week outlook | A comment can be posted. That is feedback. The plot on main is unchanged. |
| Three-to-four-week outlook | A reply is possible and not required. A merge is the optimistic case at the end of this window. |
| February 15 outlook | A merge to main is possible and not expected. That merge updates staging. It does not update the February 19, 2026 deployment branch and it is not a release. |
| External validation | The commit on main, and the staging deploy that follows a push to main. The February test app is a different branch. |
| Community impact | A scientist reviewing water-quality series would see which automated failures a person accepted, and would not lose those points into a sampled "pass" trace or a false manual flag. |
| Narrative connection | Direct. The defect is a human disposition that the display and the export misstate, while the machine results remain true on the file. |
| Remaining blocker | None for the comment. The two new export columns are a design risk. The comment invites the maintainer to reject them. Do not open the pull request first. |

### 14. Cal-ITP Benefits — issue 4395, admin widget label

| Field | Record |
| --- | --- |
| Institution | Cal-ITP, maintained by Compiler LLC for the Department of Technology, Caltrans, and agency partners. Repository `cal-itp/benefits`. |
| Contribution | The agency-admin widget would show `{system_name} - {public label} (#{pk})` so two flows that share the badge "CalFresh cardholder" are not the same choice. The public badge is unchanged. |
| Owner | Agent 4. `0002-benefits-issue-4395-unique-flow-label.patch` |
| Status | Tested by Agent 4 (1 new test, 17 admin tests). Not re-run by Agent 7. Not awaiting approval. A maintainer asked to hold on December 14, 2026. |
| Final file | The patch. Do not post the pull-request text while the hold stands. |
| Submission mechanism | A pull request to `cal-itp/benefits`, after the hold is lifted and a separate approval names this repository. |
| Submission deadline | None. The hold is the maintainer's decision. |
| Earliest plausible meaningful result | A merge after they ask for the patch. If badges stay shared, a merge could follow within a few days of that request, because the project merges several times a week. Production is the next annotated tag, which is not scheduled. Latest tag `2026.11.1`, November 20, 2026. |
| Two-week outlook | No merge path while the hold stands. |
| Three-to-four-week outlook | Same, unless the badge decision is made and they ask for the patch. |
| February 15 outlook | A merge is possible only after the hold ends. A production deploy is a further tag. If the decision makes every public label unique, do not send the patch. |
| External validation | A merge to main, and, for a production claim, the release tag. |
| Community impact | A staff user would be less likely to attach the wrong eligibility configuration to an agency. The rider does not see this screen. |
| Narrative connection | Weak. It is a configuration-time label collision. It is not the rider-facing failure, and it is not an evaluation of an automated eligibility decision. Do not inflate it. |
| Remaining blocker | The December 14 hold. Scotchester wrote that the change may be unnecessary if the CalWORKs badge has to change. Two thumbs-up on that comment. |

### 15. Office of Data and Innovation — benefits recommender language

| Field | Record |
| --- | --- |
| Institution | Office of Data and Innovation. Repository `cagov/benefits-recommender`. Production API `br.api.innovation.ca.gov` and CDN `cdn.innovation.ca.gov`. |
| Contribution | When a Spanish request is filled from English, record the language of the text that was actually chosen, set `lang` on that text, and show the language name. Do not label an English card as Spanish. Do not change which three links are chosen. |
| Owner | Agent 5. `execution/sprint10/agent-5/benefits-recommender/` |
| Status | Verified against the live API on December 17 and against main. Patch tested: 9 node tests passed when Agent 7 re-ran them on December 18. Local shadow-root check recorded by Agent 5, not repeated here, and not rechecked against the production API. Not submitted. |
| Final file | `PULL_REQUEST.md` and `PATCH.diff`. Base `8f52fc34c33eef6a6e38114a4dc5b1195054953f`. |
| Submission mechanism | One pull request containing the patch and `language-fallback.test.js`. No change to `rules.js`. |
| Submission deadline | None. Main moved December 17–18, 2026. |
| Earliest plausible meaningful result | A merge. Then a separate production deploy. The merge is not the deploy. |
| Two-week outlook | The pull request can be open. That is feedback. |
| Three-to-four-week outlook | A review is possible. A merge is possible by about January 14 because the diff does not change which links appear. It is not established. No outside contributor is in the visible history. |
| February 15 outlook | A merge can exist. A production deploy to the API and the CDN is a further Office action. This packet does not treat that deploy as scheduled. |
| External validation | The merge commit, and, for an operational claim, the production widget serving the new fields. |
| Community impact | A person on a Spanish page would be told when a card was not translated, and a screen reader would not apply Spanish pronunciation rules to the English sentence. The fires card would still be English until someone translates it. |
| Narrative connection | Real and limited. The defect is an automated assembly step that reports a language the card does not have. The patch discloses the uncertainty. It does not decide eligibility, and the product header still tells the person to check eligibility the API does not determine. |
| Remaining blocker | A yes-or-no to open the pull request. Outside acceptance is unproven. |

### 16. CalData — Engaged California sortition labels

| Field | Record |
| --- | --- |
| Institution | CalData / Office of Data and Innovation. Repository `cagov/caldata-engaged-california`. The public reports describe the Engaged California discussion lottery. |
| Contribution | Ask the maintainers which population the demographic quotas use when an automated stance label is missing, blank, or outside the six exact strings: drop the person, as the `where` does now; keep the person and call the label `mix`, as the comment says; or keep the person and call the label Non-response, which changes the stance targets. Do not merge either SQL file until they answer. |
| Owner | Agent 5. `execution/sprint10/agent-5/engaged-california/ISSUE.md` |
| Status | Verified in the public model at main `eb569988`. Synthetic tests passed (10 and 8) when Agent 7 re-ran them. No warehouse count. Drafted as an issue. Not submitted. Not a merge request. |
| Final file | `ISSUE.md`. The SQL candidates and the prompt note are internal until a maintainer answers. |
| Submission mechanism | A GitHub issue on `cagov/caldata-engaged-california`. A pull request only after they confirm the rule. |
| Submission deadline | None. Main is November 19, 2026. A scheduled run succeeded November 21, 2026. |
| Earliest plausible meaningful result | A maintainer's written choice, then a merge, then a dbt run. The merge does not itself deploy. Changing who is counted is a deliberate decision. Agent 5 does not treat acceptance of the sortition SQL as likely inside four weeks. |
| Two-week outlook | The issue can be open. The candidate table is unchanged. |
| Three-to-four-week outlook | A reply is possible. A reply that has not merged the SQL is not incorporation. The prompt-only edit could be merged if they want one vocabulary for labels not yet written. |
| February 15 outlook | An issue, and possibly a reply, can exist. A changed denominator in the warehouse is not the expected result. |
| External validation | Their issue reply naming the rule, and, for a system claim, the merged model and a subsequent dbt run. |
| Community impact | If they keep unlabeled people in the pool, those people would count toward age, region, and the other demographic quotas, and a missing classifier output would not be recorded as ambivalence. If they keep the current filter, the published comment and the code would still disagree, but the pool would not silently change. |
| Narrative connection | Direct, and the honest contribution today is the diagnosis, not a merged fix. An automated label with a failed parse currently removes a person from every stratum. The comment, the code, and the published non-response rule do not agree. The issue asks a person to choose. |
| Remaining blocker | No warehouse count. Do not claim a published chart is wrong. Do not open a pull request that changes candidate membership. |

### 17. Engaged California — prompt vocabulary

| Field | Record |
| --- | --- |
| Institution | Same repository as item 16 |
| Contribution | Use `pos`, `neg`, and `mix` in the prompt headings and the JSON schema, matching the exemplar seed. Parse the model message with `TRY_PARSE_JSON` before the brace regex, so a rationale that contains `}` does not become a null label. |
| Owner | Agent 5. `proposed_prompt_schema.md` |
| Status | Drafted as a note. Not submitted. Not applied. The label model is incremental, so this edit does not relabel existing rows. |
| Final file | `execution/sprint10/agent-5/engaged-california/proposed_prompt_schema.md` |
| Submission mechanism | A second, smaller pull request, only after a separate approval, and not as a substitute for the population question. |
| Submission deadline | None. |
| Earliest plausible meaningful result | A merge that affects respondents who are not yet labeled. |
| Two-week outlook | Not opened. |
| Three-to-four-week outlook | Could be merged if they want one vocabulary. Not established. |
| February 15 outlook | Possible and not expected. It does not fix stored `POS` labels. Those wait on a mapper that case-folds. |
| External validation | The merged prompt. |
| Community impact | Fewer new labels would fall outside the six strings the sortition filter keeps. It does not decide the population question. |
| Narrative connection | The classifier is being asked for three names for the same three classes. Aligning the prompt is a reliability fix for future rows. It is secondary to item 16. |
| Remaining blocker | Do not send it as if it answered the population question. |

### 18. CDT — model-version sentence, held out

| Field | Record |
| --- | --- |
| Institution | California Department of Technology |
| Contribution | A performance check and a version identifier before a vendor model version is used for an individualized decision. |
| Owner | Preserved in `CDT_PACKET.md` from `execution/sprint7/CDT_SIMM_PACKET.md`. Not in either email. |
| Status | Drafted. Held. Not awaiting approval. |
| Final file | The quoted sentence in `CDT_PACKET.md` under "Model version, held out." |
| Submission mechanism | None. Do not add it to either CDT email. |
| Submission deadline | None. |
| Earliest plausible meaningful result | None from this packet. Section 2.2 already covers when a changed use needs a new assessment. |
| Two-week outlook | Not sent. |
| Three-to-four-week outlook | Not sent. |
| February 15 outlook | Not a result. |
| External validation | Not applicable. |
| Community impact | Not claimed. Adding it would reopen a reuse rule the Department published on December 4, 2026, without making the decision record more checkable. |
| Narrative connection | Real, and deliberately not proposed, because it does not strengthen the decision record. |
| Remaining blocker | A later approval would have to name it. None is recommended. |

### 19. Civil Rights Council — hiring and promotion record

| Field | Record |
| --- | --- |
| Institution | Civil Rights Council |
| Contribution | One record in the file section 11013 already requires: when an automated-decision output is a basis for denying or limiting a hiring decision or a promotion, the file states whether a person reviewed it and had authority to depart from it. It does not cover discipline or termination. Labor Code section 1522, operative July 1, 2027, covers those and gives no rulemaking authority. |
| Owner | `execution/sprint5/california-ai/REGULATORY_PETITION_CANDIDATES.md`. Agent 3 says mail it only under its own approval, in its own envelope. |
| Status | Drafted. Not awaiting approval. Not in the active queue. |
| Final file | That November file. It still cites the stale "section 11008(i)" display in its cover. Re-read before any future use. |
| Submission mechanism | Paper original to the same Bannon Street address. Not with the citation petition. Not email. |
| Submission deadline | A petition can produce the 30-day writing. There is no open comment period. |
| Earliest plausible meaningful result | A grant would open Article 5, which does not finish by February 15. The Council can deny a new duty under Government Code section 11342.2. The 2025 final statement of reasons declined a broader request for human oversight of every final employment decision. |
| Two-week outlook | Do not mail it in this window. |
| Three-to-four-week outlook | Same. |
| February 15 outlook | A 30-day writing could exist if it were mailed now. That writing is not acceptance. Publication does not finish. |
| External validation | A filed regulation containing the record. |
| Community impact | An employer file would show whether a person reviewed the automated output used to deny a job or a promotion. |
| Narrative connection | Direct, and it is the substantive employment proposal. It is held because a denial could be the expected answer, and because combining it with the citation petition could sink the citations. |
| Remaining blocker | Its own approval, a morning-of code read, and a separate envelope. Not recommended in this queue. |

### 20. Government Operations Agency — reproducibility criterion

| Field | Record |
| --- | --- |
| Institution | Government Operations Agency, under Government Code section 8898.1 and Executive Order N-9-26 |
| Contribution | A held designation criterion: for each methodology, the application identifies the recorded inputs, the procedure, the output, the record a second person would use to repeat it or the recorded range if it is not deterministic, and the name of the person who accepted the conclusion and had authority to reject it. |
| Owner | `execution/sprint4/california-ai/GOVOPS_FEASIBILITY.md` |
| Status | Researched. Held. No place to send it. |
| Final file | The quoted criterion in that file. |
| Submission mechanism | None. An email to a general inbox is not the consultation section 8898.1 describes. A petition now would ask for a regulation before the Agency has posted the criteria. |
| Submission deadline | None. The order's posting date is May 1, 2027. |
| Earliest plausible meaningful result | A posted criteria document that contains the five-part record. Posting is not acceptance of this criterion unless the text contains it. |
| Two-week outlook | No draft and no form were found. |
| Three-to-four-week outlook | Same. |
| February 15 outlook | The posting date is after February 15. No result is available. |
| External validation | The posted section 8898.1 criteria. |
| Community impact | An auditor's application would name the record a second person would use. |
| Narrative connection | Direct, and there is no proceeding to put it in. Do not describe a letter in the file as a consultation. |
| Remaining blocker | No draft criteria and no written-comment process. |

### 21. Commission on Peace Officer Standards and Training — glossary

| Field | Record |
| --- | --- |
| Institution | Commission on Peace Officer Standards and Training |
| Contribution | The unsent December 17 letter would narrow the glossary phrase "often with little or no human intervention." |
| Owner | `execution/sprint9/guidance-post-sam.md`, first letter. Agents 3 and 6. |
| Status | Drafted. Rejected for sending. Not submitted. |
| Final file | That letter. Do not send it. |
| Submission mechanism | None recommended. The guidelines are not a regulation. There is no section 11340.7 clock. |
| Submission deadline | None. |
| Earliest plausible meaningful result | A further PDF. None is scheduled. The operational sections already require the evaluation. |
| Two-week outlook | Do not send. |
| Three-to-four-week outlook | Do not send. |
| February 15 outlook | A glossary edit would not change the evaluation sections 2.1, 4.1, and 4.3 already require. |
| External validation | Not sought. |
| Community impact | Not claimed. An agency that followed the operational sections would already evaluate a human-facilitated hiring or discipline tool. |
| Narrative connection | The definitional mismatch is real. It does not change the required evaluation. Sending the letter would describe a guidelines revision that the guidelines do not need in order to reach the system. |
| Remaining blocker | The decision not to send. |

### 22. State Administrative Manual section 4940.3 — IEEE citation and duplicate bullet

| Field | Record |
| --- | --- |
| Institution | Department of General Services as publisher; Department of Technology as author of the IV&V section. PS-034, December 7, 2026. |
| Contribution | The unsent letter would replace the IEEE 610 citation and delete a duplicated one-vendor bullet. |
| Owner | `execution/sprint9/guidance-post-sam.md`, second letter. |
| Status | Drafted. Rejected for sending. Not submitted. |
| Final file | That letter. Do not send it. |
| Submission mechanism | None recommended. Questions on PS-034 go to itpolicy@state.ca.gov. That is not a reason to send this letter. |
| Submission deadline | None. The live page still showed the November 2026 text on December 17. |
| Earliest plausible meaningful result | A manual edit. It would not change the test IEEE 1012 already governs. |
| Two-week outlook | Do not send. |
| Three-to-four-week outlook | Do not send. |
| February 15 outlook | Not an evaluation improvement. |
| External validation | Not sought. |
| Community impact | Not claimed. SIMM 45, the IV&V statement of work, is still marked updated August 2017. It was not re-read task by task. |
| Narrative connection | Independent verification of state technology projects is adjacent. The stale citation and the duplicate bullet do not change what the verifier tests. A human-decision record for generative systems is already drafted as items 5 and 6. |
| Remaining blocker | The decision not to send. |

### 23. CalPrivacy — operative automated-decision and risk-assessment rules

| Field | Record |
| --- | --- |
| Institution | California Privacy Protection Agency |
| Contribution | None. The review looked for a broken citation, an impossible command, or an internal contradiction that would support a petition. It did not find one. The missing decision-level record would be a new duty. |
| Owner | Agent 2. `execution/sprint10/agent-2/ADMT_REVIEW.md` |
| Status | Researched. Closed for a new petition. The rules were approved September 22, 2025, filed, and effective January 1, 2026. |
| Final file | `ADMT_REVIEW.md`. No phrase. |
| Submission mechanism | None. The open proceedings are the opt-out comment and the DROP comment. |
| Submission deadline | Not applicable. Article 11 compliance for a pre-existing use is no later than January 1, 2027. That date is the businesses' compliance date. It is not a comment deadline. |
| Earliest plausible meaningful result | None from this directory. |
| Two-week outlook | No filing. |
| Three-to-four-week outlook | No filing. |
| February 15 outlook | No filing. |
| External validation | Not applicable. |
| Community impact | Not claimed. The operative text already requires a reviewer who can interpret the output, who reviews other relevant information, and who has authority to change the decision. |
| Narrative connection | The gap that remains is a retained record. It was not proposed, because Government Code section 11342.2 lets the agency deny a duty it does not find reasonably necessary, and because the hiring-record proposal is a different statute. |
| Remaining blocker | Closed. |

### 24. AskCA

| Field | Record |
| --- | --- |
| Institution | Office of Data and Innovation, with Stanford RegLab and U.S. Digital Response. The same engine is described as the CalHR skills tool. |
| Contribution | Eight unsent prompts for a failure mode the published method does not describe: an official page that is not a step the person can take. |
| Owner | Agent 5. `execution/sprint10/agent-5/askca/SYNTHETIC_EVAL.md` |
| Status | Researched. Not run. Not submitted. |
| Final file | That file. Do not send the prompts. |
| Submission mechanism | A thumbs-down or an in-product survey, and only for a California resident who is accepted into the beta. There is no public repository and no request for an external test set. |
| Submission deadline | None found that this project can use. |
| Earliest plausible meaningful result | None. The named evaluators own the method. |
| Two-week outlook | No result. |
| Three-to-four-week outlook | No result. |
| February 15 outlook | No adoption path was found. |
| External validation | A published method or a product change that tests this case. Not available from an unsent file. |
| Community impact | Not claimed. |
| Narrative connection | The unsent set is aimed at the right kind of failure. It is not a result, and it was not executed. |
| Remaining blocker | Registration requires age 18 and California residency. This review did not try to register and does not know whether new testers are still accepted. |

### 25. CalHR skills matching

| Field | Record |
| --- | --- |
| Institution | California Department of Human Resources. The Office of Data and Innovation built the engine. |
| Contribution | None prepared. The public disclaimer already says the tool does not determine minimum qualifications. A reported curriculum-vitae result was not re-run. |
| Owner | Agent 5. No packet. |
| Status | Researched. No resume was submitted. |
| Final file | The section in `FINDINGS.md`. |
| Submission mechanism | CalCareers Help. No in-page feedback form and no public repository. |
| Submission deadline | None. |
| Earliest plausible meaningful result | None identified that an outside test can check without sending a resume to CalHR. |
| Two-week outlook | No submission. |
| Three-to-four-week outlook | No submission. |
| February 15 outlook | No submission. |
| External validation | Not available. |
| Community impact | Not claimed. |
| Narrative connection | A strength label that omits an unmet bar-admission requirement would be a consequential automated classification. It was not reproduced. Do not cite the Sacramento Bee article as this project's result. |
| Remaining blocker | Do not upload a resume to create the test. |

### 26. California Open Data assistant

| Field | Record |
| --- | --- |
| Institution | California Department of Technology, data.ca.gov |
| Contribution | None. The documented MCP tools are the public CKAN API. No official source repository was found. |
| Owner | Agent 5. No packet. |
| Status | Researched. |
| Final file | The section in `FINDINGS.md`. |
| Submission mechanism | The portal contact form, or the data steward for a dataset. Neither takes a patch. |
| Submission deadline | None. |
| Earliest plausible meaningful result | None. |
| Two-week outlook | No patch. |
| Three-to-four-week outlook | No patch. |
| February 15 outlook | No patch. |
| External validation | Not applicable. |
| Community impact | Not claimed. A leading space on one of 7,603 water-system names was observed and not proposed as a patch. |
| Narrative connection | None established. The assistant was not shown to mis-handle a consequential answer. |
| Remaining blocker | No source repository. |

### 27. Los Angeles Unified School District — grade and misconduct evidence

| Field | Record |
| --- | --- |
| Institution | Los Angeles Unified School District |
| Contribution | A supplement to BUL-151113.0: an AI detection score is not, by itself, a basis for lowering a grade or for an academic-integrity finding; the student sees the tool name, the date, and the output and may respond; the written decision states evidence other than the tool output. |
| Owner | `execution/sprint7/LAUSD_PACKET.md`. Not revived by Sprint 10. |
| Status | Drafted November 21, 2026. Not submitted. The December 9, 2026 committee window has passed. No sponsor was found. |
| Final file | That packet. It is not send-ready without a current agenda and a re-read of the bulletin. |
| Submission mechanism | A public comment at a Generative AI Ad Hoc Committee meeting, or a written request to the Office of the Superintendent. The Board listing said sign-up opens 24 hours before the meeting. The December 9 event URL returned 403 when the packet was prepared, and no agenda was found. |
| Submission deadline | December 9, 2026, was a comment window, not an adoption deadline. A news report, not a district document, named January 20, March 3, and April 7, 2027. |
| Earliest plausible meaningful result | A published bulletin supplement or an adopted Board policy. |
| Two-week outlook | No current packet. January 20 is the next date in the news report. Sprint 10 did not prepare a comment for it. |
| Three-to-four-week outlook | A comment could be made on January 20 only if the agenda is real, the sign-up is open, and a new approval is given after a re-read. None of that work was done. |
| February 15 outlook | Enough time for a staff bulletin if the Superintendent's office chooses to write one. Not established. A committee recommendation plus a full Board adoption is a short window. |
| External validation | The published bulletin or the adopted policy. |
| Community impact | A student would see the automated output before it is used to lower a grade or support a misconduct finding, and the written decision would state other evidence. |
| Narrative connection | Direct. It was left in November. Do not describe it as current work. |
| Remaining blocker | No sponsor, no retrieved December 9 agenda, and no Sprint 10 revival. The next date is a news report. |

## Rejected, deferred, closed, or not advanced

These are preserved so they are not redrafted. "Rejected" here means this project is not advancing them. It does not mean an agency denied them, except where the row says the deadline passed without a send.

| # | Institution | What was considered | Disposition | Why | File, if any |
| --- | --- | --- | --- | --- | --- |
| 28 | Office of Digital Services, State Web Template | Issues 281, 289, 290, focus-outline colors | Not advanced | Pull request 292 merged October 27, 2026. The latest release, v6.6.0, is August 3, 2026, so the released package does not yet contain the fix. A second patch was not opened. | Agent 4 `DELIVERY.md` |
| 29 | Cal-ITP Benefits | Issue 3728, failure-to-proof shown as ineligibility | Not advanced | The maintainers opened it as an epic on May 12, 2026, with acceptance criteria. Issue 4175 specifies the access-denied page. An outside patch would duplicate specified work. | Agent 4 and Agent 6 |
| 30 | Cal-ITP Benefits | Issue 4376, missing TransitAccount shown as a generic exception | Not advanced | Reproduced December 17. Pull request 4378 is an open draft by the issue author, updated December 17. No second implementation. | Agent 4 `DELIVERY.md` |
| 31 | Cal-ITP Benefits | Issue 4400, Safari loading-bar animation | Not advanced | The author has a branch and said to wait. The submit still proceeds. | Agent 4 |
| 32 | DWR outlier tool | Issue 97, a view of only the outliers | Not advanced | After the issue 92 patch, a non-empty outlier cell is the unresolved list. No second screen. | Agent 4 |
| 33 | DWR outlier tool | Issue 22, JSON Schema for data dictionaries | Not advanced | A bad dictionary can misread columns. The issue does not fix a decision on a file that already loaded. | Agent 4 |
| 34 | Cal-ITP data-infra | Issue 5455, GTFS-RT parser dropping files not named `feed` | Not advanced | Open and assigned. | Agent 4 |
| 35 | Cal-ITP data-infra | Issue 5900, schedule-validator upgrade | Not advanced | Updated December 3, 2026. A version upgrade, not a local failing test this pass could finish. | Agent 4 |
| 36 | State Water Board data center | 2023 drinking-water shortage model, `ODA-Drought-RA-2023` | Rejected | Last push January 30, 2025. No license and no issues. The 2025 needs assessment and the 2026 DWR explorer cite a different tool. | Agent 5 `FINDINGS.md` |
| 37 | California Youth Empowerment Commission | A technical recommendation | Rejected | Meetings take public comment. The bill tracker records endorsements of bills that are already chaptered, vetoed, or on the ballot. No technical standard is being drafted. | Agent 6 |
| 38 | U.S. Digital Response, and Anthropic, 211, Stanford RegLab as intakes | A volunteer or partner route onto AskCA | Rejected for a February 15 result | A government has to request the team. A match is not guaranteed. Engagements run two to four months. AskCA's evaluation method is already attributed to a U.S. Digital Response team. | Agent 5 |
| 39 | California Department of Education | Model artificial-intelligence policy and the legislative report | Rejected | The model policy is nonbinding. A legislative recommendation is not a district rule and not a noticed rulemaking. | Agent 6 |
| 40 | Office of Emergency Services | Frontier-incident portal | Rejected | An intake. Reports are exempt from public disclosure. A test report is not a contribution. The first aggregate report begins January 1, 2027, and it is not a response to a suggested field. | Agent 6 |
| 41 | Office of Administrative Law | File-and-print comment, Z2026-0928-03 | Closed | The comment date was December 9, 2026. No sent copy was found. Not revived. | `execution/sprint3/california/government-technology/packets/02-oal-file-and-print-comment.md` |
| 42 | Civil Rights Council | Pregnancy statement of reasons, Z2026-1006-03 | Closed | Written comments ended December 8, 2026, at 5:00 p.m. Pacific Time. Not sent from this workstream. Not revived. | Sprint 7 queue |
| 43 | Department of Industrial Relations | A petition to implement Labor Code sections 1520 through 1526.7 | Rejected | The part, as previously read, contains no rulemaking grant. The duties operate July 1, 2027, without a regulation. A petition would seek a denial. | Agent 3 and Agent 6 |
| 44 | Governor's Office | December 11, 2026 frontier-model announcement | Rejected | Not a notice of proposed action. An unsolicited letter is not a comment. | Sprint 8 and Sprint 9 |
| 45 | California Department of Technology | Frontier-model definitions, Business and Professions Code section 22757.14 | Rejected | The input form closed June 1, 2026. The report to the Legislature is due January 1, 2027. It will not answer a new letter. | Agent 6 |
| 46 | Judicial Council | Artificial Intelligence Task Force | Deferred | The December 11, 2026 item required no action. Comments for that meeting were due December 9. Rule 10.430 is already in effect. No open amendment was found. | Agent 6 |
| 47 | Center for Data Insights and Innovation / HCAI | Data Exchange Framework | Deferred | Technical Requirements for Exchange, version 1.1, January 21, 2026, is final. The Participant Directory amendment closed October 5, 2026. No open amendment was found. | Agent 6 |
| 48 | California Department of Public Health | HBEDS as its own comment | Not advanced | No comment docket. The overlap with the DHCS draft is raised only in the DHCS comment. Do not email HBEDS@cdph.ca.gov. | Agent 6 |
| 49 | Office of Environmental Health Hazard Assessment | CalEnviroScreen 5.0 | Closed | The draft comment period closed. The final report says comments were addressed. | Agent 6 |
| 50 | Office of Health Care Affordability | Hospital-data resubmissions | Not advanced | No draft rule or written-comment instrument was found. | Agent 6 |
| 51 | CalPERS | Limited-duration employment, Notice Register 50-Z | Not pursued | Comments close February 1, 2027. No verified decision-system defect. | Agent 6 |
| 52 | Gambling Control Commission | Fees, Notice Register 50-Z | Not pursued | Comments close January 25, 2027. Not this subject. | Agent 6 |
| 53 | CalSTRS | Administrative remedies, Notice Register 50-Z | Not pursued | Comments close February 3, 2027. Not this subject. | Agent 6 |
| 54 | Department of Motor Vehicles | Section 227.42(a), form OL 315A | Rejected | The form is the permit that would be issued. The sentence is awkward. It is not the misidentification in sections 227.02(w), 227.02(x), and 227.28(d). | Agent 3 |
| 55 | Civil Rights Council | Punctuation in section 11008(g), and "freedom from disbarment" in section 11008(h) | Rejected | Too small, or older than the renumbering. The sentence is readable. | Agent 3 and Sprint 9 |
| 56 | Civil Rights Council | A separate section 11075 petition, or a combined hiring-record petition | Rejected as a second or combined filing | The citation petition already includes section 11075(e). A denial of the new record must not decide the citations. | Agent 3 |
| 57 | CalPrivacy and DDS | A petition on the OOPS text, the DROP text, or the Early Start text | Rejected | Each is an open noticed rulemaking. The comment is the procedure. | Agents 2 and 3 |
| 58 | Department of Health Care Services | December 14, 2026 drafts other than bed capacity | Closed | Managed-care annual report, fraud reporting, and a family-first protocol. The index dates have passed. | Agent 6 |
| 59 | California Privacy Protection Agency | "ability to performance" in proposed section 7221(b)(2)(A) | Too small for its own filing | If the OOPS comment is approved, one sentence can be added there. It has not been added. | Agent 3 `additional-candidates.md` |
| 60 | California Privacy Protection Agency | A denylist of `true`, `yes`, and `?1`, and a comma-split that treats combined `1, 1` as the signal | Withdrawn December 18 | Section 3.1 equates `1` and `true` according to context. W3C issue 114 has not adopted the combined parser. The December 17 sentence that honored the combined string is withdrawn. | Agent 2 |
| 61 | California Privacy Protection Agency | Sprint 4 forwarding duty for section 7025(h) | Withdrawn | The noticed sentence does not say "forward." A duty triggered by any personal information, including an IP address, would conscript privacy features. A narrower duty was considered and is not in the comment. | Agent 2, contrasting `execution/sprint4/california-ai/CPPA_AMENDMENTS.md` |
| 62 | Department of Motor Vehicles | OL 311 application guide cites section 227.02(xx); heading order near section 227.36 | Not a defect, or not advanced | Subsection (xx) exists and defines the safety case. The guide's heading order is ambiguous, so it was not advanced. | Sprint 9 research leads 10 and 11 |
| 63 | California Department of Technology | Restore the Part 2 safeguard checklist Technology Letter 26-04 removed | Superseded | `execution/sprint7/CDT_SIMM_PACKET.md` asks for that restoration and includes the model-version sentence. Do not send it. | Agent 2 index |
| 64 | California Privacy Protection Agency | Civil Code section 1798.135(b)(1) cites paragraph (19) for technical specifications | Not a comment | Paragraph (18) is the technical-specification grant in the statute read December 17. This rulemaking cannot amend the Civil Code. | Agent 2 |
| 65 | Office of Data and Innovation | Benefits-recommender throttle returns an empty list on a thrown lookup; the header says "eligible" while the API collects no eligibility facts | Noted, not patched | The language patch does not change throttles, host matching, or which links are kept. The eligibility wording is a product limit, not this defect. | Agent 5 `FINDINGS.md` |
| 66 | Engaged California | Issue 180, point both filters at the mart | Leave the issue open | The predicates are not the same. A mechanical substitution would not preserve the non-empty-text rule and would not decide the population question. | Agent 5 `ANALYSIS.md` |
| 67 | Office of Administrative Law | Notice Register 2026, No. 51-Z | Not a lead | Scheduled for December 18. Not on the December index when checked that day. The index still ended at No. 50-Z. Read it again before a mailing. | Agents 2, 3, and 6 |
| 68 | Cornell and Justia | Pre-October 2025 displays of the employment subsections | Do not cite | Stale mirrors. Not the code. | Sprint 9 |

Sprint 7 items that are not Workstream A, and that this inventory does not reopen, are the WPT reviewer request, the AI Exchange follow-up, and the S1 approval-screen change. They live under other workstreams.

---

# 4. Three rankings

These are qualitative. They are not probabilities. They do not add scores. A filing is not acceptance. An impressive institution does not rescue a citation fix or a configuration label.

## A. Strongest eventual result if the specific change is actually adopted

| Order | Contribution | Why this order |
| --- | --- | --- |
| 1 | CDT consequential-decision record, in the SAM paragraph if that is what is published, and in the SIMM question if only the FAQ is posted | A kept record of who reviewed a generative-AI output used for a consequential decision, what independent evidence was examined, and whether the person accepted, changed, or rejected it. The SAM form is the duty. The FAQ form is the same content without amending the manual. |
| 2 | Insurance consultation, three examination records | A later title 10 regulation an examiner can apply to a consumer file. The submitted workshop comment is not that regulation. |
| 3 | State Bar comments on rules 1.1 and 5.1 | A Supreme Court order would bind lawyers. The sentences are a verification method and a time of review, not a restatement of the statute. The Board date Agent 1 read is after February 15. |
| 4 | ELTAC comparison procedure | A laboratory worksheet that says how a person verifies an artificial-intelligence output before it is an analytical result, and that a plausibility reading does not qualify. |
| 5 | Wildfire checklist sentences | A scoring model versions a methodology change on a fixed reference set, discloses features that contain the outcome, and does not treat in-sample tier means as validation. |
| 6 | DWR clearance | A reviewer's acceptance of a multi-test point stays labeled as a clearance, and the machine results remain stored. |
| 7 | DHCS display rules | A placement search names the authoritative count, shows bed versus service slot, and does not leave a stale available count or an undefined gender value. |
| 8 | Civil Rights Council hiring record | A file would show human review of an automated output used to deny a job or a promotion. Held, because the Council can deny the new duty. |
| 9 | GovOps reproducibility criterion | An auditor's method names the record a second person would use. No draft is posted. The posting date is May 1, 2027. |
| 10 | Benefits recommender language | A Spanish page no longer presents an English card as if it were Spanish. Real, and narrower than a change in which benefits are offered. |
| 11 | Engaged California labels | A missing model label does not silently drop a person from the demographic counts, if that is the rule the maintainers choose. Today the contribution is the question. |
| 12 | OOPS items 1 and 2, then 4, then 3 | The configuration sentence would cover every conforming signal, and the confirmation example would cite the display that exists. The combined-string rule was withdrawn. Item 3 refuses to invent the parser. |
| 13 | DMV form identifications | The safety-case form and the renewal form match the forms the article already defines. Consequential for a manufacturer reading the wrong line, and still a form correction. |
| 14 | LAUSD grade and misconduct supplement | The right kind of rule, and it is a November draft whose December 9 window passed. |
| 15 | Council citations | The definition cites the subsection that defines the term. The correction adds no duty. |
| 16 | Early Start notice | "A reasonable time before" still fits the rest of the chapter. Not an artificial-intelligence evaluation. |
| 17 | DROP citation | The status a consumer reads cites the subsection that exists. |
| 18 | Cal-ITP admin label | A staff user can tell two flows apart. On hold. Not the rider-facing failure. |
| 19 | POST glossary and SAM 4940.3 | The evaluation those documents already require does not turn on the sentences the unsent letters would change. |

## B. Highest likelihood of a substantive, externally accepted result within two to four weeks

Accepted means a posted sentence, a merge, or a deploy. None of these is established as likely. The order is how few steps sit between a send and a text the institution itself can change, and whether anyone is currently writing that text.

| Order | Contribution | Why it is this high, and why it may still not happen |
| --- | --- | --- |
| 1 | DHCS bed-capacity comment | The Department asked for comments by December 23 and can edit an information notice without an Article 5 hearing. It did not promise to use these sentences or to answer. |
| 2 | ELTAC recommendation | The subcommittee is still drafting and meets December 23, with a further meeting announced for January 20. A sentence can enter a posted draft without a regulation. Staff may not circulate the writing. The chair may not discuss it. |
| 3 | Wildfire checklist | Same comment date. The Department has said it may publish a final checklist. No date is posted. |
| 4 | Benefits recommender pull request | The defect is on the public API. The repository accepted merges on December 17. The diff does not change which links appear. No outside contributor is in the visible history. A merge is not a production deploy. |
| 5 | DWR issue comment, then a pull request only if asked | Tested, including the running app. The issue is open and unanswered. Main has not moved since October 21. Outside acceptance is unproven. A merge would update staging only. |
| 6 | Engaged California issue | A maintainer can reply. The reply is not a merge. The count change is not likely inside four weeks. |
| 7 | CDT SIMM question | The Office can post a question without a DGS package. Nothing schedules that posting. Do not use January 30 as the date. |
| 8 | OOPS items 1 and 2 | The comment deadline is January 20, just outside four weeks. A modified text is the earliest writing that could contain the change, and it is not adoption. |
| 9 | DROP comment | Can be filed by January 6 if the PDF still shows the defect. Adopted text is not a four-week event. |
| 10 | Council citation petition | A 30-day writing can exist inside this window if the letter is mailed now. The writing is not agreement. |
| 11 | DMV petition | Cannot start until the August 2026 text is read. The same 30-day writing would not be acceptance. |
| 12 | Early Start | The comment can be made January 7. Adopted text is not the expected result. |
| 13 | Cal-ITP 4395 | On hold. No path while the December 14 comment stands. |
| 14 | State Bar | The comment can be filed. Board adoption is February 18–19 at the earliest on the calendar that was read. |
| 15 | Insurance consultation | Already submitted. The next acceptance event is an unscheduled notice. |
| 16 | CDT SAM paragraph | Not a realistic manual page in this window. |
| 17 | GovOps, hiring record, POST, SAM 4940.3, AskCA, CalHR | No open acceptance path that is expected to change official text in two to four weeks. |

## C. Highest expected admissions value by February 15, 2027

This ranking multiplies the criteria together: a specific contribution, an external adoption or merge, a real effect, a true connection between that contribution and human–AI work, attribution that can be checked, and a date that can fall on or before February 15. A prestigious filing with no adoption path ranks below a narrower change that an office or a maintainer can actually put into the text they control.

| Order | Contribution | What could be true on February 15 | What would still be untrue |
| --- | --- | --- | --- |
| 1 | DHCS display rules | The best combination of a near-term official text and a decision a person makes from a displayed count. | That a comment caused the sentence, unless DHCS says so. That the system is fully deployed. Full participation is no sooner than July 2028. |
| 2 | ELTAC comparison | A posted draft worksheet is a real guidance change, and the appendix is a verification procedure. | That every laboratory has adopted it. A subcommittee edit is not a regulation and not a full ELTAC vote. |
| 3 | Wildfire checklist | A final checklist would be a public standard for scoring models, with a direct evaluation connection. | That a title 10 regulation exists. That every score is now reliable. |
| 4 | Benefits recommender | A merged disclosure fix is checkable on GitHub and matches a defect that was seen on the public API. | That the production CDN serves it. That the widget now determines eligibility. |
| 5 | DWR clearance | A merge to main is a checkable change in a state review tool, with tests and a browser session behind it. | That the February deployment branch moved. That a release exists. Outside acceptance is unproven, so this rank is below the recommender despite the stronger human-review content. |
| 6 | CDT SIMM question | The narrative fit is the best of the policy items. | A sent email. Publication by February 15 is not likely on the documents Agent 2 read. |
| 7 | OOPS items 1 and 2 | A filed comment can exist. The citation and the GPC-only configuration sentence are concrete. | An adopted regulation. The combined-signal theory was withdrawn and cannot be claimed. |
| 8 | Engaged California diagnosis | An issue and a maintainer reply would show a real ambiguity in an automated label used for a public lottery. | A changed denominator. The issue is a question. |
| 9 | State Bar sentences | The eventual order would be the strongest binding text in the portfolio. | Any adoption by February 15. A form receipt. |
| 10 | Insurance three records | The contribution is already in front of the Department, and it is the right kind of record. | Anything beyond submission. The Department said it need not respond. |
| 11 | Council citations and DMV forms | A 30-day writing can exist. The defects are real. | That the writing is agreement, or that the code has changed. |
| 12 | DROP, Early Start, hiring record, GovOps, admin label, POST, SAM 4940.3 | Filings or held sentences can exist. | An accepted improvement that a reader should treat as human–AI systems work. Early Start and the admin label are the clearest mismatches. |

## Hypothetical future accomplishments

These sentences are not true today. They become available only if the named external event happens. They are examples of what could then be said. They are not application prose to file now.

**If DHCS posts a notice that contains the unit-of-count, conflict, and freshness sentences.** "I submitted a written comment on the Department of Health Care Services' draft bed-capacity notice. The posted notice now requires a placement display to name the authoritative count, to show whether a number is a staffed bed or a crisis-stabilization slot, and to show the time of the last update so a stale available count is not presented as current."

**If ELTAC posts a worksheet that contains the comparison.** "I wrote a comparison procedure for the State Water Board's laboratory advisory subcommittee. The posted worksheet now says that, where a laboratory is permitted to use an artificial-intelligence tool on an analytical result, a person compares the tool with results the accredited method has already established, and a reading that the output looks reasonable does not meet that comparison."

**If the Department of Insurance posts a final scoring checklist that contains the version or the held-out sentence.** "I commented on the Department of Insurance draft checklist for wildfire risk-scoring models. The final checklist requires a new model version when a change in methodology or segmentation changes scores on a fixed reference set, and it requires tier means to be reported on observations that were not used to choose the tiers."

**If the benefits-recommender pull request is merged.** "I changed the State's benefits recommender so a card assembled from English text, in response to a Spanish request, is marked as English instead of being reported as Spanish. The change does not choose which benefits are shown."

**If the DWR patch is merged to main.** "I changed the Department of Water Resources outlier tool so a reviewer's clearance of a point that failed more than one automated test stays visible on the plot, the original test results remain stored, and the outlier column still goes blank for a point the reviewer accepted."

**If SIMM 5305-F.3 contains question 21 and SAM 4986.12 does not.** "The California Department of Technology posted a question stating what verification of a consequential generative-AI decision consists of: independent evidence, a locator to a record the program already keeps, and whether the employee accepted, changed, or rejected the output. The State Administrative Manual section was not amended."

**If the Supreme Court approves a State Bar comment that contains the comparison sentence.** "A comment I submitted is in the California Supreme Court's order on the rules of professional conduct. The comment tells a lawyer to verify an authority cited to a client by comparing it with the authority, and it says that the generating system's assurance is not that comparison."

**If a later title 10 regulation contains one of the three insurance records.** "A Department of Insurance regulation requires an insurer to keep, with an adverse decision that relied on a model output, a record of who reviewed the output and whether that person changed the action. I had submitted that record in the Department's 2026 workshop. The regulation is the Department's text."

Do not use any of those sentences now. The sentence that is true today is that drafts exist and have not been filed, except the insurance workshop comment, which was submitted and has not been adopted.

---

# 5. Evidence and what is still missing

| Item | Status that may be claimed | Evidence on file | Missing |
| --- | --- | --- | --- |
| Insurance workshop, REG-2026-00007 | Submitted. Not favorably considered. Not adopted. | The user's confirmation on December 18, 2026. The send text and the oral statement remain in the paths above. | The sent message or the mailbox receipt. `execution/SUBMISSION_LOG.md` is a GitHub register and has no CDI row. Locate the copy. Do not resend. |
| Every other letter, petition, comment, issue, and pull request | Drafted, and in four cases tested. | The files named above. Agent 7's December 18 re-run: DWR `10 passed`; benefits recommender `9 passed`; Engaged California `10` and `8` passed. | Agency receipts. Maintainer replies. Merges. Posted text. |
| DWR browser session | Tested by Agent 4 on December 18. | Screenshots and `exported.csv` under `execution/sprint10/agent-4/evidence/issue-92/`. | Agent 7 did not repeat the session. |
| Benefits 4395 | Tested by Agent 4. Not re-run here. | The recorded pytest counts in `DELIVERY.md`. | A browser click of the Django admin. A maintainer decision. |
| Benefits recommender browser fixture | Recorded by Agent 5. Not repeated here. | `PULL_REQUEST.md`. | A second call to the production API after the patch. The patch was deliberately not sent to production. |
| Register 51-Z | Not on the index when checked December 18. | Agent 2, Agent 3, and Agent 6 notes. | A later look, before any mailing. |

A section 11340.7 denial, a section 11346.9 response, a form receipt, and a beta feedback report are evidence that a writing was in a file. They are not evidence that the proposal was accepted.

---

# 6. Serious problems

1. Three writings are aimed at December 23, 2026. ELTAC is the one that cannot wait until the end of that day. If the December 23 meeting is the target, the email has to reach staff in time to be circulated before 10:00 a.m. Pacific Time. December 18 is a Friday. The practical send, if approved, is December 21 or the morning of December 22.
2. Follow Agent 1, not Agent 6, on the wildfire deadline. Do not hold the letter because of an extension. The bracket on the page says January 15, 2026.
3. Follow Agent 2, not Agent 6, on January 30. That date is not an FAQ publication date.
4. Do not mail the DMV petition until file 2026-0629-02 or the current title 13 text is read. Some or all of the four phrases may already have been corrected.
5. Do not send the DROP comment until the express-terms PDF opens and the defects are still there. It failed to open on December 18.
6. The insurance sent-email is not in the project record. Find it. Do not create a substitute by sending the letter again.
7. Do not send both CDT emails. Do not send the Sprint 7 or Sprint 8 CDT or OOPS texts. Do not send the POST letter or the SAM 4940.3 letter. Do not open the Cal-ITP 4395 pull request. Do not enclose the hiring-record petition with the citation petition. Do not open an Engaged California pull request that changes who is counted.
8. Personal information. State Bar comments become public. OOPS and DROP comments are posted with the contact information included. Petitions identify the petitioner, and the petition itself, including the mailing address and signature, can be requested from the agency. Use a post office box if a residence should not be in that copy. No telephone on any of them.
9. Early Start, the Council citations, the DROP citation, and the Cal-ITP admin label are real drafts. They are weak as evidence of designing or evaluating a human–AI system. The rankings above keep them below the verification, versioning, and review-record work.
10. Nothing in this handoff is authorized for external submission.
