# CDT — consequential-decision record

DRAFT. Do not email. Prepared December 17, 2026, and revised December 18, 2026, from Technology Letter 26-04, the live SAM 4986.12 page, SIMM 5305-F, SIMM 5305-F.1, SIMM 5305-F.2, SIMM 5305-F.3, SAM sections 0020 and 0030, and Technology Alert 26-13. The January 30 finding was checked December 18.

This packet replaces `execution/sprint8/CDT_RECOMMENDATION.md` as the send copy, if one alternative is later approved. It does not edit that file. The two alternatives are separate emails. Approve one, or approve neither.

The contribution specifies what verification of a consequential decision consists of, and what is kept with that decision. SAM 4986.12 requires verification. It does not require this record, and a note that an employee looked at the model’s draft would not meet it. The record is not a new human-approval requirement for grammar, summarization, or other uses that do not support a consequential decision.

## What was read

Official, and used for the conclusions below:

- Technology Letter 26-04, December 2026, effective December 4, 2026, signed by Chris Given, State CIO and Director. https://www.cdt.ca.gov/policy/technology-letters/technology-letter-26-04/
- Technology Alert 26-13, issued December 4, 2026, effective December 7, 2026. https://www.cdt.ca.gov/resources/tech-alerts/ta-26-13-generative-ai-risk-assessment-process-updates/
- SAM 4986.12, Acceptable Use of GenAI, page headed “Revised: 02/2026,” read December 17, 2026. https://www.dgs.ca.gov/Resources/SAM/TOC/4900/4986-12
- SIMM 5305-F, Generative Artificial Intelligence Risk Assessment, December 2026. https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-5305-F-Generative-Artificial-Intelligence-Risk-Assessment.pdf
- SIMM 5305-F.1, instructions, December 2026. https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-5305-F.1-Generative-Artificial-Intelligence-Risk-Assessment-Instructions.pdf
- SIMM 5305-F.2, roles and responsibilities guide, December 2026. The guide says it is not prescriptive. https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-5305-F.2-GenAI-Risk-Assessment-Roles-Responsibilities-Guide.pdf
- SIMM 5305-F.3, frequently asked questions, December 2026, questions 1 through 20. https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-5305-F.3-GenAI-Frequently-Asked-Questions.pdf
- SAM 0020, Revising SAM, page headed “Revised: 09/2017.” https://www.dgs.ca.gov/Resources/SAM/TOC/1/0020
- SAM 0030, SAM Publication Contacts, page headed “Reviewed: 01/2024.” https://www.dgs.ca.gov/Resources/SAM/TOC/1/0030
- CDT IT Executive Resource Guide, January 2026, state technology policy workflow. https://www.cdt.ca.gov/wp-content/uploads/2026/01/IT-Executive-Resource-Guide.pdf

## Whether the current texts already require the record

The record has four elements. Each element was checked against the December 2026 texts.

