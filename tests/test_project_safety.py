import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ProjectSafetyTests(unittest.TestCase):
    def test_dns_ports_are_loopback_bound(self):
        compose = (ROOT / "docker-compose.yml").read_text()
        self.assertIn('"127.0.0.1:5353:53/tcp"', compose)
        self.assertIn('"127.0.0.1:5353:53/udp"', compose)

    def test_admin_ui_is_loopback_bound(self):
        compose = (ROOT / "docker-compose.yml").read_text()
        self.assertIn('"127.0.0.1:3000:3000/tcp"', compose)
        self.assertIn('"127.0.0.1:3001:80/tcp"', compose)

    def test_no_public_dot_doh_ports(self):
        compose = (ROOT / "docker-compose.yml").read_text()
        self.assertNotIn('"853:853', compose)
        self.assertNotIn('"443:443', compose)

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
