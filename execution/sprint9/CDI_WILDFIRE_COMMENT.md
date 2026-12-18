# CDI — wildfire risk-scoring checklist

DRAFT. Do not email. Read December 17, 2026, from the 74-page draft PDF linked on the Department's PRID page and from the November 24, 2026 draft of the same checklist.

The checklist already requires machine-learning partitions, out-of-sample metrics, permutation importance, partial dependence, sensitivity, uncertainty, and version control. This comment does not repeat those requirements. It asks for three corrections. A human-reviewer requirement for each score was considered and is not proposed. Guideline CI-6 is an interface requirement. Guideline G-4 already traces a score into a rate or an underwriting rule.

## Deadline

The page at https://www.insurance.ca.gov/01-consumers/180-climate-change/DetermineProcedure.cfm and the draft linked there, `Draft-Wildfire-Risk-Scoring-and-Segmentation-Model-PRID-Checklist_PRID_Checklist_12-3-26.pdf`, both say comments are due December 23, 2026, and then, in brackets, "comment deadline extended to January 15th, 2026."

January 15, 2026, is before the document date of November 25, 2026, and before December 23, 2026. It cannot function as an extension of the December 23 deadline. The November 24, 2026 draft, `Wildfire_segementation_PRID_Checklist_11-24-26_ADA.pdf`, states December 23, 2026, and does not mention an extension. No Department page or PDF read on December 17, 2026, says January 15, 2027.

Until the Department publishes a date of January 15, 2027, the deadline to use is close of business on December 23, 2026.

**To:** CDIModelAdvisor@insurance.ca.gov

**Subject:** Wildfire Risk Scoring and Segmentation Model Checklist Public Comment

Comments may be public. Do not include a telephone number or an insurer's confidential model output.

## What the three sentences add

1. Disclosure G-2, item 3.D, tells the filer to provide continuous-score tier detail "under M-5." Guideline M-5 is deep learning. Guideline M-6 is the conversion of scores to tiers. The cross-reference sends the tier response to the wrong guideline.

2. Guideline CI-7 requires a new version identification when a revision changes a California residential wildfire loss cost or a probable maximum loss. The same trigger appears in Guideline CI-7 of the Wildfire Catastrophe Model Checklist, whose output is a loss cost and a probable maximum loss. This checklist's output, in Guideline G-2, is a score or a tier. A revision that changes scores or tiers, and that does not produce a loss cost or a probable maximum loss, does not trip the sentence. Version control, in the same guideline, is left as it is.

3. Guideline M-4 and Disclosure M-4 ask the modeling organization to describe any temporal or spatial split used to limit leakage. A split does not answer whether a feature is a consequence of the outcome, such as a claim payment, a post-event damage class, or the perimeter of the fire used as the label. Guideline M-6 allows breakpoints "based on observed loss-ratio differential" and then asks for the mean observed outcome by tier. It does not say that mean must be computed on observations that were not used to place the breakpoints.

## Comment, if later approved

```text
Wildfire Risk Scoring and Segmentation Model Checklist Public Comment

[Name]
[Email, only if it may be public]

I am commenting on the draft Wildfire Risk Scoring and Segmentation Model Checklist dated November 25, 2026. I am not asking the Department to repeat the validation, sensitivity, uncertainty, or version-control requirements the draft already states. Three sentences are pointed at the wrong section, the wrong output, or a check the present wording does not require.

1. Disclosure G-2, item 3.D

Item 3.D says that where segments are derived from a continuous score, detail is also provided under M-5. Guideline M-5 is Deep Learning Model Guidelines. Guideline M-6 is Conversion of Scores to Discrete Tiers and Rating Categories, and Disclosure M-6 is where the breakpoint values and the tier outcomes are reported.

Please replace "under M-5" in Disclosure G-2, item 3.D, with "under Guideline M-6 and Disclosure M-6."

2. Guideline CI-7

Guideline CI-7 says a revision that results in any change in any California residential wildfire loss cost or wildfire probable maximum loss shall result in a new version identification. Guideline G-2 defines this checklist's output as a score or a segment, not as a loss cost or a probable maximum loss. The loss-cost trigger matches Guideline CI-7 of the Wildfire Catastrophe Model Checklist. A scoring-model revision that changes the score or the tier for California properties, and that does not produce a loss cost or a probable maximum loss, does not require a new version identification under the sentence as written. The version-control software requirement in the same guideline is not the subject of this request.

Please add this sentence to Guideline CI-7, after the loss-cost sentence:

"A revision that changes the score, tier, or segment assignment for any California residential property shall also result in a new version identification."

3. Features known at the time of the score, and tier results on held-out observations

Guideline M-4 and Disclosure M-4, item 1.C, require a description of any temporal or spatial separation used to limit data leakage. They do not require the modeling organization to say whether each model feature would have been known at the time the score is applied to a property that has not yet had the outcome. A temporal split does not remove a feature that already contains the outcome.

Guideline M-6 allows breakpoints based on an observed loss-ratio differential. Disclosure M-6, item 2.C, then asks for the mean observed outcome by tier. It does not say that mean is computed on observations that were not used to choose the breakpoints.

Please add this sentence to Disclosure M-4, after item 1.C:

"For each feature used to produce the score, state whether its value would have been known at the time the score is applied to a property that has not yet experienced the predicted outcome. Identify any feature that is a consequence of that outcome, including a claim payment, a post-event damage classification, or the perimeter or scar of a fire used as the label, and state whether it was excluded."

Please add this sentence to Disclosure M-6, item 2.C:

"Where breakpoints or consolidation weights were chosen using an observed outcome, the mean outcome by tier and the discrimination comparison shall be computed on observations that were not used to choose those breakpoints or weights."

[Name]
```

## Accomplishment

The Department says it may revise the draft and publish a final checklist after comments close. It does not give a publication date. A final checklist posted on the PRID page, containing one of these sentences, is the result that can be claimed. An email is not that checklist. Publication before February 15, 2027, is possible and is not scheduled.
