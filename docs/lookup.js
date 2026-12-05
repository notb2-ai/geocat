const aggregates = ["geocat-ru", "geocat-tld"];

export function normalizeDomain(value) {
  const raw = value.trim().replace(/\.$/u, "");
  if (!raw || /[/:@#?%\\\[\]]/u.test(raw)) return "";
  try {
    const domain = new URL(`https://${raw}`).hostname.toLowerCase();
    const labels = domain.split(".");
    if (domain.length > 253 || labels.length < 2 || /^\d+$/u.test(labels.at(-1)) ||
        labels.some(label => !/^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$/u.test(label))) return "";
    return domain;
  } catch {
    return "";
  }
}

export function createLookup(index) {
  const categories = Object.entries(index.categories);
  if (index.version !== 1 || !aggregates.every(code => Array.isArray(index.categories[code]))) {
    throw new Error("Unsupported GeoCat index");
  }
  const unsupported = new Set();
  const expressions = new Map();
  for (const [, rules] of categories) {
    for (const [type, value] of rules) {
      if (type !== "regexp" || expressions.has(value) || unsupported.has(value)) continue;
      try {
        const ignoreCase = value.startsWith("(?i)");
        expressions.set(value, new RegExp(ignoreCase ? value.slice(4) : value, ignoreCase ? "iu" : "u"));
      } catch {
        unsupported.add(value);
      }
    }
  }

  function matches(domain, [type, value]) {
    switch (type) {
      case "full": return domain === value;
      case "domain": return domain === value || domain.endsWith(`.${value}`);
      case "keyword": return domain.includes(value);
      case "regexp": return expressions.get(value)?.test(domain) ?? false;
      default: return false;
    }
  }

  const manual = index.manual.map(value => ["domain", value]);
  function find(domain) {
    const sources = [];
    const matched = {};
    for (const [category, rules] of categories) {
      const hits = rules.filter(rule => matches(domain, rule));
      if (aggregates.includes(category)) matched[category] = hits;
      else if (hits.length) sources.push([category, hits]);
    }
    const manualHits = manual.filter(rule => matches(domain, rule));
    if (manualHits.length) sources.push(["Ручной список", manualHits]);
    return { sources, matched };
  }
  return { find, unsupported };
}
