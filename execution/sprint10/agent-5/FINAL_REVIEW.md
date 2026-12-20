# Final technical review

December 20, 2026. Nothing in this file has been published, pushed, forked, opened as an issue or pull request, or sent to a maintainer.

## Latest upstream commits

- `cagov/benefits-recommender` main `8f52fc34c33eef6a6e38114a4dc5b1195054953f`, December 18, 2026, 01:11 UTC. Merge of pull request 32, "Update semver for GHSA-rfgr-cjwv-66j6".
- `cagov/caldata-engaged-california` main `40fb7b759f0a56c21c1ce8a924c74a2377838a11`, December 18, 2026, 17:50 UTC. Merge of pull request 258, "Bump versions".

## Contribution policies and AI-use restrictions

Checked December 20, 2026.

- Both repositories are MIT licensed.
- Neither repository has a `CONTRIBUTING` file, code of conduct, issue template, or pull-request template.
- The benefits-recommender README asks departments to talk to the team before embedding the widget and points developers to an internal engineering note. It does not describe an outside contribution process.
- The engaged-california README describes the repository as a transparency record of the analytics methods. It does not describe an outside contribution process.
- No organization-wide `cagov/.github` contribution or AI-use policy was found. The GitHub community profile for each repository reports no contributing file.
- No AI-use restriction was found in either repository. A separate archived CalData repository, `cagov/caldata-legislation-tracker`, tells authors not to let coding assistants invent SQL comments. That note is not part of these two repositories.
- Benefits pull-request CI posts a preview URL and does not run tests. Engaged California pull-request CI builds dbt against Snowflake and runs pre-commit, including sqlfluff.

## Duplication checks

Checked December 20, 2026.

Benefits recommender:

- Open issues: none.
- Open pull requests: none.
- Closed and merged pull requests are dependency, build, icon, language-code parsing, and widget changes. None record the language of fallback card text.
- Issue and pull-request search for `language`, `fallback`, `translation`, and `lang` returned no matching items.

Engaged California:

- Open issues: 180, 100, and 15.
- Issue 180, "clean up ai label code by referencing a further downstream mart", asks two copies of a published-respondent filter to reference `govocal_ai_survey_respondents`. It does not ask whether a missing stance label should remove a candidate from demographic counts.
- Issue 100 is Python linting in pre-commit. Issue 15 is geospatial seeds.
- Open pull request 198 is Streamlit evaluation metrics. It does not change the label prompt, the JSON extractor, or the candidate filter.
- Search for `sortition`, `ai_response_label`, `stance`, and `mix` returned no issue or pull request about the candidate `where` clause.

## Hold list

Hold these items. They are not proposed for submission.

1. **JSON parser patch — HOLD.** Direct `TRY_PARSE_JSON` on `choices[0]:messages` is the documented parse for a string that is already valid JSON. Snowflake documents no code-fence stripping for `TRY_PARSE_JSON` or `PARSE_JSON`. The current extractor is `REGEXP_SUBSTR(..., '\\{[^}]+\\}')`. A greedy `'\\{.*\\}'` fallback does not reliably extract the first JSON object. Python `json.loads` does not establish Snowflake `TRY_PARSE_JSON` or `REGEXP_SUBSTR` behavior. No warehouse query was run. The parser change is not submitted.
2. **Candidate population change — HOLD.** `int_govocal_sortition_candidates.sql` is unchanged. The intended rule for a missing or invalid label is a maintainer decision.
3. **Case-folding `POS` / `NEG` / `MIX` in downstream maps — HOLD.** That would keep rows the current candidate filter drops.

## Proposed submissions

1. Benefits recommender pull request: record the language of fallback text.
2. Engaged California issue: missing or invalid stance labels remove candidates from demographic counts.
3. Engaged California pull request: use `pos`, `neg`, and `mix` in the label prompt.

---

## 1. Benefits recommender pull request

**Status:** proposed. Not opened.

**Title:** Record the language of fallback benefit text

**Body:**

