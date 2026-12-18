# Pull request text

Repository: https://github.com/ror-community/ror-api
Base: `dev`
Head file: `rorapi/common/matching_single_search.py` at `af5f8e00ebad8b6eca9c506ddddc967497d12831`, which matches `master` for this file.
Diff: `0001-closer-name-on-overlapping-tie.patch`
Do not open this until it is explicitly approved.

Suggested title: Choose the closer campus name when an overlapping affiliation tie cancels

```text
## Summary

A campus string that omits the comma currently produces no `chosen: true`
result, and the parent system is returned first at score 1.0. The same
string with the comma already chooses the campus.

Observed on https://api.ror.org/v2/organizations on 2026-12-18:

- `University of California, Los Angeles` chooses https://ror.org/046rm7j60
- `University of California Los Angeles` chooses nothing; the University of
  California System is first at score 1.0, and UCLA is second at 0.97
- The same split appears for Berkeley, San Francisco, and Davis
- `University of California San Diego` already chooses the campus, because
  that record has an alias without the comma
- `University of California` still chooses the system

`is_better` adds one point when the other name's length is farther by more
than 4 characters, and one point when one score is above 99 and the other is
not. Those two points cancel. The spans overlap, so `last_non_overlapping`
returns nothing.

This change runs only in that case. It selects the candidate whose name is
closer in length by more than 4 characters and whose alignment covers a
longer span. A unique rescore winner is unchanged. A non-overlapping tie
still uses `last_non_overlapping`. Equal distances stay unchosen.

The published affiliation docs already say to follow `chosen`, not the score
or the first row. This does not change that guidance.
https://ror.readme.io/docs/api-affiliation

`tests_single_search_overlap.py` covers the four no-comma campuses, the
comma form, the UC San Diego alias, the system name alone, and the cases
that must stay unchosen. It was run locally against the patched module
without Elasticsearch. The full affiliation benchmark was not re-run. Happy
to drop or adjust the tie-break if that benchmark disagrees.

Drafted with an AI coding assistant. The live queries and the unit tests
were run separately from the draft.

## Test

python tests_single_search_overlap.py

From a checkout, the test imports `rorapi.common.matching_single_search`.
Beside the patched file, it loads that file directly. Requires rapidfuzz,
which this repository already depends on.
```
