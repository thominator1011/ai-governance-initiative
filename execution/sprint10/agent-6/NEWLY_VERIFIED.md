# Newly verified opportunities — December 18, 2026

Nothing in this file has been emailed, mailed, filed, or posted. An approval of the bed-capacity comment does not approve any other item.

## December 18 revision

The bed-capacity comment was revised after an independent review. All four findings remain. The send text no longer asks a hospital to report to only one system. It asks the notice to name the authoritative source for each count, the rule for a conflicting update, how the displays stay synchronized, and the timestamp. Crisis-stabilization capacity stays distinct from a physical bed, and any total has to say whether it adds beds, service slots, or both. The draft’s definition of an available bed is left as written. The staffing point is limited to recording a staffing change in the source system, showing freshness, and not leaving a stale available count. Gender, if kept, is unrestricted, restricted, or unknown or unavailable. No clinical categories are proposed. The Health and Safety Code citation correction is unchanged: section 131405(b)(1) has no subdivision (d); the prohibition is the last sentence of section 131405(b)(2).

The full send text and the submission instructions are in `dhcs-bcds-comment.md`. Deadline: December 23, 2026. No hour is stated. Address: BH-CONNECT@dhcs.ca.gov. Subject: `Feedback on BCDS BHIN 26-0XX`. Phrase: `approve DHCS bed-capacity comment`.

No other new packet was verified on December 18.

Notice Register 2026, No. 51-Z, was scheduled for this day. The Office of Administrative Law’s December index, checked December 18, still ended at No. 50-Z, December 11. No new proposed action was available to read.

Cal-ITP Benefits issue 3728 is a real defect: a failure to prove identity is shown as ineligibility. The maintainers opened it as an epic on May 12, 2026, with acceptance criteria, and issue 4175 later specifies the access-denied page. Agent 4 already holds the only Benefits patch, and a maintainer asked to hold that patch. A second patch is not drafted.

The POST glossary letter and the SAM letter in `execution/sprint9/guidance-post-sam.md` remain not recommended. The December 17 reasons are below.

## December 17 record

One comment was first drafted on December 17 and revised on December 18: `dhcs-bcds-comment.md`.

## DHCS Bed Capacity Data Solution

Label: verified opportunity. Draft prepared. Not submitted.

| Item | Record |
| --- | --- |
| Instrument | Draft Behavioral Health Information Notice 26-0XX, December 8, 2026. https://www.dhcs.ca.gov/wp-content/uploads/2026/12/Bed-Capacity-Data-Solution.pdf |
| Who can change it | The Department of Health Care Services, by the information notice Health and Safety Code section 131405(d) authorizes. The Department asked for comments. |
| Where | BH-CONNECT@dhcs.ca.gov. Subject: `Feedback on BCDS BHIN 26-0XX`. Both are printed on the Department’s December 8 draft-notice index. |
| Response clock | None. The Department did not promise a written answer. |
| Adoption clock | None. The draft says further guidance will follow. Early-adopter onboarding is “no sooner than January 2027.” Full participation is “no sooner than July 2028.” Those are implementation floors, not dates by which a sentence will be adopted. |
| What would count | A later notice or a posted data-element specification that contains the requested display and reporting sentences. An email is not that notice. |

The draft was read through the signature block. No separate data dictionary, interface specification, or BCDS webpage was found. The notice says those are forthcoming. Footnote 6 is marked in the data-element paragraph. Its text was not recovered from the PDF extraction. The comment does not depend on it.

Statute read the same day from the official display:

- Section 131405(a)(2) lists the behavioral health facility types the draft uses, including general acute care hospitals with psychiatric units and crisis-stabilization sites.
- Section 131405(b)(2), last sentence: the behavioral-health data-element list shall not include personal information or personal health information. There is no subdivision (d) inside (b)(1). Section 131405(d) authorizes information notices.
- Section 131425(b)(1) requires the number of available beds and, for each, the age ranges and whether the bed is secure. Gender is not in that list. Subdivision (b)(1)(D) lets the Department add elements after consultation.
- Section 131425(c)(2) requires the solution to support a search for an available behavioral health bed appropriate for the person.

Department of Public Health page read the same day, last updated August 28, 2026: https://www.cdph.ca.gov/Programs/EPO/Pages/Hospital-Bed-and-EMS-Data-System.aspx. HBEDS collects automated staffed-bed counts from general acute care hospitals and emergency departments every 15 minutes. The contractor named there is the Hospital Association of Southern California, using ReddiNet. The page says the Department of Health Care Services will ask specified behavioral health facilities to submit data to HBEDS. The December draft instead describes a separate solution and names Juvare LLC.

