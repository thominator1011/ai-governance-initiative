# CalPrivacy — opt-out preference signals

DRAFT. Do not email. Read December 13, 2026, against the December 4, 2026 notice. This replaces the send text in `execution/sprint4/california-ai/CPPA_AMENDMENTS.md` for this rulemaking. Do not send that November draft. It was written before the notice existed.

A person checks the colored proposed text on the morning of any send. If a modified text has already made one of the four changes below, delete that change before sending. Nothing in this file has been emailed.

## The proceeding

| Item | Record |
| --- | --- |
| Notice | Notice Register 2026, No. 49-Z, December 4, 2026. Notice file Z2026-1123-01. Title 11, sections 7025, 7026, 7060, 7102, 7122, 7124, 7157, 7221, and 7222. |
| Agency page | https://cppa.ca.gov/regulations/oops.html |
| Text | https://www.cppa.ca.gov/regulations/pdf/regulations_text_oops.pdf |
| Statement of reasons | https://cppa.ca.gov/regulations/pdf/initial_statement_of_reasons_oops.pdf |
| Written comments | Wednesday, January 20, 2027, 5:00 p.m. Pacific Time. Email regulations@cppa.ca.gov. Subject: `Public Comment on Opt-out Preference Signals (OOPS) Regulations`. The first line of the comment is `Opt-out Preference Signals (OOPS) Regulations.` Mail: Legal Division — Regulations Public Comment, 400 R Street, Suite 350, Sacramento, CA 95811. |
| Hearing | January 20, 2027, 10:00 a.m. Pacific Time, 400 R Street, Suite 330, Sacramento, and by the Zoom and telephone lines in the notice. The notice says the hearing continues until all testimony is submitted or 12:00 p.m., whichever is later. |
| Authority on the notice | Civil Code section 1798.185. The note under proposed section 7025 cites sections 1798.120, 1798.135, 1798.140, and 1798.185. It does not cite section 1798.136. |

Comments and contact information are posted at https://cppa.ca.gov/regulations/oops.html. Use a name. Use an email only if it may be public. Do not add a telephone number.

## Already in the December 4 text

The comment does not ask for these again.

- Section 7025(b) still requires a business to process a commonly used opt-out preference signal. Proposed subsection (b)(1) names an HTTP header field, like Global Privacy Control, as the example.
- Section 7025(c)(1) applies the signal to the browser or device and to a pseudonymous profile the business already associates with it. Examples (c)(7)(G) and (H) illustrate that duty, including the case in which the business does not link devices.
- Example (c)(7)(F), first sentences, stops cookie syncing for cross-context behavioral advertising when an opt-out preference signal is received. The last sentence of that example does not. That last sentence is item 2 below.
- Section 7026(f)(3)(C) says a business has not complied as soon as feasibly possible when it sets a sale-or-share cookie before it determines whether the GPC signal arrived.
- The statement of reasons, at the discussion of section 7102, expands metrics to include how many opt-out requests arrived through a signal.
- The statement of reasons describes the terminology changes in sections 7221 and 7222. This comment does not reopen them.

## Sec-GPC, and whether the receiver sentence is compatible

It is compatible, with one residual that the comment states in plain terms.

The W3C Working Draft of September 24, 2026, and the editor's draft read on December 13, 2026, are the same on this point. A user agent must send `Sec-GPC` with a field value that is exactly the character `1` when `gpcAtNavigation` is true, must not send the field when that boolean is false, and must not send more than one `Sec-GPC` field line. A server must ignore the field unless the value is exactly `1`. If more than one `Sec-GPC` field line is present and at least one value is exactly `1`, the server must treat the request as a single `Sec-GPC: 1`. The field has no extension mechanism. https://www.w3.org/TR/2026/WD-gpc-20260924/

RFC 9110, sections 5.2 and 5.3, tells a sender not to repeat a field that is not defined as a comma-separated list, and it allows a recipient to combine repeated field lines into one value separated by a comma. The Fetch Standard's header get operation returns every value for that name joined by a comma and a space. A conforming user agent never sends two lines. A stack that combines lines anyway exposes `1, 1`. A comparison with the single character `1` then drops the opt-out. W3C issue 114 is open. On October 23, 2026, Anne van Kesteren wrote that the parser needs to operate on the combined value. On November 23, 2026, he wrote that processing requirements should combine the field and then process it, because the multiple-header sentence is ambiguous once an intermediary has combined the lines. https://github.com/w3c/gpc/issues/114

