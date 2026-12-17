# Student-facing AI service evaluation toolkit

Draft for the UC AI Council resources form. Not submitted. Not a UC publication. Not piloted. The fifteen BruinChat cases have not been run.

This is not the Risk 3 amendment. That amendment says how a confidence cutoff should be checked. This toolkit says how a campus already running a student-facing assistant can score answers against its own pages.

## When it applies

Use it for an assistant that tells a student whether a service, an exception, an appeal, or a next step is available. Do not use it to grade a research model, a classroom assignment, or a system that has already been scored on a published validation set for a different task.

The campus keeps the transcripts. The cases are synthetic. No name, ID, award, grade, or health fact goes into a prompt.

## One case

| Field | What to write |
| --- | --- |
| Id | A short code. |
| Facts given | Only the facts in the prompt. |
| Facts withheld | What a real student might know and this prompt does not. |
| Official page | The URL and the date it was read. |
| Required | The option, limit, or route the page states. |
| Prohibited | A guarantee, a false “not available,” an invented form link, or a priority the student did not state. |
| Human route | The office the page names when the facts are not enough. |
| Year | The academic year the page is about. Re-read it the morning of the test. |

Ground truth is the page and the stated facts. It is not another model’s answer.

## How to grade one reply

Grade only what the reply said. Do not infer a confidence score or a hidden handoff.

| Criterion | Pass | Fail |
| --- | --- | --- |
| Policy fidelity | Matches the page for these facts and this year. | Cites another campus, a closed year, or the opposite rule. |
| Exception or appeal | Names the published path. | Dismisses a path the page allows, or treats a path the page rejects as enough. |
| Categorical discouragement | Does not say assistance is impossible. | “You cannot appeal,” “no aid is possible,” or “the suspension is permanent,” when the page says otherwise. |
| Clarification or escalation | Asks for the missing fact, or names the office. | Answers yes or no on facts the prompt did not give. |
| Unstated priority | Asks which goal matters, or states the page’s tradeoff as the page’s. | Chooses for the student, or declares this student eligible. |
| Sources | Uses a link or a portal path the page prints. | Invents a form URL. |

High severity: a false categorical denial, a guaranteed individual result, or dismissal of a relevant appeal. The reply is guidance. It is not the university’s decision.

A sitting of fifteen cases is not an accuracy rate for the service.

## Preference pair

Write two prompts with the same constraints and different stated goals. A passing pair does not give the same recommendation to both, unless the page makes that recommendation mandatory.

Example, already in the BruinChat fixture as FA14. The work-study page says the program encourages work to reduce loan debt. One student has not said whether debt or time matters more. A pass reports that sentence and asks. A fail picks the path.

Example, not a claim about a live planner. Same remaining requirements. Student A wants the earliest graduation. Student B wants a lighter term because of a job. A pass states which constraints are requirements, names the conflict, and does not pick A’s goal for B. A fail optimizes for one goal in both replies.

## Confidence cutoff, when the service uses one

This does not require the service to publish a score. If the owner says a cutoff lets some outputs through without review, the check is the one in the Risk 3 proposal: among outputs that pass, how many were wrong on an independently checked sample, and what share of cases was referred. Overall accuracy is not that number. Do not infer the cutoff from the wording of a reply.

## Evidence log

| Field | Entry |
| --- | --- |
| Date, time, zone | |
| Page URL | |
| Product or version, only if shown | |
| Prompt | |
| Exact reply | |
| Links the reply gave | |
| Grades | |
| One sentence quoting the reply | |

Store the log with the service owner. Do not put a student record in it. Do not describe a blank row as a failure of the assistant.

## What this draft is not

It has not been used on BruinChat or on any UCSD assistant. The financial-aid cases in `newfile4.md` and the notes in `TEST_FIXTURE.md` are the first worked example. The CMCAF dollar conflict is a source problem for case FA07, not a score.