A procurement data dictionary and a September 2026 hospital-association slide list adult and pediatric psychiatric bed elements inside HBEDS. They were not used as the current CDPH specification. The live Excel linked from the CDPH page was not downloaded. The comment relies on the CDPH page and the statute, not on those secondary field names.

The four defects in the draft comment follow from that record. A different bed-tracking design, standing alone, is not the objection. The objection is that the draft already tells a user the display supports placement, while the draft’s own definitions let a service slot, an unstaffed bed, a blank gender value, or a second census be read as an available bed.

## POST guidelines — no amendment

The October 8, 2026 PDF was read, including the foreword, section 2.1, sections 4.1 through 4.3, and Appendix A. https://post.ca.gov/Portals/0/post_docs/publications/Artificial_Intelligence_Guidelines.pdf. Bulletin 2026-40 is September 25, 2026. The publication list dates the guidelines September 29, 2026.

Appendix A defines an automated decision system as technology that makes, assists, or informs decisions, “often with little or no human intervention.” Title 2, section 11008.1(a) includes a computational process that facilitates human decision making regarding an employment benefit. It does not require little or no human intervention. Labor Code section 1520, operative July 1, 2027, includes a process that assists or replaces human discretionary decision-making and materially affects the person. The glossary is narrower than both.

That difference does not change the evaluation the guidelines already require.

- The glossary says that if the law provides a definition, that definition supersedes the glossary.
- Section 2.1 tells an agency, before authorization, to identify the decisions an AI system may influence and to give heightened review to employment decisions, investigations, identification, and life-or-liberty uses. The review looks at known error rates, whether testing matches the agency’s use, and whether vendor materials are the only evidence. It is not limited to systems with little human intervention.
- Section 4.1 applies when a system assesses, scores, ranks, screens, or otherwise influences an employment benefit. Administrative tools are outside that section only when they do not materially influence an employment benefit. The section cites sections 11008.1, 11009, and 11013, requires a four-year retention of ADS data affecting an employment benefit, and says human review is not a ratification of the output.
- Section 4.3 restates the Labor Code definition for discipline and termination and tells agencies to judge the system’s function rather than the vendor’s label.

An agency that followed those sections would evaluate a human-facilitated hiring or discipline tool. The glossary phrase does not give it a basis to skip that evaluation. No implementation or evaluation amendment is prepared. The December 17 letter in `execution/sprint9/guidance-post-sam.md` remains in that file. It should not be sent on the theory that the definitions differ.

## SAM 4940.3 and PS-034 — no amendment

Read December 17, 2026:

- Live section 4940.3, headed “Revised: 11/2026.” https://www.dgs.ca.gov/Resources/SAM/TOC/4900/4940-3. It still attributes the verification and validation sentences to “[IEEE-STD-610],” then says IEEE-STD-1012 will guide the activities. The one-vendor limit appears in two consecutive bullets.
- PS-034, issued December 7, 2026. https://www.cdt.ca.gov/policy/announcements/ps-034-updates-to-sam-4815-and-4940-3/. It says the 4940.3 update provides flexibility in IV&V reporting for differences in entity size and structure. Questions go to itpolicy@state.ca.gov. The page does not attach the revised section text.
- The Department of General Services track-changes PDF headed “Revised: 07/2026.” https://www.dgs.ca.gov/-/media/Divisions/AD/OTAS/SAM/Track-Changes/2026/49403-TC.pdf. The extraction is a redline, not a clean text. The visible new sentences still cite IEEE Std 610, add a reporting line to the Agency Information Officer, change “non-delegated” toward “reportable,” and keep both vendor bullets. They do not state a size-based exception to what the verifier tests.
- SIMM 45, official page. The IV&V statement of work is still marked “Updated August 2017.” https://www.cdt.ca.gov/policy/simm/simm-45/. That template is the evaluation instrument section 4940.3 incorporates. It was not re-read task by task. A secondary copy of the August 2017 template describes project-oversight verification and validation, not a human-decision record.

The stale citation and the repeated bullet do not change the evaluation. The section already tells agencies to use IEEE 1012. Deleting a duplicate sentence does not change a test. PS-034’s “flexibility” sentence is not the text on the live page and is not the change visible in the July redline. There is no stable new section to correct.