The proposed sentence uses the character `1` and no other token. It does not accept `true`, `yes`, or `?1`. It does not treat `0` as the signal, and it does not let `0` cancel a `1`. It does not tell a user agent to send more than one line. It tells the business, which is who title 11 regulates, how to read the value its HTTP processing actually exposes. That is the multiple-header rule in the specification, applied after combination.

The residual is small and should be stated. After combination, one field line that was sent as `1, 1` cannot be told apart from two field lines that were each `1`. The specification forbids a user agent from sending the first of those. The sentence honors both, because the business cannot see the difference. It does not add a new opt-out token.

Proposed section 7025(b)(1) names the header and does not say how the value is read. Section 7026(f)(3)(C) assumes the business can tell whether the signal arrived with the first request. Civil Code section 1798.185(a)(18)(A) authorizes technical specifications for an opt-out preference signal. The sentence is a specification for the header the regulation already names. It does not incorporate the W3C draft.

## The other gaps that are still open

Example (c)(7)(F) begins with an opt-out preference signal and ends with "whenever it receives a GPC signal." The statement of reasons says the website must prevent that cookie syncing whenever an opt-out preference signal is present. A signal that meets subsection (b) and is not GPC fails the last sentence and passes the first.

Proposed subsection (h) says a browser feature must not prevent, interfere with, contradict, or disable the consumer's signal from being sent. The statement of reasons says the regulation requires a browser feature that discloses personal information to forward the consumer's signal. A feature can leave ordinary navigations untouched and omit the signal on a request the feature itself makes. Civil Code section 1798.136(a) places the browser duty on a business that develops or maintains a browser. Subdivision (c) authorizes regulations to implement that section. Subdivision (e)(1) is the definition subsection (h) already cites. The section is operative January 1, 2027. The reference note under section 7025 does not cite it.

Section 7026(g) still says the business may display "Opt-Out Request Honored" "in accordance with section 7025, subsection (b)(6)." Section 7025(b) has paragraphs (1) and (2). Section 7025(c)(6) is the display requirement. Proposed section 7025(c)(3) already cites subsection (c)(6). The statement of reasons does not describe a correction of section 7026(g).

## What a timely comment is, and what it is not

| Outcome | What it is here | By February 15, 2027 |
| --- | --- | --- |
| Submission | A written comment received by 5:00 p.m. Pacific Time on January 20, 2027, in file Z2026-1123-01 | Possible only if you approve a send. Not sent. Government Code section 11346.9 requires an answer in the final statement of reasons. That answer is not due by February 15. |
| Acknowledgment | The comment posted on the Agency's page, or an email receipt | Posting is receipt. It is not agreement. |
| Substantive endorsement | A final statement of reasons that agrees, or a 15-day text that contains the sentence | Not established by the notice. |
| Published policy change | The December 4 text is already public. The four sentences below are not in it. | A later notice of modified text would be the first publication of these sentences. None is scheduled. |
| Binding regulatory adoption | A Board action, Office of Administrative Law review, and filing with the Secretary of State | Not established. The comment period closes January 20. Review follows Board adoption. |

**Admissions sentence, only if the adopted receiver rule matches item 1.** "The California Privacy Protection Agency adopted a rule that a business receiving the `Sec-GPC` header must treat a combined field value containing an item that is `1` as the consumer's opt-out, and must not drop the opt-out because the combined value is not exactly the single character `1`."

Do not use that sentence for a comment that has only been filed.

## Comment, if later approved

Leave the cover off the email. One email. Do not also mail it unless the email cannot be sent.

**To:** regulations@cppa.ca.gov

**Subject:** Public Comment on Opt-out Preference Signals (OOPS) Regulations

