# CalPrivacy — opt-out preference signals

DRAFT. Do not email. Revised December 17, 2026, from the notice, the colored proposed text, the Initial Statement of Reasons, the 24 September 2026 Global Privacy Control Working Draft, the editor's draft the same day, and a local Node v22.17.0 header test.

The two editorial corrections are the comment most likely to be incorporated. The Sec-GPC rule is a technical specification. The browser item is a limit on subsection (h), not a duty to attach the signal to every request.

Nothing in this file has been emailed.

## Proceeding

Notice Register 2026, No. 49-Z, December 4, 2026. Notice file Z2026-1123-01. Written comments close Wednesday, January 20, 2027, at 5:00 p.m. Pacific Time.

**To:** regulations@cppa.ca.gov

**Subject:** Public Comment on Opt-out Preference Signals (OOPS) Regulations

First line of the comment: `Opt-out Preference Signals (OOPS) Regulations.`

Mail, only if email cannot be sent: California Privacy Protection Agency, Attn: Legal Division – Regulations Public Comment, 400 R Street, Suite 350, Sacramento, CA 95811.

Use a name. Use an email only if it may be public. No telephone. Check the colored text on the morning of any send. If a modified text has already made a change below, delete that change.

## Comment, if later approved

```text
Opt-out Preference Signals (OOPS) Regulations.
Notice file Z2026-1123-01

[Name]
[Email, only if it may be public]

I am commenting on the proposed text published December 4, 2026. I support naming Global Privacy Control as an opt-out preference signal, applying the signal to a pseudonymous profile the business already associates with the browser or device, and treating a sale-or-share cookie set before the business reads the signal as a failure to comply as soon as feasibly possible.

This comment has two editorial corrections and two technical limits. The editorial corrections are items 1 and 2.

Editorial corrections

1. Cookie syncing in section 7025(c)(7)(F)

Proposed section 7025(c)(7)(F) says: "When Business SS receives an OOPS, it must not allow these third parties to initiate or perform cookie-syncing for cross-context behavioral purposes. Accordingly, Business SS must configure its website to prevent those third parties' tracking technologies from initiating or performing cookie syncing for cross-context behavioral purposes whenever it receives a GPC signal."

The first sentence applies when the business receives an OOPS. The configuration sentence applies only when it receives a GPC signal. The Initial Statement of Reasons says the website must be configured to prevent that cookie-syncing whenever an OOPS is present. A signal that meets subsection (b) and is not GPC is covered by the first sentence and is omitted from the configuration sentence. The first sentence does not state the configuration duty.

Please replace "whenever it receives a GPC signal" with "whenever it receives an opt-out preference signal."

2. Section 7026(g)

Section 7026(g) cites "section 7025, subsection (b)(6)" for the display "Opt-Out Request Honored." Section 7025(b) contains paragraphs (1) and (2). The display requirement is section 7025(c)(6). Proposed section 7025(c)(3) already cites subsection (c)(6).

Please replace "section 7025, subsection (b)(6)" in section 7026(g) with "section 7025, subsection (c)(6)."

Technical limits

3. Repeated Sec-GPC field lines, distinguished from one nonconforming line

Proposed section 7025(b)(1) names an HTTP header field like Global Privacy Control. It does not say how the value is read.

The Global Privacy Control specification, W3C Working Draft of 24 September 2026, section 3.3, and the editor's draft read on December 17, 2026, tell a user agent to send one field line whose value is exactly the character 1, and not to send the field otherwise. A server must ignore the field unless the value is exactly 1. If more than one field line is present and at least one value is exactly 1, the server must treat the request as a single Sec-GPC: 1. One field line whose value is 1, 1 does not meet that test. The field has no extension mechanism.

HTTP allows a recipient to combine repeated field lines of the same name into one comma-separated value. After that combination, two field lines that are each 1 are exposed as 1, 1. A comparison with the single character 1 then drops an opt-out the specification requires the server to honor. The same combined characters are what a single nonconforming line, sent as 1, 1, looks like. Those two inputs can be told apart only while the field lines are still separate. On Node.js 22.17.0, the combined header value is "1, 1" for both inputs. The interface that still lists the field lines separately returns ["1", "1"] for two valid lines and ["1, 1"] for one nonconforming line.

Please add this as section 7025(b)(3):

"When the opt-out preference signal is the HTTP header field Sec-GPC, the business shall use the field lines if its processing still exposes them separately. The business has received the signal if any field line, once leading and trailing whitespace are removed, is exactly the single character 1. A field line whose value is 1, 1 is not the signal. A field line whose value is 0, and an empty field line, are not the signal, and neither cancels a field line that is 1. If the business cannot observe the field lines separately and reads only one combined value, the business has received the signal if any comma-separated item, once leading and trailing whitespace are removed, is exactly the single character 1, and it shall not treat that combined value as absent solely because the combined value is 1, 1. The combined-value test applies only when the separate field lines are no longer available. The business shall not use it to treat a value it can still see as one field line equal to 1, 1 as the signal. The tokens true, yes, and ?1 are not the signal."

Civil Code section 1798.185(a)(18)(A) authorizes technical specifications for the signal the regulation already names. The paragraph does not tell a user agent to send more than one field line, and it does not treat a nonconforming line as a new opt-out token when the business can still see that line.

4. Section 7025(h) should not be read to disable a privacy-protective feature

Proposed section 7025(h) says that if a browser, as defined in Civil Code section 1798.136(e)(1), has a feature that interacts with a business on the consumer's behalf and makes the consumer's personal information available to that business, the feature must not prevent, interfere with, contradict, or disable the consumer's opt-out preference signal, or another setting indicating the consumer's choice to opt out, from being sent to the business.

That sentence stops a feature from blocking a signal the browser would otherwise send. Please keep it. Please add this sentence at the end of subsection (h):

"This subsection does not require a feature, tool, or function to create a request, to add an opt-out preference signal to a request that would not otherwise carry one, or to disable a feature that blocks a request, removes an identifier, or otherwise avoids disclosing the consumer's personal information."

An Internet Protocol address is personal information. A rule that required every feature request that makes any personal information available to carry Sec-GPC would reach requests that do not disclose the consumer's activity on a website, and it would reach a feature whose function is to stop that disclosure. The added sentence prevents that reading. It does not require a feature to forward the signal, and it does not weaken the prohibition on stripping a signal the browser is already sending.

[Name]
```

## What was not put in the comment

The Initial Statement of Reasons says a browser feature that discloses personal information must also forward the consumer's signal. The operative sentence does not say "forward." A forwarding duty limited to "personal information" would cover connection data and could require a tracking-protection or identifier-stripping feature to attach Sec-GPC. That duty is not proposed. If the Agency writes a forwarding sentence, it should be limited to a feature-originated request that transmits the contents of the consumer's interaction with a website, or an identifier of that interaction, to a business, and it should not apply to a feature that does not make that transmission.

## Incorporation

Items 1 and 2 correct the Agency's own text. They are the changes most likely to be incorporated. Item 3 is a specification subsection (b) does not contain. It is the change most readily deferred as a new obligation. Item 4 is a limit on a sentence the Agency has just proposed. It is more likely to be incorporated than a new forwarding mandate, and less likely than items 1 and 2.

## Accomplishment

A filed comment is not adoption. The sentence that may be claimed is a later modified text, or the adopted regulation, containing the change. The comment period closes January 20, 2027. A final statement of reasons is not due by February 15, 2027. A filed regulation by that date is not established.
