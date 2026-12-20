# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base: `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`, fetched 2026-12-20.
Patch: `0001-keep-stringliteral-elm-value.patch`

`cqframework/cql-execution` is a community CQL engine. It is not a CMS, ONC, or HL7 repository.

## Title

Keep the ELM StringLiteral value unchanged

## Body

### Summary

- `StringLiteral.exec` currently removes a backslash that precedes a quote. The current translator writes the already-unescaped ELM value, so that replacement now changes a value that really contains a backslash before a quote.
- CQL source `'a\\\'b'` is the four characters `a\'b` (Developer's Guide, Table 3-C): https://cql.hl7.org/03-developersguide.html#literals. Current ELM stores that unescaped value. Clean `cql-execution` master then evaluates it as `a'b`, length 3.
- The bundled literal fixtures already store `'` for CQL `'\''`. Removing the legacy replacement matches current ELM and those fixtures.
- The patch returns `this.value` unchanged. The TODO for `clinical_quality_language` #82 is no longer applied.

Fixes #428

### Test plan

- [x] After the patch, an ELM value `a\'b` evaluates to `"a\\'b"`, length 4. An already unescaped `'` stays `"'"`.
- [x] `npx mocha --recursive test/elm/literal/stringliteral-elm-value-test.ts test/elm/literal/literal-test.ts` — 26 passing
- [x] `npm test` — 5482 passing, 97 pending
- [x] `oxlint` and Prettier on the touched files reported no findings
- [x] `npx nyc --reporter=lcov npm test` on Node 22.17.0. Master lines 94.99% (4742/4992). This patch lines 94.99% (4742/4992). `src/elm/literal.ts` lines 92.68% (38/41), the same as master. The uncovered lines are the pre-existing default `Literal` fallback, `Literal.exec`, and the `LongLiteral` getter. `StringLiteral.exec` is covered.

### Contribution checklist

Pull requests into cql-execution require the following.
Submitter and reviewer should ✔ when done.
For items that are not-applicable, mark "N/A" and ✔.

**Submitter:**

- [x] This pull request describes why these changes were made
- [x] Code diff has been done and been reviewed (it does not contain: additional white space, not applicable code changes, debug statements, etc.)
- [x] Tests are included and test edge cases
- [x] Tests have been run locally and pass
- [x] Code coverage has not gone down and all code touched or added is covered.
- [x] Code passes lint and prettier (hint: use `npm run check` to run tests, lint, and prettier)
- [x] All dependent libraries are appropriately updated or have a corresponding PR related to this change — N/A

**Reviewer:**

Name:

- [ ] Code is maintainable and reusable, reuses existing code and infrastructure where appropriate, and accomplishes the task’s purpose
- [ ] The tests appropriately test the new code, including edge cases
- [ ] You have tried to break the code

### Notes for reviewers

ELM produced by a translator from before the 2017 fix of `clinical_quality_language` #82 may still store escaped quotes. This change assumes current ELM, which stores the unescaped value. No supported current translator path was found that still writes the old escaped form.
