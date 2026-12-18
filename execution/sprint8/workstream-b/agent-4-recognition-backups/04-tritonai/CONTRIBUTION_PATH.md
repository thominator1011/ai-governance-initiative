# TritonAI — contribution paths, December 18, 2026

No pull request, email, or skill was filed.

## What the institution is

TritonAI is UC San Diego's operated AI platform. The public roadmap, reviewed December 13, 2026 on the page and re-read for this pass through search results of https://tritonai.ucsd.edu/about/roadmap.html, says the same gateway also serves UC Berkeley as BearGPT, UC Agriculture and Natural Resources, UC Merced as SCOUT, and Fairleigh Dickinson University. Those are partner deployments of one platform, not separate codebases with their own external contribution routes.

Class Planner is in production and the roadmap says its later AI features are not the live planner. Academic advising remains a prototype. Do not send a second note about the planner. The December 16 transcript-matching inquiry in `execution/sprint8/workstream-b/packets/B5_UCSD_INQUIRY.md` is the existing ask. This pass does not rewrite it and does not authorize sending it.

## Two ways onto the skills library

The public skills page, https://tritonai.ucsd.edu/skills/index.html, says a local skill is shared from inside the TritonAI Harness with "Share with UCSD." That opens a GitHub pull request. It requires the GitHub integration. The catalog is the public repository https://github.com/dbalders/UCSD-Skills-Library, synced at the page's cited commit `e89f790eab9c` on November 2, 2026. The page listed 9 skills and Harness 0.4.2.

The repository's CONTRIBUTING.md, read December 18, 2026, allows a second route. People who are not on the private AI-team allowlist put a skill under `community/<skill-name>/`, with `maintainer:` in the front matter, and open a pull request. `tritonai/` is only for the allowlist. Automated checks, CodeRabbit, and a human review run before merge. There is no stated review-time promise.

## Review speed, from the pull-request list

| Pull request | Author | Opened | Merged | Note |
| --- | --- | --- | --- | --- |
| 17, Jira community skills | CoGibby | 2026-10-26 | 2026-10-27 | About one day |
| 8, accessibility review in a branding skill | bpollak | 2026-07-22 | 2026-09-01 | About six weeks |
| 20, TritonAI overview skill | 415matt | 2026-11-09 | 2026-12-14 | About five weeks |
| 19, Jira approval limits | CoGibby | 2026-11-06 | 2026-12-14 | About five weeks |
| 21 and 22 | bpollak | 2026-12-13 and 2026-12-15 | Still open on 2026-12-18 | Not evidence of a fast close |
| 23, README links | dbalders | 2026-12-17 | 2026-12-17 | Maintainer, same day |

The maintainer account dbalders committed as recently as December 17, 2026. External review is real and uneven. It is not a reliable two-week acceptance path. One community skill merged in a day. Others waited weeks.

## Why no skill was written

The library's current skills are operational: Jira review, Jira worklogs, TritonAI feedback, Harness configuration, accessibility, the CMS, data classification, the decorator, and memory. None is an evaluation method for student-facing advice. A new "how to evaluate confidence" skill would be a prompt package, not a fix to a defect in the platform. The public transcript-matching gap is already the subject of the unsent B5 inquiry. Building a skill the Harness page says must be shared from inside UCSD, in order to have a pull request, would be contribution farming.

No code change is queued for TritonAI.

## What a later acceptance would mean

A merged community skill would show that UC San Diego's skills-library reviewers accepted a named contribution. It would not show that TritonAI changed transcript matching, Class Planner, or BearGPT. That is a weaker institutional result than a reply from the solutions team on the existing inquiry, and weaker than a conference acceptance.

Truthful description, only after a merge that has not happened: "A community skill I wrote was reviewed and published in UC San Diego's TritonAI skills library." Do not use that sentence now.
