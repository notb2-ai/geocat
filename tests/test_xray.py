"""Optional routing integration against a local official Xray executable."""

import json
import os
from pathlib import Path
import re
import socket
import subprocess
import tempfile
import time
import unittest

from scripts.domain_dedup import FULL
from test_domain_dedup import attr, categories, rule


@unittest.skipUnless(os.environ.get("XRAY_BINARY"), "set XRAY_BINARY to the verified Xray executable")
class XrayRoutingTests(unittest.TestCase):
    def assert_routes(self, assets, category, cases):
        with socket.socket() as reserve:
            reserve.bind(("127.0.0.1", 0))
            port = reserve.getsockname()[1]
        access = assets / "access.log"
        access.unlink(missing_ok=True)
        config = assets / "xray.json"
        config.write_text(json.dumps({
            "log": {"access": str(access), "loglevel": "warning"},
            "inbounds": [{"listen": "127.0.0.1", "port": port, "protocol": "socks", "tag": "probe"}],
            "outbounds": [{"protocol": "blackhole", "tag": tag} for tag in ("miss", "hit")],
            "routing": {"domainStrategy": "AsIs", "rules": [{
                "type": "field", "domain": [f"geosite:{category}"], "outboundTag": "hit",
            }]},
        }))
        with subprocess.Popen(
            [os.environ["XRAY_BINARY"], "run", "-c", config],
            env={**os.environ, "XRAY_LOCATION_ASSET": str(assets)},
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        ) as process:
            try:
                for _ in range(100):
                    if process.poll() is not None:
                        self.fail(process.stdout.read().decode(errors="replace"))
                    try:
                        socket.create_connection(("127.0.0.1", port), timeout=0.1).close()
                        break
                    except ConnectionRefusedError:
                        time.sleep(0.02)
                else:
                    self.fail("Xray failed to listen on loopback")
                for name, match in cases.items():
                    with self.subTest(category=category, domain=name):
                        address = name.encode("ascii")
                        with socket.create_connection(("127.0.0.1", port), timeout=1) as conn, conn.makefile("rb") as wire:
                            conn.sendall(b"\x05\x01\x00")
                            self.assertEqual(wire.read(2), b"\x05\x00")
                            conn.sendall(b"\x05\x01\x00\x03" + bytes([len(address)]) + address + b"\x00\x50")
                            self.assertEqual(wire.read(2), b"\x05\x00")
                        pattern = re.compile(r"accepted tcp:" + re.escape(name) + r":80 \[probe (?:->|>>) (hit|miss)\]")
                        for _ in range(30):
                            if access.exists() and (routed := pattern.search(access.read_text())):
                                self.assertEqual(routed[1] == "hit", match)
                                break
                            time.sleep(0.01)
                        else:
                            self.fail(f"No Xray route logged for {name}")
            finally:
                process.terminate()
                process.wait(timeout=5)

    def test_unfiltered_aggregates_and_original_attribute_filter(self):
        tag = attr("ads")
        _, data = categories([
            rule("example.com"), rule("ads.example.com", FULL, (tag,)),
            rule("ads.example.ru", FULL, (tag,)), rule("OTHER.net", FULL), rule("UPPER.test"),
        ])
        with tempfile.TemporaryDirectory() as directory:
            assets = Path(directory)
            (assets / "geosite.dat").write_bytes(data)
            cases = {"example.com": True, "ads.example.com": True, "ads.example.ru": True,
                     "other.net": True, "other.ru": False, "example.guru": False,
                     "notexample.com": False, "sub.other.net": False, "sub.upper.test": True}
            self.assert_routes(assets, "geocat-ru", cases)
            self.assert_routes(assets, "geocat-tld", {**cases, "other.ru": True})
            self.assert_routes(assets, "upstream@ads", {
                **dict.fromkeys(cases, False), "ads.example.com": True, "ads.example.ru": True,
            })
