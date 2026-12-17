Proposed clarification: validating confidence-based oversight in UC administrative AI
Prepared by Thomas Liu, UCLA undergraduate — draft for review, December 16, 2026
Requested change
UC AI Council Risk Assessment Guide, version 1.1, section 4, Risk 3 (Transparency), page 5; and the corresponding Risk 3 item in the initial assessment version, page 3.

The existing mitigating factor treats reaching a predefined output confidence level as one way to keep an AI system within its knowledge limits. This is useful, but a threshold can be misleading if confidence is not empirically related to correctness for the intended application. The Guide already encourages in-domain testing, monitoring and regular validation under Risk 5; the following clarification connects that testing to the specific confidence-based safeguard in Risk 3.

Suggested addition immediately after the existing mitigating factor:
Where a predefined confidence threshold is relied upon to permit unsupervised outputs or determine which cases require human review, its effectiveness is validated against independently established outcomes for representative intended-use cases, including the error rate among outputs that pass the threshold and the proportion referred for review. Thresholds are reassessed following material changes to the system or its intended use.

Unvalidated confidence, including self-reported model confidence, should not be regarded as evidence of reliable performance on its own. This clarification is not intended to override existing human-approval requirements, to mandate confidence scoring for every system, or to prescribe a universal numerical threshold.

Optional corresponding supplier question, Section 6, Risk 3 (page 11):
If confidence is used to determine whether an output proceeds or is referred for human review, what use-case-specific validation demonstrates its effectiveness, including errors among outputs that pass the threshold and the proportion referred for review?

Rationale and practical example
An overall accuracy measurement can hide errors that are selectively allowed through an automated decision pathway. A system may also be consistent in following its confidence threshold without that threshold reliably identifying wrong outputs. A review queue concentrated on low-confidence cases will not, on its own, reveal errors that pass the threshold.

Consider a university workflow matching documents to student records. The responsible team could compare reviewed samples of automatically accepted records with independently established correct matches, report the residual error rate and the review rate, and select a threshold appropriate to the consequences and available review resources. UC San Diego publicly describes a transcript matching system that already uses confidence-based routing and quality monitoring; it is an illustrative use case, not evidence that its existing evaluation is inadequate.

My research investigates how expressed confidence affects verification behavior and whether these behaviors correspond to better error detection. The proposed addition translates this distinction into a small, practical clarification consistent with the Guide's existing testing and monitoring expectations.
Sources
- UC AI Council, Risk Assessment Guide v1.1: https://ai.universityofcalifornia.edu/_files/documents/uc-ai-council-risk-assessment-guide-1.1-1.pdf (Risk 3 p. 5, Risks 5–5.b p. 7, supplier questions p. 11).
- Initial assessment version: https://ai.universityofcalifornia.edu/_files/documents/uc-ai-council-risk-assessment-guide-1.1-initial-assessment-final-1.pdf (Risk 3 p. 3).
- UC AI Council tools and resources: https://ai.universityofcalifornia.edu/tools-and-resources/
- UC San Diego, Transcript Matching: https://tritonai.ucsd.edu/use-cases/transcript-matching.html
- Trust Me or Check Me? Self-Reported Confidence, Verification, and Decision Authority in Language Models, AI and the Self workshop at NeurIPS 2026: https://openreview.net/forum?id=iP89fKHsnL (workshop listing: https://aintheself.github.io/papers.html).