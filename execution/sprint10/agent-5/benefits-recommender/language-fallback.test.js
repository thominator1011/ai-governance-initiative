const test = require("node:test");
const assert = require("node:assert/strict");
const currentLinks = require("./current/links");
const proposedLinks = require("./proposed/links");
const currentSnippets = require("./current/snippets");
const proposedSnippets = require("./proposed/snippets");
const currentTemplates = require("./current/templates");
const proposedTemplates = require("./proposed/templates");

const targets = [
  {
    id: "lafires",
    translations: {
      en: {
        lead: "Help for people affected by the Los Angeles fires",
        catalyst: "How to get disaster assistance",
        url: "https://www.ca.gov/lafires/",
        icon: "flame",
        analytics: "",
      },
    },
  },
  {
    id: "eitc",
    translations: {
      en: {
        lead: "Tax credits for working",
        catalyst: "How to apply",
        url: "https://example.com/eitc-en",
        icon: "tax",
        analytics: "",
      },
      es: {
        lead: "Créditos fiscales para trabajadores",
        catalyst: "Cómo solicitar",
        url: "https://example.com/eitc-es",
        icon: "tax",
        analytics: "",
      },
    },
  },
  {
    id: "partial",
    translations: {
      en: {
        lead: "English lead",
        catalyst: "English catalyst",
        url: "https://example.com/partial-en",
        icon: "tax",
        analytics: "",
      },
      es: {
        lead: "Texto en español",
        catalyst: "Llamada en español",
        icon: "tax",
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

test("current code labels an English-only card with the requested language", () => {
  const links = currentLinks.assembleLinks(targets, "es", undefined);
  const fires = links.find((link) => link.id === "lafires");
  assert.equal(fires.language, "es");
  assert.equal(
    fires.lead,
    "Help for people affected by the Los Angeles fires"
  );
  assert.equal(fires.contentLanguage, undefined);
});

test("proposed code records English as the content language of an untranslated card", () => {
  const links = proposedLinks.assembleLinks(targets, "es", undefined);
  const fires = links.find((link) => link.id === "lafires");
  const eitc = links.find((link) => link.id === "eitc");
  assert.equal(fires.language, "es");
  assert.equal(fires.contentLanguage, "en");
  assert.equal(fires.leadLanguage, "en");
  assert.equal(fires.urlLanguage, "en");
  assert.equal(eitc.contentLanguage, "es");
  assert.equal(eitc.url, "https://example.com/eitc-es");
});

test("a Spanish lead with an English URL is marked mixed, not as a full translation", () => {
  const links = proposedLinks.assembleLinks(targets, "es", undefined);
  const partial = links.find((link) => link.id === "partial");
  assert.equal(partial.leadLanguage, "es");
  assert.equal(partial.urlLanguage, "en");
  assert.equal(partial.url, "https://example.com/partial-en");
  assert.equal(partial.contentLanguage, "mixed");
});

test("a target with no English translation does not throw", () => {
  const spanishOnly = [
    {
      id: "solo",
      translations: {
        es: {
          lead: "Solo español",
          catalyst: "Continuar",
          url: "https://example.com/solo",
          icon: "tax",
        },
      },
    },
  ];
  assert.throws(() => currentLinks.assembleLinks(spanishOnly, "en", undefined));
  const links = proposedLinks.assembleLinks(spanishOnly, "en", undefined);
  assert.equal(links[0].lead, "Solo español");
  assert.equal(links[0].contentLanguage, "es");
});

test("the current HTML does not mark the English card as English", () => {
  const links = currentLinks.assembleLinks(targets, "es", undefined);
  const html = currentTemplates.generateHtml(
    {
      header: "Consulte si es elegible",
      links,
      experimentName: "2023-08-01-resume-tracking",
      experimentVariation: "lafires",
      host: { query: "https://example.ca.gov/page", selection: "null" },
      language: { query: "es", selection: "es" },
    },
    undefined
  );
  assert.equal(html.includes('lang="en"'), false);
  assert.equal(
    html.includes("Help for people affected by the Los Angeles fires"),
    true
  );
});

test("the proposed HTML marks the untranslated card and the translated header", () => {
  const links = proposedLinks.assembleLinks(targets, "es", undefined);
  const html = proposedTemplates.generateHtml(fixtureData(links), undefined);
  assert.match(html, /<h2 lang="es">Consulte si es elegible<\/h2>/);
  assert.match(
    html,
    /<span class="lead" lang="en">Help for people affected by the Los Angeles fires<span class="language-note" lang="en">English<\/span><\/span>/
  );
  assert.match(
    html,
    /<span class="lead" lang="es">Créditos fiscales para trabajadores<\/span>/
  );
  assert.equal(html.includes(">English</span></span>\n  <a"), true);
  assert.equal(html.includes('lang="mixed"'), false);
  assert.match(
    html,
    /hreflang="en" href="https:\/\/example.com\/partial-en"/
  );
});

function fixtureData(links) {
  return {
    header: "Consulte si es elegible",
    headerLanguage: "es",
    links,
    experimentName: "2023-08-01-resume-tracking",
    experimentVariation: "lafires",
    host: { query: "https://example.ca.gov/page", selection: "null" },
    language: { query: "es", selection: "es" },
  };
}

test("fallback disclosure does not change which cards or URLs are returned", () => {
  const current = currentLinks.assembleLinks(targets, "es", undefined);
  const proposed = proposedLinks.assembleLinks(targets, "es", undefined);
  const identity = (link) => [link.id, link.lead, link.catalyst, link.url];
  assert.deepEqual(current.map(identity), proposed.map(identity));
});

test("snippet selection can return an English tagline for a Spanish request, and the proposal says so", () => {
  const current = currentSnippets.assembleSnippets(snippets, "es", undefined);
  const proposed = proposedSnippets.assembleSnippets(snippets, "es", undefined);
  assert.equal(current.header, "Consulte si es elegible");
  assert.equal(current.tagline, "You might be able to get:");
  assert.equal(current.taglineLanguage, undefined);
  assert.equal(proposed.headerLanguage, "es");
  assert.equal(proposed.tagline, "You might be able to get:");
  assert.equal(proposed.taglineLanguage, "en");
});

test("the repository's link-back assertion does not see a lowercase id, and double-parsing JSON throws", async () => {
  const served = [{ id: "calfresh" }];
  assert.equal(
    served.some((link) => link.id === "CALFRESH"),
    false
  );
  const result = { json: async () => ({ links: served }) };
  await assert.rejects(async () => JSON.parse(await result.json()));
  const parsed = await result.json();
  assert.equal(parsed.links[0].id, "calfresh");
});
