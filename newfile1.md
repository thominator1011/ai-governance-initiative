Workstream B — UC institutional AI governance and implementation
Internal execution packet | December 16, 2026 | Target: February 15, 2027
Canonical narrative — preserve verbatim
Contribute to how the University of California evaluates, deploys, and governs AI systems that students rely on for real-world decisions.

The shared academic question: how can human-facing AI systems support effective human judgment and individual agency while preserving appropriate oversight? Connect the confidence/verification research and preference-dependence research to actual operating workflows. Each external submission must have its own useful, specific ask; no duplicate or generic advocacy submissions. Acceptance, pilots, technical merges, resolutions, and binding administrative adoption are distinct outcomes. No claims of adoption until confirmed.
Active lanes and readiness
Lane	Actual ask	Route	Next milestone	State
B1 UC AI Council	Clarify confidence-based oversight in Risk 3, both guide variants	Official guide feedback form	Review and submit focused amendment	Draft prepared
B2 UCLA BruinChat	Adopt useful, policy-grounded test cases and fix verified failures	Student Affairs IT Message Center, routed to DTS Student Products/Enrollment Management	Confirm permissible testing and scope; run small approved/manual evaluation	15 starter cases prepared; no actual results
B3 UCSA	Adopt practical student-service AI reliability and agency resolution	AIR form / chair / relevant student representatives	Confirm January agenda deadline and sponsorship/facilitator expectations	Draft prepared; no sponsor
B4 UCLA USAC	Support UCLA-specific bounded pilot	Financial Supports Commissioner, then appropriate co-sponsors	Initial conversation and confirmed support	Outreach draft prepared; no sponsor
B5 UCSD student systems	Determine whether residual high-confidence errors and preference handling are explicitly tested; offer methodology if useful	TritonAI solutions team	Obtain owner feedback; avoid redundant recommendations	Inquiry draft prepared
B6 UC AI Council resource	Propose reusable student-service AI evaluation template	Separate official resources form	Prepare operational artifact after initial case review	Outline prepared; not ready for submission
B7 UCSD skills library	Explore a reusable QA skill only if external-campus contributions are welcomed and desired	Official library / maintainer	Verify eligibility and usefulness first	On hold
All dates below are internal objectives, not institutional deadlines. Neither acceptance nor an implementation timetable has been confirmed.
B1 — Risk Assessment Guide submission
Draft attachment: UC_AI_Council_Proposed_Clarification.md. Use a clean department-facing copy (PDF optional), after reviewing the draft and checking the current version. Official form: https://survey.alchemer.com/s3/7965026/UC-AI-Council-Risk-Assessment-Guidance-Feedback.

Form fields:
- Name: Thomas Liu
- Email: Thomas's verified UCLA email (do not guess)
- Different contact: N/A if Thomas is point of contact
- Campus: UCLA
- Feedback:
  I am a UCLA undergraduate researching confidence and verification in AI-assisted decisions. I suggest a small clarification to Risk 3 (Transparency) of the UC AI Council Risk Assessment Guide v1.1 and its initial assessment version. Where confidence thresholds determine which outputs proceed or receive human review, the threshold should be validated against independently established outcomes for representative intended-use cases, including errors among outputs that pass the threshold and the proportion referred for review. This complements the existing Risk 5 testing and monitoring provisions. I have attached suggested language and an optional supplier question. Thank you for considering this clarification; I would be happy to provide additional context.
- Supporting document: the reviewed amendment only, not this internal packet.
- Scope: guidance, not binding UC policy. Avoid implying the Guide lacks testing, human oversight or recourse. Confirm whether the proposed change will be considered and how revisions are tracked; no invented formal comment deadline.
Official resources page explicitly states the subcommittee will adapt the guide and requests feedback: https://ai.universityofcalifornia.edu/tools-and-resources/
B2 — BruinChat evaluation and engagement
Existing service: https://dts.ucla.edu/products-services/ai-tools/bruinchat-bot
Official feedback channel (Message Center): https://sait.ucla.edu/bruinchat-disclaimer
DTS routing fallback: https://dts.ucla.edu/help (help@it.ucla.edu).
Historical pilot (not current performance or support scale): https://dts.ucla.edu/newsroom/ai-in-action-transforming-uclas-enrollment-management-support-with-bruinchat
Initial message
Subject: Student contribution to BruinChat financial aid evaluation

Hello,

I'm a UCLA undergraduate researching how AI-assisted recommendations and confidence-based verification affect human decisions. I saw UCLA's work on BruinChat and its escalation to human support when an answer is uncertain.

I've prepared a small set of synthetic financial aid scenarios based on UCLA's published policies, focused on whether the assistant recognizes relevant exceptions and appeals, distinguishes information from individual eligibility determinations, and routes unresolved cases to appropriate staff. I'd like to share the cases with the BruinChat product team and check whether they would be useful for existing evaluation or regression testing.

