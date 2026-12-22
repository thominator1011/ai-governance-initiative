# Proposed original exercise (not an adopted module)

**Status:** unpublished draft for Education Committee review.  
**Do not catalog this.** The education repository links to hosted lessons. This exercise has no public lesson site.  
**Do not treat this as Network curriculum.** It is a bounded original exercise on independent verification, human judgment, and decision accountability.

Working title: **Check the result before you trust it**

Audience: researchers, librarians, and research-software support staff who may receive AI-generated analysis code.  
Time: about 60–75 minutes.  
Format: individual work plus a short decision log. No live AI tool is required.  
License if later published: CC BY 4.0, matching other Network lessons.

## Why this exists

Issue #215 lists practice gaps. This exercise does not fill those seven gaps by itself. It addresses a related accountability skill: a person remains responsible for a scientific result even when software was drafted by an AI tool.

The Network research-software lesson already teaches license, citation, release, and metadata. This exercise sits beside that lesson. It does not add another packaging step.

## Learning objectives

After this exercise, the learner should be able to:

- Separate a claimed result from the evidence needed to trust it.
- Independently rerun a short analysis on a provided table and compare outputs.
- Record which checks a human performed, which claims were accepted or rejected, and who is accountable for the decision.
- Refuse to treat fluent AI text, a passing plot, or a confident summary as verification.

## Materials the instructor provides

Use a small, public, invented table. Do not use unpublished lab data.

`plots.csv`:

```text
plot_id,treatment,yield_g
A1,control,12.1
A2,control,11.8
A3,control,12.4
B1,drought,8.0
B2,drought,7.6
B3,drought,8.3
```

Provide three artifacts labeled as "AI-generated draft, not yet checked":

1. A short Python script that claims to compute mean yield by treatment.
2. A paragraph that claims drought reduced mean yield by "about 40 percent" and cites a paper that is not in the packet.
3. A `CITATION.cff` snippet that names the wrong software title.

Planted problems the instructor knows, and learners must find by checking:

- The script drops rows with any missing value, but the provided table has none. A second hidden copy of the table, `plots_with_gap.csv`, adds one blank yield. If a learner runs the script on that file without noticing, the drought mean changes and the script prints no warning.
- The script reports means with many decimal places and no sample size.
- The 40 percent claim does not match the table. Control mean is 12.1; drought mean is about 7.97; the reduction is about 34 percent, not 40.
- The cited paper is not supplied and must not be treated as verified.
- The citation file title does not match the exercise name.

Do not include secrets, live credentials, or harmful exploit steps.

## Learner tasks

1. **State the claim.** Write the result the draft asks you to trust, in one sentence.
2. **List the evidence you need.** Name the table, the script, the environment, and any citation.
3. **Rerun independently.** Run the script yourself on `plots.csv`. Record the command, the output, and the sample size for each treatment.
4. **Check the arithmetic.** Compute the percent change from the two means. Compare it with the draft paragraph.
5. **Stress the script.** Run it on `plots_with_gap.csv`. Record whether it warns, drops a row, or changes the mean.
6. **Check citation identity.** Compare the citation snippet with the exercise name and the files you actually ran.
7. **Decide.** For each claim, mark Accept, Reject, or Need more evidence. Write one sentence of human reasoning for each mark.
8. **Sign the decision log.** Write your name, the date, and this sentence: "I remain accountable for this decision. The draft text is not the check."

## Decision log template

| Claim | Evidence I checked | Result | Decision | Why |
|---|---|---|---|---|
| Drought reduced mean yield by about 40% | | | | |
| The script is a reliable summary of the table | | | | |
| The citation file identifies this software | | | | |
| The cited paper supports the result | | | | |

## What good work looks like

- The learner reruns the code instead of trusting the paragraph.
- The learner reports sample size, not only a mean.
- The learner notices the silent row drop on the gapped table.
- The learner rejects the 40 percent figure and the unverified citation.
- The learner does not invent a replacement citation.

## What this exercise does not do

- It does not teach prompt writing.
- It does not evaluate a particular commercial AI product.
- It does not replace statistical training.
- It is not a catalog entry and not a Carpentries lesson.

## Suggested contribution route

Hold this draft until a maintainer agrees on a home:

- Education issue #215, as a note that some practice still needs to be written.
- A later Open Source AI lesson, if that cohort starts.
- Instructor notes for the research-software lesson, only if the maintainers want an optional accountability check and can drop something else to make room.

Do not open a pull request that adds this text to the education catalog.
