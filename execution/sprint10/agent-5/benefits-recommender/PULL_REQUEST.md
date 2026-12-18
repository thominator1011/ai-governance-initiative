# Show the language a benefit card actually uses

This pull request has not been opened.

Base: `cagov/benefits-recommender` main `8f52fc34c33eef6a6e38114a4dc5b1195054953f`.

## Summary

- A Spanish request can return an English card and still record the card's language as Spanish. The requested language stays on `language`. The patch adds the language of the lead, the catalyst, and the URL, and a single `contentLanguage` when those agree.
- The HTML sets `lang` on the heading and on the text that was actually chosen, sets `hreflang` on the link, and shows the language name when that text is not in the requested language. A Spanish card does not get the note.
- The id, lead, catalyst, and URL of each card are unchanged for a catalog in which the English fields exist. The shuffle in `rules.js` is untouched.

## Why

`assembleLinks` fills a missing translation from English and then stores the requested language on the link. The HTML template has no `lang` attribute. A screen reader on a Spanish page reads the English sentence with Spanish pronunciation rules, and a sighted reader is not told that the card was not translated.

On December 17, 2026 a public `GET` with `language=es` returned a Spanish heading, Spanish CalEITC and WIC cards, and a Los Angeles fires card whose lead and catalyst were English, with the response language set to `es`. This patch was rechecked against a local fixture of that shape. It was not rechecked by calling the production API again.

The tagline in that response was the English sentence "You might be able to get:" while the header was Spanish. `assembleSnippets` now returns the language of the snippet it chose. The HTML still does not render the tagline, so an English tagline is not newly shown on a Spanish page.

## What this does not do

It does not translate the fires card. It does not change throttles, host matching, or which three links are kept. It does not change the widget beacon, which still records the page language. A target with no English object used to throw and fail the whole response. It now uses another language's fields when those exist, and names that language. That path is only reached when English is absent.

## Test

`node --test language-fallback.test.js` — 9 tests, passed December 18, 2026.

The browser check used a local page built from the same fixture, loaded in a shadow root the way the widget injects API HTML. It did not request `br.api.innovation.ca.gov`. The accessibility tree showed the Spanish heading with language `es`, the fires lead with language `en` and the visible name ending in "English", and the CalEITC lead with language `es` and no English note. The fires URL and the CalEITC URL were the fixture URLs.

## Deploy

Merging this repository does not update `https://br.api.innovation.ca.gov` or `https://cdn.innovation.ca.gov/br/cagov-benefits-recs.js`. Those change when the production deploy runs.
