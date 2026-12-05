"""Compile the aggregate GeoCat GeoSite categories for sing-box."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from scripts.build_geosite_lite import AGGREGATE_CODES, atomic_write, domain_records, domain_rule, parse_geosites
from scripts.domain_dedup import FULL, ROOT_DOMAIN, deduplicate, verify_coverage


# Xray Domain.Type: Plain, Regex, RootDomain, Full.
DOMAIN_FIELDS = ("domain_keyword", "domain_regex", "domain_suffix", "domain")
SRS_VERSION = 2
REGEX = 1
REPORT_MARKER = "\n<!-- sing-box-report -->\n"


def site_rule(entry):
    projected = {}
    for domain in domain_records(entry):
        kind, value, attrs, unknown = domain_rule(domain)
        if attrs:
            raise ValueError(f"Domain.Attribute in aggregate rule {value!r}")
        if unknown:
            raise ValueError(f"Cannot prove sing-box equivalence for {value!r}: unknown GeoSite protobuf fields")
        if (kind >= len(DOMAIN_FIELDS) or not value
                or (kind in (ROOT_DOMAIN, FULL) and any(mark in value for mark in "\r\n"))):
            raise ValueError(f"Invalid GeoSite rule: {kind}, {value!r}")
        if kind != REGEX and value != value.lower():
            # Xray lowercases non-regex patterns before matching. sing-box
            # lowercases the queried name, but compiles patterns as supplied.
            # ASCII casing is exact in both kernels; leave the DAT bytes alone.
            if kind not in (ROOT_DOMAIN, FULL) or not value.isascii():
                raise ValueError(f"Cannot prove sing-box equivalence while preserving the pattern {value!r}")
            value = value.lower()
        projected[kind, value] = (kind, value, (), ())
    kept = deduplicate(projected)
    verify_coverage(projected, kept, category="sing-box DAT projection")
    rule = {}
    for kind, value in kept:
        rule.setdefault(DOMAIN_FIELDS[kind], []).append(value)
    return rule


def verify_compiled_rule(decoded, expected):
    if not isinstance(decoded, dict) or type(decoded.get("version")) is not int or decoded["version"] != SRS_VERSION:
        raise ValueError("Unexpected sing-box rule-set version")
    if set(decoded) != {"version", "rules"}:
        raise ValueError("Unexpected sing-box rule-set fields")
    rules = decoded.get("rules")
    if not isinstance(rules, list) or len(rules) != 1 or not isinstance(rules[0], dict):
        raise ValueError("Expected exactly one sing-box domain rule")
    actual = rules[0]
    extra_fields = actual.keys() - set(DOMAIN_FIELDS)
    if extra_fields:
        raise ValueError(f"Unexpected sing-box rule fields: {sorted(extra_fields)}")

    expected_values = {field: set(expected.get(field, ())) for field in DOMAIN_FIELDS}
    domains, suffixes = expected_values["domain"], expected_values["domain_suffix"]
    # NewMatcher folds literal exact/suffix pairs. Its decompiler also prints the
    # legacy pair (exact "x", subdomain suffix ".x") as the v2 suffix "x".
    # Verify this representation without rewriting any values sent to the compiler.
    domains.difference_update(suffixes)
    legacy_pairs = {suffix for suffix in suffixes if suffix.startswith(".") and suffix[1:] in domains}
    suffixes.difference_update(legacy_pairs)
    suffixes.update(suffix[1:] for suffix in legacy_pairs)
    domains.difference_update(suffixes)

    for field in DOMAIN_FIELDS:
        decoded_values = actual.get(field, [])
        if isinstance(decoded_values, str):  # sing-box marshals singleton lists as scalars.
            decoded_values = [decoded_values]
        if not isinstance(decoded_values, list) or not all(isinstance(value, str) for value in decoded_values):
            raise ValueError(f"Unexpected sing-box {field} values")
        actual_values = set(decoded_values)
        if len(decoded_values) != len(actual_values):
            raise ValueError(f"sing-box {field}: duplicate values in decompiled rule")
        missing = expected_values[field] - actual_values
        extra = actual_values - expected_values[field]
        if missing or extra:
            raise ValueError(f"sing-box {field}: missing ({len(missing)}) {sorted(missing)[:5]!r}, "
                             f"unexpected ({len(extra)}) {sorted(extra)[:5]!r}")


def build(root, compiler):
    entries = parse_geosites((root / "geosite.dat").read_bytes())
    output = root / "sing-box"
    filenames = [f"{code}.srs" for code in AGGREGATE_CODES]
    verified = {}
    with TemporaryDirectory(dir=root) as directory:
        staging = Path(directory)
        for code, filename in zip(AGGREGATE_CODES, filenames):
            if code not in entries:
                raise ValueError(f"Missing GeoSite category: {code}")
            rule = site_rule(entries[code])
            if not rule:
                raise ValueError(f"Empty rule set: {code}")
            source = staging / f"{code}.json"
            target = staging / filename
            decoded = staging / f"{code}-decoded.json"
            # Version 2 supports all emitted fields and is readable since sing-box 1.10.
            source.write_text(json.dumps({"version": SRS_VERSION, "rules": [rule]}), encoding="utf-8")
            subprocess.run([compiler, "rule-set", "compile", "--output", str(target), str(source)], check=True)
            if not target.stat().st_size:
                raise ValueError(f"Empty compiled rule set: {filename}")
            subprocess.run([compiler, "rule-set", "decompile", "--output", str(decoded), str(target)], check=True)
            decompiled = json.loads(decoded.read_text(encoding="utf-8"))
            verify_compiled_rule(decompiled, rule)
            actual = {
                field: {values} if isinstance(values, str) else set(values)
                for field, values in decompiled["rules"][0].items()
            }
            counts = {field: len(values) for field, values in actual.items()}
            binary = target.read_bytes()
            original = [domain_rule(record) for record in domain_records(entries[code])]
            dat_values = {}
            for kind, value, *_ in original:
                dat_values.setdefault(DOMAIN_FIELDS[kind], set()).add(value)
            dat_rules = len(original)
            verified[code] = {
                "dat_rules": dat_rules,
                "srs_rules": sum(counts.values()),
                "rule_counts": counts,
                "bytes": len(binary),
                "sha256": hashlib.sha256(binary).hexdigest(),
                "version": SRS_VERSION,
                "equivalence": "verified",
                "representation_changed": (
                    actual != dat_values
                    or dat_rules != sum(counts.values())
                ),
            }

        output.mkdir(exist_ok=True)
        for filename in filenames:
            compiled = staging / filename
            published = output / filename
            if not published.exists() or published.read_bytes() != compiled.read_bytes():
                compiled.replace(published)
            print(f"Compiled and verified sing-box/{filename}")
        for obsolete in output.glob("*.srs"):
            if obsolete.name not in filenames:
                obsolete.unlink()
    return verified


def write_summary(root, verified):
    geosite_path = root / "metadata/geosite.dat.json"
    status_path = root / "metadata/status.json"
    report_path = root / "STATUS.md"
    geosite = json.loads(geosite_path.read_text(encoding="utf-8"))
    status = json.loads(status_path.read_text(encoding="utf-8"))
    report = report_path.read_text(encoding="utf-8").split(REPORT_MARKER, 1)[0].rstrip()
    dat = next(row for row in status["files"] if row["file"] == "geosite.dat")
    digest = hashlib.sha256((root / "geosite.dat").read_bytes()).hexdigest()
    if digest != geosite["output_sha256"] or digest != dat["sha256"]:
        raise ValueError("sing-box: GeoSite checksum mismatch in build metadata")
    if any(stats["dat_rules"] != geosite["category_counts"][code] for code, stats in verified.items()):
        raise ValueError("sing-box: GeoSite rule count mismatch in build metadata")

    lines = [
        "", "## Проверенные DAT и SRS", "",
        "| Категория | Записей DAT | Записей SRS v2 | SRS, байт | Покрытие |",
        "|---|---:|---:|---:|---|",
    ]
    for code, stats in verified.items():
        coverage = "Эквивалентное представление" if stats["representation_changed"] else "Эквивалентно"
        lines.append(
            f'| `{code}` | {stats["dat_rules"]} | {stats["srs_rules"]} | {stats["bytes"]} | {coverage} |'
        )
    lines.extend(["", f'Общий `geosite.dat` — {dat["bytes"]:,} байт. '
                      'SHA-256 DAT и SRS указаны в [метаданных](metadata/geosite.dat.json).'])
    for path, metadata in ((geosite_path, geosite), (status_path, status)):
        metadata["sing_box"] = verified
        atomic_write(path, (json.dumps(metadata, indent=2, ensure_ascii=False) + "\n").encode())
    atomic_write(report_path, (report + "\n" + REPORT_MARKER + "\n".join(lines) + "\n").encode())


if __name__ == "__main__":
    root = Path.cwd()
    write_summary(root, build(root, sys.argv[1]))
