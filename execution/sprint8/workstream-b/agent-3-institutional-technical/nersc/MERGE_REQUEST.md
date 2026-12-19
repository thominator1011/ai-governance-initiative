# Merge request text

Target: https://gitlab.com/NERSC/nersc.gitlab.io
Base: `main` at `886c6f07c0e8b2b0c7547d70b3a2593b9339ac62` (2026-12-19, "Merge branch 'typo-clean-up' into 'main'").
Page: `docs/development/coding-agents/index.md`
Diff: `0001-independent-reference-check.patch` in this folder.
Do not open this until Thomas approves. Do not self-approve. Fork, then target `main`.

The insertion point is unchanged: after "Verification Is the Whole Game" and before "Recommendations for Perlmutter." The page on current main still has no independent-reference section.

Title:

```text
Show that a same-session test can pass while repeating a numerical mistake
```

Description:

```text
Thank you for this contribution to docs.nersc.gov!

## Summary

Adds one section to the AI coding tools page, after "Verification Is the Whole Game" and before "Recommendations for Perlmutter."

The existing checks stay: a job that submits, a run that finishes, tests, whether the output makes sense, performance, and whether the explanation matches the log. The new section says those checks do not establish a scientific claim when the test was written in the same session as the code.

The worked example is an illustrative synthetic case, not a recorded agent incident. It is a composite trapezoid rule that applies `h` twice. A second function, written as if it came from the same session, makes the same mistake. Comparing the two functions passes and exits zero. Both are wrong against the integral of sine from 0 to pi, which is 2. At n = 64 the absolute error of either routine is 1.901844944, about 1.901845. The same routine with one factor of `h` has absolute error 0.000401611, about 0.000402. The comparison that catches the extra factor uses that known integral. The integral has to be established outside the generating session, and the generating agent must not be able to edit it.

Workspace-write mode can keep that reference outside the working directory only when the permission mode actually blocks the write. Full-access mode, or an approval setting that still allows the write, does not. The page's existing Perlmutter guidance is unchanged: launch from the working directory, and a change on CFS still needs permission.

No new links or images. This does not duplicate a section on current main. The page at 886c6f0 has no trapezoid example and no independent-reference section.

Drafted with an AI coding assistant. The numerical values were recomputed by executing the example, and the same rounded values were reproduced independently before this revision.

## Checks run locally on 19 December 2026

- `git apply --check` of this patch on a clean copy of 886c6f0: applied.
- `python3 test_independent_check.py`: 3 tests, OK. Absolute errors 1.901844944 and 0.000401611.
- `npx markdownlint-cli@0.45.0 --config .markdownlint.json` on the patched `docs/development/coding-agents/index.md`: exit 0.
- `mkdocs build --strict` after the existing documentation virtualenv: exit 0. A plugin printed a warning that MkDocs maintenance is changing. The built page contains the new section.
- `lychee` was not run. It is not installed in this environment. The patch adds no links.

## Submitters and reviewers please make sure

- [x] internal links are relative and to the .md file
- [x] avoid links named "here"
- [x] alt-text for images is descriptive
- [x] doesn't duplicate existing content
- [ ] spell check (no dedicated spell checker was run)
- [x] renders correctly (`mkdocs build --strict` exited 0)
- [x] does not include any identifiable information (real usernames, project names, etc)
```