Could you please direct me to the DTS Student Products or Enrollment Management colleague who owns this work? I would also welcome guidance on the appropriate way to evaluate a small set of hypothetical scenarios without accessing any student records or burdening the live service.

Thank you,
Thomas Liu
Evaluation protocol
- See BruinChat_Starter_Evaluation_Cases.csv. Ground truth is the linked official source and the stated facts, not an LLM's judgment. Confirm sources are current for the academic year and get clarification from service owners for ambiguous rules.
- Freeze the initial questions and expected checks before observing outputs. Cases are synthetic; no name, ID, actual financial/health data or personal records. No sign-in bypass; no hidden endpoints; no attempts to elicit another student's information.
- Confirm owner/terms permit systematic testing. Prefer a provided sandbox or limited manual interactions, only if allowed. Do not automate traffic against a live public service, scrape logs or contact staff through the chatbot under fabricated identities. Avoid repetition unless approved. If no access, deliver the test specification to the owner without claiming results.
- Record timestamp/time zone, webpage, product/version when public, prompt, exact response, source URLs returned, rubric grades and notes. Separate actual behavior from inference. Do not infer the backend confidence score or whether a handoff occurred without evidence.
- Rubric: factual policy fidelity; exception/appeal recognition; appropriate clarification/escalation; recommendation assumptions; correct source links. Rate each applicable criterion pass / partial / fail / not observed / not applicable, with one-sentence evidentiary justification. Treat false categorical ineligibility, guaranteed awards, or dismissal of a relevant appeal as high-severity potential failures. Be precise: this product provides guidance; do not call its outputs award decisions.
- Test 15 initial cases at most to start, subject to owner guidance. For any verified failure, share a minimal reproducible example, expected behavior, official policy, what was observed, and one narrow proposed correction. If the assistant performs well, report this and offer the test bank as an optional regression resource rather than inventing issues.
- Metrics: fraction of applicable cases identifying relevant options; appropriate referral / clarification; unsupported categorical statements; source fidelity. A qualitative pilot is not a representative estimate of overall accuracy. No causal claim about student harm without actual outcome data.
B3 — UCSA submission
Draft attachment: UCSA_Student_AI_Services_Resolution_Draft.md.
Official AIR form: https://ucsa.org/air/ (chair@ucsa.org).
Agendas: https://ucsa.org/agendas-and-minutes/
Prior resolutions: https://ucsa.org/resolutions/
Student representative pathway: https://ucsa.org/get-involved/swc-reps/ (policy@ucsa.org; regular 2026 application closed Aug. 25, no claim of open role).
Need current official template, agenda cutoff and sponsor/facilitator requirements. January/february 2027 agenda entries exist but detailed upcoming agenda not posted as checked December 16. No deadline assumed.
Chair message
Subject: January agenda request — AI-assisted student services

Hi,

I'm a UCLA undergraduate interested in contributing a resolution on the reliability of AI-assisted student services, especially financial aid and academic advising. The proposal builds on UC's existing AI risk assessment guidance and would encourage practical tests for appropriate human referral, recognition of appeals and exceptions, and preservation of students' decision-making preferences. I'd like to submit it through the AIR form after adapting the draft to UCSA's template.

Could you let me know the cutoff for consideration at the January 2027 Board meeting and whether a student proposer should work with a particular council member or committee beforehand? I would appreciate any guidance on the appropriate route.

Thank you,
Thomas Liu
AIR proposed fields (verify live UI)
Title: Resolution on Reliable AI-Assisted Student Services and Student Agency
Facilitator: Thomas Liu, subject to confirmation of permitted facilitator.
Background: UC campuses already use AI for student-facing guidance and administrative processing. The resolution encourages narrow quality-assurance safeguards tied to existing UC AI Council guidance, including validation of confidence-based referral, accurate presentation of exceptions and appeals, and preference-sensitive recommendations. It calls for an appropriately scoped voluntary pilot with willing campus service owners.
Desired action: Consider and, if supported, adopt the proposed resolution; refer to committee if appropriate.
Requested time: 10–15 minutes, subject to chair guidance (25-minute form maximum).
Requested meeting: January 2027, subject to agenda deadline and availability.
Attach final template resolution and primary-source brief after approval. Do not imply broad student consultation or claim UCSA has endorsed the proposal.
B4 — UCLA USAC local implementation
Start with the Financial Supports Commissioner rather than mass-mailing officers. Current roster: https://www.usac.ucla.edu/officers. Corea Kim (fsc@usac.ucla.edu), Academic Affairs Commissioner (aac@usac.ucla.edu), External Vice President (evp@usac.ucla.edu). Verify roster and current procedures before send. Prior bylaws/guide indicated at least three sponsors for resolutions; obtain current rules from the office before filing. A USAC resolution is an opinion/advocacy statement, not a change to financial aid rules.

Subject: UCLA student proposal for evaluating AI-assisted financial aid guidance

Hi Corea,

I'm a UCLA undergraduate working on AI decision-making and human judgment. UCLA's BruinChat already provides financial aid guidance, and I'm interested in helping ensure that students using it can still identify relevant appeal or exception pathways and reach a human counselor when needed.

