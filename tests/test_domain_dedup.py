import itertools
import unittest

from scripts import build_geosite_lite as geo
from scripts.build_all import validate_aggregate, validate_aggregates
from scripts.domain_dedup import FULL, ROOT_DOMAIN
from scripts.diff_inspector import annotate_aggregate_changes, diff_file, render_diffs


def rule(value, kind=ROOT_DOMAIN, attributes=(), extra=b""):
    return (b"\x08" + geo.varint_write(kind) + geo.length_delimited(2, value.encode())
            + b"".join(geo.length_delimited(3, attribute) for attribute in attributes) + extra)


def categories(records):
    source = geo.length_delimited(1, geo.encode_category("upstream", records))
    output = geo.append_aggregate(source, ())
    return source, output


def attr(key, value=b"\x10\x01"):
    return geo.length_delimited(1, key.encode()) + value


class DomainDeduplicationTests(unittest.TestCase):
    def assert_optimized(self, pairs, kept):
        records = [rule(value, kind) for kind, value in pairs]
        optimized = geo.optimize_category(geo.AGGREGATE_CODE, geo.unique_domains(records))
        expected = [rule(value, kind) for kind, value in kept]
        self.assertEqual(list(geo.domain_records(optimized)), expected)
        validate_aggregate(records, optimized)

    def test_exact_and_nested_suffixes(self):
        pairs = [
            (FULL, "example.com"), (FULL, "example.com"), (FULL, "api.example.com"),
            (ROOT_DOMAIN, "v2.api.example.com"), (ROOT_DOMAIN, "api.example.com"),
            (ROOT_DOMAIN, "example.com"), (ROOT_DOMAIN, "example.com"),
        ]
        self.assert_optimized(pairs, [(ROOT_DOMAIN, "example.com")])

    def test_full_does_not_cover_names_and_no_parent_is_synthesized(self):
        pairs = [
            (FULL, "example.com"), (FULL, "api.example.com"),
            (ROOT_DOMAIN, "a.example.com"), (ROOT_DOMAIN, "b.example.com"),
        ]
        self.assert_optimized(pairs, pairs)

    def test_dns_label_boundaries_and_single_label_roots(self):
        kept = [
            (ROOT_DOMAIN, "example.com"), (FULL, "notexample.com"), (FULL, "example.com.net"),
            (ROOT_DOMAIN, "ru"), (FULL, "guru"), (FULL, "example.guru"), (FULL, "ru.com"),
            (FULL, "russia.com"),
        ]
        self.assert_optimized(kept + [(FULL, "example.ru"), (ROOT_DOMAIN, "api.example.ru")], kept)

    def test_dots_case_and_idn_are_preserved_punycode_is_labeled(self):
        kept = [
            (ROOT_DOMAIN, "example.com"), (ROOT_DOMAIN, ".example.com"),
            (FULL, "api.example.com."), (FULL, ".api.example.com"),
            (FULL, "api.EXAMPLE.COM"), (ROOT_DOMAIN, "EXAMPLE.COM"), (FULL, "sub.EXAMPLE.COM"),
            (ROOT_DOMAIN, "пример.рф"), (FULL, "под.пример.рф"),
            (ROOT_DOMAIN, "xn--e1afmkfd.xn--p1ai"), (FULL, "api..example.com"),
        ]
        self.assert_optimized(kept + [(FULL, "sub.xn--e1afmkfd.xn--p1ai")], kept)

    def test_attributes_and_unknown_fields_preserve_original_bytes(self):
        a, b = attr("special"), attr("value", b"\x18\x05")
        unknown_attr = attr("special", b"\x10\x01\x20\x0f")
        opaque = b"\x2b\x30\x07\x2c"  # Unknown protobuf group.
        parent = rule("example.com", attributes=(a, b))
        opaque_parent = rule("example.net", extra=opaque)
        kept = [
            parent, rule("different.example.com", FULL, (a,)),
            rule("unfiltered.example.com", FULL),
            rule("value.example.com", FULL, (a, attr("value", b"\x18\x06"))),
            rule("unknown-attr.example.com", FULL, (unknown_attr, b)),
            rule("opaque.example.com", FULL, (a, b), opaque),
            opaque_parent, rule("api.example.net", FULL, extra=opaque),
            rule("clean.example.net", FULL),
        ]
        records = kept + [parent, opaque_parent, rule("same.example.com", FULL, (b, a))]
        optimized = geo.optimize_category(geo.AGGREGATE_CODE, geo.unique_domains(records))
        self.assertEqual(list(geo.domain_records(optimized)), kept)
        stats, _ = validate_aggregate(records, optimized)
        self.assertEqual(stats["removed_full"], 1)
        self.assertEqual(stats["retained_conservative"], 8)

    def test_regexp_keyword_and_unrecognized_type_are_opaque_to_suffix_optimization(self):
        kept = [(ROOT_DOMAIN, "example.com"), (1, r"\.example\.com$"), (0, "example.com"),
                (6, "api.example.com")]
        self.assert_optimized(kept + kept, kept)

    def test_order_independence_and_idempotence(self):
        records = [rule("a.example.com"), rule("example.com"), rule("example.net"), rule("a.example.com", FULL)]
        kept = {records[1], records[2]}
        for permutation in itertools.permutations(records):
            optimized = geo.optimize_category(geo.AGGREGATE_CODE, geo.unique_domains(permutation))
            unique = geo.unique_domains(geo.domain_records(optimized))
            self.assertEqual({wire for wire, _ in unique.values()}, kept)
            self.assertEqual(geo.optimize_category(geo.AGGREGATE_CODE, unique), optimized)

    def test_aggregate_statistics_and_fixed_zones(self):
        outside = rule("api.example.com", FULL)
        inside = rule("api.example.ru")
        root = rule("example.com")
        records = [root, root, outside, inside, inside, rule("ru", attributes=(attr("x"),))]
        source, output = categories(records)
        entries = geo.parse_geosites(output)
        self.assertTrue(output.startswith(source))
        self.assertEqual(list(geo.domain_records(entries[geo.AGGREGATE_CODE])), [root, rule("ru")])
        zones = [geo.root_domain(zone) for zone in geo.TLD_SUFFIXES]
        self.assertEqual(len(set(zones)), 11)
        self.assertEqual(list(geo.domain_records(entries[geo.TLD_CODE])), zones + [root])
        stats, witnesses = validate_aggregates(geo.parse_geosites(source), entries, ("upstream",), ())
        expected = {
            geo.AGGREGATE_CODE: (6, 4, 2, 2, 0, 1, 1, 0, 66.67),
            geo.TLD_CODE: (17, 13, 12, 3, 1, 0, 1, 0, 29.41),
        }
        keys = ("before", "before_semantic", "after", "identical_duplicates", "covered_by_fixed_tld",
                "removed_root_domain", "removed_full", "retained_conservative", "reduction_percent")
        for code, values in expected.items():
            self.assertEqual(tuple(stats[code][key] for key in keys), values)
            self.assertEqual(stats[code]["equivalence"], "verified")
            self.assertEqual(stats[code]["removed_attributes"], 1)
            self.assertEqual(stats[code]["records_with_removed_attributes"], 1)
            self.assertEqual(witnesses[code], {
                geo.domain_rule(outside): geo.domain_rule(root),
                geo.domain_rule(inside): geo.domain_rule(rule("ru")),
            })

    def test_validator_rejects_loss_expansion_and_remaining_redundancy(self):
        parent, child = rule("a.example.com"), rule("api.a.example.com", FULL)
        records = [parent, child]
        for output, error in (
            ([child], "missing.*a.example.com"),
            ([rule("example.com"), parent], "unexpected.*example.com"),
            ([parent, child], "redundant.*api.a.example.com"),
            ([parent, parent], "duplicate"),
        ):
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                validate_aggregate(records, geo.encode_category(geo.AGGREGATE_CODE, output))

    def test_validator_rejects_wire_rewrite_and_missing_fixed_zone(self):
        root = rule("example.com")
        alternate = geo.length_delimited(2, b"example.com") + b"\x08\x02"
        with self.assertRaisesRegex(ValueError, "unexpected protobuf"):
            validate_aggregate([root], geo.encode_category(geo.AGGREGATE_CODE, [alternate]))
        source, output = categories([root])
        entries = geo.parse_geosites(output)
        entries[geo.TLD_CODE] = geo.encode_category(geo.TLD_CODE, [root])
        with self.assertRaisesRegex(ValueError, "geocat-tld: missing.*11"):
            validate_aggregates(geo.parse_geosites(source), entries, ("upstream",), ())

    def test_strip_attributes_keeps_wire_data_and_is_idempotent(self):
        unknown = b"\x2b\x30\x07\x2c"
        prefix = geo.length_delimited(2, b"example.net") + unknown
        full_type = b"\x08\x03"
        record = prefix + geo.length_delimited(3, attr("first")) + full_type
        record += geo.length_delimited(3, attr("second", b"\x18\x07"))
        self.assertEqual(geo.strip_domain_attributes(record), (prefix + full_type, 2))
        self.assertEqual(geo.strip_domain_attributes(prefix + full_type), (prefix + full_type, 0))

    def test_aggregate_cleans_all_types_and_restores_child_when_parent_disappears(self):
        first, second = attr("one"), attr("two")
        parent = rule("example.com", attributes=(first,))
        child = rule("api.example.com", FULL, (second,))
        child_suffix = rule("sub.example.com", attributes=(first,))
        taken = [
            rule("other.org", FULL), rule("other.org", FULL, (first,)),
            rule("other.org", FULL, (second,)),
            rule("elsewhere.org", attributes=(first, second)),
            rule(r"^example\.com$", 1, (first,)), rule(r"^example\.com$", 1, (second,)),
            rule("example", 0, (second,)),
        ]
        for earlier, retained in (([parent, child, child_suffix], [rule("example.com")]),
                                 ([child, child_suffix], [rule("api.example.com", FULL), rule("sub.example.com")])):
            source, database = categories(earlier + taken)
            entries = geo.parse_geosites(database)
            source_entries = geo.parse_geosites(source)
            self.assertEqual(entries["upstream"], source_entries["upstream"])
            self.assertEqual(list(geo.domain_records(entries["upstream"])), earlier + taken)
            kept = retained + [rule("other.org", FULL), rule("elsewhere.org"),
                               rule(r"^example\.com$", 1), rule("example", 0)]
            self.assertEqual(list(geo.domain_records(entries[geo.AGGREGATE_CODE])), kept)
            self.assertEqual(list(geo.domain_records(entries[geo.TLD_CODE])),
                             list(map(geo.root_domain, geo.TLD_SUFFIXES)) + kept)
            stats, _ = validate_aggregates(source_entries, entries, ("upstream",), ())
            self.assertEqual(stats[geo.AGGREGATE_CODE]["identical_duplicates"], 3)
            self.assertEqual(stats[geo.AGGREGATE_CODE]["removed_attributes"], len(earlier) + 7)

    def test_tld_validator_checks_full_unfiltered_input(self):
        genuine = rule("foo.ru.", FULL)
        source, database = categories([genuine])
        entries = geo.parse_geosites(database)
        zones = list(map(geo.root_domain, geo.TLD_SUFFIXES))
        entries[geo.TLD_CODE] = geo.encode_category(geo.TLD_CODE, zones)
        with self.assertRaisesRegex(ValueError, r"geocat-tld: missing.*foo.ru"):
            validate_aggregates(geo.parse_geosites(source), entries, ("upstream",), ())

    def test_unknown_fields_survive_dat_preparation_even_inside_fixed_zones(self):
        extra = b"\x20\x01"
        source, database = categories([rule("opaque.ru", FULL, (attr("special"),), extra)])
        entries = geo.parse_geosites(database)
        clean = rule("opaque.ru", FULL, extra=extra)
        for code in geo.AGGREGATE_CODES:
            self.assertIn(clean, geo.domain_records(entries[code]))
        validate_aggregates(geo.parse_geosites(source), entries, ("upstream",), ())

    def test_diff_displays_attribute_cleanup_and_dedup_separately_from_coverage_changes(self):
        first, second = attr("one"), attr("two")
        records = [rule("example.com"), rule("child.example.com", FULL, (first,)),
                   rule("exact.net", FULL, (first,)), rule("exact.net", FULL, (second,)),
                   rule("one.ru", FULL, (first,)), rule("without-parent.net", FULL)]
        source, database = categories(records[:-1])
        old = source + geo.length_delimited(1, geo.encode_category(geo.TLD_CODE, records))
        current = geo.parse_geosites(database)
        _, witnesses = validate_aggregates(geo.parse_geosites(source), current, ("upstream",), ())
        diff = diff_file("geosite.dat", old, database)
        annotate_aggregate_changes(diff, current, witnesses)
        report = "\n".join(render_diffs([diff]))
        self.assertIn("атрибуты удалены у 1 зап.", report)
        self.assertIn("объединено после очистки атрибутов — 1 зап.", report)
        self.assertNotIn("➖ <code>full:exact.net", report)
        self.assertIn("семантическая оптимизация, покрыто <code>domain:example.com</code>", report)
        self.assertIn("TLD-оптимизация, покрыто <code>domain:ru</code>", report)
        self.assertIn("➖ <code>full:without-parent.net</code>\n", report)