| Element | Where a reader might think it is already required | What that text actually does |
| --- | --- | --- |
| Who reviewed the consequential output | SAM 4986.12 requires human verification of GenAI output used for decision making. SIMM 5305-F Part 1 is signed by the business sponsor, the information security officer, and the chief information officer. Part 2, for a Moderate or High determination, is signed by the agency information security officer and the agency information officer. SIMM 5305-F.2 assigns assessment roles. | The verification sentence does not name the employee who reviewed a particular output. The signatures affirm the assessment. SIMM 5305-F.1 section 4 says an agency signature “does not constitute independent verification of the assessment.” SIMM 5305-F.2 is a non-prescriptive RACI for completing the assessment. None of these names the person who reviewed the output used for a decision. |
| What independent evidence that person examined | SAM 4986.12 requires verification “to ensure accuracy and factuality,” and requires users to review output for relevance. SIMM 5305-F.1 section 1.4 defines human verification as review and validation “to ensure its accuracy, correctness, and alignment with factual information before it is used or implemented.” Appendix A lists verification against authoritative or trusted sources. | None of those sentences requires the reviewer to examine evidence other than the model’s own explanation, or to identify that evidence by source and subject. Appendix A says its examples “do not establish additional requirements.” The phrase in Appendix A is “when appropriate.” |
| Whether the reviewer could accept, modify, or reject the output | SIMM 5305-F.1 section 3.4(b) scores Moderate when a person “retains the authority and practical ability to independently evaluate the GenAI output and make the final decision.” It scores High when the system materially determines a consequential decision, replaces meaningful human decision-making, or acts without human intervention. The same cell says the use does not become High solely because the output is referenced in a consequential decision when a person independently evaluates the information and retains meaningful authority. Appendix A lists authority “to stop, override, correct, or reverse” GenAI-generated actions “when technically and operationally feasible.” | Section 3.4(b) is a score given when the assessment is completed. It describes a capability. It does not say that, for a consequential decision, the reviewer may accept, change, or reject the output, and it does not require that authority to be recorded with the decision. Appendix A is illustrative and disclaims additional requirements. |
| What action the reviewer took | Appendix A lists “records of inputs, outputs, system activity, and resulting actions when necessary for auditability” and “sufficient documentation to support review of significant GenAI-assisted decisions or actions when appropriate.” | “When necessary” and “when appropriate” do not require the file to state whether the employee accepted, changed, or rejected the output. Section 3.5 requires a list of safeguards for the intended use. That list is not a record kept with the decision. |

SIMM 5305-F.3 questions 1 through 20 do not address this record. Question 14 says legal, SAM, and SIMM requirements continue to apply at every risk level. That preserves SAM 4986.12. It does not supply the four elements.

Conclusion: current requirements require human verification of GenAI output used for decision making, and they use a person’s authority and practical ability as a risk score. They do not require a record, kept with a consequential decision, of who reviewed the output, what independent evidence that person examined, whether that person could accept, change, or reject the output, and what that person did.

## Model version, held out

SIMM 5305-F.1 section 2.2 already tells an entity when a completed assessment may be reused. The factors include decision-making role and potential impacts. A new assessment is required when a change introduces risks that were not reasonably evaluated, including when a drafting or summarization tool is expanded to make or recommend decisions affecting individuals. Section 3.2 of the form accepts limited vendor disclosure. A separate sentence requiring a performance check and a version identifier on every later vendor model would reopen a reuse rule the Department published on December 4, 2026. It does not make the decision record more checkable. It is not in either email.

The sentence preserved from `execution/sprint7/CDT_SIMM_PACKET.md`, and not approved for sending, is:

> Before a vendor-supplied model version is used as a basis for that individualized decision, the entity records a performance check of that version on the same decision type, including the date, the version identifier, and the result. Use of a version without that record fails this safeguard.

## Who decides, and how a change is published

The policy owner is the California Department of Technology, Office of Information Security. Technology Letter 26-04, SIMM 5305-F.1 section 5, and SIMM 5305-F.3 all direct questions to that office at security@state.ca.gov. That is the send address for either alternative.

The State CIO signs a technology letter when CDT announces a SAM or SIMM change. Technology Letter 26-04 amended SAM 4986.9. It did not amend SAM 4986.12. The live 4986.12 page is still the February 2026 revision.

SIMM is published by CDT under the Director and State CIO. The January 2026 IT Executive Resource Guide says the State IT Policy Office maintains it. A new SIMM 5305-F.3 question is a CDT publication. It does not amend SAM 4986.12.

SAM is published by the Department of General Services. SAM 0020 assigns the revision to the authoring department. The author submits a revision package: clean text, track changes, a revision summary, and Form GS 237. The SAM coordinator checks cross-references, including technology letters. The author approves the website draft. The DGS director or designee gives final approval. SAM 0020 says the coordinator posts within two business days of that approval when possible, and notifies subscribers at the beginning of each fiscal quarter. The quarterly notice is not the posting date.

SAM 0030, reviewed January 2024, lists Chin Emodi, chinedu.emodi@state.ca.gov, telephone 916-281-5354, as the contact for SAM chapters 4800 through 5100, which include section 4986.12. SAM 0020 also gives DGSPolicyUnit@dgs.ca.gov for questions about how to revise the manual. Neither address is the contact printed on the December 2026 GenAI letter. Do not send the recommendation to the named person or to the DGS mailbox. DGS posts a section after CDT submits the package. DGS does not decide the GenAI sentence.

