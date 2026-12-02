# CDT — decision record for consequential GenAI output

DRAFT. Do not email. Prepared 2026-11-21 from the documents named below. A person checks every quotation against those documents before any later send.

This is not a proposal to require human review as if California had none. SAM 4986.12 and SIMM 5305-F already require human verification. The missing piece is a record that the person could change the action and looked at evidence other than the model's explanation, plus a check when a vendor changes the model version used for that kind of decision.

## What was read

- SIMM 5305-F, Generative Artificial Intelligence Risk Assessment, August 2025, https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-5305-F-Generative-Artificial-Intelligence-Risk-Assessment.pdf
- SAM 4986.3, 4986.9, and 4986.12 as published by the Department of General Services on the SAM pages retrieved 2026-11-21
- SAM 4986.1 through 4986.13 in the courts.ca.gov copy of the February 2025 text, used only where the live SAM page was not fetched
- Technology Letter 25-01, February 2025, https://www.cdt.ca.gov/policy/technology-letters/technology-letter-25-01/
- Government Code section 11549.65, as displayed on leginfo on 2026-11-21
- SAM 4986.12 track-changes file dated February 2026, https://www.dgs.ca.gov/-/media/Divisions/AD/OTAS/SAM/Track-Changes/2026/SAM-498612-TC-022026.pdf

## The requirement that already exists

SAM 4986.12, Acceptable Use of GenAI, current DGS text:

> All GenAI output used for decision making must be supplemented with human verification to ensure accuracy and factuality.

The same section also says users must review and verify GenAI output for relevance before use, to mitigate hallucinations, misinformation, and bias.

SIMM 5305-F, August 2025, Part 2, Mandatory Minimum Safeguards. The instructions say: "Checkmark all the safeguards your system is in compliance with. All safeguards must be met and will be discussed with CDT during consultation for compliance." One safeguard is:

> The GenAI system workflow includes human verification to ensure accuracy and factuality of the output.

Part 2 is completed only when the assessed risk is moderate or high. The same part asks, as narrative questions, how customers correct or appeal an error, and what ability system owners have to accept, reject, and correct data. Section V gives sample mitigations, including subject-matter review before implementation and an appeal mechanism. The form says those samples are tailored by the entity. They are not the mandatory checkbox list.

SAM 4986.6 requires a proof of concept or minimum viable product to validate performance, accuracy, and relevance before production. SAM 4986.9(B)(4) requires, for moderate and high risk, vendor documentation of development, training, datasets, algorithms, and pre-trained models. SAM 4986.11 requires continuous monitoring of security, privacy, and operational risk. Government Code section 11549.65 does not impose a per-decision record. Subsection (a) tells CDT to update its report as needed and to consult academia and others as appropriate.

## What those provisions do not require

They do not require the decision file to name the employee who could accept, change, or reject the output. They do not require that employee to examine evidence other than the model's own explanation. A checkbox, or a narrative answer, can be completed by someone who rubber-stamps the recommendation. They do not say that "N/A" is unavailable when the output is used for an individualized consequence. N/A remains appropriate for safeguards that do not apply, such as a data-sharing agreement for a system that is not shared.

They also do not require a recorded performance check of a later vendor model version before that version is used on the same kind of individualized decision. The procurement evaluation and the proof-of-concept test happen before the first deployment. A silent vendor update can follow them.

This packet does not propose a human signature on every GenAI output. Grammar tools, summarization, and other low-risk office uses stay outside the new sentences. SAM 4986.12 already covers human verification for decision-making output at every risk level. The form change below attaches only where Part 2 already applies and the output is used for an individualized consequence.

## Proposed addition

Add two sentences to the Part 2 human-verification safeguard in SIMM 5305-F. Leave the existing sentence in place.

> When that output is a basis for a decision about a person's eligibility, benefit, right, obligation, or similar individualized consequence, N/A is not available. The entity keeps a record, with the decision, naming the employee who could accept, change, or reject the output, identifying the evidence that employee examined other than the model's explanation, and stating whether the employee accepted, changed, or rejected the output.