A request to add a consequential-decision record to IV&V would repeat the unsent letter in `execution/sprint8/CDT_RECOMMENDATION.md`, which already asks for that record in SAM 4986.12 or, alternatively, in SIMM 5305-F.1. No second letter is drafted. The December 17 SAM letter in `execution/sprint9/guidance-post-sam.md` should not be sent as an evaluation improvement.

## Leads examined for a further fast result

The bar used here: a named office that can adopt the text, a written remote path, and a specific contribution about how a system is evaluated or how a person uses its output. An open mailbox without that contribution is recorded and not counted.

| Lead | Authority and path | Result |
| --- | --- | --- |
| DHCS bed-capacity notice | Department of Health Care Services. Email by December 23, 2026. No response statute. | Counted. Draft prepared. |
| State Bar rules 1.1, 1.4, 1.6, 3.3, 5.1, and 5.3 | Board of Trustees, then the Supreme Court. Public-comment form through January 12, 2027, 11:59 p.m. https://www.calbar.ca.gov/public-comment/proposed-amendments-rules-professional-conduct-related-artificial-intelligence-0 | Not counted. The proposed rule 1.1 comment already requires professional judgment over inputs and outputs. The proposed rule 3.3 comment already requires verification that a cited authority exists, is accurate, and is not fabricated, including an authority generated with artificial intelligence, and it cites Business and Professions Code section 6068.1. Rule 5.3 already covers supervision of a nonlawyer’s use of the technology. No uncovered defect was found. |
| Judicial Council Artificial Intelligence Task Force | The Council. The December 11, 2026 item was an update with no action. Written comments for that meeting were due December 9. | Not counted. Rule 10.430 already requires reasonable steps to verify generative-AI material. No open draft invitation was found after that meeting. |
| Data Exchange Framework | HCAI adopts policies and procedures and has used a written comment template. The Participant Directory amendment closed October 5, 2026. The Technical Requirements for Exchange policy is final, version 1.1, January 21, 2026. | Not counted. No open amendment was found. |
| CDPH HBEDS | CDPH operates the system. The public page does not open a comment period. | Not counted as its own filing. The conflict with the DHCS draft is raised in the DHCS comment. |
| Department of Education legislative report | The report page. A secondary tracker says the 2026 report was posted by December 8. The earlier pass found the page saying the report was not yet available. | Not counted. Recommendations to the Legislature are not a comment docket. No notice of proposed action was found. |
| CalEnviroScreen 5.0 | OEHHA. The draft comment period closed in 2026. The final report says comments were addressed. | Not counted. No open revision. |
| Office of Health Care Affordability, hospital financial resubmissions | The Health Care Affordability Board discussed resubmitted hospital data in early 2026. No draft rule or written-comment notice for a correction method was found. | Not counted. A board public-comment period is not this contribution. |
| GovOps auditor criteria | Government Operations Agency. Executive Order N-9-26 sets May 1, 2027, for posting. No draft and no comment form were found. | Not counted. Preserved. Do not email a general inbox. |
| Youth Empowerment Commission | The Commission. Meetings take public comment. The bill tracker records endorsements of bills that are already chaptered, vetoed, or on the ballot. | Not counted. No technical standard is being drafted. |
| CDT frontier-model definitions | Business and Professions Code section 22757.14. The Department’s recommendations are due January 1, 2027. The input form closed June 1, 2026. | Not counted. The acceptance path is closed. |
| CalPrivacy automated-decisionmaking and risk-assessment rules | The Agency. The rules are effective January 1, 2026. The open proceedings are the opt-out signal comment and the DROP comment, both already drafted elsewhere. | Not counted as a new packet. Left with the existing drafts. |
| Notice Register 2026, No. 50-Z, December 11 | CalPERS limited-duration employment, comments close February 1, 2027. Gambling Control Commission fees, January 25, 2027. CalSTRS administrative remedies, February 3, 2027. | Not counted. None is an evaluation or decision-system defect verified in this pass. Register 51-Z is scheduled for December 18 and was not published when this file was written. |
| Other December DHCS drafts on the same index | Managed-care annual report, fraud reporting, and a family-first protocol. Comment dates on the index were December 14, 2026. | Not counted. The dates have passed. They are not this subject. |

No state repository with a consequential open bug, an identified maintainer, and a merge path was verified in this pass. Ordinary dataset feedback forms were not treated as leads.
