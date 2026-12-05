"""Explain content changes between two GeoCat Xray GeoSite/GeoIP protobuf files.

Read-only, standard-library only; this tool does not resolve domains or change routes.
"""
from __future__ import annotations

from collections import Counter
from html import escape
from ipaddress import ip_address

from scripts.build_geosite_lite import (
    TLD_CODE, TLD_SUFFIXES, _int_field, _opaque_fields, _unique_field,
    domain_records, domain_rule, parse_geosites, protobuf_fields,
)

TYPE_NAMES = {0: 'keyword', 1: 'regexp', 2: 'domain', 3: 'full'}
MAX_DISPLAY_ITEMS = 4000
MAX_FIELD_LENGTH = 500


def geosite_items(entry: bytes) -> Counter:
    """Count GeoSite rules by type, value, and attributes."""
    return Counter(map(domain_rule, domain_records(entry)))


def _geoip_items(entry: bytes) -> Counter:
    count = Counter()
    fields = list(protobuf_fields(entry))
    rev_span = _unique_field(fields, 3, 0)
    reverse = bool(_int_field(entry, *rev_span)) if rev_span else False
    for n, w, start, end, *_ in fields:
        if n != 2:
            continue
        if w != 2:
            raise ValueError('GeoIP CIDR has invalid wire type')
        payload = entry[start:end]
        sub = list(protobuf_fields(payload))
        ip_span = _unique_field(sub, 1, 2)
        prefix_span = _unique_field(sub, 2, 0)
        if ip_span is None:
            raise ValueError('GeoIP CIDR missing IP')
        raw_ip = payload[ip_span[0]:ip_span[1]]
        address = ip_address(raw_ip)
        prefix = _int_field(payload, *prefix_span) if prefix_span else 0
        if prefix > address.max_prefixlen:
            raise ValueError('GeoIP CIDR invalid prefix')
        item = (str(address), prefix, reverse, _opaque_fields(payload, sub, {1, 2}))
        count[item] += 1
    return count


def diff_file(filename: str, old: bytes, new: bytes) -> dict:
    """Compare logical records, preserving category and duplicate-count changes."""
    if filename not in ('geosite.dat', 'geoip.dat'):
        raise ValueError('Unsupported database filename')
    if not old:
        return {'file': filename, 'state': 'no_baseline', 'added': 0, 'removed': 0, 'categories': []}
    if old == new:
        return {'file': filename, 'state': 'unchanged', 'added': 0, 'removed': 0, 'categories': []}
    previous, current = parse_geosites(old), parse_geosites(new)
    extract = geosite_items if filename == 'geosite.dat' else _geoip_items
    categories, total_add, total_remove = [], 0, 0
    for category in dict.fromkeys((*current, *previous)):
        before = extract(previous[category]) if category in previous else Counter()
        after = extract(current[category]) if category in current else Counter()
        added, removed = after - before, before - after
        if not (added or removed):
            continue
        total_add += sum(added.values())
        total_remove += sum(removed.values())
        categories.append({'category': category,
                           'before': sum(before.values()), 'after': sum(after.values()),
                           'added': sorted(added.items(), key=lambda pair: repr(pair[0])),
                           'removed': sorted(removed.items(), key=lambda pair: repr(pair[0]))})
    return {'file': filename, 'state': 'changed' if categories else 'same_rules',
            'added': total_add, 'removed': total_remove, 'categories': categories}


def annotate_aggregate_changes(diff, entries, witnesses):
    """Classify old aggregate rules using the verified new aggregate and coverage proof."""
    for category in diff['categories']:
        code = category['category']
        if code not in witnesses:
            continue
        after = geosite_items(entries[code])
        added = dict(category['added'])
        removed, attributes, optimized = [], [], {}
        for item, times in category['removed']:
            kind, name, attrs, opaque = item
            clean = (kind, name, (), opaque)
            if attrs and clean in after:
                # Match a replacement once. Further variants coalesce into it.
                replacements = min(times, added.get(clean, 0))
                if replacements:
                    added[clean] -= replacements
                attributes.append((item, times, replacements))
                diff['added'] -= replacements
                diff['removed'] -= times
                continue
            if clean in witnesses[code]:
                optimized[item] = witnesses[code][clean]
            removed.append((item, times))
        category.update(added=[(item, n) for item, n in added.items() if n],
                        removed=removed, attribute_changes=attributes, optimized=optimized)


