# CalPrivacy — opt-out preference signals

DRAFT. Do not email. Prepared December 17, 2026, and revised December 18, 2026, from the December 4, 2026 notice, the proposed text, the Initial Statement of Reasons, Civil Code sections 1798.135, 1798.136, 1798.140, and 1798.185, the W3C Global Privacy Control Working Draft of 24 September 2026, the editor’s draft read December 17, 2026, RFC 9110, W3C issue 114 read December 18, 2026, and a local Node.js v22.17.0 header test.

This packet replaces `execution/sprint8/CPPA_OOPS_COMMENT.md` as the send copy, if it is later approved. It does not edit that file.

The comment period is the procedure. A petition on the same words is not prepared.

## Proceeding

Notice Register 2026, No. 49-Z, December 4, 2026. Notice file Z2026-1123-01. The Agency page lists the notice, the proposed text, the Initial Statement of Reasons, and the economic and fiscal impact statement. No modified text was posted when this packet was written. https://cppa.ca.gov/regulations/oops.html

**Hearing:** January 20, 2027, 10:00 a.m. Pacific Time, Cannabis Control Appeals Panel Hearing Room, 400 R Street, Suite 330, Sacramento, and by the video and telephone links in the notice. The hearing continues until all testimony is submitted or until 12:00 p.m., whichever is later.

**Written comments close:** Wednesday, January 20, 2027, at 5:00 p.m. Pacific Time. Only written comments received by that time will be considered.

**To:** regulations@cppa.ca.gov

**Subject:** Public Comment on Opt-out Preference Signals (OOPS) Regulations

The notice requires the proposed rulemaking action at the top of the comment: `Opt-out Preference Signals (OOPS) Regulations.`

**Mail, only if email cannot be sent:** California Privacy Protection Agency, Attn: Legal Division – Regulations Public Comment, 400 R Street, Suite 350, Sacramento, CA 95811.

Use a name. Use an email only if it may be public. No telephone. Comments, attachments, and contact information are public and will be posted at https://cppa.ca.gov/regulations/oops.html.

Check the colored proposed text on the morning of any send. If a modified text has already made a change below, delete that change. The plain-text extraction used here loses underline and strikeout. The four quotations below were read as continuous sentences in the December 2026 proposed text.

Accommodation requests are a separate email, to the same address, by 5:00 p.m. on January 13, 2027. This packet does not request an accommodation.

## How the four Sprint 8 proposals stand

| Proposal | Class | Result of the reevaluation |
| --- | --- | --- |
| 1. Cookie-syncing configuration in §7025(c)(7)(F) | High-confidence correction | The first sentence and the Initial Statement of Reasons apply the configuration duty when an opt-out preference signal is present. The second sentence applies it only when the signal is GPC. A signal that meets subsection (b) and is not GPC is omitted from the configuration sentence. The correction uses the term the rest of section 7025 uses. |
| 2. Citation in §7026(g) | High-confidence correction | Subsection (b) has paragraphs (1) and (2). The display “Opt-Out Request Honored” is subsection (c)(6). Subsection (c)(3) and subsection (c)(4) already cite subsection (c)(6). |
| 3. Sec-GPC field lines | Separable technical comment. It does not choose a parser for the combined value. | The regulation names the header and does not say how the value is read. While field lines are still separate, the published server rule and a local Node test distinguish two lines of `1` from one line of `1, 1`. After RFC 9110 combination, both inputs are the string `1, 1`. A comma-split of that string classifies both as the signal and does not distinguish them. W3C issue 114 is open. The comment asks the Agency to require the field-line test where the lines are still available, and not to deem the combined string an opt-out or a non-opt-out. |
| 4. Browser features in §7025(h) | Separable clarification. Direction changed from the Sprint 4 draft. | The noticed sentence prohibits a feature from preventing the signal from being sent. It does not say “forward.” Sprint 4 would have replaced that sentence with a duty to carry the signal on a feature’s own request. This comment does not request that duty. It asks the Agency to keep the noticed sentence and to say that subsection (h) does not require a feature to create a request, attach a signal to a request that would not otherwise carry one, or disable a feature that avoids a disclosure. |

Held out of the comment:

