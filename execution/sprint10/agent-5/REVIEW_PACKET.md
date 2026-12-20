# Technical review packet

December 20, 2026. Nothing in this packet has been posted, opened as a pull request, pushed, or sent to a maintainer.

## Upstream

- `cagov/benefits-recommender` main `8f52fc34c33eef6a6e38114a4dc5b1195054953f`, December 18, 2026, 01:11 UTC. MIT. No `CONTRIBUTING` file, issue template, or pull-request template. The readme asks departments to talk to the team before embedding the widget and points developers to an internal engineering note. The pull-request workflow posts a preview URL. It does not run tests.
- `cagov/caldata-engaged-california` main `40fb7b759f0a56c21c1ce8a924c74a2377838a11`, December 18, 2026, 17:50 UTC. MIT. No `CONTRIBUTING` file. Pull-request CI builds dbt against Snowflake and runs pre-commit, including sqlfluff. The two commits since `eb569988` change only `uv.lock`. The label model and the candidate model are unchanged.

## Benefits recommender

The change records the language of the text and URL that the existing fallback already selects. Field selection is still requested translation, then English, then an empty string. A third language is not used. `language` remains the requested language. `rules.js` is unchanged.

Review results:

- API compatibility: existing JSON fields stay. New language fields are additive. Templates still render if those fields are absent.
- Language metadata: `leadLanguage`, `catalystLanguage`, and `urlLanguage` name the catalog record that supplied each field. `contentLanguage` is that shared catalog language, or `mixed` when they differ.
- Valid tags: the API produces a two-letter code, `zh-Hans`, or `zh-Hant`. Only those tags are written as `lang`. `mixed` is not written as a `lang` value.
- Destination language: the catalog language of a URL does not establish the language of the destination page. The HTML does not set `hreflang`.
- Accessible labeling: `lang` is set on the heading, lead, and catalyst. A visible language name appears when the displayed text is not in the requested language. The note sits outside the catalyst anchor, so the accessible link name stays the catalyst text.
- Styling: the note uses the existing text-color variable and the existing type stack. Card layout, colors, and link styling are unchanged.
- Missing translations: English fallback is unchanged. A target with no English object still throws.
- Missing or invalid URLs: an empty URL stays empty. An invalid URL is returned unchanged. Analytics parameters are appended only when the URL parses.
- Analytics: `addAnalytics` is unchanged. The widget click beacon still reads the catalyst anchor text.

Local browser check of a Spanish fixture, including the shadow root: the heading was `lang=es`; the English fires card had `lang=en` and a visible `English` note; the Spanish cards had `lang=es` and no note; no `hreflang` was present; catalyst link names were the catalyst strings. Desktop and a 390-pixel viewport were checked.

### Proposed pull request

Title: Record the language of fallback benefit text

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

### Tests

```
cd benefits-recommender   # clone of main 8f52fc3 with the patch applied
npm run test:language
```

Result: 12 passed, 0 failed. The tests import `src/shared/links.js`, `src/shared/snippets.js`, and `src/shared/templates.js` from the repository layout. `api:test` was not run.

### Diff

