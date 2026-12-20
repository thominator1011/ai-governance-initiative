# Pull request draft

This pull request has not been opened.

**Title:** Record the language of fallback benefit text

**Base:** `cagov/benefits-recommender` main `8f52fc34c33eef6a6e38114a4dc5b1195054953f`

## Body

### Summary

- Keep the existing recommendation text, URLs, and English fallback. A missing translation still uses the English field. A third language is not used.
- Keep `language` as the language the caller requested.
- Add the catalog language of the lead, catalyst, and URL that were actually selected.
- Set `lang` on the heading and on the displayed lead and catalyst when that catalog language is a tag this API already produces.
- Show the language name when the displayed text is not in the requested language.
- Do not set `hreflang`. The catalog language of a URL does not establish the language of the destination page.

### Why

`assembleLinks` fills a missing translation from English and then stores the requested language on the link. The HTML template has no `lang` attribute. On a Spanish page, an English fallback card is presented as Spanish.

This change records the language of the text that the existing fallback already selected. It does not change which fields are chosen, and it does not change the shuffle in `rules.js`.

### Compatibility

Existing JSON fields remain: `id`, `language`, `lead`, `catalyst`, `url`, and `graphic`. The new fields are additive. Google Analytics query parameters are unchanged. The widget click beacon still records the catalyst text, because the language note is outside the anchor. A target with no English object still throws, matching current behavior. An invalid URL is still returned unchanged. An empty URL stays empty.

`zh-Hans` and `zh-Hant` are accepted as `lang` values. `mixed` is a JSON summary only and is not written as a `lang` attribute.

### Tests

```
npm run test:language
```

`tests/language-fallback.test.js` imports the modules in `src/shared`. 12 tests passed locally on Node. The existing `api:test` script was not run. The pull-request workflow posts a preview URL and does not run tests.

### Limitations

The language fields describe the catalog record that supplied the text or URL. They do not inspect the destination page. The production API was not called again for this revision.
