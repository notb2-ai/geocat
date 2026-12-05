import { createLookup, normalizeDomain } from "./lookup.js";

const indexUrl = "https://raw.githubusercontent.com/notb2-ai/geocat/main/metadata/domain-index.json";
const form = document.querySelector("#lookup");
const input = document.querySelector("#domains");
const button = form.querySelector("button");
const status = document.querySelector("#status");
const results = document.querySelector("#results");
const summary = document.querySelector("#summary");
const rows = document.querySelector("#rows");
const version = document.querySelector("#version");
const labels = ["Домен", "Исходные категории", "geocat-ru", "geocat-tld"];
const ruleLabels = { domain: "Суффикс", full: "Точное имя", keyword: "Фрагмент", regexp: "Регулярное выражение" };
let lookup;

function cell(row, index) {
  const td = row.insertCell();
  td.dataset.label = labels[index];
  return td;
}

function showMatches(td, groups, empty) {
  if (!groups.length) {
    td.textContent = empty;
    return;
  }
  const content = document.createElement("div");
  for (const [name, rules] of groups) {
    const match = document.createElement("div");
    match.className = "match";
    if (name) {
      const title = document.createElement("strong");
      title.textContent = name;
      match.append(title);
    }
    for (const [type, value] of rules) {
      const rule = document.createElement("small");
      rule.textContent = `${ruleLabels[type]} · ${value}`;
      match.append(rule);
    }
    content.append(match);
  }
  td.append(content);
}

form.addEventListener("submit", event => {
  event.preventDefault();
  const tokens = input.value.trim().split(/[\s,;]+/u).filter(Boolean);
  const domains = new Set();
  const invalid = new Set();
  for (const token of tokens) {
    const domain = normalizeDomain(token);
    if (domain) domains.add(domain);
    else invalid.add(token);
  }
  rows.replaceChildren();
  if (domains.size > 100) {
    results.hidden = true;
    status.textContent = "За один раз можно проверить до 100 доменов.";
    return;
  }
  let found = 0;
  for (const domain of domains) {
    const { sources, matched } = lookup.find(domain);
    const row = rows.insertRow();
    cell(row, 0).textContent = domain;
    showMatches(cell(row, 1), sources, "—");
    for (const [index, category] of [[2, "geocat-ru"], [3, "geocat-tld"]]) {
      const hits = matched[category];
      showMatches(cell(row, index), hits.length ? [["", hits]] : [], "Не найден");
    }
    if (matched["geocat-ru"].length || matched["geocat-tld"].length) found++;
  }
  status.textContent = invalid.size ? `Некорректные значения: ${[...invalid].join(", ")}` : "";
  if (!tokens.length) status.textContent = "Введи хотя бы один домен.";
  results.hidden = !domains.size;
  if (domains.size) {
    summary.textContent = `Найдено ${found} из ${domains.size}`;
    summary.focus();
  }
});

try {
  const response = await fetch(indexUrl, { cache: "no-cache" });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const index = await response.json();
  lookup = createLookup(index);
  const warning = lookup.unsupported.size
    ? ` · Браузер пропускает регулярных выражений: ${lookup.unsupported.size}`
    : "";
  version.textContent = `База GeoCat от ${index.checkedAt} · RunetFreedom ${index.release}${warning}`;
  button.disabled = false;
  status.textContent = "";
} catch {
  status.textContent = "Индекс GeoCat недоступен. Обнови страницу или проверь статус базы.";
}
