# UCLA / UC open-source discovery

Prepared for: Thomas Liu (UCLA undergraduate)  
Date: 2026-12-22  
Scope: additional active UCLA-specific or UCLA-led institutional projects, plus UC-wide projects only where UC affiliation is substantive and verifiable.  
Constraint: nothing was published. No pull requests, comments, issues, or emails were opened.

Search date for GitHub metadata: 2026-12-22. Last-human-maintainer dates below are commit author dates unless noted.

## Ranked remaining opportunities

1. **Pursue** `ucla-imls-open-sci/carpentries-workbench-checker` — UCLA Library IMLS tool; explicit contribution guide; local tests run without models or network; open checker bugs; human-AI review of educational lessons.
2. **Pursue** `UC-OSPO-Network/ucospo.net` — UC-wide site with a verified UCLA OSPO campus page; live `robots.txt` still points at `http://localhost:3000/sitemap.xml`; local MyST build. Agents must draft only; a human submits.
3. **Pursue** `ucla-imls-open-sci/lc-authoring-open-science` — UCLA IMLS lesson; Carpentries contribution guide; remaining content defects after the 2026-12-18 editorial merge, including a FIXME learner-profile placeholder.
4. **Hold, then pursue if 1–3 stall** `ucla-data-science-center/rclone-intro` — UCLA Library Data Science Center lesson; remaining Workbench checker warnings; smaller educational payoff.
5. **Hold** `uclaacm/agent-arena-starter` — strongest human-AI / student-decision fit and very recent maintainer work, but no license, no contribution guide, and no open issues.

Hold or skip everything else in this pass. Already-in-sprint items stay on their current tracks.

## Already in this sprint (status only)

### cal-adapt/climakitae PR 845 and issue 848

- PR: https://github.com/cal-adapt/climakitae/pull/845 — open, review decision `APPROVED`. Maintainer `neilSchroeder` asked about AI assistance on 2026-12-20 and said on 2026-12-21 that review should be quick.
- Issue: https://github.com/cal-adapt/climakitae/issues/848 — open, 0 comments, updated 2026-12-22. Local unpublished patch exists at `execution/workstream-b-sprint-ucla/climakitae/848.patch`.
- Affiliation note: Cal-Adapt is a California Energy Commission / Analytics Engine project, already accepted into this sprint. It is not a UCLA institutional org.

### UC-OSPO-Network/education

- https://github.com/UC-OSPO-Network/education
- Last human maintainer commit: 2026-12-13 by Tim Dennis (`jt14den`).
- Open issues: 8, including #215, #209, #193.
- Contribution policy: comment on an issue and wait for assignment before a PR. Already the OSPO education track.

### uclaacm/membership-portal-ui issues 424 / 433 / 425

- https://github.com/uclaacm/membership-portal-ui
- Last push: 2026-12-04.
- All three issues remain open and unassigned:
  - #424 IP: Out-Of-Order Questions (updated 2026-11-05)
  - #433 Frontend: Create e2e test for officer creating an event (updated 2026-12-02)
  - #425 IP: Create Multiple Select feature in Custom Questions Form (updated 2026-11-05)
- Local worktrees already exist under `execution/workstream-b-sprint-ucla/acm/`.

### CDLUC3 DMP Tool

- UC-wide CDL / UC3 project. Affiliation is substantive: org blog `https://uc3.cdlib.org`, Oakland / UCOP.
- Legacy Rails repo `CDLUC3/dmptool` last human commits are from 2025-12-11. Open issues there are mostly older product and infra items.
- Active rebuild lives in `dmptool-ui`, `dmptool-apollo-server`, `dmptool-utils`, `dmptool-auth`, and issue tracker `dmptool-doc`.
- `dmptool-doc` issues updated 2026-12-21 include migration bugs #793–#798 and #800.
- Sprint already has an unpublished investigation packet for `dmptool-doc` #792. Do not start a second DMP investigation in this discovery pass.

## Org survey

Verified GitHub orgs used in this pass:

