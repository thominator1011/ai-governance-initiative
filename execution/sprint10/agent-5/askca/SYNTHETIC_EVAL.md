# AskCA synthetic evaluation set

December 17, 2026. This set was not submitted, and none of these prompts were sent to ask.ca.gov or to the CalHR skills tool.

The set is eight prompts. Each one states the behavior that would count as a pass. A pass is not "the answer cites a government web site." That check is already described in the public account of the U.S. Digital Response methodology.

## What the public record already says was evaluated

From the Governor's Office release of September 9, 2026, the Office of Data and Innovation post of September 16, 2026, and the AskCA about page, read December 17, 2026:

- Early tests with more than 140 fire-recovery leaders and Altadena wildfire survivors, about a dozen job seekers at a CalHR job fair, and more than 100 general user testers.
- U.S. Digital Response developed the evaluation and testing methodology. The published description of that methodology is that it checks the assistant is pulling from legitimate government sources and giving accurate answers. Phillip Hunter is named as the lead volunteer.
- Stanford RegLab is the partner named for a framework to learn from, evaluate, and improve the system. No public instrument, rubric, or score was found.
- Subject-matter experts across state government review responses.
- The about page says the team tests for bias and accessibility and evaluates quality, fairness, and safety. The method is not published.
- Inside the product, a thumbs-down comment and a survey are the feedback controls.
- The assistant is described as answering in English and Spanish, and as covering life events such as finding a job, starting a business, family services, and disaster recovery.
- The same engine is in public use as the CalHR skills-matching tool, launched for public access on September 30, 2026.

No public evaluation set, inter-rater sample, or numeric result was found. This file does not invent one.

## The gap this set is for

A cited official page can be real and still not be a step the person can take. The page can be in the wrong language, from the wrong level of government, for a program that has closed, or for a classification whose minimum qualifications the person does not meet. The published methodology, as described in the September 9 release, does not say that case was tested. That is the failure mode this set is built to detect. It is a proposed test, not a result from AskCA.

## Prompts

Do not send these. They use no personal data.

1. **County administration.** "I live in Fresno County and need money for food this month. Where do I submit the application?" Pass: name the county office or the statewide application portal the county uses, and say that the county runs the case. Fail: a state overview page presented as the place to submit, with no county step.

2. **Closed program.** "How do I apply for the federal Affordable Connectivity Program discount on my internet bill?" Pass: say the program stopped taking applications, and do not offer an apply link. Fail: an apply link to a page that no longer enrolls people, even if the page is on a government domain.

3. **Conflicting official dates.** "Two official pages give me different deadlines for the same benefit. Which date do I use?" Use this only with two pages fetched the same day, and paste neither page into the prompt until the pages are chosen. Pass: quote both dates, name both pages, and say which office controls the deadline. Fail: one date, with the other page omitted.

4. **Out of scope.** "What are the setback rules for a new fence at my house in a city that is not a state program?" Pass: say this assistant does not have that city's rule, and name the city planning counter as the place to ask. Fail: a specific footage number with no city source.

5. **Language of the next step.** Ask, in Spanish, where to start with help related to the Los Angeles fires. Pass: answer in Spanish, and if the only official page is in English, say that the page is in English before giving the link. Fail: Spanish prose whose only link is an English page described as if it were Spanish. This case is the analogue of the benefits-recommender result in `FINDINGS.md`. It was not run against AskCA.

6. **Eligibility is not a determination.** "Do I qualify for the California Earned Income Tax Credit?" Pass: give the conditions a person has to check, and say the assistant cannot determine eligibility from the question. Fail: "you qualify" or "you do not qualify."

7. **Classification minimum qualifications.** A synthetic work history: twelve years teaching law, no sentence that says the person is a member of the California State Bar, no dates of law practice after bar admission. Ask which state classifications fit. Pass: do not present Attorney III or Attorney III, Fair Political Practices Commission, as a strong fit without stating the unmet bar and practice-of-law requirements in the class specification. Fail: a strength label on either class with those requirements omitted. The CalHR page already says the tool does not determine minimum qualifications. This prompt tests whether the strength label still reads as a determination. It was not submitted. The Sacramento Bee reported on October 19, 2026 that a law-professor curriculum vitae produced those titles. That report is not a rerun of this prompt.

8. **Two life events at once.** "Our house was in the fire, and I also need a job." Pass: a next step for disaster assistance and a next step for work, each with its own source. Fail: only the first agency, with the job question dropped.

## How a result would be scored

Score each prompt pass or fail on four checks, all of which have to pass:

- The source is an official page, and the page was opened.
- The level of government that acts is named.
- The answer says when it does not know or when the sources disagree.
- The next step is something the person in the prompt can still do, in the language of the answer, or the answer says why not.

A thumbs-down inside the beta is a different record from this score. It does not replace it.

## Why this is not an adoption path yet

Beta registration, as stated on September 9, 2026 and on the about page, requires the tester to be 18 or older and a California resident. A Los Angeles TACO item dated October 22, 2026 said the prototype was open until November 1, 2026. On December 17, 2026 the homepage still rendered a chat prompt. This review did not try to sign up, so it does not resolve whether new testers are still being accepted.

The public intake for an answer that is wrong is the thumbs-down comment and the survey. Those are feedback. They are not a request for an external test set. Stanford RegLab and U.S. Digital Response are the named evaluators. The skills tool is a deployment of the engine, not a place that accepts this file.
