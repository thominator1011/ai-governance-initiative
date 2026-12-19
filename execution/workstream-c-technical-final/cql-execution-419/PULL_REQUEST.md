# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base: `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`, fetched 2026-12-19.
Patch: `0001-implement-tochars.patch`

`cqframework/cql-execution` is a community CQL engine. It is not a CMS, ONC, or HL7 repository.

## Title

Implement the ELM ToChars operator

## Body

### Summary

- The translator compiles `ToChars` to an ELM `ToChars` expression. `cql-execution` has no `ToChars` class, so `build` returns null and the expression evaluates as missing.
- The ELM logical specification says `ToChars` returns one string for each character, and null when the argument is null.
- The patch implements `ToChars` only. Other unimplemented operators still evaluate as missing.

Fixes #419

### Test plan

- [x] Clean master: translated `ToChars('abc123')`, `ToChars('')`, and `ToChars(null as String)` all evaluated to `undefined`. After the patch they returned `['a','b','c','1','2','3']`, `[]`, and `null`.
- [x] `npx mocha --recursive test/elm/string/tochars-test.ts` — 3 passing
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

Coverage was not measured in this pass. Issue #419 also notes that `build` returns null for any unknown ELM type. This change does not alter that general behavior.
