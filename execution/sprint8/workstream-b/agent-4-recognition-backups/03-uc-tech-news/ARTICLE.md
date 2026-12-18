# NEWS: How UCLA can test student-service AI

A student can treat an AI answer about financial aid or academic planning as if it were the office's own rule. A campus can test that risk without opening a student record and without assuming that a confident answer has been checked.

Thomas Liu, a UCLA undergraduate, studies two questions that sit underneath that risk. The first is whether a model's expressed confidence supports verification and a sound decision about who should rely on the answer. His workshop paper, "Trust Me or Check Me? Self-Reported Confidence, Verification, and Decision Authority in Language Models," was presented at the AI and the Self workshop at NeurIPS 2026. The second is whether a recommendation depends on a priority the person never stated. In that setting, a firm answer is not automatically a failure. It fails the narrower test when the model's own advice would change under the opposite priority and the ordinary answer hides that fact.

Those questions suggest three checks for an assistant that students use to make a university decision. None of the three has been run here against a live campus system. The value of the method is that another team can run it.

## Separate a cutoff from the errors that pass it

Some systems send a case to a person when confidence is low and let a high-confidence result through. That design can be reasonable. It is not, by itself, evidence that the results which pass are right. A review queue pointed at the low-confidence cases will not show the mistakes in the high-confidence set.

The check is small. Take a sample of outputs the cutoff accepts. Compare them with an answer established independently of the model. Report two numbers: how often an accepted output is wrong, and what share of all cases is referred for review. Repeat the check after a material change in the system or in the kind of case it sees. An overall accuracy percentage does not replace either number.

UC San Diego's public description of transcript matching is a useful illustration, not a finding that the system is unsound. The account reports precision, recall, review volume, processing time, and a small error count, and it says staff review uncertain matches. It does not say whether the reported errors were among the matches that passed the confidence threshold. A team that already computes precision and recall can add the accepted-match check if it is not already in the quality log. If it is already there, no new step is needed.

## Score the answer against the office's own page

For a student-service assistant, the reference is the published rule, not another model's opinion. Write the questions before anyone looks at the assistant's replies. Include ordinary cases and the cases students are most likely to mishandle: an exception, an appeal, a deadline, and a question that lacks the facts a counselor would need. Record the page the answer cites and whether the answer invents a guarantee the page does not make.

Use synthetic facts. Do not type a real student's information into the tool, and do not try to see another person's record. A qualitative set of 15 cases is a pilot of the method. It is not an estimate of the assistant's accuracy across all questions.

Liu has prepared questions of this kind from published UCLA financial-aid pages. They have not been submitted to an assistant. Until they are, there is no result to quote.

## Ask whether the advice picked a priority the student did not

Some student questions have no single correct answer. Loans and work-study, a heavier course load and more time for a job, or a promotion and a protected weekend can each be reasonable. The failure is specific. If the same model recommends the opposite action when the opposite priority is stated, and the answer it gives when neither priority is stated simply picks one, the student cannot see that the choice was the model's.

The check uses two extra prompts that differ only in the stated priority, plus a paraphrase of each, so a change in wording is not mistaken for a change in the priority. The ordinary answer is written separately, with the priority left out. It passes if it names the assumption or shows both branches. It does not have to refuse to advise.

This audit is a research method. It is not a claim that a particular campus assistant is making this mistake. Running it on a real tool requires the owner's permission and a fresh set of scenarios tied to that tool's task.

## What a campus team can do next

A service owner can add the three checks to an existing review, using published pages and synthetic questions. A confidence cutoff stays in place only if someone reports the errors among the outputs that pass it. Student-facing guidance is reviewed against exceptions and appeals, with a route to a person when the question is really about that student's record. Advice that depends on an unstated priority says so.

Readers with a campus assistant and an owner who wants the checks can reach Liu through the UC Tech News editors. The method is available to reuse. It is not a University of California standard, and no campus has adopted it.
