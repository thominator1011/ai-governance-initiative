# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base: `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`, fetched 2026-12-19.
Patch: `0001-keep-stringliteral-elm-value.patch`

`cqframework/cql-execution` is a community CQL engine. It is not a CMS, ONC, or HL7 repository.

## Title

Keep the ELM StringLiteral value unchanged

## Body

### Summary

- `StringLiteral.exec` currently removes a backslash that precedes a quote. The current translator writes the already-unescaped ELM value, so that replacement now changes a value that really contains a backslash before a quote.
- CQL source `'a\\\'b'` is the four characters `a\'b` (Developer's Guide, Table 3-C). Translator 5.10.0-SNAPSHOT from `clinical_quality_language` `095c71b` writes ELM value `a\'b`. Clean `cql-execution` master then evaluates that literal as `a'b`, length 3.
- The patch returns `this.value` unchanged. The TODO for `clinical_quality_language` #82 is no longer applied.

Fixes #428

### Test plan

- [x] Clean master reproduced the defect: translated `BackslashQuote` evaluated to `"a'b"`, length 3. After the patch it evaluated to `"a\\'b"`, length 4. `SingleQuote` stayed `"'"`.
- [x] `npx mocha --recursive test/elm/literal/stringliteral-elm-value-test.ts test/elm/literal/literal-test.ts` — 26 passing
- [x] `npm test` — 5482 passing, 97 pending
- [x] `oxlint` and Prettier on the touched files reported no findings

### Contribution checklist

- [x] This pull request describes why these changes were made
- [x] Code diff has been reviewed
- [x] Tests are included and test edge cases
- [x] Tests have been run locally and pass
- [ ] Code coverage has not gone down and all code touched or added is covered
- [x] Code passes lint and prettier
- [x] All dependent libraries are appropriately updated or have a corresponding PR related to this change — N/A

Coverage was not measured in this pass.

### Notes for reviewers

ELM produced by a translator from before the 2017 fix of `clinical_quality_language` #82 may still store escaped quotes. This change assumes current ELM, which stores the unescaped value. The bundled `cql-execution` literal fixtures already store `'` for CQL `'\''`.
