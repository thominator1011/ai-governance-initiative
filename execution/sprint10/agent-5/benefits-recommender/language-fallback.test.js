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