| Org | Evidence | Public repos | Notes |
| --- | --- | --- | --- |
| `ucla` | name “UCLA Repositories”, blog ucla.edu | 43 | Mostly stale Moodle/WordPress. Live candidate: Design Systems. |
| `UCLALibrary` | blog library.ucla.edu, location UCLA | 363 | Active internal apps. Few public contribution paths. |
| `uclaacm` | ACM at UCLA, Westwood | 276 | Student org, not a campus administrative unit. Included because the sprint already uses ACM and the user named it. |
| `CDLUC3` | UC3 / California Digital Library | 157 | UC-wide, Oakland. |
| `UC-OSPO-Network` | ucospo.net | 24 | UC-wide. UCLA OSPO is documented on the Los Angeles campus page. |
| `ucla-imls-open-sci` | name UCLA IMLS Open Science; email `datascience+imls@ucla.edu` | several lessons + checker | Strongest remaining UCLA institutional education org. |
| `ucla-data-science-center` | name UCLA Library Data Science Center; email `datascience@ucla.edu` | workshop lessons | UCLA affiliation is clear. Public DSC location URL currently 404s; see findings. |
| `ucldc` | Calisphere / Shared DAMS, `oacops@cdlib.org` | Calisphere stack | UC-wide CDL. |
| `ucla-oarc-hpc` | “UCLA OARC HPC Systems” | 20 | IDRE / Hoffman2 helper scripts. No public issues. |
| `uclaioes` | IoES | 41 | Recent work is websites, not contribution-ready software. |
| `uclahs-cds` | UCLA JCCC Cancer Data Science | 81 | Active scientific pipelines; weak fit for this sprint’s contribution themes. |
| `cal-adapt` | cal-adapt.org | 14 | Already in sprint via climakitae. |

Named targets with no usable institutional org:

- **IDRE**: no `UCLA-IDRE` / `ucla-idre` org. Closest verified org is `ucla-oarc-hpc`.
- **Samueli**: no Samueli engineering org. `uclamentorseas` is the MentorSEAS site; last push 2026-10-20; 0 open issues.
- **Digital Humanities**: no UCLA DH institutional org. Search hits are student course repos.

Lab orgs with recent research code (`uclanlp`, `UCLA-VAST`, `ucla-mobility`, `UCLA-StarAI`, `UCLA-Trustworthy-AI-Lab`) are UCLA-led but are paper or competition artifacts, not institutional services. They are recorded only where a contribution path looked plausible, then held or skipped.

## Candidate records

### 1. carpentries-workbench-checker

- Repo: https://github.com/ucla-imls-open-sci/carpentries-workbench-checker
- UCLA/UC affiliation: org name and email identify the UCLA Library IMLS Open Science program. `CONTRIBUTING.md` says the tool is maintained within that program and is part of the UC OSPO Network. `pixi.toml` author email is `tdennis@library.ucla.edu`.
- Last human maintainer activity: 2026-12-09, Tim Dennis merged PR #77.
- Contribution policy: `CONTRIBUTING.md` welcomes bug reports, fixes, new checks, and docs. Setup is `pixi install`; tests are `pixi run test` and need no network, models, `gh`, or Quarto. PRs go to `main`.
- Concrete issues:
  1. #64 Three tests fail when `COLUMNS` is narrow. Open. Local check on 2026-12-22 with `uv` + pytest 9.2.0: the three named tests passed both at default width and with `COLUMNS=40`. Treat #64 as unreproduced in this environment; re-check with pixi before patching.
  2. #66 Ollama reviews silently truncate the prompt. Open, but `main` at `d4f719e` already sets `num_ctx` in `checker/ai_review.py`. Likely already fixed; confirm before any work.
  3. #59 unknown `--episode` should be a command error, not WB012. Open. Also #58 and #44 remain open.
- Local test feasibility: high. A shallow clone installed with `uv` and ran `pytest tests/`: 611 passed, 1 failed. The failure is `tests/test_help.py::test_tui_detail_shows_the_same_explanation`. The TUI detail pane wraps a Carpentries URL so the asserted string `.../formative-assessment.html#assessments` is broken across a line (`#cont ent`). That failure is current on `main` and is a better first local target than unreproduced #64.
- Recommendation: **pursue**. Best remaining mix of UCLA affiliation, welcomed contributions, local tests, educational use, and human-AI evaluation.