def _display(item: tuple, filename: str) -> str:
    if filename == 'geoip.dat':
        address, prefix, reverse, unknown = item
        result = f'{address}/{prefix}' + (' [reverse]' if reverse else '')
        if unknown:
            result += ' [unknown protobuf fields: ' + repr(unknown) + ']'
        return result
    kind, value, attrs, unknown = item
    result = f'{TYPE_NAMES.get(kind, f'unknown({kind})')}:{value}'
    if attrs:
        descriptions = [f'{k}={v}' if typ == 'none' else f'{k}={typ}:{v}' for k, typ, v, _ in attrs]
        result += ' [attrs: ' + ', '.join(descriptions) + ']'
        if any(extra for _, _, _, extra in attrs):
            result += ' [unknown attribute fields: ' + repr(
                [(key, extra) for key, _, _, extra in attrs if extra]) + ']'
    if unknown:
        result += ' [unknown protobuf fields: ' + repr(unknown) + ']'
    return result


def _safe(s: str) -> str:
    if len(s) > MAX_FIELD_LENGTH:
        s = s[:MAX_FIELD_LENGTH] + '… [обрезано]'
    return escape(s, quote=True).replace('\n', '&#10;').replace('\r', '&#13;')


def render_diffs(diffs: list[dict]) -> list[str]:
    """Return Markdown lines for STATUS.md. No changes -> no extra section."""
    interesting = [d for d in diffs if d['state'] != 'unchanged']
    if not interesting:
        return []
    lines = ['', '## 🔍 Что изменилось', '']
    for d in interesting:
        name = d['file']
        state = d['state']
        if state == 'no_baseline':
            lines += [f'**' + chr(96) + name + chr(96) + '**: нет предыдущего файла для сравнения (первая сборка).', '']
            continue
        if state == 'unavailable':
            lines += [f'**' + chr(96) + name + chr(96) + '**: ⚠️ подробное сравнение недоступно; сборка баз выполнена штатно.', '']
            continue
        if state == 'same_rules':
            lines += [f'**' + chr(96) + name + chr(96) + '**: бинарный файл изменился, но состав правил не изменился.', '']
            continue
        lines += [f'**' + chr(96) + name + chr(96) + f'**: добавлено **{d["added"]}**, удалено **{d["removed"]}**.', '']
        shown = 0
        for category in d['categories']:
            plus = sum(n for _, n in category['added'])
            minus = sum(n for _, n in category['removed'])
            lines += [f'<details>',
                      f'<summary><code>{_safe(category["category"])}</code>: +{plus} / −{minus} (было {category["before"]}, стало {category["after"]})</summary>', '']
            for item, times, replacements in category.get('attribute_changes', []):
                if shown >= MAX_DISPLAY_ITEMS:
                    break
                label = _safe(_display(item, name))
                merged = times - replacements
                notes = ([f'атрибуты удалены у {replacements} зап.'] if replacements else [])
                if merged:
                    notes.append(f'объединено после очистки атрибутов — {merged} зап.')
                lines.append(f'- <code>{label}</code> · ' + ', '.join(notes))
                shown += 1
            for sign, items in (('➕', category['added']), ('➖', category['removed'])):
                for item, times in items:
                    if shown >= MAX_DISPLAY_ITEMS:
                        break
                    label = _safe(_display(item, name))
                    line = f'- {sign} <code>{label}</code>' + (f' ×{times}' if times != 1 else '')
                    if sign == '➖' and item in category.get('optimized', {}):
                        covering = category['optimized'][item]
                        parent = _safe(_display(covering, name))
                        reason = 'семантическая оптимизация'
                        if category['category'] == TLD_CODE and covering[1] in TLD_SUFFIXES:
                            reason = 'TLD-оптимизация'
                        line += f' · {reason}, покрыто <code>{parent}</code>'
                        if item[2]:
                            line += ' после очистки атрибутов'
                    lines.append(line)
                    shown += 1
            lines += ['', '</details>', '']
        omitted = sum(len(c['added']) + len(c['removed']) + len(c.get('attribute_changes', ())) for c in d['categories']) - shown
        if omitted:
            lines += [f'⚠️ В отчёте скрыты ещё {omitted} уникальных записей из-за лимита вывода.', '']
    lines += ['Изменения типа и изменения атрибутов исходных категорий отображаются как удаление старой записи и добавление новой.', '']
    return lines
