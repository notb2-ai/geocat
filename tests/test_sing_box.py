import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts.build_geosite_lite import parse_geosites
from scripts.build_sing_box import SRS_VERSION, build, site_rule, verify_compiled_rule
from scripts.domain_dedup import FULL
from test_domain_dedup import attr, categories, rule


class CompiledRuleTests(unittest.TestCase):
    def test_accepts_exact_domain_covered_by_same_suffix(self):
        expected = {"domain": ["example.org", "exact.org"], "domain_suffix": ["example.org"]}
        decoded = {"version": SRS_VERSION, "rules": [
            {"domain_suffix": ["example.org"], "domain": ["exact.org"]},
        ]}
        verify_compiled_rule(decoded, expected)

    def test_rejects_changed_rules(self):
        expected = {"domain": ["exact.org"], "domain_suffix": ["example.org"]}
        suffix = {"domain_suffix": ["example.org"]}
        for rules, error in (
            ([suffix], "missing"),
            ([{**suffix, "domain": ["exact.org", "extra.org"]}], "unexpected"),
            ([{**suffix, "domain": ["exact.org", "exact.org"]}], "duplicate"),
            ([{**suffix, "domain": ["exact.org"], "invert": True}], "rule fields"),
            ([suffix, {"domain": ["exact.org"]}], "exactly one"),
        ):
            with self.subTest(rules=rules), self.assertRaisesRegex(ValueError, error):
                verify_compiled_rule({"version": SRS_VERSION, "rules": rules}, expected)


class SingBoxProjectionTests(unittest.TestCase):
    def test_attributes_are_projected_out_and_uncovered_names_survive(self):
        records = [
            rule("vk.com"), rule("adv.vk.com", attributes=(attr("ads"),)),
            rule("ads.vk.com", FULL, (attr("ads"),)),
            rule("exact.test", FULL), rule("notvk.com", FULL),
            rule(r"^rx[0-9]+\.test$", 1), rule("keyword", 0), rule("keyword", 0),
        ]
        _, database = categories(records)
        projected = site_rule(parse_geosites(database)["geocat-ru"])
        self.assertEqual(projected, {
            "domain_suffix": ["vk.com"],
            "domain": ["exact.test", "notvk.com"],
            "domain_regex": [r"^rx[0-9]+\.test$"],
            "domain_keyword": ["keyword"],
        })

    def test_decompiler_singletons_and_legacy_pair(self):
        verify_compiled_rule({"version": 2, "rules": [{"domain_suffix": "example.org", "domain": "exact.net"}]},
                             {"domain_suffix": [".example.org"], "domain": ["example.org", "exact.net"]})
        with self.assertRaisesRegex(ValueError, "unexpected"):
            verify_compiled_rule({"version": 2, "rules": [{"domain_suffix": "example.org"}]},
                                 {"domain_suffix": [".example.org"]})


@unittest.skipUnless(os.environ.get("SING_BOX_COMPILER"), "set SING_BOX_COMPILER to the verified compiler")
class OfficialCompilerTests(unittest.TestCase):
    def test_both_srs_round_trip_match_and_rebuild(self):
        compiler = os.environ["SING_BOX_COMPILER"]
        records = [
            rule("example.com"), rule("api.example.com", FULL, (attr("special"),)),
            rule("example.ru", FULL), rule("example.guru", FULL), rule("exact.net", FULL),
            rule(".legacy.test"), rule("legacy.test", FULL),
            rule("trailing.test."), rule("trailing.test.", FULL),
            rule("UPPER.test"), rule("UPPER.test", FULL),
            rule("пример.орг"), rule("пример.орг", FULL),
            rule(r"^rx[0-9]+\.test$", 1), rule("keyword", 0),
        ]
        _, dat = categories(records)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "geosite.dat").write_bytes(dat)
            build(root, compiler)
            outputs = sorted((root / "sing-box").glob("*.srs"))
            self.assertEqual([path.name for path in outputs], ["geocat-ru.srs", "geocat-tld.srs"])
            initial = [path.read_bytes() for path in outputs]
            build(root, compiler)
            self.assertEqual([path.read_bytes() for path in outputs], initial)

            for path in outputs:
                cases = {
                    "example.com": True, "api.example.com": True, "notexample.com": False,
                    "example.com.net": False, "example.guru": True, "foo.example.guru": False,
                    "example.ru": True, "other.ru": path.name == "geocat-tld.srs",
                    "foo.exact.net": False, "legacy.test": True, "sub.legacy.test": True,
                    "foo.keyword.net": True, "rx1.test": True,
                }
                for domain, matches in cases.items():
                    with self.subTest(path=path.name, domain=domain):
                        output = subprocess.run(
                            [compiler, "rule-set", "match", "-f", "binary", str(path), domain],
                            capture_output=True, text=True, check=True,
                        )
                        self.assertEqual("match rules.[0]:" in output.stderr, matches, output.stderr)

            # A decompilation mismatch in the second category must leave both binaries untouched.
            verify = verify_compiled_rule
            calls = 0

            def reject_second(decoded, expected):
                nonlocal calls
                calls += 1
                if calls == 2:
                    decoded["rules"][0]["domain_suffix"] = ["unexpected.test"]
                verify(decoded, expected)

            with patch("scripts.build_sing_box.verify_compiled_rule", side_effect=reject_second):
                with self.assertRaisesRegex(ValueError, "unexpected"):
                    build(root, compiler)
            self.assertEqual([path.read_bytes() for path in outputs], initial)