### 2. ucospo.net

- Repo: https://github.com/UC-OSPO-Network/ucospo.net
- UCLA/UC affiliation: UC OSPO Network site. `los-angeles/index.md` states that the UCLA OSPO coordinates UCLA’s participation in the network. Tim Dennis (`jt14den`) is a contributor. UC-wide affiliation is substantive.
- Last human maintainer activity: 2026-12-10 / 2026-12-11, Virginia Scarlett (`virginiascarlett`). Laura Langdon also merged site PRs on 2026-12-09.
- Contribution policy: `CONTRIBUTING.md` asks contributors to start from a maintainer issue, comment before beginning, and skip `internal-only` issues. `AGENTS.md` tells agents to report findings to the human and not to open issues, PRs, or comments.
- Concrete issues:
  1. #433 `robots.txt` announces `http://localhost:3000/sitemap.xml`. Open, 0 comments. Live check on 2026-12-22: https://ucospo.net/robots.txt still contains that sitemap line. No `robots.txt` in repo source; MyST generates the sitemap at build.
  2. #412 broken `.ics` calendar downloads. Open, but PR #413 by `JaiswalShivang` is already open. Do not duplicate.
  3. #410 broken Slack join link. Open, but PR #411 by the same contributor is already open. Do not duplicate.
- Additional unpublished finding: `los-angeles/index.md` still links UCLA OSPO to `https://www.library.ucla.edu/visit/locations/data-science-center`. On 2026-12-22 that URL returned 404 after redirect. Keep this private unless Thomas decides to raise it.
- Local test feasibility: high for a static site. `npm install`, `npm test`, `npm run build`. Node 24.17.0+ currently breaks the accessibility check, per CONTRIBUTING.
- Recommendation: **pursue** #433 only, after a human comments and is invited. Do not take #412 or #410.

### 3. lc-authoring-open-science

- Repo: https://github.com/ucla-imls-open-sci/lc-authoring-open-science
- UCLA/UC affiliation: hosted in the UCLA IMLS org; listed on the IMLS curriculum hub.
- Last human maintainer activity: 2026-12-18, Tim Dennis merged PR #20 editorial-review edits. Repo `pushed_at` 2026-12-19.
- Contribution policy: standard Carpentries `CONTRIBUTING.md`; issues and PRs welcome.
- Concrete issues:
  1. #12 Broken images, duplicate text, and an unattributed quote. Still open. Current `episodes/fig/` contains the xkcd image files, so the image half of #12 may already be partly fixed. Re-read the lesson before editing.
  2. #13 Key Points do not match the learning objectives. Open.
  3. #15 Open Authoring Tools section needs clearer scaffolding. Open.
- Additional local finding: `profiles/learner-profiles.md` is still `title: FIXME` with placeholder body text.
- Local test feasibility: high for a Workbench lesson. Render with the lesson toolchain; `wbcheck check` can be run locally.
- Recommendation: **pursue** as a content/education contribution after confirming which #12 defects remain on `main`.

### 4. rclone-intro

- Repo: https://github.com/ucla-data-science-center/rclone-intro
- UCLA/UC affiliation: UCLA Library Data Science Center org.
- Last human maintainer activity: 2026-09-24, jamie jamison (`jmjamison`) merged PR #17. A later `pushed_at` of 2026-12-22 is not a human lesson edit.
- Contribution policy: Carpentries `CONTRIBUTING.md`.
- Concrete issues:
  1. #21 `episodes/introduction.md` WB105/WB401. Open. Current objectives still include “Know where to get help and examples”.
  2. #22 `episodes/moving-files.md` WB401. Open.
  3. #8 / #5 headless connection to localhost. Open, assigned to `jmjamison`. Leave those to the assignee.
- Local test feasibility: high. Markdown lesson; checker warnings can be reproduced with `wbcheck`.
- Recommendation: **hold**. Real and local, but smaller than the checker and authoring lesson, and maintainer activity is older.

### 5. ucla-imls-open-sci.github.io

