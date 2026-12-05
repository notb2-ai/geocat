#!/usr/bin/env python3
"""Check one upstream release, build both GeoCat databases, and report changes."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
import hashlib
import json
import os
from pathlib import Path
import re
import time

from scripts.build_geosite_lite import (AGGREGATE_CODE, AGGREGATE_CODES, RELEASE_API, MAX_SOURCE_BYTES,
    TLD_CODE, TLD_SUFFIXES, aggregate_rules, append_aggregate, atomic_write, domain_records, download,
    parse_geosites, protobuf_fields, root_domain, strip_domain_attributes, tld_inputs, trim, unique_domains)
from scripts.build_geoip_lite import verify_geoip
from scripts.category_config import FILES, MANUAL_DOMAINS_FILE, manual_domains, selections, render_catalog
from scripts.diff_inspector import annotate_aggregate_changes, diff_file, render_diffs
from scripts.domain_dedup import ROOT_DOMAIN, conservative_retention, verify_coverage

ROOT = Path(__file__).resolve().parent.parent

NAMES = ('geosite.dat', 'geoip.dat')
ORIGIN = 'runetfreedom/russia-v2ray-rules-dat'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def encoded(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False) + '\n').encode()

def fingerprint():
    root = Path(__file__).resolve().parent
    h = hashlib.sha256()
    for name in ('build_all.py', 'build_geosite_lite.py', 'build_geoip_lite.py',
                 'category_config.py', 'diff_inspector.py', 'domain_dedup.py'):
        h.update(name.encode()); h.update((root / name).read_bytes())
    return h.hexdigest()

def read_json(path):
    try:
        result = json.loads(path.read_text())
        return result if isinstance(result, dict) else {}
    except (OSError, ValueError):
        return {}

def validate(name, data, wanted):
    entries = parse_geosites(data)
    if set(entries) != set(wanted):
        raise ValueError(f'{name}: unexpected categories')
    counts = {}
    for code, payload in entries.items():
        counts[code] = sum(n == 2 and w == 2 for n, w, *_ in protobuf_fields(payload))
        if not counts[code]:
            raise ValueError(f'{name}: empty category {code}')
    if name == 'geoip.dat':
        verify_geoip(data, wanted)
    return counts

def validate_aggregate(records, aggregate, code=AGGREGATE_CODE):
    incoming = unique_domains(records)
    expected = {identity: rule for identity, (_, rule) in incoming.items()}
    final_records = list(domain_records(aggregate))
    actual = {identity: rule for identity, (_, rule) in unique_domains(final_records).items()}
    if len(final_records) != len(actual):
        raise ValueError(f'{code}: duplicate rules')

    removed = verify_coverage(expected, actual, category=code)
    if set(final_records) - set(records):
        raise ValueError(f'{code}: unexpected protobuf records')
    witnesses = {expected[identity]: actual[parent] for identity, parent in removed.items()}
    roots = sum(expected[identity][0] == ROOT_DOMAIN for identity in removed)
    return {
        'after': len(actual),
        'identical_duplicates': len(records) - len(incoming),
        'removed_root_domain': roots,
        'removed_full': len(removed) - roots,
        'retained_conservative': conservative_retention(actual),
        'equivalence': 'verified',
    }, witnesses


def validate_aggregates(source_entries, entries, wanted, domains):
    if not set((*wanted, *AGGREGATE_CODES)) <= entries.keys():
        raise ValueError('GeoSite: missing selected or aggregate category')
    selected = {code: source_entries[code] for code in wanted}
    if any(entries[code] != payload for code, payload in selected.items()):
        raise ValueError('GeoSite: a source category changed')
    raw, attributed, attributes = aggregate_rules(selected, domains)
    statistics, witnesses = {}, {}
    for code, records in ((AGGREGATE_CODE, raw), (TLD_CODE, tld_inputs(raw))):
        final = entries[code]
        if any(strip_domain_attributes(record)[1] for record in domain_records(final)):
            raise ValueError(f'{code}: Domain.Attribute is forbidden in an aggregate')
        stats, witnesses[code] = validate_aggregate(records, final, code)
        duplicates = stats['identical_duplicates']
        covered = 0
        if code == TLD_CODE:
            fixed_records = set(map(root_domain, TLD_SUFFIXES))
            if not fixed_records.issubset(domain_records(final)):
                raise ValueError(f'{TLD_CODE}: missing fixed zones')
            for (kind, *_), parent in witnesses[code].items():
                if parent[1] in TLD_SUFFIXES:
                    stats['removed_root_domain' if kind == ROOT_DOMAIN else 'removed_full'] -= 1
                    covered += 1
        statistics[code] = {
            'before': len(records),
            'before_semantic': len(records) - duplicates - covered,
            'records_with_removed_attributes': attributed,
            'removed_attributes': attributes,
            'covered_by_fixed_tld': covered,
            'reduction_percent': round(100 * (len(records) - stats['after']) / len(records), 2),
            **stats,
        }
    return statistics, witnesses


def expected_hash(asset, assets, name):
    digest = asset.get('digest') or ''
    if digest.startswith('sha256:'):
        value = digest[7:].lower()
    else:
        lines = download(assets[name + '.sha256sum']['browser_download_url'], 4096).decode().splitlines()
        values = [line.split()[0].lower() for line in lines
                  if len(line.split()) == 2 and line.split()[1].lstrip('*') == name]
        if len(values) != 1:
            raise ValueError(f'{name}: checksum file must name exactly one matching asset')
        value = values[0]
    if not re.fullmatch('[0-9a-f]{64}', value):
        raise ValueError(f'{name}: invalid upstream SHA-256')
    return value

def build_one(name, release, assets, outdir, build_hash, force=False, *, wanted, domains=()):
    started = time.monotonic()
    asset = assets[name]
    expected = expected_hash(asset, assets, name)
    if not 0 < asset['size'] <= MAX_SOURCE_BYTES:
        raise ValueError(f'{name}: invalid asset size')
    path = outdir / name
    old_meta = read_json(outdir / 'metadata' / (name + '.json'))
    old = path.read_bytes() if path.exists() else b''
    old_hash = sha(old) if old else None
    is_geosite = name == 'geosite.dat'
    published_categories = (*wanted, *AGGREGATE_CODES) if is_geosite else wanted
    reusable = (not force and old_meta.get('builder_sha256') == build_hash
                and old_meta.get('source_sha256') == expected
                and old_meta.get('source_bytes') == asset['size']
                and old_meta.get('source_asset_id') == asset['id']
                and old_meta.get('selected_categories') == list(wanted)
                and (not is_geosite or old_meta.get('manual_domains') == list(domains))
                and old_meta.get('output_sha256') == old_hash
                and old_meta.get('output_bytes') == len(old) and bool(old))
    optimization, witnesses = {}, {}
    if reusable:
        try:
            counts = validate(name, old, published_categories)
            if is_geosite:
                entries = parse_geosites(old)
                optimization, witnesses = validate_aggregates(entries, entries, wanted, domains)
        except (ValueError, IndexError, UnicodeError):
            reusable = False
    if reusable:
        print(f'{name}: source and verified local file unchanged; download skipped', flush=True)
        output = old
        meta = dict(old_meta)
    else:
        print(f'{name}: downloading {asset["size"]:,} bytes', flush=True)
        source = download(asset['browser_download_url'], MAX_SOURCE_BYTES)
        if len(source) != asset['size'] or sha(source) != expected:
            raise ValueError(f'{name}: upstream size or SHA-256 mismatch; refusing publication')
        output, stats = trim(source, wanted)
        if is_geosite:
            output = append_aggregate(output, domains)
            stats.update(manual_domains=list(domains), output_bytes=len(output),
                         output_sha256=sha(output))
        counts = validate(name, output, published_categories)
        if is_geosite:
            optimization, witnesses = validate_aggregates(
                parse_geosites(source), parse_geosites(output), wanted, domains)
        meta = dict(stats)
    meta.update(origin_repo=ORIGIN, release_tag=release['tag_name'],
                published_at=release.get('published_at'), source_sha256=expected,
                source_asset_id=asset['id'], builder_sha256=build_hash,
                category_counts=counts, rule_count=sum(counts.values()))
    if is_geosite:
        meta.pop('sing_box', None)  # Only the verified SRS build can report these artifacts.
        meta['semantic_optimization'] = optimization
    if name == 'geoip.dat':
        meta['geoip_private_cidr_count'] = counts.get('private', 0)
    changed = output != old
    state = 'updated' if changed else ('source_updated' if old_meta.get('release_tag') != release['tag_name'] else 'unchanged')
    row = dict(file=name, state=state, previous_release=old_meta.get('release_tag'),
               release=release['tag_name'], previous_sha256=old_hash,
               sha256=sha(output), bytes=len(output), rules=sum(counts.values()),
               download_skipped=reusable, seconds=round(time.monotonic()-started, 3))
    print(f'{name}: {state}; release {row["previous_release"]} -> {row["release"]}; '
          f'{len(output):,} bytes; SHA256 {row["sha256"]}; {row["seconds"]}s', flush=True)
    return output, meta, row, witnesses

LAST_CHANGE_PREFIX = '**Последнее изменение правил:** '

def last_change_line(previous_status, diffs, checked_at):
    changes = []
    labels = {'geosite.dat': 'GeoSite', 'geoip.dat': 'GeoIP'}
    for diff in diffs:
        if diff['state'] != 'changed':
            continue
        counts = []
        if diff['added']:
            counts.append(f"+{diff['added']}")
        if diff['removed']:
            counts.append(f"−{diff['removed']}")
        changes.append(f"{labels[diff['file']]} {' / '.join(counts) or 'очистка атрибутов'}")
    if not changes:
        return next((line for line in previous_status.splitlines()
                     if line.startswith(LAST_CHANGE_PREFIX)), '')
    label = ' · '.join([checked_at, *changes])
    repo = os.environ.get('GITHUB_REPOSITORY')
    run_id = os.environ.get('GITHUB_RUN_ID')
    if repo and run_id:
        server = os.environ.get('GITHUB_SERVER_URL', 'https://github.com').rstrip('/')
        label = f'[{label}]({server}/{repo}/actions/runs/{run_id})'
    return LAST_CHANGE_PREFIX + label

def render_report(report, diffs=(), previous_status=''):
    labels = {'updated': '🆕 Обновлён', 'source_updated': '✅ Проверен — изменений нет', 'unchanged': '✅ Проверен — изменений нет'}
    lines = ['# GeoCat — статус обновлений', '',
             f'Последняя успешная проверка: **{report["checked_at_moscow"]}**.', '',
             '| Файл | Статус |',
             '|---|---|']
    for r in report['files']:
        lines.append(f'| {r["file"]} | {labels[r["state"]]} |')
    last_change = last_change_line(previous_status, diffs, report['checked_at_moscow'])
    if last_change:
        lines.extend(['', last_change])
    if optimization := report.get('semantic_optimization'):
        lines.extend([
            '', '## Оптимизация агрегатов GeoSite', '',
            '| Категория | Вход | После | Записей с очищенными атрибутами | Атрибутов удалено | '
            'Дубликаты | Покрыты TLD | До семантической дедупликации | '
            'Удалено RootDomain | Удалено Full | Сохранены по метаданным или формату | Сокращение | Покрытие |',
            '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|',
        ])
        for code, stats in optimization.items():
            lines.append(
                f'| `{code}` | {stats["before"]} | {stats["after"]} | {stats["records_with_removed_attributes"]} | '
                f'{stats["removed_attributes"]} | {stats["identical_duplicates"]} | '
                f'{stats["covered_by_fixed_tld"]} | {stats["before_semantic"]} | {stats["removed_root_domain"]} | '
                f'{stats["removed_full"]} | {stats["retained_conservative"]} | '
                f'{stats["reduction_percent"]:.2f}% | Эквивалентно |'
            )
        lines.extend(['', f'В исходный счётчик `{TLD_CODE}` входят {len(TLD_SUFFIXES)} фиксированных зон. '
                      'Покрытие проверено относительно полного нефильтрованного входа каждой категории.'])
    lines.extend(render_diffs(diffs))
    return '\n'.join(lines) + '\n'


def run(outdir, force=False, config_dir=None, changes=None, *, domains_add='', domains_remove=''):
    config_dir = Path(config_dir) if config_dir is not None else ROOT / 'config'
    selected = selections(config_dir, changes)
    domains_path = config_dir / MANUAL_DOMAINS_FILE
    domains = manual_domains(domains_path, domains_add, domains_remove)
    status_path = outdir / 'STATUS.md'
    previous_status = status_path.read_text(encoding='utf-8') if status_path.exists() else ''
    readme_path = outdir / 'README.md'
    catalog = {**selected, 'geosite.dat': (*selected['geosite.dat'], *AGGREGATE_CODES)}
    readme = render_catalog(readme_path.read_text(encoding='utf-8'), catalog, domains) if readme_path.exists() else None
    started = time.monotonic()
    print('Checking latest RunetFreedom release once for both databases...', flush=True)
    release = json.loads(download(RELEASE_API, 1_000_000))
    if release.get('draft') or release.get('prerelease') or not re.fullmatch(r'[A-Za-z0-9._-]+', release['tag_name']):
        raise ValueError('Invalid release')
    assets = {a['name']: a for a in release['assets']}
    if len(assets) != len(release['assets']):
        raise ValueError('Duplicate release asset names')
    missing = [name for name in NAMES if name not in assets]
    if missing:
        raise ValueError(f'Upstream release {release["tag_name"]} is incomplete: missing {", ".join(missing)}')
    for name in NAMES:
        if assets[name].get('state', 'uploaded') != 'uploaded':
            raise ValueError(f'Upstream release {release["tag_name"]}: {name} is not fully uploaded')
    build_hash = fingerprint()
    print(f'Pinned upstream release: {release["tag_name"]}', flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [
            pool.submit(build_one, name, release, assets, outdir, build_hash, force,
                        wanted=selected[name], domains=domains if name == 'geosite.dat' else ())
            for name in NAMES
        ]
        results = [f.result() for f in futures]
    # Observe-only: diff errors do not block verified database publication.
    # Run before writing outputs so existing files remain the baseline.
    diffs = []
    for name, (output, _meta, _row, witnesses) in zip(NAMES, results):
        try:
            path = outdir / name
            previous = path.read_bytes() if path.exists() else b''
            diff = diff_file(name, previous, output)
            if witnesses:
                annotate_aggregate_changes(diff, parse_geosites(output), witnesses)
            diffs.append(diff)
        except Exception as exc:
            print(f'::warning::{name}: Diff Inspector unavailable: {type(exc).__name__}', flush=True)
            diffs.append({'file': name, 'state': 'unavailable'})
    # No output is written until BOTH databases have passed all validation.
    for name, (output, meta, _, _witnesses) in zip(NAMES, results):
        if not (outdir / name).exists() or (outdir / name).read_bytes() != output:
            atomic_write(outdir / name, output)
        atomic_write(outdir / 'metadata' / (name + '.json'), encoded(meta))
    for name, filename in FILES.items():
        atomic_write(config_dir / filename, ('\n'.join(selected[name]) + '\n').encode())
    atomic_write(domains_path, ''.join(domain + '\n' for domain in domains).encode())
    if readme is not None:
        atomic_write(readme_path, readme.encode())
    now = datetime.now(timezone.utc)
    report = dict(checked_at=now.isoformat(timespec='seconds'),
                  checked_at_moscow=now.astimezone(timezone(timedelta(hours=3))).strftime('%d.%m.%Y %H:%M:%S МСК'),
                  release=release['tag_name'], seconds=round(time.monotonic()-started, 3),
                  files=[r[2] for r in results])
    report['semantic_optimization'] = results[NAMES.index('geosite.dat')][1]['semantic_optimization']
    atomic_write(outdir / 'metadata' / 'status.json', encoded(report))
    atomic_write(status_path, render_report(report, diffs, previous_status).encode())
    print(f'Both databases verified successfully in {report["seconds"]}s. Publication is the next workflow step.', flush=True)
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT)
    parser.add_argument('--force', action='store_true', help='Download and rebuild even when cached outputs match')
    parser.add_argument('--config-dir', type=Path, default=ROOT / 'config')
    for kind in ('geosite', 'geoip'):
        for operation in ('add', 'remove'):
            parser.add_argument(f'--{kind}-{operation}', default=os.environ.get(f'{kind}_{operation}'.upper(), ''))
    parser.add_argument('--domains-add', default=os.environ.get('GEOCAT_DOMAINS_ADD', ''))
    parser.add_argument('--domains-remove', default=os.environ.get('GEOCAT_DOMAINS_REMOVE', ''))
    args = parser.parse_args()
    changes = {kind + '.dat': (getattr(args, kind + '_add'), getattr(args, kind + '_remove'))
               for kind in ('geosite', 'geoip')}
    try:
        run(args.output_dir, args.force, args.config_dir, changes,
            domains_add=args.domains_add, domains_remove=args.domains_remove)
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Ошибка: {exc}\n')

if __name__ == '__main__':
    main()
