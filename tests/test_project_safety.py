import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ProjectSafetyTests(unittest.TestCase):
    def setUp(self):
        self.compose = (ROOT / "docker-compose.yml").read_text()

    def test_dns_ports_are_loopback_bound(self):
        self.assertIn('"127.0.0.1:5353:53/tcp"', self.compose)
        self.assertIn('"127.0.0.1:5353:53/udp"', self.compose)

    def test_admin_ui_is_loopback_bound(self):
        self.assertIn('"127.0.0.1:3000:3000/tcp"', self.compose)
        self.assertIn('"127.0.0.1:3001:80/tcp"', self.compose)

    def test_no_public_dot_doh_ports(self):
        self.assertNotIn('"853:853', self.compose)
        self.assertNotIn('"443:443', self.compose)

    def test_container_image_is_version_pinned(self):
        self.assertRegex(
            self.compose,
            r"(?m)^\s*image:\s*adguard/adguardhome:v[0-9]+\.[0-9]+\.[0-9]+@sha256:[a-f0-9]{64}\s*$",
        )
        self.assertNotRegex(self.compose, r"(?m)^\s*image:.*:latest\s*$")

    def test_container_hardening_is_present(self):
        self.assertIn("no-new-privileges:true", self.compose)
        self.assertRegex(self.compose, r"(?m)^\s*cap_drop:\s*$")
        self.assertRegex(self.compose, r"(?m)^\s*- ALL\s*$")
        self.assertIn("NET_BIND_SERVICE", self.compose)
        self.assertNotIn("privileged: true", self.compose)
        self.assertNotIn("network_mode: host", self.compose)

    def test_public_readiness_is_explicitly_blocked(self):
        doc = (ROOT / "docs" / "PUBLIC_READINESS.md").read_text()
        self.assertIn("NOT READY", doc)
        self.assertIn("no public endpoint is deployed", doc)

    def test_runtime_state_is_ignored(self):
        ignore = (ROOT / ".gitignore").read_text()
        self.assertIn("conf/", ignore)
        self.assertIn("work/", ignore)

    def test_rattle_contract_exists(self):
        contract = (ROOT / "tests" / "acceptance.rattle").read_text()
        self.assertIn('SUITE "HarrisDNS local-only safety"', contract)
        self.assertIn("Public release gate", contract)


if __name__ == "__main__":
    unittest.main()