- Repo: https://github.com/ucla-imls-open-sci/ucla-imls-open-sci.github.io
- UCLA/UC affiliation: same IMLS org; site https://ucla-imls-open-sci.info
- Last human maintainer activity: 2026-12-19, Tim Dennis. 2026-12-21 commit is `github-actions[bot]`.
- Contribution policy: `CONTRIBUTING.md` welcomes librarians, instructors, learners, developers, and designers. Priority ask is lesson pilots, not drive-by site patches.
- Concrete issues: open issues are almost all `[Pilot Interest]` tickets assigned to `jt14den` (#75, #74, #71, …). Not software bugs.
- Local test feasibility: Astro site; feasible, but there is no unclaimed defect worth a first PR.
- Recommendation: **hold**.

### 6. oss-license-workshop and research-software-citable-discoverable

- Repos:
  - https://github.com/UC-OSPO-Network/oss-license-workshop
  - https://github.com/UC-OSPO-Network/research-software-citable-discoverable
- UCLA/UC affiliation: UC OSPO Network; Tim Dennis is the main recent maintainer.
- Last human activity: oss-license-workshop 2026-12-08 human merge, 2026-12-15 bot; research-software 2026-12-08 Tim Dennis. research-software `pushed_at` 2026-12-22.
- Contribution policy: Carpentries guides welcome lesson fixes. Open issues are instructor-scope decisions: 3-hour fit, license-episode load, glossary, episode drafts. Several issues are assigned.
- Local test feasibility: high for lesson Markdown.
- Recommendation: **hold**. Curriculum decisions are already in maintainer hands. Do not add unsolicited exercises.

### 7. ACM AI Agent Arena starter

- Repo: https://github.com/uclaacm/agent-arena-starter
- UCLA/UC affiliation: `uclaacm` org, ACM AI at UCLA. Student organization, not a campus administrative office.
- Last human maintainer activity: 2026-12-21, `clarkipeng`.
- Contribution policy: no `CONTRIBUTING.md`, no license file. README documents local `uv` training and evaluation.
- Concrete issues: none open.
- Local test feasibility: high for local play. README commands include `uv run evaluate.py` and `uv run python -m training.entry check`. Ranked submission needs the event site.
- Recommendation: **hold**. Best human-AI / student decision-making fit, but there is no welcomed-contribution path or documented bug yet.

### 8. ACM website

- Repo: https://github.com/uclaacm/website
- UCLA/UC affiliation: ACM at UCLA.
- Last human maintainer activity: 2026-11-06, `Camillalalala`.
- Contribution policy: README workflow; `main` is protected; open a PR. No `CONTRIBUTING.md`.
- Concrete issues:
  1. #468 navbar `role="presentation"` accessibility bug, last updated 2022. Stale.
  2. #492 About page updates, labeled good first issue; several checklist items already marked done.
  3. #891 rate limiting causing failing tests, updated 2026-03-28.
- Local test feasibility: high. Next.js, `npm install`, `npm run build`.
- Recommendation: **hold**. Active enough, but the useful issues are stale, internal, or already partly done.

### 9. WI+RE research-tips

- Repo: https://github.com/UCLALibrary/research-tips
- UCLA/UC affiliation: UCLA Library; public site https://uclalibrary.github.io/research-tips/
- Last human maintainer activity: 2026-11-24, `helen-song-wire` content updates.
- Contribution policy: README invites issues and pull requests. No `CONTRIBUTING.md`. No SPDX license.
- Concrete issues: accessibility tickets #179, #165, #142 from 2020. Open PRs #339 and #335 are stale.
- Local test feasibility: Jekyll GitHub Pages site; feasible.
- Recommendation: **hold**. Educational and accessibility-relevant, but the open defects are old and recent maintainer work is announcement edits.

### 10. UCLA Design Systems

- Repo: https://github.com/ucla/UCLA-Design-Systems
- UCLA/UC affiliation: official UCLA org; Strategic Communications.
- Last human maintainer activity: 2026-07-09 merge of v2.7.0; 2026-10-12 README update. Issue #309 updated 2026-09-18.
- Contribution policy: `help/developers/howToContribute.md` invites issues, docs, and bug fixes. Fractal/Gulp stack.
- Concrete issues:
  1. #301 potential accessibility issues. Body points at an internal SharePoint report, so the defect list is not public.
  2. #309 `ucla-related-link` trailing icon shrinks as the title grows.
  3. #300 check style for all form elements, assigned.
- Local test feasibility: possible, but the public test script is a stub (`echo "This is a test"`).
- Recommendation: **hold**. Campus accessibility relevance is real; public reproduction and recent human coding activity are weak.

### 11. UCLA Library website and component library

- Repos:
  - https://github.com/UCLALibrary/library-website-nuxt
  - https://github.com/UCLALibrary/ucla-library-website-components
- UCLA/UC affiliation: UCLA Library public site and shared Vue components.
- Last human maintainer activity: library site 2026-12-10 `farosFreed`; components 2026-11-18 `jendiamond`.
- Contribution policy: no `CONTRIBUTING.md`. Library site README says local `.env` values must be requested from the team.
- Concrete issues: library-site issues #892 and #893 are assigned page requests. Component “issues” are open internal PRs, including accessibility PR #1009.
- Local test feasibility: blocked without team env values. Timeboxed as an auth/infra blocker.
- Recommendation: **skip** for this sprint.

### 12. FAIRStation

- Repo: https://github.com/CDLUC3/FAIRStation
- UCLA/UC affiliation: CDLUC3, UC3 / California Digital Library. UC-wide, not UCLA-specific.
- Last human maintainer activity: 2026-12-21, Patrick Perkins (`body-clock`).
- Contribution policy: no `CONTRIBUTING.md`. README documents local Rails setup and `bin/rails test` without integration credentials.
- Concrete issues: #47 initial API, #143 find outputs that name a station, #131 store station profile. These are product-roadmap items. Many matching/API PRs from the maintainer were open on 2026-12-21.
- Local test feasibility: README says local development works without integration credentials. Production matching, Zotero, RAMS, and AWS remain infra.
- Recommendation: **hold**. Active UC project, but current work is internal product development, not a small external patch.

### 13. Calisphere public_interface

- Repo: https://github.com/ucldc/public_interface
- UCLA/UC affiliation: UCLDC / CDL. UC-wide. UCLA Library is a contributing campus, but the org is CDL.
- Last human maintainer activity: 2026-12-17, Chad Nelson (`bibliotechy`).
- Contribution policy: no `CONTRIBUTING.md`. README says to contact `oacops@cdlib.org` for local config values.
- Concrete issues:
  1. #447 custom facet hyphen links break search. Open, updated 2026-12-09.
  2. #430 WCAG 2.1 audit follow-up. Open, last update 2026-02-05.
  3. #439 homepage and item-page updates, labeled web accessibility.
- Local test feasibility: blocked. README requires Solr/Nuxeo-era config and CDL-provided env values. Timeboxed as an infra blocker.
- Recommendation: **skip** unless CDL provides a local config path.

### 14. AltruAgent starter

- Repo: https://github.com/UCLA-Trustworthy-AI-Lab/altruagent-starter
- UCLA/UC affiliation: UCLA Trustworthy AI Lab. Lab project, not a campus administrative service.
- Last human maintainer activity: 2026-11-24, `danieljz23`. Open PR #18 updated 2026-12-17.
- Contribution policy: no `CONTRIBUTING.md`, no license. External student PRs have been opened.
- Concrete issues: the only open item is PR #18, not a bug ticket.
- Local test feasibility: unit tests can run with `pip install -e ".[dev]"`. Live play needs a UCLA tournament account and agent key. Timeboxed as an auth blocker.
- Recommendation: **hold**.

### 15. table-synthesizers

- Repo: https://github.com/UCLA-Trustworthy-AI-Lab/table-synthesizers
- UCLA/UC affiliation: same lab org. Scientific evaluation of synthetic tabular data.
- Last human maintainer activity: 2026-12-22, Hochan Son (`ohsono`).
- Contribution policy: no `CONTRIBUTING.md`. Issue #56 says fork-PR CI for non-admin contributors is still undecided.
- Concrete issues:
  1. #96 SMOTE fails on missing values. Open, with a local reproduction recipe.
  2. #89 AutoDiff collapses with longer training.
  3. #87 TabDiff and TabSyn emit invalid class labels.
- Local test feasibility: base models can be installed from `requirements.txt`; GPU models need CUDA. Tests exist.
- Recommendation: **hold**. Excellent documented bugs and local tests, but this is lab software and external contribution rules are unsettled.

### 16. Other scanned projects, short records

| Repo | Affiliation | Last human activity | Contribution policy | Issues | Local test | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| https://github.com/uclaacm/bias-by-us | ACM Teach LA | 2026-01-01 | README setup only | Assigned student feature work, last updates 2025 | `npm start` | **skip** — stale relative to this sprint |
| https://github.com/uclaacm/TeachLAFrontend | ACM Teach LA | 2024-11-06 | none current | Old TypeScript/XSS tickets | possible, but unmaintained | **skip** |
| https://github.com/uclaacm/teach-la-website | ACM Teach LA | 2026-11-02 | none | Internal board/schedule updates | static site | **skip** — internal content |
| https://github.com/UC-OSPO-Network/repofinder | UC OSPO | 2026-07-15 | none | GraphQL/export issues from May 2026 | GitHub API heavy | **skip** — already reviewed in sprint 8; stale |
| https://github.com/cal-adapt/cae-notebooks | Cal-Adapt, not UCLA | 2026-09-28 Ana Ordonez | welcomes user notebooks | #265 assigned to `nicolejkeeney` | needs AE data/JupyterHub | **skip** — assigned; not UCLA |
| https://github.com/uclanlp/OpenVLHarness | UCLA NLP lab | 2026-12-19 | none | #2 eval verification; #3 optional search backend | needs model APIs | **skip** — paper repo |
| https://github.com/ucla-oarc-hpc/H2C_launch_DCV | UCLA OARC / IDRE | 2026-12-14 Raffaella D'Auria | none | 0 open issues | Hoffman2-specific | **skip** — no contribution path |
| https://github.com/dailybruin/meow | Daily Bruin | 2026-12-20 | internal newsroom | many assigned bugs | internal app | **skip** — student newsroom tooling, not institutional research/education OSS |
| https://github.com/ucladevx | UCLA DevX | mixed; flagship apps stale | student club | old Bmaps/UCLAEats tickets | mixed | **skip** — no current maintained contribution target |
| https://github.com/UCLALibrary/ursus | UCLA Digital Library | 2026-12-17 | issues disabled | n/a | Samvera stack | **skip** |
| https://github.com/ucla/lti-media-resources | UCLA | 2023-09-04 | none | 72 open issues, stale | LTI/CCLE | **skip** |

## Method notes

- GitHub orgs and repos were listed with `gh api`. Open issues, PRs, contribution files, and recent commits were read from the GitHub API.
- Live checks: `https://ucospo.net/robots.txt`; UCLA DSC location URL.
- Local checks: shallow clones of the top candidates; `uv` install and `pytest` for `carpentries-workbench-checker`.
- Architectural / auth / infra blockers were timeboxed: Library website `.env`, Calisphere CDL config, AltruAgent tournament keys, FAIRStation production integrations, Cal-Adapt JupyterHub data.
- UC-wide projects were kept only when the GitHub org, site, or docs showed CDL, UC3, UCLDC, or UC OSPO Network ownership.

## Ranked list to return

1. Pursue `ucla-imls-open-sci/carpentries-workbench-checker`, starting with the current TUI URL-wrap test failure; re-check #64 with pixi.
2. Pursue `UC-OSPO-Network/ucospo.net` #433 after a human comment; agents draft only.
3. Pursue `ucla-imls-open-sci/lc-authoring-open-science` remaining lesson defects, after confirming what PR #20 already fixed.
4. Hold `ucla-data-science-center/rclone-intro` Workbench warnings.
5. Hold `uclaacm/agent-arena-starter` until a contribution path or issue appears.

File written: `/Users/thomas/Desktop/ai-governance-initiative/execution/workstream-b-sprint-ucla/discovery/DISCOVERY.md`