```
assembleLinks uses the requested translation, then English, and stores the requested language on the link. The HTML has no lang attribute, so an English fallback card on a Spanish page is marked as Spanish.

This keeps the same lead, catalyst, URL, icon, and English fallback. It does not use a third language. language remains the requested language. The patch adds the catalog language of the selected lead, catalyst, and URL, sets lang on the heading and displayed text, and shows the language name when that text is not in the requested language. hreflang is not set.

Existing JSON fields are unchanged. Click events still record the catalyst text. Templates still render if the new fields are absent.

npm run test:language
```

### Verification

Widget build:

```
npm run widget:build
```

Result: esbuild wrote `widget/dist/cagov-benefits-recs.js`, 2.2kb. The widget source was not modified. `dist` is gitignored.

Repository tests:

```
npm run test:language
```

Result: 13 passed, 0 failed.

```
TAP version 13
ok 1 - an English-only card keeps the requested language field and records English content
ok 2 - a translated card keeps the Spanish strings and records Spanish content
ok 3 - a missing Spanish URL still falls back to the English catalog URL
ok 4 - a missing Spanish field falls back to English and does not use a third language
ok 5 - a missing Spanish lead or catalyst still falls back to the English field
ok 6 - a target with no English translation still throws
ok 7 - existing link fields stay present for JSON consumers
ok 8 - Google Analytics parameters are still appended, and an invalid URL is returned unchanged
ok 9 - snippet ranking is unchanged, and the chosen snippet language is recorded
ok 10 - HTML marks fallback English text and does not claim a destination language
ok 11 - the catalyst anchor text stays free of the language note
ok 12 - zh-Hans is a valid lang value, and an unknown tag is omitted
ok 13 - templates still render when the new language fields are absent
# tests 13
# pass 13
# fail 0
```

`api:test` was not run.

Browser check of a local Spanish fixture, including the shadow root, on desktop and at 390px:

- Heading `lang=es`.
- English fires lead `lang=en`, with visible `English` note, `display: inline-block`, `margin-left: 8px`.
- English catalyst link `lang=en`, accessible name and `innerText` `How to get disaster assistance`.
- Spanish card lead and link `lang=es`, no language note.
- No `hreflang`.

