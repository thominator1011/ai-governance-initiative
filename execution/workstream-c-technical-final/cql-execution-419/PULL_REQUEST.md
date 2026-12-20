# Draft pull request (not opened)

Repository: https://github.com/cqframework/cql-execution
Base: `master` at `cf8d3b50e32ab6d0714a055c9c673451cf8184f7`, fetched 2026-12-20.
Patch: `0001-implement-tochars.patch`

`cqframework/cql-execution` is a community CQL engine. It is not a CMS, ONC, or HL7 repository.

## Title

Implement the ELM ToChars operator

## Body

### Summary

- The translator compiles `ToChars` to an ELM `ToChars` expression. `cql-execution` has no `ToChars` class, so `build` returns null and the expression evaluates as missing.
- The ELM logical specification says `ToChars` returns one string for each character, and null when the argument is null: https://cql.hl7.org/04-logicalspecification.html#tochars. It does not say whether a character is a Unicode code point or a UTF-16 code unit.
- Length in this library uses JavaScript `.length`. Length and ToChars in the reference engine use UTF-16 (`operand.length` and `toCharArray()`). On `😀`, the reference engine returns two strings and Length 2.
- The patch implements `ToChars` with `String(arg).split('')`, which uses that same UTF-16 unit. Other unimplemented operators still evaluate as missing.

Fixes #419

### Test plan

- [x] Clean master: translated `ToChars('abc123')`, `ToChars('')`, and `ToChars(null as String)` all evaluated as missing. After the patch they returned `['a','b','c','1','2','3']`, `[]`, and `null`.
- [x] `é` stays one string. `😀` splits into the two UTF-16 units that Length counts.
- [x] `npx mocha --recursive test/elm/string/tochars-test.ts` — 5 passing
- [x] `npm test` — 5484 passing, 97 pending
- [x] `oxlint` and Prettier on the touched files reported no findings
- [x] `npx nyc --reporter=lcov npm test` on Node 22.17.0. Master lines 94.99% (4742/4992). This patch lines 94.99% (4748/4998). `src/elm/string.ts` lines 100% (112/112).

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

Issue #419 also notes that `build` returns null for any unknown ELM type. This change does not alter that general behavior.