```diff
diff --git a/package.json b/package.json
index 0c370a3..cb54b53 100644
--- a/package.json
+++ b/package.json
@@ -5,6 +5,7 @@
   "scripts": {
     "api:start": "npx sandbox",
     "api:test": "node tests/http-test.js",
+    "test:language": "node --test tests/language-fallback.test.js",
     "widget:build": "npm run build --workspace=widget",
     "widget:build:preview": "npm run build:preview --workspace=widget",
     "serve": "node utils/stack-server.js",
diff --git a/src/http/get-benefits/index.js b/src/http/get-benefits/index.js
index adb7c23..7a0ae8c 100644
--- a/src/http/get-benefits/index.js
+++ b/src/http/get-benefits/index.js
@@ -71,8 +71,13 @@ exports.handler = arc.http.async(async (req) => {
 
   const data = {
     header: snippets.header || "Apply for more benefits!",
+    headerLanguage: snippets.header ? snippets.headerLanguage : "en",
     tagline: snippets.tagline || "You might be able to get:",
+    taglineLanguage: snippets.tagline ? snippets.taglineLanguage : "en",
     experimentName: snippets.experimentName || "2023-08-01-resume-tracking",
+    experimentNameLanguage: snippets.experimentName
+      ? snippets.experimentNameLanguage
+      : "en",
     experimentVariation: links.map((link) => link.id).join("-"),
     host: {
       query: hostQuery,
diff --git a/src/shared/links.js b/src/shared/links.js
index 33ca718..79733dc 100644
--- a/src/shared/links.js
+++ b/src/shared/links.js
@@ -39,7 +39,17 @@ const addAnalytics = (linkUrl, analytics, hostDef) => {
  * @property {string} id
  * The id of this target link.
  * @property {string} language
- * The language for this target link.
+ * The language the caller requested. Unchanged from the previous response shape.
+ * @property {string|null} contentLanguage
+ * Catalog language shared by the selected lead, catalyst, and URL, or "mixed"
+ * when those catalog languages differ. This is not a destination-page language.
+ * @property {string|null} leadLanguage
+ * Catalog language of the lead text that was selected.
+ * @property {string|null} catalystLanguage
+ * Catalog language of the catalyst text that was selected.
+ * @property {string|null} urlLanguage
+ * Catalog language of the translation record that supplied the URL.
+ * This does not establish the language of the destination page.
  * @property {string} lead
  * The "lead text" of this target link.
  * @property {string} catalyst
@@ -50,6 +60,33 @@ const addAnalytics = (linkUrl, analytics, hostDef) => {
  * The SVG icon for this target link, as a string.
  */
 
+/**
+ * Record which catalog language supplied a field, using the same
+ * requested-then-English order as the existing fallback.
+ * @param {object|undefined} translation
+ * @param {object} english
+ * @param {string} key
+ * @param {string} requestedLanguage
+ * @returns {string|null}
+ */
+const catalogLanguage = (translation, english, key, requestedLanguage) => {
+  if (translation?.[key]) return requestedLanguage;
+  if (english?.[key]) return "en";
+  return null;
+};
+
+/**
+ * @param {Array<string|null>} languages
+ * @returns {string|null}
+ */
+const summarizeLanguage = (languages) => {
+  const present = languages.filter((entry) => entry);
+  const unique = [...new Set(present)];
+  if (unique.length === 1) return unique[0];
+  if (unique.length === 0) return null;
+  return "mixed";
+};
+
 /**
  * From the list of target definitions, construct link objects for the given language and host.
  * @param {import('./s3.js').Target[]} targets
@@ -79,6 +116,14 @@ exports.assembleLinks = (targets, language, hostDef) => {
     const linkUrl = translation?.url || en.url || "";
     const analytics = translation?.analytics || en.analytics || "";
     const urlWithAnalytics = addAnalytics(linkUrl, analytics, hostDef);
+    const leadLanguage = catalogLanguage(translation, en, "lead", language);
+    const catalystLanguage = catalogLanguage(
+      translation,
+      en,
+      "catalyst",
+      language
+    );
+    const urlLanguage = catalogLanguage(translation, en, "url", language);
 
     return {
       lead,
@@ -86,6 +131,14 @@ exports.assembleLinks = (targets, language, hostDef) => {
       url: urlWithAnalytics,
       graphic,
       language,
+      contentLanguage: summarizeLanguage([
+        leadLanguage,
+        catalystLanguage,
+        urlLanguage,
+      ]),
+      leadLanguage,
+      catalystLanguage,
+      urlLanguage,
       id,
     };
   });
diff --git a/src/shared/snippets.js b/src/shared/snippets.js
index d44ceba..4851866 100644
--- a/src/shared/snippets.js
+++ b/src/shared/snippets.js
@@ -30,18 +30,28 @@ exports.assembleSnippets = (snippetDefs, language, hostDef) => {
     .map((rankedSnippetDef) => rankedSnippetDef.snippetDef);
 
   // Find highest ranked snippet for each placement.
-
-  const header = sortedSnippetDefs.find(
-    (snippetDef) => snippetDef.placement === "header"
-  )?.text;
-
-  const tagline = sortedSnippetDefs.find(
-    (snippetDef) => snippetDef.placement === "tagline"
-  )?.text;
-
-  const experimentName = sortedSnippetDefs.find(
-    (snippetDef) => snippetDef.placement === "experiment_name"
-  )?.text;
-
-  return { header, tagline, experimentName };
+  // Ranking is unchanged. The extra language fields record which snippet was chosen.
+
+  const pick = (placement) => {
+    const snippetDef = sortedSnippetDefs.find(
+      (snippetDef) => snippetDef.placement === placement
+    );
+    return {
+      text: snippetDef?.text,
+      language: snippetDef?.language || null,
+    };
+  };
+
+  const header = pick("header");
+  const tagline = pick("tagline");
+  const experimentName = pick("experiment_name");
+
+  return {
+    header: header.text,
+    headerLanguage: header.language,
+    tagline: tagline.text,
+    taglineLanguage: tagline.language,
+    experimentName: experimentName.text,
+    experimentNameLanguage: experimentName.language,
+  };
 };
diff --git a/src/shared/templates.js b/src/shared/templates.js
index 4421318..211c6e7 100644
--- a/src/shared/templates.js
+++ b/src/shared/templates.js
@@ -109,6 +109,15 @@ ul.link-list li:last-child {
   background: var(--benefits-recs-icon-background, #EDEDEF);
   fill: var(--benefits-recs-icon-fill, #003688);
 }
+
+.language-note {
+  display: inline-block;
+  margin-left: 0.5rem;
+  font-size: 0.875rem;
+  font-weight: 600;
+  line-height: 1.2;
+  color: var(--benefits-recs-text-color, #3B3A48);
+}
 `;
 
 const openIcon = /* html */ `
@@ -118,18 +127,53 @@ const openIcon = /* html */ `
 </svg>
 `;
 
-const defaultLinkHtml = (link) => /* html */ `
+// Emit lang only for tags this API already produces: a two-letter code,
+// zh-Hans, or zh-Hant. "mixed" is a summary value, not a language tag.
+const langAttr = (code) =>
+  typeof code === "string" && /^(?:[a-z]{2}|zh-Hans|zh-Hant)$/.test(code)
+    ? ` lang="${code}"`
+    : "";
+
+const LANGUAGE_NAMES = {
+  en: "English",
+  es: "Español",
+  "zh-Hans": "简体中文",
+  "zh-Hant": "繁體中文",
+};
+
+const languageNote = (fieldLanguage, requestedLanguage) => {
+  if (!fieldLanguage || fieldLanguage === requestedLanguage) return "";
+  const name = LANGUAGE_NAMES[fieldLanguage];
+  if (!name) return "";
+  return `<span class="language-note"${langAttr(fieldLanguage)}>${name}</span>`;
+};
+
+const defaultLinkHtml = (link, requestedLanguage) => {
+  const leadNote = languageNote(link.leadLanguage, requestedLanguage);
+  const catalystNote =
+    link.catalystLanguage && link.catalystLanguage !== link.leadLanguage
+      ? languageNote(link.catalystLanguage, requestedLanguage)
+      : "";
+
+  // Keep the catalyst note outside the anchor so click analytics still
+  // record the catalyst text alone.
+  return /* html */ `
 <li>
   <span class="link-icon" aria-hidden="true">${link.graphic}</span>
-  <span class="lead">${link.lead}</span>
-  <a class="catalyst" href="${link.url}" target="_blank" rel="noopener noreferrer">
+  <span class="lead"${langAttr(link.leadLanguage)}>${link.lead}${leadNote}</span>
+  <a class="catalyst"${langAttr(link.catalystLanguage)} href="${link.url}" target="_blank" rel="noopener noreferrer">
     ${link.catalyst}<span class="open-icon" aria-hidden="true">${openIcon}</span>
-  </a>
+  </a>${catalystNote}
 </li>
 `;
+};
 
 const defaultHtml = (data) => {
-  const linkList = data.links.map((link) => defaultLinkHtml(link)).join("\n");
+  const requestedLanguage = data.language?.selection;
+  const linkList = data.links
+    .map((link) => defaultLinkHtml(link, requestedLanguage))
+    .join("\n");
+  const headerNote = languageNote(data.headerLanguage, requestedLanguage);
 
   return /* html */ `
     <section 
@@ -141,7 +185,7 @@ const defaultHtml = (data) => {
       data-language-query="${data.language.query}"
       data-language-selection="${data.language.selection}"
     >
-      <h2>${data.header}</h2>
+      <h2${langAttr(data.headerLanguage)}>${data.header}${headerNote}</h2>
       <ul class="link-list">
         ${linkList}
       </ul>
diff --git a/tests/language-fallback.test.js b/tests/language-fallback.test.js
new file mode 100644
index 0000000..111ad28
--- /dev/null
+++ b/tests/language-fallback.test.js
@@ -0,0 +1,351 @@
+const test = require("node:test");
+const assert = require("node:assert/strict");
+const { assembleLinks } = require("../src/shared/links");
+const { assembleSnippets } = require("../src/shared/snippets");
+const { generateHtml } = require("../src/shared/templates");
+
+const icon = "taxBook";
+
+const englishCard = {
+  lead: "Help for people affected by the Los Angeles fires",
+  catalyst: "How to get disaster assistance",
+  url: "https://www.ca.gov/lafires/",
+  icon,
+  analytics: "",
+};
+
+const spanishCard = {
+  lead: "Créditos fiscales para trabajadores",
+  catalyst: "Cómo solicitar",
+  url: "https://example.com/eitc-es",
+  icon,
+  analytics: "",
+};
+
+const targets = [
+  {
+    id: "lafires",
+    translations: { en: englishCard },
+  },
+  {
+    id: "eitc",
+    translations: {
+      en: {
+        lead: "Tax credits for working",
+        catalyst: "How to apply",
+        url: "https://example.com/eitc-en",
+        icon,
+        analytics: "",
+      },
+      es: spanishCard,
+    },
+  },
+  {
+    id: "partial",
+    translations: {
+      en: {
+        lead: "English lead",
+        catalyst: "English catalyst",
+        url: "https://example.com/partial-en",
+        icon,
+        analytics: "",
+      },
+      es: {
+        lead: "Texto en español",
+        catalyst: "Llamada en español",
+        icon,
+        analytics: "",
+      },
+    },
+  },
+];
+
+const snippets = [
+  { placement: "header", language: "es", text: "Consulte si es elegible" },
+  { placement: "header", language: "en", text: "Check if you are eligible" },
+  { placement: "tagline", language: "en", text: "You might be able to get:" },
+  {
+    placement: "experiment_name",
+    language: "en",
+    text: "2023-08-01-resume-tracking",
+  },
+];
+
+const htmlData = (links, extras = {}) => ({
+  header: "Consulte si es elegible",
+  headerLanguage: "es",
+  links,
+  experimentName: "2023-08-01-resume-tracking",
+  experimentVariation: "lafires",
+  host: { query: "https://example.ca.gov/page", selection: "null" },
+  language: { query: "es", selection: "es" },
+  ...extras,
+});
+
+test("an English-only card keeps the requested language field and records English content", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const fires = links.find((link) => link.id === "lafires");
+  assert.equal(fires.language, "es");
+  assert.equal(fires.lead, englishCard.lead);
+  assert.equal(fires.catalyst, englishCard.catalyst);
+  assert.equal(fires.url, englishCard.url);
+  assert.equal(fires.leadLanguage, "en");
+  assert.equal(fires.catalystLanguage, "en");
+  assert.equal(fires.urlLanguage, "en");
+  assert.equal(fires.contentLanguage, "en");
+});
+
+test("a translated card keeps the Spanish strings and records Spanish content", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const eitc = links.find((link) => link.id === "eitc");
+  assert.equal(eitc.language, "es");
+  assert.equal(eitc.lead, spanishCard.lead);
+  assert.equal(eitc.url, spanishCard.url);
+  assert.equal(eitc.leadLanguage, "es");
+  assert.equal(eitc.contentLanguage, "es");
+});
+
+test("a missing Spanish URL still falls back to the English catalog URL", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const partial = links.find((link) => link.id === "partial");
+  assert.equal(partial.lead, "Texto en español");
+  assert.equal(partial.catalyst, "Llamada en español");
+  assert.equal(partial.url, "https://example.com/partial-en");
+  assert.equal(partial.leadLanguage, "es");
+  assert.equal(partial.catalystLanguage, "es");
+  assert.equal(partial.urlLanguage, "en");
+  assert.equal(partial.contentLanguage, "mixed");
+});
+
+test("a missing Spanish field falls back to English and does not use a third language", () => {
+  const mixedCatalog = [
+    {
+      id: "third",
+      translations: {
+        en: {
+          lead: "English lead",
+          catalyst: "English catalyst",
+          url: "https://example.com/en",
+          icon,
+        },
+        fr: {
+          lead: "Texte français",
+          catalyst: "Continuer",
+          url: "https://example.com/fr",
+          icon,
+        },
+      },
+    },
+  ];
+  const [link] = assembleLinks(mixedCatalog, "es", undefined);
+  assert.equal(link.lead, "English lead");
+  assert.equal(link.catalyst, "English catalyst");
+  assert.equal(link.url, "https://example.com/en");
+  assert.equal(link.leadLanguage, "en");
+  assert.equal(link.language, "es");
+});
+
+test("a target with no English translation still throws", () => {
+  const spanishOnly = [
+    {
+      id: "solo",
+      translations: {
+        es: {
+          lead: "Solo español",
+          catalyst: "Continuar",
+          url: "https://example.com/solo",
+          icon,
+        },
+      },
+    },
+  ];
+  assert.throws(() => assembleLinks(spanishOnly, "en", undefined));
+});
+
+test("existing link fields stay present for JSON consumers", () => {
+  const [link] = assembleLinks(targets, "es", undefined);
+  for (const key of ["id", "language", "lead", "catalyst", "url", "graphic"]) {
+    assert.equal(Object.hasOwn(link, key), true);
+  }
+  assert.equal(typeof link.graphic, "string");
+  assert.equal(link.graphic.includes("<svg"), true);
+});
+
+test("Google Analytics parameters are still appended, and an invalid URL is returned unchanged", () => {
+  const hostDef = { id: "cdph_wic_elig" };
+  const withAnalytics = [
+    {
+      id: "wic",
+      translations: {
+        en: {
+          lead: "Cash aid",
+          catalyst: "How to get WIC",
+          url: "https://myfamily.wic.ca.gov/Home/HowCanIGetWIC",
+          icon,
+          analytics: "ga",
+        },
+      },
+    },
+  ];
+  const [tracked] = assembleLinks(withAnalytics, "en", hostDef);
+  assert.equal(
+    tracked.url,
+    "https://myfamily.wic.ca.gov/Home/HowCanIGetWIC?utm_source=cdph_wic_elig&utm_medium=referral&utm_campaign=odibr"
+  );
+
+  const invalid = [
+    {
+      id: "bad",
+      translations: {
+        en: {
+          lead: "Lead",
+          catalyst: "Go",
+          url: "not a url",
+          icon,
+          analytics: "ga",
+        },
+      },
+    },
+  ];
+  const [bad] = assembleLinks(invalid, "en", hostDef);
+  assert.equal(bad.url, "not a url");
+  assert.equal(bad.urlLanguage, "en");
+
+  const missingUrl = [
+    {
+      id: "empty",
+      translations: {
+        en: {
+          lead: "Lead",
+          catalyst: "Go",
+          url: "",
+          icon,
+          analytics: "",
+        },
+      },
+    },
+  ];
+  const [empty] = assembleLinks(missingUrl, "es", undefined);
+  assert.equal(empty.url, "");
+  assert.equal(empty.urlLanguage, null);
+});
+
+test("snippet ranking is unchanged, and the chosen snippet language is recorded", () => {
+  const result = assembleSnippets(snippets, "es", undefined);
+  assert.equal(result.header, "Consulte si es elegible");
+  assert.equal(result.headerLanguage, "es");
+  assert.equal(result.tagline, "You might be able to get:");
+  assert.equal(result.taglineLanguage, "en");
+  assert.equal(result.experimentName, "2023-08-01-resume-tracking");
+  assert.equal(result.experimentNameLanguage, "en");
+});
+
+test("HTML marks fallback English text and does not claim a destination language", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const html = generateHtml(htmlData(links), undefined);
+  assert.match(html, /<h2 lang="es">Consulte si es elegible<\/h2>/);
+  assert.match(
+    html,
+    /<span class="lead" lang="en">Help for people affected by the Los Angeles fires<span class="language-note" lang="en">English<\/span><\/span>/
+  );
+  assert.match(
+    html,
+    /<a class="catalyst" lang="en" href="https:\/\/www.ca.gov\/lafires\/"/
+  );
+  assert.match(
+    html,
+    /<span class="lead" lang="es">Créditos fiscales para trabajadores<\/span>/
+  );
+  assert.equal(html.includes("hreflang="), false);
+  assert.equal(html.includes('lang="mixed"'), false);
+  assert.equal(html.includes('lang="en" href="https://example.com/partial-en"'), false);
+});
+
+test("the catalyst anchor text stays free of the language note", () => {
+  const links = assembleLinks(targets, "es", undefined);
+  const html = generateHtml(htmlData(links), undefined);
+  const anchors = [...html.matchAll(/<a class="catalyst"[\s\S]*?<\/a>/g)].map(
+    (match) => match[0]
+  );
+  assert.equal(anchors.length, 3);
+  for (const anchor of anchors) {
+    assert.equal(anchor.includes("language-note"), false);
+    assert.equal(anchor.includes("English"), false);
+  }
+  assert.match(
+    html,
+    /Cómo solicitar<span class="open-icon" aria-hidden="true">/
+  );
+});
+
+test("zh-Hans is a valid lang value, and an unknown tag is omitted", () => {
+  const chinese = [
+    {
+      id: "zh",
+      translations: {
+        en: englishCard,
+        "zh-Hans": {
+          lead: "火灾援助",
+          catalyst: "如何申请",
+          url: "https://example.com/zh",
+          icon,
+        },
+      },
+    },
+  ];
+  const links = assembleLinks(chinese, "zh-Hans", undefined);
+  assert.equal(links[0].leadLanguage, "zh-Hans");
+  const html = generateHtml(
+    htmlData(links, {
+      header: "查看资格",
+      headerLanguage: "zh-Hans",
+      language: { query: "zh-Hans", selection: "zh-Hans" },
+    }),
+    undefined
+  );
+  assert.match(html, /<h2 lang="zh-Hans">查看资格<\/h2>/);
+  assert.match(html, /<span class="lead" lang="zh-Hans">火灾援助<\/span>/);
+
+  const unknown = generateHtml(
+    htmlData(
+      [
+        {
+          ...links[0],
+          leadLanguage: "not a tag",
+          catalystLanguage: "not a tag",
+          language: "es",
+        },
+      ],
+      { header: "查看资格", headerLanguage: "not a tag" }
+    ),
+    undefined
+  );
+  assert.equal(unknown.includes('lang="not a tag"'), false);
+  assert.match(unknown, /<h2>查看资格<\/h2>/);
+});
+
+test("templates still render when the new language fields are absent", () => {
+  const html = generateHtml(
+    {
+      header: "Check if you are eligible",
+      links: [
+        {
+          id: "lafires",
+          language: "en",
+          lead: englishCard.lead,
+          catalyst: englishCard.catalyst,
+          url: englishCard.url,
+          graphic: "",
+        },
+      ],
+      experimentName: "2023-08-01-resume-tracking",
+      experimentVariation: "lafires",
+      host: { query: "https://example.ca.gov/page", selection: "null" },
+      language: { query: "en", selection: "en" },
+    },
+    undefined
+  );
+  assert.match(html, /<h2>Check if you are eligible<\/h2>/);
+  assert.match(html, /<span class="lead">Help for people affected by the Los Angeles fires<\/span>/);
+  assert.equal(html.includes('class="language-note"'), false);
+});
```

## Engaged California

The full trace remains in `engaged-california/ANALYSIS.md`. The population-policy drafts are retained locally and are not offered for merge.

The label vocabulary and the JSON extractor can be changed without deciding who belongs in the candidate population. The candidate filter is unchanged. A later successful parse of a previously null label would be kept by the existing filter. That is a consequence of recovering a label.

Case-folding `POS` in the candidate mapper was left out. That change would keep respondents the current filter drops.

### Proposed issue

# Confirm the candidate rule when an AI label is missing

This issue has not been posted.

Repository: `cagov/caldata-engaged-california`  
Main: `40fb7b759f0a56c21c1ce8a924c74a2377838a11`

This asks which population the candidate table should use. It does not claim that a published chart or a selection outcome is wrong. No warehouse query was run.

## Source

`transform/models/intermediate/go_vocal/int_govocal_sortition_candidates.sql`

The label join maps only the exact strings `pro`, `anti`, and `neutral`. Then:

```sql
-- add ai lables, with filtering to ensure any unexpected label values are converted to 'mix'
add_ai_labels as (
    select
        g.*,
        coalesce(ai.ai_response_label, 'mix') as ai_response_label
    from group_categorize as g
    left join ai_response_label as ai
        on g.survey_respondent_id = ai.survey_respondent_id
    where ai.ai_response_label in ('pos', 'neg', 'mix')
),
```

`int_govocal_sortition_targets` counts age, gender, race and ethnicity, region, field of work, and `ai_response_label` from those same rows.

## Filter behavior

The left join plus that `where` keeps a respondent only when the mapped label is `pos`, `neg`, or `mix`. A missing label row, a null label, or any other string removes the person from the candidate table. The `coalesce` to `mix` does not run for those rows.

## Synthetic example

Three constructed respondents pass the eligibility predicates:

| id | age | label after the synonym map |
| --- | --- | --- |
| A | 18-24 | `pos` |
| B | 45-64 | null |
| C | 45-64 | `unclear` |

The current filter keeps A only. The age 18-24 count is 1. The age 45-64 count is 0. The missing label and the invalid label also remove B and C from the demographic counts.

## Comment and code

The comment says unexpected label values are converted to `mix`. The `where` removes those rows instead.

## Mixed

The classification prompt defines `mix` as ambivalence, no clear directional stance, or views in both directions, including a positive outlook only if government can oversee AI. A missing or unparsed label is not that definition.

## Question

For a respondent who otherwise meets the candidate predicates, and whose label is missing, null, or outside `pos` / `neg` / `mix` after the synonym map, should that person remain in the candidate table used for the demographic counts?

### Proposed label-model pull request

# Candidate pull request draft

This pull request has not been opened. It does not change the sortition candidate filter.

**Title:** Align AI label vocabulary and parse JSON that contains braces

**Base:** `cagov/caldata-engaged-california` main `40fb7b759f0a56c21c1ce8a924c74a2377838a11`

## Body

### Summary

- Use `pos`, `neg`, and `mix` in the classification prompt headings and JSON schema, matching the exemplar seed and the column description.
- Parse the Cortex message with `TRY_PARSE_JSON`, and fall back to the first JSON object in the message. A rationale may contain `}`.
- Leave `int_govocal_sortition_candidates.sql` unchanged.

### Why this can be reviewed separately

The candidate filter already maps `pro`, `anti`, and `neutral`, and already drops any other value, including null. This change does not decide whether an unlabeled respondent belongs in the candidate table.

The label model is incremental. A prompt edit does not relabel a respondent who already has a label. A null label is retried on the next run. If a previously failed parse then succeeds, the existing candidate filter will keep that respondent. That is a consequence of recovering a label, not a new population rule.

### Tests

```
python3 tests/test_label_contract.py
```

7 tests passed locally. They read the SQL and use a Python stand-in for the parse order. They do not run Snowflake, Cortex, or dbt. The repository CI builds dbt models and does not run this Python file.

### Limitations

The new extractor was not executed in Snowflake. Existing stored labels are unchanged until a row is classified again.

### Tests

```
python3 tests/test_label_contract.py
```

Result: 7 passed. The tests read the patched SQL and use a Python stand-in for the parse order. Snowflake, Cortex, dbt, and sqlfluff were not run.

### Diff

```diff
diff --git a/transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql b/transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql
index a1efe7c..b23c24a 100644
--- a/transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql
+++ b/transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql
@@ -69,19 +69,19 @@ classified AS (
                             || 'position and attitude toward AI as a technology —'
                             || 'not the emotional tone of their writing.'
 
-                            || 'POS: The respondent views AI as broadly beneficial or more'
+                            || 'pos: The respondent views AI as broadly beneficial or more'
                             || 'beneficial than harmful and supports'
                             || 'its development, adoption, or expansion. They may also desire'
                             || 'less or light government regulation'
                             || 'of AI, or greater public investment in AI development.'
 
-                            || 'NEG: The respondent views AI as broadly harmful or more harmful'
+                            || 'neg: The respondent views AI as broadly harmful or more harmful'
                             || 'than good and opposes its development'
                             || 'adoption, or expansion. They may also desire greater government'
                             || 'regulation of AI, or divestment from'
                             || 'and restrictions on AI development.'
 
-                            || 'MIX: The respondent is ambivalent, does not express a clear'
+                            || 'mix: The respondent is ambivalent, does not express a clear'
                             || 'directional stance, or expresses'
                             || 'views that are both strongly pro- or strongly anti-. They may have'
                             || 'mixed or uncertain feelings about'
@@ -89,7 +89,7 @@ classified AS (
                             || 'a positive outlook if the government can satisfactorily oversee it.'
 
                             || 'Respond with JSON only, no markdown:'
-                            || '{"label": "pro|anti|neutral", "rationale": "one sentence"}'
+                            || '{"label": "pos|neg|mix", "rationale": "one sentence"}'
                             || 'EXAMPLES (use these as calibration references): '
                             || e.exemplar_block
                         ),
@@ -114,10 +114,18 @@ classified AS (
 parsed AS (
     SELECT
         survey_respondent_id,
-        TRY_PARSE_JSON(
-            REGEXP_SUBSTR(
-                ai_response_raw:choices[0]:messages::VARCHAR,
-                '\\{[^}]+\\}'
+        -- Parse the Cortex message itself so a rationale may contain '}'.
+        -- Fall back to the first JSON object if the message has surrounding text.
+        -- A failed parse stays null. This model does not decide candidate membership.
+        COALESCE(
+            TRY_PARSE_JSON(
+                ai_response_raw:choices[0]:messages::VARCHAR
+            ),
+            TRY_PARSE_JSON(
+                REGEXP_SUBSTR(
+                    ai_response_raw:choices[0]:messages::VARCHAR,
+                    '\\{.*\\}'
+                )
             )
         ) AS ai_response_json
     FROM classified
diff --git a/tests/test_label_contract.py b/tests/test_label_contract.py
new file mode 100644
index 0000000..a0dd120
--- /dev/null
+++ b/tests/test_label_contract.py
@@ -0,0 +1,100 @@
+"""Local checks for the label-model contract.
+
+These tests read the SQL in this repository. They do not run Snowflake, Cortex,
+or dbt. The extractor cases are a Python stand-in for the parse order in
+int_govocal_ai_response_label.sql. They are not a warehouse result.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+import unittest
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[1]
+LABEL_SQL = (
+    ROOT
+    / "transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql"
+).read_text()
+CANDIDATE_SQL = (
+    ROOT
+    / "transform/models/intermediate/go_vocal/int_govocal_sortition_candidates.sql"
+).read_text()
+
+
+def current_extract(message: str):
+    match = re.search(r"\{[^}]+\}", message)
+    if not match:
+        return None
+    try:
+        return json.loads(match.group(0))
+    except json.JSONDecodeError:
+        return None
+
+
+def proposed_extract(message: str):
+    try:
+        parsed = json.loads(message)
+        if isinstance(parsed, dict):
+            return parsed
+    except json.JSONDecodeError:
+        pass
+    match = re.search(r"\{.*\}", message)
+    if not match:
+        return None
+    try:
+        parsed = json.loads(match.group(0))
+    except json.JSONDecodeError:
+        return None
+    return parsed if isinstance(parsed, dict) else None
+
+
+class LabelContractTest(unittest.TestCase):
+    def test_prompt_schema_uses_documented_vocabulary(self):
+        self.assertIn('{"label": "pos|neg|mix", "rationale": "one sentence"}', LABEL_SQL)
+        self.assertNotIn("pro|anti|neutral", LABEL_SQL)
+        self.assertIn("|| 'pos: The respondent views AI", LABEL_SQL)
+        self.assertIn("|| 'neg: The respondent views AI", LABEL_SQL)
+        self.assertIn("|| 'mix: The respondent is ambivalent", LABEL_SQL)
+        self.assertNotIn("|| 'POS:", LABEL_SQL)
+        self.assertNotIn("|| 'NEG:", LABEL_SQL)
+        self.assertNotIn("|| 'MIX:", LABEL_SQL)
+
+    def test_extractor_no_longer_stops_at_the_first_closing_brace(self):
+        self.assertNotIn(r"\{[^}]+\}", LABEL_SQL)
+        self.assertIn("TRY_PARSE_JSON(", LABEL_SQL)
+        self.assertIn(r"\\{.*\\}", LABEL_SQL)
+
+    def test_candidate_population_rule_is_unchanged(self):
+        self.assertIn("where ai.ai_response_label in ('pos', 'neg', 'mix')", CANDIDATE_SQL)
+        self.assertIn("coalesce(ai.ai_response_label, 'mix') as ai_response_label", CANDIDATE_SQL)
+        self.assertIn("when 'neutral' then 'mix'", CANDIDATE_SQL)
+        self.assertIn("when 'pro' then 'pos'", CANDIDATE_SQL)
+        self.assertIn("when 'anti' then 'neg'", CANDIDATE_SQL)
+
+    def test_current_extractor_fails_when_rationale_contains_a_brace(self):
+        message = (
+            '{"label": "pos", "rationale": "Supports AI if oversight } is required."}'
+        )
+        self.assertIsNone(current_extract(message))
+        parsed = proposed_extract(message)
+        self.assertEqual(parsed["label"], "pos")
+        self.assertIn("}", parsed["rationale"])
+
+    def test_proposed_extractor_reads_a_plain_json_message(self):
+        message = '{"label": "mix", "rationale": "Ambivalent about expansion."}'
+        self.assertEqual(current_extract(message)["label"], "mix")
+        self.assertEqual(proposed_extract(message)["label"], "mix")
+
+    def test_proposed_extractor_recovers_json_surrounded_by_text(self):
+        message = 'Result: {"label": "neg", "rationale": "Opposes expansion."}'
+        self.assertEqual(proposed_extract(message)["label"], "neg")
+
+    def test_failed_parse_stays_empty(self):
+        self.assertIsNone(proposed_extract("no json here"))
+        self.assertIsNone(current_extract("no json here"))
+
+
+if __name__ == "__main__":
+    unittest.main()
```

## Limitations

- The benefits production API was not called again for this revision. The December 17 observation remains the last live check.
- Catalog language is taken from the translation key. The destination page language was not fetched.
- The existing benefits HTTP test was not run. It depends on the Architect sandbox and remote definitions, and the checked-in assertions do not match the current response shape.
- No warehouse count was taken for Engaged California. The synthetic rows are constructed.
- The label-model patch was not executed in Snowflake. Existing stored labels stay in place until a row is classified again.
- Acceptance by either maintainer team is not established. Neither repository shows an outside contribution path beyond the public license.