The IT Executive Resource Guide describes the ordinary CDT path for a policy change: policy-office consultation, directorate approval, subject-matter review of 10 business days, Information Technology Executive Council review of 10 business days, counsel and communications review, and signature by the chief deputy director and the director. A FAQ is a smaller publication than a SAM amendment. It can still be reviewed inside CDT. Question 21 specifies contents SAM 4986.12 does not state, so the Office may treat it as a policy change rather than a restatement. There is no public comment period and no duty to adopt either alternative.

## What the FAQ adds

SAM 4986.12 requires human verification of accuracy, factuality, and relevance. It does not say what the employee must examine, and it does not say what is kept with the decision. A note that an employee looked at the output would satisfy a bare reading of that sentence. The model’s own explanation would also satisfy it.

SIMM 5305-F.1 section 3.4(b) scores, at assessment time, whether a person has authority and the practical ability to evaluate the output. Appendix A lists verification against authoritative sources and records “when appropriate,” and it says those examples do not establish additional requirements. SIMM 5305-F.3 questions 1 through 20 do not describe the decision note.

Question 21 does not restate those sentences. It states the missing content for a consequential decision:

- The employee examines a source the employee can inspect without using the model to describe that source.
- The model’s draft, the model’s explanation, a source named only by the model, and another answer from the same model do not count.
- The decision note names the employee, points to evidence the program already retains, and states whether the employee accepted, changed, or rejected the output.
- The note does not paste the sensitive record. The record stays in the system that already holds it.
- If the employee cannot examine that kind of evidence, the output is not verified and is not a basis for the decision.

The example is one eligibility decision and one case-system record. It uses a file the worker already opens for that decision. It does not add a second hearing, a signature on grammar or summarization, or a new assessment when a model version changes.

## January 30 is not an FAQ publication date

Checked December 18, 2026.

| Document | What it says about January 30, 2027 | What it does not say |
| --- | --- | --- |
| Technology Alert 26-13 | Prior SIMM 150 and prior SIMM 5305-F forms may be submitted through January 29, 2027. | No revision of SIMM 5305-F.3. No second publication. |
| SIMM 5305-F.3 question 18 | Beginning January 30, 2027, the updated assessment form is required when a new assessment must be completed. The revision history is one row: initial release, December 2026. | No planned question 21. No FAQ update. |
| Technology Letter 26-04 | A training video “will be established.” Lunch-and-learns “will be established.” | No date for either. No statement that the FAQ will be reissued with the form transition. |

No CDT page found on this pass schedules an update of SIMM 5305-F.3 on or about January 30. The FAQ route is still the one to send first, because the Office of Information Security can post the PDF without a Department of General Services revision package. That is a shorter mechanism. It is not a scheduled publication, and it is not evidence that the FAQ will change on January 30.

## Publication windows

A reply has no statutory clock. CDT does not have to answer.

| Alternative | Realistic adoption | February 15, 2027 |
| --- | --- | --- |
| 2. SIMM 5305-F.3 question | The next time the Office of Information Security revises that PDF. Nothing dates that revision. The training video and lunch-and-learns in Technology Letter 26-04 are also undated. Posting can occur without the SAM 0020 package, the DGS director’s approval, or the two 10-business-day reviews described for a SAM policy change. | A posted question is possible only if the Office chooses to revise the PDF. No document makes that choice likely by this date. A sent email is not the question. |
| 1. SAM 4986.12 paragraph | CDT review, State CIO signature, a SAM 0020 revision package, and DGS director approval. SAM 0020’s two-business-day posting runs from that approval. Technology Letter 26-04 left section 4986.12 on the February 2026 text. | Not a realistic published section. |

## Recommendation

Send Alternative 2 first. It is the faster publication mechanism, and it is the text that tells a state employee what to write down. Do not describe January 30, 2027, as its publication date.

