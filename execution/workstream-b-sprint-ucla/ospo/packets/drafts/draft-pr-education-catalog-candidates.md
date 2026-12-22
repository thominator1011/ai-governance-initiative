# Draft pull request text — DO NOT PUBLISH

Repository: `UC-OSPO-Network/education`  
Base: `main` at `06587e0`  
Status: unpublished. Thomas Liu must read, edit, and decide whether to submit.  
CONTRIBUTING.md asks contributors to comment on an issue and wait for assignment before opening a PR. That comment has not been posted.

Suggested title:

```text
Add seven unreviewed practice candidates for issue 215 gaps
```

Suggested body. Rewrite this in your own words before any public use. Carpentries-style AI policy on related lesson repos requires the human to write PR descriptions.

```markdown
## What this PR does

Part of #215. It adds seven `keepCandidate` catalog records for existing third-party resources. It does not mark any of them `keep`, and it does not add original lesson content.

The live catalog already has 58 active records: 41 `keep` and 17 `keepCandidate`. Several issue 215 gaps are only partly covered by reading guides. These candidates add practice or first-review material where a current public resource exists.

## Candidates

- GitHub Skills: Introduction to Secret Scanning — exposed-credential practice
- GitHub Skills: Introduction to CodeQL — security-alert triage practice
- GitHub Skills: Introduction to Repository Management — assigning collaboration rights; not handover or archive
- Choose an open source license — license choice, including a pointer to non-software licenses
- W3C Easy Checks — first accessibility review, including keyboard checks on web pages
- Digital.gov: How to conduct a usability test — a script for watching someone try tasks
- Section508.gov: Create Accessible PDFs — PDF accessibility guidance and checklists

Each record uses `keepStatus: keepCandidate`, so the site will show the existing "Not yet reviewed" badge.

## What this PR does not do

- It does not close #215. Community moderation cases, maintainer handover, archive practice, mixed license cases, notebook testing, SBOM preparation, and original lessons remain open.
- It does not catalog the Network licensing lesson, which is still pre-alpha.
- It does not add an original exercise on checking AI-generated research software.

## Checks I ran locally

- Confirmed each learner URL returned HTTP 200 on 2026-12-22.
- Compared each candidate with the current catalog so these are not duplicates of existing entries.
- Schema-shaped JSON follows recent candidate records from #212 and #214.

Please treat license fields that are empty, and the W3C document-license URL, as items for curator review.

## AI assistance

This catalog proposal was prepared with substantial assistance from an AI coding agent (Grok / Cursor). The agent cloned the repository, read CONTRIBUTING.md, schema docs, and the catalog, checked issue #215 and related issues, and drafted the JSON records and this description. I am responsible for the submission. I have reviewed the URLs, the gap claims, and the wording, and I can explain each record.

Assisted-by: Grok 4.7 / Cursor
```

## Draft issue comment for #215 — DO NOT POST

```markdown
I read #215 against the current catalog. Several gaps are real as hands-on practice, even where a reading guide already exists.

I have unpublished candidate records for a few third-party resources that still exist and load: GitHub Skills secret scanning and CodeQL, GitHub Skills repository management, Choose a License, W3C Easy Checks, Digital.gov usability testing, and Section508.gov accessible PDFs. I have not opened a pull request.

I would like to know whether the Education Working Group wants catalog candidates for #215, or only a search report on this issue. I will wait for that before any PR.

Assisted-by: Grok 4.7 / Cursor
```
