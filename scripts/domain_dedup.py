"""Conservative suffix optimization shared by GeoSite and sing-box."""

import re
from collections import defaultdict

ROOT_DOMAIN, FULL = 2, 3
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


def ordinary_domain(value):
    # Compare literal DNS labels. Case, Unicode and dots are left as stored.
    return len(value) <= 253 and all(LABEL.fullmatch(label) for label in value.split("."))


def coverage_key(rule):
    kind, value, attributes, unknown = rule
    if (kind in (ROOT_DOMAIN, FULL) and not unknown
            and not any(attr[-1] for attr in attributes) and ordinary_domain(value)):
        return attributes
    return None


def deduplicate(rules):
    """Return a subset of a mapping from record identity to parsed rule."""
    roots = {(rule[1], coverage_key(rule)) for rule in rules.values()
             if rule[0] == ROOT_DOMAIN and coverage_key(rule) is not None}
    kept = {}
    for identity, rule in rules.items():
        kind, value, *_ = rule
        key = coverage_key(rule)
        if key is not None:
            labels = value.split(".")
            if any((".".join(labels[i:]), key) in roots
                   for i in range(0 if kind == FULL else 1, len(labels))):
                continue
        kept[identity] = rule
    return kept


def verify_coverage(expected, actual, *, category):
    """Prove provenance, coverage and minimality against the final rules."""
    roots = defaultdict(dict)
    for identity, rule in actual.items():
        if rule[0] == ROOT_DOMAIN and coverage_key(rule) is not None:
            roots[rule[1]][coverage_key(rule)] = identity

    def covering(rule):
        kind, value, *_ = rule
        key = coverage_key(rule)
        if key is None:
            return None
        start = 0 if kind == FULL else value.find(".") + 1
        if kind == ROOT_DOMAIN and start == 0:
            return None
        while True:
            parent = roots.get(value[start:], {})
            if key in parent:
                return parent[key]
            dot = value.find(".", start)
            if dot < 0:
                return None
            start = dot + 1

    removed = {identity: covering(rule) for identity, rule in expected.items() if identity not in actual}
    errors = []
    missing = [expected[identity][:2] for identity, parent in removed.items() if parent is None]
    unexpected = [rule[:2] for identity, rule in actual.items() if identity not in expected]
    redundant = [rule[:2] for rule in actual.values() if covering(rule) is not None]
    for label, rules in (("missing", missing), ("unexpected", unexpected), ("redundant", redundant)):
        if rules:
            errors.append(f"{label} ({len(rules)}): {sorted(rules)[:5]!r}")
    if errors:
        raise ValueError(f"{category}: " + ", ".join(errors))
    return removed


def conservative_retention(rules):
    """Count suffix/exact records kept for ambiguous matching or distinct metadata."""
    roots = {rule[1] for rule in rules.values() if rule[0] == ROOT_DOMAIN}
    count = 0
    for rule in rules.values():
        kind, value, *_ = rule
        if kind not in (ROOT_DOMAIN, FULL):
            continue
        labels = value.split(".")
        if coverage_key(rule) is None or any(
            ".".join(labels[i:]) in roots
            for i in range(0 if kind == FULL else 1, len(labels))
        ):
            count += 1
    return count