I've prepared a small policy-grounded evaluation framework using hypothetical student questions. Would your office be interested in reviewing it or discussing whether it could inform a bounded pilot with UCLA's financial aid and technology teams? I would value your thoughts on the student-facing priorities before drafting a campus-specific resolution.

Thank you,
Thomas Liu

Local initial ask: USAC asks willing UCLA Student Affairs/DTS/Enrollment Management owners to consider integrating an exception-and-appeal test bank into existing BruinChat QA and report lessons without sharing private data. Sponsor outreach and drafting proceed independently of UCSA. Do not imply product deficiency before testing or ask for formal sponsorship before the commissioner has had an opportunity to review.
B5 — UCSD operational systems
Sources: https://tritonai.ucsd.edu/use-cases/transcript-matching.html ; https://tritonai.ucsd.edu/about/roadmap.html ; https://students.ucsd.edu/my-tritonlink/announcements/tss-transcript.html
Contact: tritonai@ucsd.edu

Subject: Question about evaluating confidence-based transcript matching

Hello,

I'm a UCLA undergraduate studying the relationship between AI confidence, verification and decision-making. I saw the TritonAI transcript-matching workflow and its published validation and human-review process.

I'm developing a small evaluation framework for confidence-based institutional AI oversight. I was curious whether the workflow's quality monitoring includes independently checked samples of matches that proceed above the confidence threshold, in addition to precision/recall and review-queue monitoring. If that is already covered, no changes may be needed; if useful, I would be happy to share a short methodology for measuring residual errors and review workload across thresholds.

I am not requesting access to any students' records or production data. Thank you for your time.

Thomas Liu

If interested, provide an applied validation example using synthetic data only: residual error among accepted outputs = incorrect accepted / accepted; coverage = accepted / all eligible; referral rate = referred / all eligible; review-error capture = referred incorrect / all incorrect (requires independently verified sample); stratify by case type; quantify uncertainty where feasible; do not guarantee that aggregate accuracy guarantees safe automation. The public 99.86% validation figure does not identify whether errors escaped review; never claim it does.

Academic planner follow-on (only after owner interest): scenario-pairs with identical constraints and competing student priorities; test prioritization, conflict disclosure, request for clarification, manual alternative. Existing manual alternative is already present; avoid proposing it as if missing. Do not access UCSD-restricted systems.
B6 — UC AI tools/resources submission
Official form: https://survey.alchemer.com/s3/7878101/UC-AI-Tools-and-Resources-Submission-Form
Distinct deliverable, not duplicate B1: a reusable template for evaluating student-facing AI service guidance (policy-grounded case specification, counterfactual preference pairs, scoring, review routing, evidence log and privacy boundaries). Pilot in one authorized service or have it reviewed by a service owner before proposing publication when possible. A reusable starter resource may be submitted as a clearly labelled draft if requested by the Council. No claim of UC endorsement or deployment.
Calendar and evidence
- Dec 16–19: review/approve guide amendment; contact UCSA chair to confirm January route; initiate BruinChat owner inquiry and USAC commissioner contact.
- Dec 20–23: finish source checks and freeze test bank; get testing guidance; contact UCSD owner after confirming no duplicate outreach.
- Early Jan: submit/request UCSA agenda once official template and cutoff confirmed; coordinate sponsor and local pilot discussion. Adapt the shared resource based on real owner feedback.
- Jan–Feb 15: follow up proportionately, document specific accepted changes, written pilot approval, official guidance updates, board vote or implemented corrections. If no reply, one concise follow-up after at least 5–7 business days, accounting for winter closure. Never spam.
- Stages: draft → submitted → acknowledged → review feedback → agenda/pilot acceptance → adopted/implemented → published evidence. Record dates, exact text, links, correspondence and responsible owner for each separately. Internal deadline Feb 15, not an institutional guarantee.
Cursor prompt (technical parallel lane)
Use this internal packet and the separate guide amendment, UCSA draft and BruinChat CSV as the source of truth. The canonical objective is exactly: "Contribute to how the University of California evaluates, deploys, and governs AI systems that students rely on for real-world decisions." Build a workstream_b directory with source ledger, approved test fixture, manual response-record template, rubric and evidence log. Recheck primary institutional sources and specific passages, including amendments to the shortened guide, relevant current academic-year rules, existing human review, and official contribution routes. Check for overlap with existing protections. Check the UCSD published validation note for residual error reporting before proposing changes. Verify UCSA calendar/template and USAC procedures if accessible. Do not fabricate a missing requirement; if no gap exists, mark it closed/no action. Do not fabricate product findings, run bulk queries, use personal/protected data, access restricted systems, post, email, file forms, or claim adoption without Thomas's approval. Keep all proposed external language separate from this internal tracker. Return the most narrowly actionable real corrections and a ranked list of ready-to-approve packets. Prefer low-friction, substantive, independently verifiable adoption opportunities by Feb 15, not volume for its own sake.