### Complete diff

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
index 0000000..49fb5e6
--- /dev/null
+++ b/tests/language-fallback.test.js
@@ -0,0 +1,404 @@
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
+test("a missing Spanish lead or catalyst still falls back to the English field", () => {
+  const [lead] = assembleLinks(
+    [
+      {
+        id: "nolead",
+        translations: {
+          en: {
+            lead: "English lead",
+            catalyst: "Go",
+            url: "https://example.com/en",
+            icon,
+          },
+          es: { catalyst: "Ir", url: "https://example.com/es", icon },
+        },
+      },
+    ],
+    "es",
+    undefined
+  );
+  assert.equal(lead.lead, "English lead");
+  assert.equal(lead.leadLanguage, "en");
+  assert.equal(lead.catalyst, "Ir");
+  assert.equal(lead.url, "https://example.com/es");
+
+  const [catalyst] = assembleLinks(
+    [
+      {
+        id: "nocat",
+        translations: {
+          en: {
+            lead: "English lead",
+            catalyst: "English go",
+            url: "https://example.com/en",
+            icon,
+          },
+          es: { lead: "Texto", url: "https://example.com/es", icon },
+        },
+      },
+    ],
+    "es",
+    undefined
+  );
+  assert.equal(catalyst.catalyst, "English go");
+  assert.equal(catalyst.catalystLanguage, "en");
+  const html = generateHtml(htmlData([catalyst]), undefined);
+  assert.match(html, /<a class="catalyst" lang="en"/);
+  assert.match(html, /English go<span class="open-icon"/);
+  assert.match(
+    html,
+    /<\/a><span class="language-note" lang="en">English<\/span>/
+  );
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

### Complete test file

`tests/language-fallback.test.js`

```javascript
const test = require("node:test");
const assert = require("node:assert/strict");
const { assembleLinks } = require("../src/shared/links");
const { assembleSnippets } = require("../src/shared/snippets");
const { generateHtml } = require("../src/shared/templates");

const icon = "taxBook";

const englishCard = {
  lead: "Help for people affected by the Los Angeles fires",
  catalyst: "How to get disaster assistance",
  url: "https://www.ca.gov/lafires/",
  icon,
  analytics: "",
};

const spanishCard = {
  lead: "Créditos fiscales para trabajadores",
  catalyst: "Cómo solicitar",
  url: "https://example.com/eitc-es",
  icon,
  analytics: "",
};

const targets = [
  {
    id: "lafires",
    translations: { en: englishCard },
  },
  {
    id: "eitc",
    translations: {
      en: {
        lead: "Tax credits for working",
        catalyst: "How to apply",
        url: "https://example.com/eitc-en",
        icon,
        analytics: "",
      },
      es: spanishCard,
    },
  },
  {
    id: "partial",
    translations: {
      en: {
        lead: "English lead",
        catalyst: "English catalyst",
        url: "https://example.com/partial-en",
        icon,
        analytics: "",
      },
      es: {
        lead: "Texto en español",
        catalyst: "Llamada en español",
        icon,
        analytics: "",
      },
    },
  },
];

const snippets = [
  { placement: "header", language: "es", text: "Consulte si es elegible" },
  { placement: "header", language: "en", text: "Check if you are eligible" },
  { placement: "tagline", language: "en", text: "You might be able to get:" },
  {
    placement: "experiment_name",
    language: "en",
    text: "2023-08-01-resume-tracking",
  },
];

const htmlData = (links, extras = {}) => ({
  header: "Consulte si es elegible",
  headerLanguage: "es",
  links,
  experimentName: "2023-08-01-resume-tracking",
  experimentVariation: "lafires",
  host: { query: "https://example.ca.gov/page", selection: "null" },
  language: { query: "es", selection: "es" },
  ...extras,
});

test("an English-only card keeps the requested language field and records English content", () => {
  const links = assembleLinks(targets, "es", undefined);
  const fires = links.find((link) => link.id === "lafires");
  assert.equal(fires.language, "es");
  assert.equal(fires.lead, englishCard.lead);
  assert.equal(fires.catalyst, englishCard.catalyst);
  assert.equal(fires.url, englishCard.url);
  assert.equal(fires.leadLanguage, "en");
  assert.equal(fires.catalystLanguage, "en");
  assert.equal(fires.urlLanguage, "en");
  assert.equal(fires.contentLanguage, "en");
});

test("a translated card keeps the Spanish strings and records Spanish content", () => {
  const links = assembleLinks(targets, "es", undefined);
  const eitc = links.find((link) => link.id === "eitc");
  assert.equal(eitc.language, "es");
  assert.equal(eitc.lead, spanishCard.lead);
  assert.equal(eitc.url, spanishCard.url);
  assert.equal(eitc.leadLanguage, "es");
  assert.equal(eitc.contentLanguage, "es");
});

test("a missing Spanish URL still falls back to the English catalog URL", () => {
  const links = assembleLinks(targets, "es", undefined);
  const partial = links.find((link) => link.id === "partial");
  assert.equal(partial.lead, "Texto en español");
  assert.equal(partial.catalyst, "Llamada en español");
  assert.equal(partial.url, "https://example.com/partial-en");
  assert.equal(partial.leadLanguage, "es");
  assert.equal(partial.catalystLanguage, "es");
  assert.equal(partial.urlLanguage, "en");
  assert.equal(partial.contentLanguage, "mixed");
});

test("a missing Spanish field falls back to English and does not use a third language", () => {
  const mixedCatalog = [
    {
      id: "third",
      translations: {
        en: {
          lead: "English lead",
          catalyst: "English catalyst",
          url: "https://example.com/en",
          icon,
        },
        fr: {
          lead: "Texte français",
          catalyst: "Continuer",
          url: "https://example.com/fr",
          icon,
        },
      },
    },
  ];
  const [link] = assembleLinks(mixedCatalog, "es", undefined);
  assert.equal(link.lead, "English lead");
  assert.equal(link.catalyst, "English catalyst");
  assert.equal(link.url, "https://example.com/en");
  assert.equal(link.leadLanguage, "en");
  assert.equal(link.language, "es");
});

test("a missing Spanish lead or catalyst still falls back to the English field", () => {
  const [lead] = assembleLinks(
    [
      {
        id: "nolead",
        translations: {
          en: {
            lead: "English lead",
            catalyst: "Go",
            url: "https://example.com/en",
            icon,
          },
          es: { catalyst: "Ir", url: "https://example.com/es", icon },
        },
      },
    ],
    "es",
    undefined
  );
  assert.equal(lead.lead, "English lead");
  assert.equal(lead.leadLanguage, "en");
  assert.equal(lead.catalyst, "Ir");
  assert.equal(lead.url, "https://example.com/es");

  const [catalyst] = assembleLinks(
    [
      {
        id: "nocat",
        translations: {
          en: {
            lead: "English lead",
            catalyst: "English go",
            url: "https://example.com/en",
            icon,
          },
          es: { lead: "Texto", url: "https://example.com/es", icon },
        },
      },
    ],
    "es",
    undefined
  );
  assert.equal(catalyst.catalyst, "English go");
  assert.equal(catalyst.catalystLanguage, "en");
  const html = generateHtml(htmlData([catalyst]), undefined);
  assert.match(html, /<a class="catalyst" lang="en"/);
  assert.match(html, /English go<span class="open-icon"/);
  assert.match(
    html,
    /<\/a><span class="language-note" lang="en">English<\/span>/
  );
});

test("a target with no English translation still throws", () => {
  const spanishOnly = [
    {
      id: "solo",
      translations: {
        es: {
          lead: "Solo español",
          catalyst: "Continuar",
          url: "https://example.com/solo",
          icon,
        },
      },
    },
  ];
  assert.throws(() => assembleLinks(spanishOnly, "en", undefined));
});

test("existing link fields stay present for JSON consumers", () => {
  const [link] = assembleLinks(targets, "es", undefined);
  for (const key of ["id", "language", "lead", "catalyst", "url", "graphic"]) {
    assert.equal(Object.hasOwn(link, key), true);
  }
  assert.equal(typeof link.graphic, "string");
  assert.equal(link.graphic.includes("<svg"), true);
});

test("Google Analytics parameters are still appended, and an invalid URL is returned unchanged", () => {
  const hostDef = { id: "cdph_wic_elig" };
  const withAnalytics = [
    {
      id: "wic",
      translations: {
        en: {
          lead: "Cash aid",
          catalyst: "How to get WIC",
          url: "https://myfamily.wic.ca.gov/Home/HowCanIGetWIC",
          icon,
          analytics: "ga",
        },
      },
    },
  ];
  const [tracked] = assembleLinks(withAnalytics, "en", hostDef);
  assert.equal(
    tracked.url,
    "https://myfamily.wic.ca.gov/Home/HowCanIGetWIC?utm_source=cdph_wic_elig&utm_medium=referral&utm_campaign=odibr"
  );

  const invalid = [
    {
      id: "bad",
      translations: {
        en: {
          lead: "Lead",
          catalyst: "Go",
          url: "not a url",
          icon,
          analytics: "ga",
        },
      },
    },
  ];
  const [bad] = assembleLinks(invalid, "en", hostDef);
  assert.equal(bad.url, "not a url");
  assert.equal(bad.urlLanguage, "en");

  const missingUrl = [
    {
      id: "empty",
      translations: {
        en: {
          lead: "Lead",
          catalyst: "Go",
          url: "",
          icon,
          analytics: "",
        },
      },
    },
  ];
  const [empty] = assembleLinks(missingUrl, "es", undefined);
  assert.equal(empty.url, "");
  assert.equal(empty.urlLanguage, null);
});

test("snippet ranking is unchanged, and the chosen snippet language is recorded", () => {
  const result = assembleSnippets(snippets, "es", undefined);
  assert.equal(result.header, "Consulte si es elegible");
  assert.equal(result.headerLanguage, "es");
  assert.equal(result.tagline, "You might be able to get:");
  assert.equal(result.taglineLanguage, "en");
  assert.equal(result.experimentName, "2023-08-01-resume-tracking");
  assert.equal(result.experimentNameLanguage, "en");
});

test("HTML marks fallback English text and does not claim a destination language", () => {
  const links = assembleLinks(targets, "es", undefined);
  const html = generateHtml(htmlData(links), undefined);
  assert.match(html, /<h2 lang="es">Consulte si es elegible<\/h2>/);
  assert.match(
    html,
    /<span class="lead" lang="en">Help for people affected by the Los Angeles fires<span class="language-note" lang="en">English<\/span><\/span>/
  );
  assert.match(
    html,
    /<a class="catalyst" lang="en" href="https:\/\/www.ca.gov\/lafires\/"/
  );
  assert.match(
    html,
    /<span class="lead" lang="es">Créditos fiscales para trabajadores<\/span>/
  );
  assert.equal(html.includes("hreflang="), false);
  assert.equal(html.includes('lang="mixed"'), false);
  assert.equal(html.includes('lang="en" href="https://example.com/partial-en"'), false);
});

test("the catalyst anchor text stays free of the language note", () => {
  const links = assembleLinks(targets, "es", undefined);
  const html = generateHtml(htmlData(links), undefined);
  const anchors = [...html.matchAll(/<a class="catalyst"[\s\S]*?<\/a>/g)].map(
    (match) => match[0]
  );
  assert.equal(anchors.length, 3);
  for (const anchor of anchors) {
    assert.equal(anchor.includes("language-note"), false);
    assert.equal(anchor.includes("English"), false);
  }
  assert.match(
    html,
    /Cómo solicitar<span class="open-icon" aria-hidden="true">/
  );
});

test("zh-Hans is a valid lang value, and an unknown tag is omitted", () => {
  const chinese = [
    {
      id: "zh",
      translations: {
        en: englishCard,
        "zh-Hans": {
          lead: "火灾援助",
          catalyst: "如何申请",
          url: "https://example.com/zh",
          icon,
        },
      },
    },
  ];
  const links = assembleLinks(chinese, "zh-Hans", undefined);
  assert.equal(links[0].leadLanguage, "zh-Hans");
  const html = generateHtml(
    htmlData(links, {
      header: "查看资格",
      headerLanguage: "zh-Hans",
      language: { query: "zh-Hans", selection: "zh-Hans" },
    }),
    undefined
  );
  assert.match(html, /<h2 lang="zh-Hans">查看资格<\/h2>/);
  assert.match(html, /<span class="lead" lang="zh-Hans">火灾援助<\/span>/);

  const unknown = generateHtml(
    htmlData(
      [
        {
          ...links[0],
          leadLanguage: "not a tag",
          catalystLanguage: "not a tag",
          language: "es",
        },
      ],
      { header: "查看资格", headerLanguage: "not a tag" }
    ),
    undefined
  );
  assert.equal(unknown.includes('lang="not a tag"'), false);
  assert.match(unknown, /<h2>查看资格<\/h2>/);
});

test("templates still render when the new language fields are absent", () => {
  const html = generateHtml(
    {
      header: "Check if you are eligible",
      links: [
        {
          id: "lafires",
          language: "en",
          lead: englishCard.lead,
          catalyst: englishCard.catalyst,
          url: englishCard.url,
          graphic: "",
        },
      ],
      experimentName: "2023-08-01-resume-tracking",
      experimentVariation: "lafires",
      host: { query: "https://example.ca.gov/page", selection: "null" },
      language: { query: "en", selection: "en" },
    },
    undefined
  );
  assert.match(html, /<h2>Check if you are eligible<\/h2>/);
  assert.match(html, /<span class="lead">Help for people affected by the Los Angeles fires<\/span>/);
  assert.equal(html.includes('class="language-note"'), false);
});
```

---

## 2. Engaged California issue

**Status:** proposed. Not opened.

**Title:** Missing AI labels drop sortition candidates from demographic counts

**Body:**

```
int_govocal_sortition_candidates maps only the exact labels pro, anti, and neutral, then keeps a row only when the mapped label is pos, neg, or mix:

    left join ai_response_label as ai
        on g.survey_respondent_id = ai.survey_respondent_id
    where ai.ai_response_label in ('pos', 'neg', 'mix')

The comment above that block says unexpected labels are converted to mix. The where clause removes those rows. The coalesce to mix does not run for them.

int_govocal_sortition_targets counts age, gender, race and ethnicity, region, field of work, and ai_response_label from the remaining rows.

Synthetic example, eligibility predicates already applied:

- A, age 18-24, label pos
- B, age 45-64, label null
- C, age 45-64, label unclear

The current filter keeps A only. Age 18-24 count is 1. Age 45-64 count is 0. The null label and the invalid label also remove B and C from the demographic counts.

The prompt defines mix as ambivalence, no clear direction, or views in both directions, including support that depends on oversight. A missing or unparsed label is not that definition.

No warehouse query was run. This is not a claim about published counts.

Question: if a respondent otherwise meets the candidate predicates, and the label is missing, null, or outside pos/neg/mix after the synonym map, should that person remain in the candidate table used for the demographic counts?
```

---

## 3. Engaged California vocabulary pull request

**Status:** proposed. Not opened. Independent of the held parser change.

**Title:** Use pos, neg, and mix in the AI label prompt

**Body:**

```
int_govocal_ai_response_label asks the model for pro|anti|neutral. The exemplar seed, the column description, and notebooks/ai_impact_survey/sentiment_analysis.ipynb use pos|neg|mix.

This changes only those prompt strings. The JSON extractor and int_govocal_sortition_candidates are unchanged.

Downstream maps in int_govocal_sortition_candidates, int_ai_engagement_participants, and govocal_user_counts already convert pro, anti, and neutral, and they keep pos, neg, and mix. The model is incremental, so rows that already have a label are not reclassified.

python3 tests/test_label_vocabulary.py
```

Why this is independently worthwhile: the production prompt currently requests a different label vocabulary from the documented column values and from the notebook prompt. Downstream consumers already accept both vocabularies, so new `pos`/`neg`/`mix` labels pass through, and leftover `pro`/`anti`/`neutral` labels still map.

### Verification

```
python3 tests/test_label_vocabulary.py
```

Result: 4 passed, 0 failed.

```
....
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

These tests read SQL text. They do not call Cortex or Snowflake. sqlfluff and dbt were not run.

### Complete diff

```diff
diff --git a/transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql b/transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql
index a1efe7c..71a43ce 100644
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
diff --git a/tests/test_label_vocabulary.py b/tests/test_label_vocabulary.py
new file mode 100644
index 0000000..e0a9e80
--- /dev/null
+++ b/tests/test_label_vocabulary.py
@@ -0,0 +1,50 @@
+"""Check that the label prompt uses the documented pos/neg/mix vocabulary.
+
+This reads SQL text. It does not call Cortex or Snowflake.
+"""
+
+from pathlib import Path
+import unittest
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
+PARTICIPANT_SQL = (
+    ROOT
+    / "transform/models/intermediate/ai_engagement/int_ai_engagement_participants.sql"
+).read_text()
+USER_COUNTS_SQL = (
+    ROOT / "transform/models/marts/go_vocal/govocal_user_counts.sql"
+).read_text()
+
+
+class LabelVocabularyTest(unittest.TestCase):
+    def test_prompt_asks_for_documented_labels(self):
+        self.assertIn('{"label": "pos|neg|mix", "rationale": "one sentence"}', LABEL_SQL)
+        self.assertNotIn("pro|anti|neutral", LABEL_SQL)
+        self.assertIn("|| 'pos: The respondent views AI", LABEL_SQL)
+        self.assertIn("|| 'neg: The respondent views AI", LABEL_SQL)
+        self.assertIn("|| 'mix: The respondent is ambivalent", LABEL_SQL)
+
+    def test_parser_is_unchanged(self):
+        self.assertIn(r"\\{[^}]+\\}", LABEL_SQL)
+        self.assertIn("TRY_PARSE_JSON(", LABEL_SQL)
+
+    def test_downstream_maps_still_accept_legacy_labels(self):
+        for sql in (CANDIDATE_SQL, PARTICIPANT_SQL, USER_COUNTS_SQL):
+            self.assertIn("when 'neutral' then 'mix'", sql)
+            self.assertIn("when 'pro' then 'pos'", sql)
+            self.assertIn("when 'anti' then 'neg'", sql)
+
+    def test_candidate_filter_is_unchanged(self):
+        self.assertIn("where ai.ai_response_label in ('pos', 'neg', 'mix')", CANDIDATE_SQL)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

### Complete test file

`tests/test_label_vocabulary.py`

```python
"""Check that the label prompt uses the documented pos/neg/mix vocabulary.

This reads SQL text. It does not call Cortex or Snowflake.
"""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LABEL_SQL = (
    ROOT
    / "transform/models/intermediate/go_vocal/int_govocal_ai_response_label.sql"
).read_text()
CANDIDATE_SQL = (
    ROOT
    / "transform/models/intermediate/go_vocal/int_govocal_sortition_candidates.sql"
).read_text()
PARTICIPANT_SQL = (
    ROOT
    / "transform/models/intermediate/ai_engagement/int_ai_engagement_participants.sql"
).read_text()
USER_COUNTS_SQL = (
    ROOT / "transform/models/marts/go_vocal/govocal_user_counts.sql"
).read_text()


class LabelVocabularyTest(unittest.TestCase):
    def test_prompt_asks_for_documented_labels(self):
        self.assertIn('{"label": "pos|neg|mix", "rationale": "one sentence"}', LABEL_SQL)
        self.assertNotIn("pro|anti|neutral", LABEL_SQL)
        self.assertIn("|| 'pos: The respondent views AI", LABEL_SQL)
        self.assertIn("|| 'neg: The respondent views AI", LABEL_SQL)
        self.assertIn("|| 'mix: The respondent is ambivalent", LABEL_SQL)

    def test_parser_is_unchanged(self):
        self.assertIn(r"\\{[^}]+\\}", LABEL_SQL)
        self.assertIn("TRY_PARSE_JSON(", LABEL_SQL)

    def test_downstream_maps_still_accept_legacy_labels(self):
        for sql in (CANDIDATE_SQL, PARTICIPANT_SQL, USER_COUNTS_SQL):
            self.assertIn("when 'neutral' then 'mix'", sql)
            self.assertIn("when 'pro' then 'pos'", sql)
            self.assertIn("when 'anti' then 'neg'", sql)

    def test_candidate_filter_is_unchanged(self):
        self.assertIn("where ai.ai_response_label in ('pos', 'neg', 'mix')", CANDIDATE_SQL)


if __name__ == "__main__":
    unittest.main()
```

---

## JSON parser investigation — HOLD

Current SQL:

```sql
TRY_PARSE_JSON(
    REGEXP_SUBSTR(
        ai_response_raw:choices[0]:messages::VARCHAR,
        '\\{[^}]+\\}'
    )
)
```

Snowflake `COMPLETE`, when `options` is present and `response_format` is not, returns a JSON object whose `choices[0].messages` value is the model response string. The prompt asks for JSON only, no markdown.

`TRY_PARSE_JSON` returns a VARIANT for a valid JSON string and NULL on parse error. `PARSE_JSON` usage notes, which `TRY_PARSE_JSON` incorporates, document empty or whitespace-only strings as NULL. They do not document markdown code-fence handling.

Direct `TRY_PARSE_JSON(messages)` would parse a message that is exactly a JSON object, including a rationale that contains `}`. It would return NULL for a fenced message such as a markdown `json` block, which the current regex can still extract when the rationale has no `}`.

No Snowflake session was available. Parser behavior was not executed. The parser patch stays on hold.

The earlier combined patch that used `'\\{.*\\}'` as a fallback is withdrawn.

---

## Material limitations

- The benefits production API was not called on December 20. The last live Spanish response check was December 17.
- Catalog language is the translation key. Destination page language was not fetched.
- `api:test` was not run. The checked-in HTTP test does not match the current response parsing and id casing.
- Benefits widget click analytics were checked by reading catalyst `innerText` and accessible link names. A live `/event` beacon was not sent.
- No Engaged California warehouse query was run. The issue example is synthetic.
- The vocabulary change was not executed in Snowflake or Cortex. Existing stored labels stay in place until a row is classified again.
- The parser was not validated in Snowflake and is on hold.
- The candidate population rule is unchanged pending maintainer confirmation.
- Neither repository documents an outside contribution path. Acceptance is not established.