- A requirement that a feature attach Sec-GPC to every request.
- A California token, extension, or field value other than the single character 1.
- A correction of Civil Code section 1798.135(b)(1), which cites paragraph (19) of section 1798.185(a) for technical specifications. In the statute read on December 17, 2026, paragraph (18) is the technical-specification grant and paragraph (19) governs how a business responds to the signal. The proposed regulation does not repeat that paragraph number. This rulemaking cannot amend the Civil Code.
- The repeated words “tracking party tracking” in the Initial Statement of Reasons discussion of subsection (c)(7)(F). That phrase is not in the regulation.
- Hyphenation. The text extraction of the second sentence of subsection (c)(7)(F) shows “cross context” without a hyphen, while the first sentence shows “cross-context.” The duty that changes is “GPC signal,” not the hyphen. A morning-of read of the colored PDF confirms the words that are actually underlined.

## What the Agency gains

The notice says these amendments generally clarify duties the statute and the existing regulations already impose.

- Item 1 makes the configuration sentence cover every signal subsection (b) already requires the business to process. A consumer who uses a conforming signal other than GPC gets the same stop on automated cookie syncing that the first sentence and the statement of reasons already describe.
- Item 2 makes the confirmation example point at the display the consumer uses to see that the automated opt-out was honored.
- Item 3 stops a business that can still read the field lines from dropping a line that is exactly `1` because a combined getter returned `1, 1`. It does not invent a California answer for the combined string.
- Item 4 keeps a privacy-protective browser feature from being read as unlawful, and it keeps the prohibition on stripping a signal the browser is already sending.

## Sec-GPC: what can be distinguished

Checked against the W3C Working Draft of 24 September 2026, section 3.3; the editor’s draft read December 17, 2026; RFC 9110, sections 5.2, 5.3, and 5.6.1; GitHub w3c/gpc issue 114, still open on December 18, 2026; and a local Node.js v22.17.0 loopback test run December 17, 2026.

| Input | Combined value Node exposes | Field lines Node still lists | Published server rule, applied to the lines |
| --- | --- | --- | --- |
| Two field lines, each `Sec-GPC: 1` | `1, 1` | `1` and `1` | The signal. At least one line is exactly `1`. |
| One field line, `Sec-GPC: 1, 1` | `1, 1` | `1, 1` | Not the signal. The value is not exactly `1`. |
| `Sec-GPC: 0` and then `Sec-GPC: 1` | `0, 1` | `0` and `1` | The signal. The `0` does not cancel the `1`. |
| One field line, `Sec-GPC: 1` | `1` | `1` | The signal. |

The two inputs in the first two rows are distinguishable only while the field lines remain separate. RFC 9110, section 5.2, says a recipient may combine repeated field lines of the same name into one comma-separated list “without changing the semantics of the message.” Section 5.3 says the recipient must not combine a field in a way that changes its semantics. Sec-GPC is not defined as a list. Its value is the character `1`. Combining two lawful lines into `1, 1`, and then requiring equality with `1`, changes the result the published multiple-line rule requires.

A rule that splits the combined string on commas and treats any item equal to `1` as the signal does the opposite. It honors both rows. It cannot tell a pair of lawful lines from one nonconforming line, and it treats the nonconforming line as the signal. The specification says a server must ignore a field line unless the value is exactly `1`.

Issue 114, opened by Anne van Kesteren on November 14, 2025, asks how to define the header parser. It remains open. The editors’ note on the issue, October 22, 2026, says pull requests are welcome and the issue is otherwise planned for after version 1. On October 23, 2026, van Kesteren wrote: “The parser needs to operate on the combined value.” On November 23, 2026, he wrote that the server-processing requirements are ambiguous when an intermediary combines naively, and that processing should not be defined in terms of one or multiple headers: combine, then process. The published Working Draft has not been changed to that rule, and the issue does not say whether the combined characters `1, 1` are the signal. The December 17 comment treated that combined string as the signal. That sentence is withdrawn. It chose an answer the specification has not adopted, and it did not distinguish the cases it described.

The paragraph now in the comment applies the published field-line test where the lines are still available. It says a combined value of `1, 1` does not by itself establish presence or absence. If the Working Group changes the server rule before adoption, the paragraph yields to that rule.