Alternative 1 remains the binding text. Keep it. Do not send it unless a later approval chooses the manual amendment. A FAQ does not amend SAM 4986.12. Appendix A still says its examples do not establish additional requirements, which is why question 21 is a frequently asked question and not an appendix bullet.

Do not send both emails. Do not put both sentences in one email.

## Strongest objections to Alternative 2

| Objection | Why it is serious | What the draft does about it |
| --- | --- | --- |
| A FAQ is not a duty. An entity can ignore question 21. | This is the main limit of the faster route. | Alternative 1 is retained for a later SAM amendment. The claim, if only the FAQ is posted, is the posted question. |
| The question adds elements SAM 4986.12 does not state, so it is a new requirement wearing a clarification label. | A reader can say the manual already requires verification and the FAQ is trying to amend it without the SAM package. | The email says the manual requires verification and does not say what is examined or what is kept. It asks for the question as implementation guidance. It does not say the four elements are already in SAM. |
| Staff cannot do this on a real case without copying a confidential file or opening a new investigation. | A record that demands a paste, or a new document, will not be used. | The example uses the income record the worker already opens. The note stores a locator. The sensitive contents stay in the case system. |
| Appendix A already says to verify against authoritative sources and to keep records when appropriate. | CDT can answer that the examples cover it. | Appendix A says those examples do not establish additional requirements, and “when appropriate” does not identify the employee, the locator, or the disposition. The model’s explanation is excluded by name. |

## Alternative 1 — mandatory SAM amendment

Leave the cover off the email. Use a name and an email only if the email may be public. No telephone.

**To:** security@state.ca.gov

**Subject:** SAM 4986.12 — what verification of a consequential GenAI decision requires

```text
California Department of Technology
Office of Information Security

Technology Letter 26-04, effective December 4, 2026, revised SIMM 5305-F and SAM 4986.9. I am not asking you to amend SAM 4986.9, to restore the former Part 2 safeguard checklist, or to require a new assessment when a model version changes.

SAM 4986.12 requires that GenAI output used for decision making be supplemented with human verification of accuracy and factuality, and that users review and verify the output for relevance before use. SIMM 5305-F.1 defines that verification and defines “consequential decision.” Section 3.4(b) treats a person’s authority and practical ability to evaluate the output as the difference between a Moderate score and a High score. Section 3.5 requires the entity to list safeguards. Appendix A gives examples, including human review, verification against authoritative or trusted sources, and records when necessary for auditability. The instructions say those examples do not establish additional requirements. SIMM 5305-F.2 assigns roles for completing the assessment and says the guide is not prescriptive. SIMM 5305-F.3 does not describe a record kept with the decision.

Those provisions require the verification. They do not require a record, kept with the decision, of the employee who performed it, the independent evidence that employee examined, the employee’s authority to accept, change, or reject the output, and the action the employee took. The Moderate score describes a capability when the assessment is completed. An example that says “when necessary” or “when appropriate” does not name the reviewer, the independent evidence, or the disposition.

Please add this paragraph to SAM 4986.12, after the sentence that GenAI output used for decision making must be supplemented with human verification:

“When that output is a basis for a consequential decision, as that term is defined in SIMM 5305-F.1, the employee who reviews the output examines independent evidence before relying on the output. The employee may accept the output, change it, or reject it, and the decision may be made on that employee’s determination. A statement that the employee reviewed the output does not meet this paragraph. The model’s draft, the model’s explanation, a source named only by the model, and another answer from the same model are not independent evidence. Independent evidence is a source the employee inspects without using the model to describe it. It may be a record the program already keeps for the decision. The state entity keeps a record with the decision. The record names the employee. It identifies the independent evidence by the system or file in which that evidence remains, and by a locator such as the subject and the date. It does not copy the sensitive contents. The record states whether the employee accepted the output, changed it, or rejected it. If the employee cannot examine independent evidence, the output is not verified and is not a basis for the decision. This paragraph does not apply when the output is not a basis for a consequential decision.”

The paragraph uses the term SIMM 5305-F.1 already defines. Human verification of other decision-making output remains the sentence SAM 4986.12 already has. The paragraph does not require a new document, a paste of a confidential file, a numeric performance result, a new appeal, a signature on every GenAI output, or a new assessment of a model version that section 2.2 of SIMM 5305-F.1 still treats as closely aligned.

Name
Email
```

