"""Compile the aggregate GeoCat GeoSite categories for sing-box."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from scripts.build_geosite_lite import AGGREGATE_CODES, domain_records, domain_rule, parse_geosites
from scripts.domain_dedup import FULL, ROOT_DOMAIN, deduplicate, verify_coverage


# Xray Domain.Type: Plain, Regex, RootDomain, Full.
DOMAIN_FIELDS = ("domain_keyword", "domain_regex", "domain_suffix", "domain")
SRS_VERSION = 2


def site_rule(entry):
    projected = {}
    for domain in domain_records(entry):
        kind, value, _, _ = domain_rule(domain)
        if (kind >= len(DOMAIN_FIELDS) or not value
                or (kind in (ROOT_DOMAIN, FULL) and any(mark in value for mark in "\r\n"))):
            raise ValueError(f"Invalid GeoSite rule: {kind}, {value!r}")
        # sing-box matches the unfiltered category and has no protobuf metadata.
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
            verify_compiled_rule(json.loads(decoded.read_text(encoding="utf-8")), rule)

        output.mkdir(exist_ok=True)
        for filename in filenames:
            (staging / filename).replace(output / filename)
            print(f"Compiled and verified sing-box/{filename}")
        for obsolete in output.glob("*.srs"):
            if obsolete.name not in filenames:
                obsolete.unlink()


if __name__ == "__main__":
    build(Path.cwd(), sys.argv[1])