The Sprint 8 denylist of `true`, `yes`, and `?1` stays out. Section 3.1 says the preference is expressed as `1` or equivalently `true` according to context, and the JavaScript property is a boolean.

## Why the browser request changed direction

`execution/sprint4/california-ai/CPPA_AMENDMENTS.md` asked the Agency to replace section 7025(h) with a forwarding duty. A browser feature that made a request on the consumer’s behalf, and that made personal information available, would have had to carry the same opt-out preference signal the browser would send on a consumer-initiated navigation, and could not send a contradictory value. That draft also asked to add Civil Code section 1798.136 to the reference note and to make subsection (h) operative on or after January 1, 2027.

`execution/sprint8/CPPA_OOPS_COMMENT.md` changed direction. It kept the noticed sentence and added a limit: subsection (h) does not require a feature to create a request, to add a signal to a request that would not otherwise carry one, or to disable a feature that blocks a request, removes an identifier, or avoids disclosing personal information. A narrower forwarding sentence was written in that file as a note and was not put in the comment.

This comment keeps that later position and states it as a request: do not add a forwarding duty. The narrower sentence is still not requested.

The later position is the one to send.

The noticed sentence does not say “forward.” The notice says these amendments generally clarify duties that already exist. Sprint 4 would add a duty. The Initial Statement of Reasons describes forwarding. The operative text does not impose it. Asking the statement of reasons to describe the sentence that was noticed is a smaller change than writing the duty the statement of reasons describes.

“Personal information” is the wrong trigger for a new forwarding duty. Civil Code section 1798.140(v)(1)(A) lists an Internet Protocol address as an identifier. A feature that still reveals an address, while blocking a tracker, stripping an identifier, or declining to request a page, would have to attach Sec-GPC or stop. Attaching the header discloses that the consumer uses the signal. It can also force contact with a host the feature was built not to contact. Civil Code section 1798.185(a)(18)(A)(iv) says the signal should not conflict with other privacy tools consumers use. Section 1798.136(a), operative January 1, 2027, requires a browser to be able to send an opt-out preference signal. The noticed subsection (h) already stops a feature from blocking a signal the browser would otherwise send.

| Approach | What it closes | What it opens |
| --- | --- | --- |
| Sprint 4 forwarding duty, not requested | A feature can no longer leave ordinary browsing opted out and omit the signal on its own request when that request still discloses page contents or an identifier of the interaction. An automated sale or share of that disclosure is harder to run without the instruction. | Tracker-blocking, identifier-stripping, and request-avoiding features that still expose an IP address must add the signal or shut off. Adding the signal discloses the preference. A feature designed not to contact a host can be required to send the header if any request is made. |
| Current request: keep the noticed sentence and add the limit | A feature cannot strip, contradict, or disable a signal the browser is already sending. A privacy feature is not required to create a request or to announce the preference on a request that would not have carried the signal. | A feature-originated request that transmits the contents of the consumer’s interaction, or an identifier of that interaction, can omit the signal even when the consumer’s own navigation would have sent it. Sale or share of that disclosure can proceed. |

The residual gap in the current request is real. Closing it with the Sprint 4 sentence would conscript privacy features because an IP address is personal information. A sentence limited to a feature request that transmits interaction contents or an interaction identifier would be narrower. It is not in the comment. Putting it there would attach a new duty to two corrections the Agency can adopt without it.

## Strongest objections

| Item | Strongest objection | Response in the comment |
| --- | --- | --- |
| 1 | The configuration sentence names GPC because subsection (b)(1) names GPC, and other signals are already covered by the first sentence. | The first sentence forbids allowing the sync. It does not state the configuration duty. The statement of reasons states that duty for an OOPS. The correction uses the term the first sentence uses. |
| 2 | The citation error is obvious and the Agency will fix it without a comment. | The comment still asks for the correction. A wrong cross-reference in an example of compliance is the sort of error a 15-day text can fix. The item does not depend on items 3 or 4. |
| 3 | A content-delivery network or application stack may already have discarded the field lines. `headers.get` returns only the combined value. The business then has no rule, and a lawful duplicate can still be dropped. | The comment states that limit. A comma-split rule would give those businesses an answer, and that answer would also honor one nonconforming line. Issue 114 has not adopted either answer. The Agency can decline item 3 and still adopt items 1 and 2. |
| 4 | The limit leaves AI-summary, reader, translation, and prefetch requests able to disclose page contents without the opt-out the navigation would have carried. | The comment accepts that gap rather than impose a duty triggered by any personal information, including an IP address. The noticed sentence still prohibits stripping. The Agency can decline item 4 and still adopt items 1 and 2. |

