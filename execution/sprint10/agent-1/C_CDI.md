# Department of Insurance — wildfire risk-scoring checklist

DRAFT. Do not email. Revised December 18, 2026. The December 17 text is `previous/C_CDI_2026-12-17.md`. The December 17 sprint 9 draft at `execution/sprint9/CDI_WILDFIRE_COMMENT.md` is unchanged.

The three findings are unchanged. The version-identification sentence now separates a change in the model from a routine change in a property's own data, and it uses a fixed reference set that cannot be drawn to avoid the change. The feature sentence now requires an as-of date or as-of rule, and it allows a group of features that share one rule. The held-out tier sentence is unchanged.

The letter below the line is the only text to email if the approval sentence is given. Email it once. Do not also mail it.

After approval, send promptly. Do not wait out an extension. On the morning of the send, reopen the procedure page and the current PDF and read the deadline sentence, so the comment is not sent after the period has closed. If the page still shows the bracket "January 15th, 2026," that date is not a functioning extension. Send under the approval if December 23, 2026, has not passed. If the Department has published a later date, send after approval anyway. The later date is not a reason to hold the letter.

## What was read

Current draft, linked from the procedure page. The file name is `Draft-Wildfire-Risk-Scoring-and-Segmentation-Model-PRID-Checklist_PRID_Checklist_12-3-26.pdf`. The cover date is November 25, 2026. The pages are numbered through 74.

https://www.insurance.ca.gov/01-consumers/180-climate-change/upload/Draft-Wildfire-Risk-Scoring-and-Segmentation-Model-PRID-Checklist_PRID_Checklist_12-3-26.pdf

Procedure page:

https://www.insurance.ca.gov/01-consumers/180-climate-change/DetermineProcedure.cfm

Earlier draft, November 24, 2026, which states December 23, 2026, and does not mention an extension:

https://www.insurance.ca.gov/01-consumers/180-climate-change/upload/Wildfire_segementation_PRID_Checklist_11-24-26_ADA.pdf

Wildfire catastrophe-model checklist. Guideline CI-7 of that checklist is the loss-cost and probable-maximum-loss version trigger:

https://www.insurance.ca.gov/01-consumers/180-climate-change/upload/WildfireCatastropheModelChecklist_PRID_20251208.pdf

No Department release found on December 17, 2026, says the scoring-checklist deadline is January 15, 2027. This revision does not re-check that page. Re-read it the morning of the send.

## Deadline

The procedure page and the current PDF both say comments are due December 23, 2026, and then, in brackets, "comment deadline extended to January 15th, 2026."

The body of the current PDF says: "All comments must be received no later than close of business on December 23, 2026," and then the same bracket.

January 15, 2026, is before the cover date of November 25, 2026, and before December 23, 2026. It cannot extend the December 23 deadline. The November 24 draft states December 23, 2026, close of business, and does not mention an extension.

The year 2027 did not appear in either official deadline sentence on December 17. If a later date is published before the send, send after approval. Do not postpone because the period was lengthened.

## Where it goes

To: CDIModelAdvisor@insurance.ca.gov

Subject: Wildfire Risk Scoring and Segmentation Model Checklist Public Comment

The current PDF asks for that subject line. It says comments may be public. Do not include a telephone number, a model file, or an insurer's output.

After the period closes, the PDF says the Department will review comments and may revise the draft before publishing a final checklist. It does not set a publication date. The checklist is not a notice of proposed regulatory action. Title 10, section 2644.9, already governs mitigation in rating plans and wildfire risk models. This draft is the Model Advisor's checklist for a possible later pre-application review of scoring models, and the PDF says similar information may be required in a complete rate application for a model that has not had that review.

## The three gaps that survive

The checklist already requires machine-learning partitions, out-of-sample metrics, permutation importance, partial dependence, sensitivity, uncertainty characterization, and version-control software. Guideline M-7 requires validation against the stated outcome. Guideline M-8 requires sensitivity. Guideline M-9 requires the sources of uncertainty. Guideline G-4 requires the path from a score to a rate or an underwriting rule. Guideline CI-6 is an interface requirement. A human review of each score is not proposed.

### 1. Disclosure G-2, item 3.D, cites the wrong guideline

Item 3.D says that where segments are derived from a continuous score, detail is also provided under M-5. Guideline M-5 is deep learning. Guideline M-6 is the conversion of scores to tiers. Disclosure M-6 is where the breakpoint values and the tier outcomes are reported. The cross-reference sends the tier response to the wrong guideline.

### 2. Version, component, and reproducibility sentences name the catastrophe model's output