## Alternative 2 — implementation question in SIMM 5305-F.3

This is the recommended email. Leave the cover off. Use a name and an email only if the email may be public. No telephone.

**To:** security@state.ca.gov

**Subject:** SIMM 5305-F.3 — what verification of a consequential GenAI decision consists of

```text
California Department of Technology
Office of Information Security

Technology Letter 26-04, effective December 4, 2026, moved the assessment instructions to SIMM 5305-F.1 and the common questions to SIMM 5305-F.3. I am not asking you to amend SAM 4986.12 in this letter, to restore the former Part 2 safeguard checklist, or to require a new assessment when a model version changes.

SAM 4986.12 requires human verification of GenAI output used for decision making, and it requires users to review that output for relevance before use. Those sentences do not say what the employee examines. A note that someone reviewed the draft, or a copy of the model’s explanation, can be filed without anyone checking a source the model did not write. SIMM 5305-F.1 defines “consequential decision” and defines human verification as review for accuracy, correctness, and factual alignment. Section 3.4(b) scores whether a person has authority and the practical ability to evaluate the output. That score is made when the assessment is completed. Appendix A lists verification against authoritative sources and records “when appropriate,” and it says the examples do not establish additional requirements. SIMM 5305-F.3 does not say what the decision note contains.

Please add this question to SIMM 5305-F.3:

“21. When GenAI output is a basis for a consequential decision, what shows that the employee verified it?

A statement that an employee reviewed the output does not show that the output was verified. The model’s draft, the model’s explanation, a source named only by the model, and another answer from the same model are not independent evidence.

When the output is a basis for a consequential decision, as Section 1.4 defines that term, the employee who reviews the output may accept it, change it, or reject it, and the decision may be made on that employee’s determination. Before relying on the output, the employee examines independent evidence. Independent evidence is a source the employee inspects without using the model to describe that source. It may be a record the program already keeps for the decision.

The entity keeps a short record with the decision. The record names the employee. It identifies the independent evidence by the system or file in which that evidence remains, and by a locator, such as the subject and the date, that lets an authorized reader find it there. The record does not copy the sensitive contents into the decision note. The record states whether the employee accepted the output, changed it, or rejected it. If the employee cannot examine independent evidence, the output is not verified and is not a basis for the decision.

Example. A worker is deciding whether a person remains eligible for a benefit. The GenAI draft says the person is over the income limit and names a pay record. The worker opens that income record in the case system, reads the amount stored there, and denies eligibility because of the amount in the case system. The decision note names the worker, identifies the case system and the income record for that pay period, and states that the worker rejected the draft’s figure and used the figure in the case system. The note does not paste the pay record. The pay record stays in the case system that already retains it.

The entity can name this record in the Section 3.5 safeguard list when Section 3.4(b) is Moderate or High because the use supports a consequential decision. This question does not apply when the output is not a basis for a consequential decision. It does not require a new document, a second review of grammar or summarization, or a new assessment under Section 2.2 for a model version that remains closely aligned.”

The question supplies the contents of the verification for a consequential decision. It is not a restatement of SAM 4986.12, and it is not an Appendix A example. Appendix A says its examples do not establish additional requirements. The same paragraph, written as a manual duty, is a separate request and is not asked for in this email.

Name
Email
```

## What a later reader may claim

| Published text | Sentence that may be claimed |
| --- | --- |
| SAM 4986.12 contains the Alternative 1 paragraph | The manual requires the decision-level record when GenAI output is a basis for a consequential decision. |
| SIMM 5305-F.3 contains question 21, and SAM 4986.12 does not | CDT published what a consequential-decision verification consists of, including independent evidence, a locator rather than a copy, and the employee’s disposition. The claim is the posted question. It is not a claim that SAM was amended. |
| An email was sent, or a reply does not say the sentence will be published | A recommendation. Not a policy change. |