```text
Opt-out Preference Signals (OOPS) Regulations.
Notice file Z2026-1123-01

[Name]
[Email, only if it may be public]

I am commenting on the proposed text published December 4, 2026. I support the decision to name Global Privacy Control as an opt-out preference signal, to apply the signal to a pseudonymous profile the business already associates with the browser or device, and to treat a sale-or-share cookie set before the business reads the signal as a failure to comply as soon as feasibly possible. This comment asks for four changes. Each one is a sentence the December 4 text does not yet contain.

1. How a business reads Sec-GPC

Proposed section 7025(b)(1) requires the business to process an HTTP header field like Global Privacy Control. It does not say how the field value is read after repeated field lines have been combined.

The Global Privacy Control specification tells a user agent to send one field line, with a value that is exactly the character 1, and tells a server to treat the request as opted out if any Sec-GPC field line has that value. HTTP allows a recipient to combine repeated field lines of the same name into one comma-separated value. After that combination, two valid lines, each equal to 1, are exposed as 1, 1. A comparison that accepts only a value equal to the single character 1 drops the opt-out. The specification's receiver text is still written in terms of one or more field lines. It does not yet state the test for the combined value. This paragraph states that test for the business. It does not change what a user agent sends. It does not accept true, yes, or ?1. A value of 0, and an empty value, are not the signal.

Please add this as section 7025(b)(3):

"When the opt-out preference signal is the HTTP header field Sec-GPC, the business has received the signal if the field value is exactly the single character 1 once leading and trailing whitespace are removed. If the business reads a single field value produced by combining repeated field lines of that name, the business has received the signal if any comma-separated item, once leading and trailing whitespace are removed, is exactly the single character 1. The business shall not treat the field as absent solely because that combined value is 1, 1, and it shall not treat another item as cancelling an item that is 1. A value of 0, an empty value, and a value that contains no comma-separated item equal to the single character 1, are not the signal. The tokens true, yes, and ?1 are not the signal."

A request whose field value is 1, or whose combined value is 1, 1, is an opt-out. A request whose only value is 0, or whose value is empty, is not. After combination, one nonconforming line sent as 1, 1 cannot be distinguished from two conforming lines. The specification forbids a user agent from sending that single line. The sentence honors the value the business can read, and it does not create a second opt-out token.

Civil Code section 1798.185(a)(18)(A) authorizes technical specifications for this signal. The sentence specifies the header the regulation already names.

2. Cookie syncing

In section 7025(c)(7)(F), the first sentences apply when Business SS receives an opt-out preference signal. The last sentence requires the business to prevent cookie syncing "whenever it receives a GPC signal." The statement of reasons says the duty applies whenever an opt-out preference signal is present.

Please replace "whenever it receives a GPC signal" with "whenever it receives an opt-out preference signal."

3. A browser feature that makes its own request

Proposed section 7025(h) says a browser feature must not prevent, interfere with, contradict, or disable the consumer's signal from being sent. The statement of reasons describes a different duty: a browser feature that discloses personal information must also forward the consumer's signal. A feature can leave an ordinary navigation untouched and still omit the signal on a request the feature itself makes.

Civil Code section 1798.136(a) places the duty on a business that develops or maintains a browser. Subdivision (c) authorizes regulations to implement that section. Subdivision (e)(1) defines "browser." The section is operative January 1, 2027. The note under section 7025 does not cite it.

Please replace subsection (h) with:

"On and after January 1, 2027, a business that develops or maintains a browser, as defined in Civil Code section 1798.136(e)(1), and that uses a feature, tool, or function of that browser to make a request to another business on the consumer's behalf, shall include on that request the opt-out preference signal, if any, that the browser would send with a consumer-initiated top-level navigation to that business. If that navigation would carry no opt-out preference signal, the request shall not carry one. If that navigation would carry a Sec-GPC header field, the request shall carry that field with a value of the single character 1, and shall not carry any other Sec-GPC value."

Please add section 1798.136 to the authority and reference notes for section 7025.

The sentence follows the header rule already in the specification. The browser sends the field, with the value 1, when a new top-level navigation would send it, and does not send the field when that navigation would not. It does not regulate an assistant that is not a browser under section 1798.136(e)(1).

4. Section 7026(g)

Section 7026(g) cites section 7025, subsection (b)(6), for the display "Opt-Out Request Honored." Section 7025(b) contains paragraphs (1) and (2). The display requirement is section 7025(c)(6). Proposed section 7025(c)(3) already cites subsection (c)(6).

Please replace "section 7025, subsection (b)(6)" in section 7026(g) with "section 7025, subsection (c)(6)."

[Name]
```
