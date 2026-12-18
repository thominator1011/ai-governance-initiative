const icons = require("./icons");
const url = require("./url");

const AnalyticEngines = {
  GA: "ga",
  PIWIK: "piwik",
};

/**
 * Add query string parameters for the target site's analytics engine.
 * @param {string} linkUrl
 * The target link's URL as string.
 * @param {string} analytics
 * The target site's analytics engine, represented by a short code. @see AnalyticEngines
 * @param {import('./s3.js').Host} hostDef
 * A host object from the Airtable-derived definitions.
 * @returns {string}
 * A modified target link URL, including analytics query parameters if relevant.
 */
const addAnalytics = (linkUrl, analytics, hostDef) => {
  const pUrl = url.parse(linkUrl);

  if (pUrl && hostDef) {
    if (hostDef && analytics === AnalyticEngines.GA) {
      pUrl.searchParams.append("utm_source", hostDef.id);
      pUrl.searchParams.append("utm_medium", "referral");
      pUrl.searchParams.append("utm_campaign", "odibr");
    }

    return pUrl.href;
  } else {
    return linkUrl;
  }
};

/**
 * @typedef TargetLink
 * @type {object}
 * @property {string} id
 * The id of this target link.
 * @property {string} language
 * The language the caller requested, as an ISO 639-1 code or a Chinese script code.
 * @property {string|null} contentLanguage
 * The language of the strings actually chosen. "mixed" when fields come from more than one language.
 * @property {string|null} leadLanguage
 * Language of the lead text that was selected.
 * @property {string|null} catalystLanguage
 * Language of the catalyst text that was selected.
 * @property {string|null} urlLanguage
 * Language of the URL that was selected.
 * @property {string} lead
 * The "lead text" of this target link.
 * @property {string} catalyst
 * The "call to action" text of this target link.
 * @property {string} url
 * The URL of this target link, as a string.
 * @property {string} graphic
 * The SVG icon for this target link, as a string.
 */

/**
 * Use a translated field when it is present. Otherwise use the English field.
 * A missing English translation is an empty string, not a thrown error.
 * @param {object|undefined} translation
 * @param {object} english
 * @param {string} key
 * @param {string} requestedLanguage
 * @returns {{value: string, language: (string|null)}}
 */
const pickField = (translations, requestedLanguage, key) => {
  const translation = translations[requestedLanguage];
  const english = translations.en;
  if (translation && translation[key]) {
    return { value: translation[key], language: requestedLanguage };
  }
  if (english && english[key]) {
    return { value: english[key], language: "en" };
  }
  const alternate = Object.entries(translations).find(
    ([code, pack]) => pack && pack[key] && code !== requestedLanguage
  );
  if (alternate) {
    return { value: alternate[1][key], language: alternate[0] };
  }
  return { value: "", language: null };
};

/**
 * @param {Array<string|null>} languages
 * @returns {string|null}
 */
const summarizeLanguage = (languages) => {
  const present = languages.filter((language) => language);
  const unique = [...new Set(present)];
  if (unique.length === 1) return unique[0];
  if (unique.length === 0) return null;
  return "mixed";
};

/**
 * From the list of target definitions, construct link objects for the given language and host.
 * @param {import('./s3.js').Target[]} targets
 * Target definitions from the Airtable-derived `benefits-recs-defs.json` file.
 * @param {string} language
 * The language for this request, as an ISO 639-1 code.
 * @param {import('./s3.js').Host} hostDef
 * The host page, as a URL (string), from which the widget sent this request.
 * @returns {TargetLink[]}
 * A processed list of target links in the requested language.
 */
exports.assembleLinks = (targets, language, hostDef) => {
  const links = targets.map((target) => {
    const { id, translations = {} } = target;
    const translation = translations[language];
    const english = translations.en || {};

    const lead = pickField(translations, language, "lead");
    const catalyst = pickField(translations, language, "catalyst");
    const linkUrl = pickField(translations, language, "url");
    const analytics = translation?.analytics || english.analytics || "";
    const iconKey =
      translation?.icon ||
      english.icon ||
      (lead.language ? translations[lead.language]?.icon : undefined);
    const graphic = iconKey ? icons[iconKey] : "";
    const urlWithAnalytics = addAnalytics(linkUrl.value, analytics, hostDef);

    return {
      lead: lead.value,
      catalyst: catalyst.value,
      url: urlWithAnalytics,
      graphic,
      language,
      contentLanguage: summarizeLanguage([
        lead.language,
        catalyst.language,
        linkUrl.language,
      ]),
      leadLanguage: lead.language,
      catalystLanguage: catalyst.language,
      urlLanguage: linkUrl.language,
      id,
    };
  });

  return links;
};