Guideline CI-7 requires a new version identification when a revision changes a California residential wildfire loss cost or a wildfire probable maximum loss. That sentence matches Guideline CI-7 of the Wildfire Catastrophe Model Checklist. Guideline G-2 of this checklist defines the output as a score, a tier, or a segment. A score may be a relative index, a probability, or a loss-cost relativity. A relativity is not a loss cost, and it is not a probable maximum loss. A revision that changes scores or tiers, and that does not change a loss cost or a probable maximum loss, does not trip the sentence.

The next sentence of Guideline CI-7 says new version identifications are not intended to be limited solely to that reason. That sentence permits a new version. It does not require one when the model changes. The version-control software sentence in the same guideline is not the subject of this request.

A sentence that required a new version whenever any property's score changed would also fire when the model is unchanged and only that property's own data changed. The requested sentence does not do that. It requires a new version when methodology, fitted parameters, or segmentation rules change, and it separates that change from a routine update of property input data.

The comparison that shows the change uses one fixed reference set, specified before the two versions are run. A set chosen so that it misses the inputs or segments the change can affect does not qualify. Knowledge that the change can alter an assignment outside the set still requires a new version.

Guideline CI-4 requires a table of software components "actively contributing to wildfire loss costs and wildfire probable maximum loss levels." Disclosure CI-5, item 1, asks whether two executions with unchanged inputs produce the same wildfire loss costs and probable maximum loss levels. A scoring model that does not produce those quantities can satisfy both sentences without showing that the score or the tier is unchanged. Those two sentences are the same copied output. They are not the reference-set test.

### 3. A feature can contain the outcome, and tier means can be fit on the data that chose the tiers

Guideline M-4 and Disclosure M-4, item 1.C, require a description of any temporal or spatial separation used to limit leakage. A split does not state the as-of date of a feature, and it does not say whether the feature would have been known when the score is applied to a property that has not yet had the outcome. A claim payment, a post-event damage class, or the perimeter of the fire used as the label can sit inside the feature set after a clean split. The vulnerability guidelines separately allow post-event damage data as validation against observed damage. That use is not this request.

The requested disclosure is the as-of date or the rule that sets it. Features that share one as-of rule may be stated as a group. A group is not available for features that do not share that rule.

Guideline M-6 allows breakpoints "based on observed loss-ratio differential," and it requires that mean observed outcome not decrease as tier severity increases. Disclosure M-6, item 2.C, asks for the mean observed loss or damage by tier. Neither sentence says the mean is computed on observations that were not used to place the breakpoints. That held-out requirement is unchanged.

Out-of-sample metrics under Guideline M-4 score the model. They do not recompute the tier means on observations withheld from the choice of breakpoints.

## If adopted

A final checklist would send tier detail to Guideline M-6. It would require a new version when methodology, fitted parameters, or segmentation rules change the score on a fixed reference set, or when the modeling organization knows the change can do so outside that set. A routine refresh of a property's own data would not, by itself, be a new model version. The component table and the repeatability disclosure would name the score or the tier. Each feature, or each group sharing one as-of rule, would carry that rule, and tier means fit to an observed outcome would be reported on observations that were not used to choose the breakpoints.

## Why it may be rejected

The cross-reference may be dismissed as editorial. Staff may have meant M-5 because some scores come from a deep-learning model. The letter asks for M-6 for the tier detail, and it says to add M-5 when the score itself is a deep-learning output.

On versioning, a filer may say the reference set is a new test, or that a relativity is close enough to a loss cost to trip the existing sentence. A relativity is not the loss cost the catastrophe checklist measures. The reference set is the way to show the change without treating every new roof as a new model. The sentence that a set may not omit the inputs the change can affect is what keeps the set from being drawn around the change.

On features, a filer may say a feature-by-feature narrative is burdensome. The sentence allows one disclosure for a group that shares an as-of rule. The held-out sentence applies only where breakpoints or weights were chosen using an observed outcome.

## What would count

An admissions-credible result is a final checklist posted by the Department that contains one of the requested sentences. Publication before February 15, 2027, is possible and is not scheduled. The email is a submission. It is not the checklist.

## Dates

| Event | Earliest plausible date | What it is not |
| --- | --- | --- |
| Comment received | As soon as the approval is given, and in any case by close of business on December 23, 2026, if no later date has been published. If a later date is published, send after approval rather than on the last day. | Not a revision. |
| Staff review | After the period the Department is then using. No schedule is posted. | Not publication. |
| Final checklist posted | After that review. No date is posted. Before February 15, 2027, is possible. | Not a title 10 regulation, and not promised. |

---

## Letter

