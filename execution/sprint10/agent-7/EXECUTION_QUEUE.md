# Workstream A — execution queue

December 18, 2026. Nothing below is authorized by being listed. Each row needs its own yes. One yes does not send the next row.

Today is Friday, December 18. The next business days before the December 23 meeting are Monday, December 21, and Tuesday, December 22. December 23 is a Wednesday.

## Do this week, if you approve the words

| Order | When | What you do | What happens only after you say yes |
| --- | --- | --- | --- |
| 1 | Before Monday if you want the December 23 meeting | Read Item C in `APPROVAL_PACKET.md`. Reopen the ELTAC meetings page. If December 23, 2026, 10:00 a.m., is still listed, decide `approve ELTAC recommendation`. | Email Christopher.Hand@Waterboards.ca.gov the letter and the appendix. Ask him to confirm the members received it. Do not treat the sent email as circulation. |
| 2 | Monday or Tuesday | Read Item A. Open the DHCS draft PDF and check the four quoted strings. Decide `approve DHCS bed-capacity comment`. | Email BH-CONNECT@dhcs.ca.gov with subject `Feedback on BCDS BHIN 26-0XX`. Keep the sent copy. |
| 3 | Monday or Tuesday, and no later than the business day on December 23 | Read Item B. Reopen the insurance procedure page and read the deadline sentence. Decide `approve CDI scoring comment`. | Email CDIModelAdvisor@insurance.ca.gov once. Do not wait if the page has extended the period. Do not send the Sprint 9 letter. |

If December 23 is no longer on the ELTAC page, do not send Item C for that date. Hold it and ask again when the next notice is posted.

## Do not do

- Do not resend the insurance workshop comment. Locate the sent message and file a copy in the project record. `execution/SUBMISSION_LOG.md` has no CDI row. The file header on `execution/sprint5/california-ai/CDI_FINAL_APPROVAL.md` still says the letter was not filed. That header is stale. Your December 18 confirmation controls.
- Do not send both CDT emails. If you write both phrases, send neither until you withdraw one.
- Do not send the Sprint 7 or Sprint 8 CDT or OOPS drafts.
- Do not send the POST letter or the SAM 4940.3 letter.
- Do not mail the DMV petition until someone reads file 2026-0629-02 or the current title 13 text.
- Do not mail the hiring-record petition with the citation petition.
- Do not open the Cal-ITP Benefits issue 4395 pull request while the December 14 hold stands.
- Do not open an Engaged California pull request that changes who is counted.
- Do not send the AskCA prompts.
- Do not email GovOps, HBEDS, or a general inbox to create a consultation.
- Do not push the local clones under `execution/sprint10/agent-4/repos/`.

## After December 23, in this order

| Order | Item | Your decision | Gate |
| --- | --- | --- | --- |
| 4 | DWR issue 92 comment | A yes that names that repository. | Issue still open, no pull request already filed. Post the comment. Do not open the pull request unless perryg83 asks. |
| 5 | Benefits recommender pull request | A yes that names `cagov/benefits-recommender`. | Rebase if main has moved. Open one pull request. Do not call the production API with the patch. |
| 6 | CDT SIMM question | `approve CDT guideline`, and not the SAM phrase. | Morning-of check that question 20 is still last and that security@state.ca.gov is still the address. |
| 7 | Council citation petition | `approve CRC citation petition` | Full Barclays read of the five sections, and a look at any Notice Register after December 11, including 51-Z if it has appeared. Sign one paper original. No email. No hiring-record enclosure. |
| 8 | DROP comment | `approve DROP citation` | The express-terms PDF opens and the two defects are still in unstruck text. Send once by 5:00 p.m. Pacific Time on January 6, 2027. |
| 9 | Early Start comment | `approve DDS comment` | Express terms still replace "a reasonable time before." Send once by the close of the January 7, 2027 hearing. |
| 10 | State Bar comment | `approve State Bar comment` | Clean PDF still matches the quotations. Upload once through the form before 11:59 p.m. on January 12, 2027. Email only if the form will not take the upload. |
| 11 | OOPS comment | `approve OOPS comment` | Colored PDF still contains the defects the comment names. Send once so it is received by 5:00 p.m. Pacific Time on January 20, 2027. |
| 12 | Engaged California issue | A yes that names that repository. | Post the question. Do not post either SQL file as a pull request. |

## Blocked until something outside this queue changes

| Item | What has to happen before it returns |
| --- | --- |
| DMV petition | A person reads the current title 13 text or file 2026-0629-02. Then delete every request that text already satisfies. If none remain, do not mail. |
| Cal-ITP issue 4395 | The maintainers lift the December 14 hold and say the public badges will stay shared. If they make every public label unique, discard the patch. |
| Engaged California SQL | A maintainer picks one of the three population rules. Then a new approval names the pull request. |
| CDT SAM paragraph | You withdraw the SIMM question and accept that a manual page by February 15 is not realistic. |
| Hiring-record petition | A separate approval, a morning-of code read, and its own envelope. Not recommended before February 15. |
| GovOps criterion | A posted draft of the section 8898.1 criteria, or a written-comment process. The order's posting date is May 1, 2027. |
| LAUSD supplement | A current agenda and a re-read of the bulletin. The December 9 window has passed. A news report named January 20, 2027. No packet was prepared for that date. |
| AskCA prompts | Do not send them to create a result. A resident accepted into the beta could use the in-product controls. That would be feedback, not an accepted evaluation method. |
| Insurance comment, next step | A future notice of proposed action. Only the portion that still applies, and only with a new approval. None is published. |

## What you have to supply that the drafts do not contain

- The name that will be public.
- An email, only where the channel posts it or where the message may be a public record.
- For the two petitions and any mailed comment, a mailing address where the agency's writing will reach you. A post office box is enough. Do not use a residence if you do not want it in a copy an interested person can request.
- A signature, in ink, on the Council petition and, later, on the DMV petition.
- The GitHub account that would post the issue comment, the pull request, and the Engaged California issue.
- The sent insurance email, from your mailbox, so the project record matches the confirmation.

## What a result is, so the queue is not mistaken for one

| If this is in hand | Call it | Do not call it |
| --- | --- | --- |
| Your approval in this chat | Approved | Submitted |
| A sent email, a form confirmation, a mailing receipt, or a posted issue | Submitted | Accepted |
| Christopher Hand confirms the members received the ELTAC writing | Circulated | Adopted |
| An agency's 30-day denial, or a final statement of reasons that only answers the comment | A response | Favorable consideration |
| An agency writing that says it will use the sentence, or a 15-day text that includes it | Favorably considered | Adopted |
| The official PDF, manual, checklist, or code contains the sentence | Adopted or published | Your accomplishment until the document is the public one |
| A maintainer merges the patch to the branch the project builds from | Merged | Deployed, when production is a different branch or a later tag |
| The running site or the staging app that tracks main is updated | Deployed, and say which environment | A release, unless a release was cut |

## February 15, 2027

A published sentence is not scheduled for any item. The places an office or a maintainer can still change the text itself, without an Article 5 hearing, are the DHCS notice, the ELTAC draft, the wildfire checklist, a SIMM FAQ, and a repository merge. Possible is not expected. The State Bar Board date that was read is February 18–19, which is after February 15. A filed regulation from the petitions or the open rulemakings is not the expected result by February 15.