Add one safeguard immediately after it:

> Before a vendor-supplied model version is used as a basis for that individualized decision, the entity records a performance check of that version on the same decision type, including the date, the version identifier, and the result. Use of a version without that record fails this safeguard.

No change to the risk table. No new appeal hearing. Existing program appeal statutes stay where they are. The record is what lets those appeals see whether a person exercised the authority SAM 4986.12 already names.

## Why CDT can do this without a statute

SIMM 5305-F is CDT's form. The Office of Information Security revised it in July 2024 and August 2025. Technology Letter 25-01, signed by the State Chief Information Officer, announced the February 2025 GenAI policies and directed questions to ITpolicy@state.ca.gov. SAM sections are published by the Department of General Services. SAM 4986.12 has a February 2026 revision file, so the administrative manual is amended by publication rather than by an Office of Administrative Law rulemaking file.

No open SIMM or SAM comment docket was found. CDT has no duty to answer a letter or to name the writer. The July 2024 SIMM history names CDT staff, not an outside commenter. Public evidence of adoption would be a later SIMM 5305-F PDF, or a SAM page, containing the sentences. A reply email is not adoption. An official revised version could be posted before February 15, 2027, because CDT has revised these documents on its own calendar. Nothing retrieved schedules that revision.

Government Code section 11549.65(a) authorizes consultation. It does not create a petition proceeding.

## Letter, if later approved

Leave the cover off the email. The name and a public email are required. No telephone.

**To:** ITpolicy@state.ca.gov

**Subject:** SIMM 5305-F — record of human verification for an individualized GenAI decision

```text
California Department of Technology
State IT Policy Office

I recommend two sentences in SIMM 5305-F, Part 2, beside the existing mandatory safeguard that a GenAI workflow include human verification of accuracy and factuality.

SAM 4986.12 already says that GenAI output used for decision making must be supplemented with human verification. The form asks whether the workflow includes that verification, and it asks narratively how an error is corrected or appealed. Neither the form nor SAM 4986.6, 4986.9, or 4986.11 requires the decision file to name the employee who could change the action, to identify evidence that employee examined other than the model's explanation, or to record a performance check before a later vendor model version is used for the same kind of decision.

Please add, to that existing safeguard:

"When that output is a basis for a decision about a person's eligibility, benefit, right, obligation, or similar individualized consequence, N/A is not available. The entity keeps a record, with the decision, naming the employee who could accept, change, or reject the output, identifying the evidence that employee examined other than the model's explanation, and stating whether the employee accepted, changed, or rejected the output."

Please add one further safeguard:

"Before a vendor-supplied model version is used as a basis for that individualized decision, the entity records a performance check of that version on the same decision type, including the date, the version identifier, and the result. Use of a version without that record fails this safeguard."

These sentences apply only to moderate- and high-risk assessments, and only when the output is a basis for an individualized consequence. They do not require a signature on every GenAI output, and they do not create a new appeal.

Name
Email
```

## Effort and obstacles

The letter is short. The obstacle is institutional, not drafting. CDT does not have to open a revision. Agencies may say a narrative answer or an existing case file is enough. A per-decision record has an operational cost, which is why the sentence is limited to individualized consequences. Vendor version identifiers are sometimes withheld. The sentence fails the safeguard when the identifier is absent. It does not require the vendor to disclose training data.

February 15, 2027 feasibility is low. The route is real and administrative. It is not an open proceeding with a deadline.

## Accurate application sentence, only if the published form contains the record

"The California Department of Technology added a record to its generative-AI risk assessment: when a moderate- or high-risk system output is a basis for an individualized decision, the file must name the employee who could change the output and the evidence that employee examined other than the model's explanation."

If only the vendor-version sentence is published, use that sentence alone. If neither is published, this letter is a recommendation, not an accomplishment.