## Comment, if later approved

```text
Opt-out Preference Signals (OOPS) Regulations.
Notice file Z2026-1123-01

[Name]
[Email, only if it may be public]

I am commenting on the proposed text published December 4, 2026. I support naming Global Privacy Control as an opt-out preference signal, applying the signal to a pseudonymous profile the business already associates with the browser or device, and treating a sale-or-share cookie set before the business reads the signal as a failure to comply as soon as feasibly possible.

Items 1 and 2 are requested on their own. Each can be adopted if the Agency declines item 3, item 4, or both.

High-confidence corrections

1. Cookie syncing in section 7025(c)(7)(F)

Proposed section 7025(c)(7)(F) says that when Business SS receives an OOPS, it must not allow these third parties to initiate or perform cookie syncing for cross-context behavioral purposes. The next sentence requires Business SS to configure its website to prevent those third parties’ tracking technologies from initiating or performing that cookie syncing “whenever it receives a GPC signal.”

The first sentence applies when the business receives an OOPS. The configuration sentence applies when it receives a GPC signal. The Initial Statement of Reasons says the website must be configured to prevent that cookie-syncing whenever an OOPS is present. A signal that meets subsection (b) and is not GPC is covered by the first sentence and is omitted from the configuration sentence. The first sentence does not state the configuration duty. Subsection (b)(1) gives Global Privacy Control as an example of a conforming signal. It does not make that example the only signal.

Please replace “whenever it receives a GPC signal” with “whenever it receives an opt-out preference signal.”

2. Section 7026(g)

Section 7026(g) cites “section 7025, subsection (b)(6)” for the display “Opt-Out Request Honored.” Section 7025(b) contains paragraphs (1) and (2). The display requirement is section 7025(c)(6). Proposed section 7025(c)(3) and section 7025(c)(4) already cite subsection (c)(6).

Please replace “section 7025, subsection (b)(6)” in section 7026(g) with “section 7025, subsection (c)(6).”

Technical correction

3. Repeated Sec-GPC field lines

Proposed section 7025(b)(1) names an HTTP header field like Global Privacy Control. It does not say how the value is read.

The Global Privacy Control specification, W3C Working Draft of 24 September 2026, section 3.3, tells a user agent to send one field line whose value is exactly the character 1, and not to send the field otherwise. A server must ignore the field unless the value is exactly 1. If more than one field line is present and at least one value is exactly 1, the server must treat the request as a single Sec-GPC: 1. One field line whose value is 1, 1 does not meet that test. The editor’s draft read on December 17, 2026, does not change that server rule.

RFC 9110, sections 5.2 and 5.3, allows a recipient to combine repeated field lines of the same name into one comma-separated value, and it says the recipient must not do so in a way that changes the semantics of the field. Sec-GPC is not defined as a list. On Node.js 22.17.0, two field lines that are each 1 and one field line whose value is 1, 1 are both exposed as the combined value “1, 1.” The interface that still lists the field lines returns [“1”, “1”] for the first input and [“1, 1”] for the second. Those inputs can be distinguished only while the field lines remain separate. A rule that splits the combined value on commas and treats any item equal to 1 as the signal does not distinguish them. It treats both as the signal, including the single field line the specification says the server must ignore.

W3C issue 114 remains open. On October 23, 2026, a comment on that issue said the parser needs to operate on the combined value. On November 23, 2026, a comment said the server-processing requirements should not be defined in terms of one or multiple headers, and that the recipient should combine and then process. The Working Draft has not adopted that parser, and the issue does not say whether the combined characters 1, 1 are the signal. The editors have described the issue as planned for after version 1. This comment does not ask the Agency to supply the missing parser.

Please add this as section 7025(b)(3):

“When the opt-out preference signal is the HTTP header field Sec-GPC, the business has received the signal if any field line with that field name, once leading and trailing whitespace are removed, is exactly the single character 1. The business shall apply that test to the field lines before combining field lines of that name. A field line whose value is 1, 1 is not the signal. A field line whose value is 0, and an empty field line, are not the signal, and neither cancels a field line that is 1. The business shall not combine the field lines and then decide whether the signal is present by comparing the combined value with the single character 1. A combined value of 1, 1 does not by itself establish that the signal was received or that it was not received. This paragraph does not require a user agent to send more than one field line. If the specification’s server rule for this field changes before the Agency adopts this regulation, the Agency shall use that server rule.”

Civil Code section 1798.185(a)(18) authorizes technical specifications for the signal the regulation already names. The paragraph applies the published field-line test where the lines are still available. It does not treat the combined string 1, 1 as an opt-out. It does not add a token, and it does not tell a user agent to send a field the specification tells the user agent not to send. A business whose intermediary has already discarded the field lines cannot apply the test. This comment does not give that business a substitute rule.

Clarification, separate from the corrections

4. Section 7025(h)

Proposed section 7025(h) says that if a browser, as defined in Civil Code section 1798.136(e)(1), has a feature that interacts with a business on the consumer’s behalf and makes the consumer’s personal information available to that business, the feature must not prevent, interfere with, contradict, or disable the consumer’s opt-out preference signal, or another setting indicating the consumer’s choice to opt out, from being sent to the business.

That sentence stops a feature from blocking a signal the browser would otherwise send. Please keep it. The Initial Statement of Reasons describes a further duty: a feature that discloses personal information must also forward the signal. The operative sentence does not say “forward.” Please do not add a forwarding duty. Please add this sentence at the end of subsection (h):

“This subsection does not require a feature, tool, or function to create a request, to add an opt-out preference signal to a request that would not otherwise carry one, or to disable a feature that blocks a request, removes an identifier, or otherwise avoids disclosing the consumer’s personal information.”

Civil Code section 1798.140(v)(1)(A) includes an Internet Protocol address among identifiers. A rule that required every feature request that makes any personal information available to carry Sec-GPC would reach requests that do not disclose the consumer’s activity on a website, and it would reach a feature whose function is to stop that disclosure. Civil Code section 1798.185(a)(18)(A)(iv) says the signal should not conflict with other privacy tools consumers use. The added sentence prevents that conflict. It does not weaken the prohibition on stripping a signal the browser is already sending. If the Agency retains subsection (h) as written, the Initial Statement of Reasons should describe that sentence, rather than a forwarding duty the text does not impose.

[Name]
```

