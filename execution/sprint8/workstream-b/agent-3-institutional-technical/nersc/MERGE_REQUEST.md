# Merge request text

Target: https://gitlab.com/NERSC/nersc.gitlab.io
Base: `main`
Source of the diff: `0001-independent-reference-check.patch`
Page: `docs/development/coding-agents/index.md`
Do not open this until it is explicitly approved.

Suggested title: Distinguish an independent numerical check from a passing run

```text
Thank you for this contribution to docs.nersc.gov!

## Summary

Adds one section to the AI coding tools page, after "Verification Is the
Whole Game."

The existing checks stay: a job that submits, a run that finishes, tests,
whether the output makes sense, performance, and whether the explanation
matches the log. The new section says those checks do not establish a
scientific claim when the test was written in the same session as the code.
It asks for a reference kept outside the directory the agent can edit, and
it gives one composite trapezoid example. At n = 64 the routine in the
example, which applies h twice, has absolute error greater than 1.9 against
the integral of sine from 0 to pi. The same routine with one factor of h has
absolute error less than 0.0005. A self-comparison of the wrong routine
passes.

Drafted with an AI coding assistant. The inequalities were checked by
executing the example.

## Submitters and reviewers please make sure

- [x] internal links are relative and to the .md file
- [x] avoid links named "here"
- [x] alt-text for images is descriptive
- [x] doesn't duplicate existing content
- [ ] spell check
- [ ] renders correctly
- [x] does not include any identifiable information (real usernames, project names, etc)

No new links or images. Markdownlint was run locally with the repository
config. Mkdocs was not run here.
```
