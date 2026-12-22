# Affiliation, AI rules, and remaining human review

## Affiliation evidence

Verified pages:

- https://ucospo.net/los-angeles/ — "The UCLA OSPO is based at the UCLA Library Data Science Center" and "UCLA leads the network's education and workforce development activities." Page leads: Tim Dennis and Leigh Phan. The DSC link on that page currently 404s.
- https://ucospo.net/about/get-involved/working-groups/education/ — Education Working Group chair: Tim Dennis. The group curates existing lessons and develops new ones where gaps remain.
- https://ucospo.net/about/guiding-themes/education/ — Network education theme page loads.
- https://www.library.ucla.edu/about/news/ucla-joins-multi-uc-campus-effort-to-build-network-of-open-source-program-offices/ — 15 May 2024. Names Tim Dennis as Director of the UCLA Library Data Science Center and UCLA co-PI.
- https://www.library.ucla.edu/help/services-resources/data-services/ — current UCLA Library data services page. It mentions open-source best practices. It does not use the Data Science Center name in the extracted text.
- education `CITATION.cff` still lists Shawn Wang and Gianna Kim with affiliation UCLA Library Data Science Center.

Do not check any personal-review attestation for Thomas. UCLA undergraduate status was given in the assignment and was not independently verified here.

Current affiliation wording needs a human decision because public UCLA pages and a campus news report no longer describe the Data Science Center the way the Network Los Angeles page does.

## AI contribution restrictions

- **education:** no `AGENTS.md`, no PR template, no written ban on AI help. `MEETING_PREP_GUIDE.md` allows AI drafts plus human review for some metadata tasks. CONTRIBUTING.md still requires issue comment and assignment before a PR.
- **ucospo.net:** `AGENTS.md` and `CONTRIBUTING.md` allow AI tools if the human understands every line. Agents must not open issues, PRs, or comments. Scanning findings go to the human, not to GitHub.
- **oss-license-workshop:** CONTRIBUTING.md requires the Carpentries Generative AI Contributions Policy. Contributors must acknowledge LLM use, write PR text themselves, and not use agents to automate contributions.
- **research-software-citable-discoverable:** Carpentries-style CONTRIBUTING.md; no separate AI policy file found in the clone.

Draft PR text in this packet discloses substantial AI assistance. Thomas must rewrite public wording himself if he later submits.

## Remaining human-review requirements

1. Read every proposed JSON record and the original exercise.
2. Recheck each URL in a browser.
3. Confirm licenses, especially Digital.gov, Section508.gov, and the W3C document license.
4. Decide whether Choose a License is worth adding beside INTERSECT Software Licensing.
5. Confirm current UCLA affiliation wording before any public bio line.
6. Comment on #215 and wait for maintainer assignment before any education PR.
7. Do not submit the original exercise as a catalog record.
8. Do not open PRs on the licensing lesson or the research-software lesson unless a maintainer asks.
9. Run the education validation commands locally after any real branch is prepared: `node .github/scripts/validate-data.mjs`, `npm run validate:lessons`, `npx astro check`, `npm run build`.
10. Write the public PR description in your own words and keep the AI disclosure.

## Blocked or not done

- No public GitHub communication.
- No personal-review attestation.
- Full `npm install` / Astro build was not required to judge catalog fit; proposed files were JSON-parsed and checked against required candidate fields. A real PR still needs the repo's CI checks.
- Digital.gov and Section 508 license fields remain empty on purpose.
- Software Heritage license was not confirmed, so that resource was not proposed.
- No third-party simulated community-moderation case was verified.
