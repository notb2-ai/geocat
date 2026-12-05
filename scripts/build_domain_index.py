"""Export the verified GeoSite database for the browser domain checker."""

import hashlib
import json
from pathlib import Path

from scripts.build_geosite_lite import AGGREGATE_CODES, atomic_write, parse_geosites
from scripts.diff_inspector import TYPE_NAMES, geosite_items


def build(root):
    metadata = json.loads((root / "metadata/geosite.dat.json").read_text())
    status = json.loads((root / "metadata/status.json").read_text())
    database = (root / "geosite.dat").read_bytes()
    digest = hashlib.sha256(database).hexdigest()
    geosite_status = next(row for row in status["files"] if row["file"] == "geosite.dat")
    if digest != metadata["output_sha256"] or digest != geosite_status["sha256"]:
        raise ValueError("Domain index: GeoSite checksum mismatch")

    entries = parse_geosites(database)
    if set(entries) != {*metadata["selected_categories"], *AGGREGATE_CODES}:
        raise ValueError("Domain index: unexpected GeoSite categories")

    categories = {}
    for code, entry in entries.items():
        rules = geosite_items(entry)
        if sum(rules.values()) != metadata["category_counts"][code]:
            raise ValueError(f"Domain index: unexpected rule count for {code}")
        # Attributes are irrelevant when matching the whole, unfiltered category.
        categories[code] = sorted({(TYPE_NAMES[kind], value) for kind, value, _, _ in rules})

    index = {
        "version": 1,
        "checkedAt": status["checked_at_moscow"],
        "release": metadata["release_tag"],
        "sha256": digest,
        "manual": metadata["manual_domains"],
        "categories": categories,
    }
    data = json.dumps(index, ensure_ascii=False, separators=(",", ":")) + "\n"
    atomic_write(root / "metadata/domain-index.json", data.encode("utf-8"))


if __name__ == "__main__":
    build(Path.cwd())