```text
Wildfire Risk Scoring and Segmentation Model Checklist Public Comment

[Name]
[Email, only if it may be public]

I am commenting on the draft Wildfire Risk Scoring and Segmentation Model Checklist dated November 25, 2026, the file posted as Draft-Wildfire-Risk-Scoring-and-Segmentation-Model-PRID-Checklist_PRID_Checklist_12-3-26.pdf. I am not asking the Department to repeat the validation, sensitivity, uncertainty, or version-control requirements the draft already states. Three passages point at the wrong section, the wrong output, or a check the present wording does not require.

1. Disclosure G-2, item 3.D

Item 3.D says that where segments are derived from a continuous score, detail is also provided under M-5. Guideline M-5 is Deep Learning Model Guidelines. Guideline M-6 is Conversion of Scores to Discrete Tiers and Rating Categories. Disclosure M-6 is where the breakpoint values and the mean outcome by tier are reported.

Please replace "under M-5" in Disclosure G-2, item 3.D, with "under Guideline M-6 and Disclosure M-6." Where the continuous score itself is produced by a deep-learning model, the modeling organization should also provide the Guideline M-5 materials. The tier detail should not be placed under M-5 in place of M-6.

2. Guideline CI-7, Guideline CI-4, and Disclosure CI-5

Guideline CI-7 says a revision that results in any change in any California residential wildfire loss cost or wildfire probable maximum loss shall result in a new version identification. The same sentence appears in Guideline CI-7 of the Wildfire Catastrophe Model Checklist. Guideline G-2 of this checklist defines the output as a score, a tier, or a segment. A score may be a relative index, a probability, or a loss-cost relativity. A revision that changes the score or the tier, and that does not change a loss cost or a probable maximum loss, does not require a new version identification under the sentence as written. The following sentence, which says new version identifications are not limited to that reason, permits a new version. It does not require one. The version-control software requirement in Guideline CI-7 is not the subject of this request.

A new version should also not be required merely because a property's own characteristics changed and the model did not. The requirement should attach to a change in methodology, fitted parameters, or segmentation rules, and the change in output should be shown on a fixed reference set that covers the change.

Guideline CI-4 requires a table of components contributing to wildfire loss costs and wildfire probable maximum loss levels. Disclosure CI-5, item 1, asks whether two unchanged executions produce the same wildfire loss costs and probable maximum loss levels. A scoring model that does not produce those quantities can meet both sentences while the score or the tier changes, or while two runs do not reproduce the score.

Please add these sentences to Guideline CI-7, after the loss-cost sentence:

"A revision that changes the model's methodology, its fitted parameters, or its segmentation rules, including breakpoints, tier logic, or model weights, shall result in a new version identification when that change alters the score, tier, or segment assignment of any input in a fixed reference set of California residential properties, or when the modeling organization knows that the change can alter an assignment for a California residential property the reference set does not include. The reference set is specified before the comparison and is identical for the version before the revision and the revised version. It includes inputs on which the changed methodology, parameter, or rule operates, and it includes each segment the model can assign. A reference set that omits those inputs or segments does not satisfy this paragraph. Updating property-level input data, while the methodology, fitted parameters, and segmentation rules remain the same, does not by itself require a new version identification."

Please add this sentence to the component-table paragraph of Guideline CI-4:

"Where the model output is a score, tier, or segment, the table shall identify the components that contribute to that score, tier, or segment."

Please add this sentence to Disclosure CI-5, item 1:

"Where the model output is a score, tier, or segment, state whether the two executions produce the same score, tier, or segment assignment."

3. Features known at the time of the score, and tier results on held-out observations

Guideline M-4 and Disclosure M-4, item 1.C, require a description of any temporal or spatial separation used to limit data leakage. They do not require the as-of date of a feature, or a statement of whether the feature would have been known at the time the score is applied to a property that has not yet had the outcome. A temporal split does not remove a feature that already contains the outcome. This request does not change the use of post-event damage data to validate a vulnerability score. That use is already addressed in the vulnerability guidelines.

Guideline M-6 allows breakpoints based on an observed loss-ratio differential and requires that mean observed outcome not decrease as tier severity increases. Disclosure M-6, item 2.C, asks for the mean observed loss or damage by tier. Neither sentence says the mean is computed on observations that were not used to choose the breakpoints.

Please add this sentence to Disclosure M-4, after item 1.C, and the same sentence to Guideline M-4:

"For each feature used to produce the score, or for a group of features that share one as-of rule, state the as-of date or the rule that sets it, and state whether the value would have been known at the time the score is applied to a property that has not yet experienced the predicted outcome. Features may be grouped only when every feature in the group is governed by the same as-of rule. Identify any feature that is a consequence of that outcome, including a claim payment, a post-event damage classification, or the perimeter or scar of a fire used as the label, and state whether it was excluded from the features."

Please add this sentence to Guideline M-6, after the rank-ordering sentence, and to Disclosure M-6, item 2.C:

"Where breakpoints or consolidation weights were chosen using an observed outcome, the mean outcome by tier and the discrimination comparison shall be computed on observations that were not used to choose those breakpoints or weights."

[Name]
```
