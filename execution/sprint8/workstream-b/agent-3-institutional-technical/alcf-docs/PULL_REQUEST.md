# ALCF user guides — opened

Public pull request: https://github.com/argonne-lcf/user-guides/pull/1450
Status: submitted, open, not adopted. The `content` label could not be added.

Repository: https://github.com/argonne-lcf/user-guides
Base: `main` at `edacc0d8b9d1c4d479e0bd62b21307a18c06c2d4` (2026-12-16, "Merge pull request #1448 from argonne-lcf/remove-old-auth-for-iri").
Page: `docs/dev-environment/ai-coding-agents.md`, last changed 2026-12-01.
Patch: `0001-independent-check.patch`
Do not open until Thomas approves.

## Why this is an ALCF page change

The current page tells a user where an agent may run: the IRI API, SSH to a login node, a local install, and a model backend. It tells the user to keep confirmation prompts on, to keep account and node limits in the tool server, and to review commands that run on a login node. Those checks decide whether a job is allowed to start. They do not decide whether the numerical result of a finished PBS job is correct.

The page's own example asks an agent to submit a debug job and show the output. A completed job is charged to the user's project. Home and project file systems are writable by an agent that has the user's permissions. A reference stored in those locations is not protected unless the write is actually blocked.

The added section stays on that ALCF page. It does not copy the NERSC trapezoid example, and it does not repeat the NERSC four-step list. The shared requirement is the same scientific one: compare the result with a reference the agent cannot overwrite. The surrounding facts are the IRI limits, the login-node review, the allocation charge, and the ALCF file systems already named on this page.

## Checks on 19 December 2026

- `vale` on the changed page: 0 errors, 0 warnings, 0 suggestions.
- Full clone with submodules: 7,319 commits on `main`.
- The first strict builds failed because Apple Git 2.39.5 returns no commits for `git log --diff-filter=r`, the filter used by the revision-date plugin. The unpatched tree failed the same way. A shallow clone and missing submodules were earlier, separate failures.
- After Git 2.56.1 was installed, `mkdocs build --strict` exited 0 on both the unpatched tree and the patched tree. The inbound-link check reported 13 valid URLs and 0 invalid URLs. The built page contains the new section.

## Title

```text
Add a result check to the AI coding agents page
```

## Description

```text
The AI coding agents page covers where an agent may run, which IRI limits to enforce, and which login-node commands to review. It does not cover how to check a scientific result after a job finishes.

This adds a short section. A submitted job, a finished PBS run, and a zero exit code do not show that a numerical result is correct. Before a generated analysis is used at scale, the result should be compared with a reference established outside that session. A reference stored on home or a project file system is not protected unless the agent is effectively blocked from writing it. If the agent can overwrite the expected value, the integrity of the independent check is not protected.

No new links. Vale reported no issues on the changed page. The command executed locally was `mkdocs build --strict`, which exited 0. The inbound-link check reported no invalid URLs.

AI tools were used to draft this section. The ALCF facts in the section were checked against the current page: IRI limits, login-node review, allocation charge, and writable home and project file systems.
```