## Incorporation and dates

Items 1 and 2 correct the Agency’s own text. They can be adopted if items 3 and 4 are declined. Item 3 asks for the published field-line test and refuses to decide the combined string while W3C issue 114 is open. It is the item most likely to be deferred, because many stacks never see the field lines. Item 4 asks the Agency to keep the sentence it noticed and to reject a forwarding duty. It is separable from items 1 and 2. A forwarding duty is not requested.

A filed comment is not adoption. The sentence that may be claimed is a later modified text, or the adopted regulation, containing the change.

| Date | What it is |
| --- | --- |
| January 20, 2027, 5:00 p.m. Pacific Time | Last moment a written comment can be received. |
| January 20, 2027, 10:00 a.m. Pacific Time | Hearing. Oral comment is not a substitute for this written comment unless the written text is also submitted by 5:00 p.m. |
| A modified text made available after the comment period | The notice says the Agency will accept comments on a sufficiently related modification for 15 days. A modified text published on January 21, 2027, would still be in that 15-day period on February 5, 2027. Publication of a modified text is not adoption. |
| February 15, 2027 | A final statement of reasons is not due on this date. Board adoption, Office of Administrative Law review, and filing with the Secretary of State are later. A filed regulation by this date is not established. |

The earliest plausible public response is the Agency’s posting of the comment after January 20, or a 15-day modified text if the Agency issues one. Neither is an adopted rule.
