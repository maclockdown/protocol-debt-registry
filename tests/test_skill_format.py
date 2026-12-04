import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert match, "SKILL.md has no frontmatter"
    return yaml.safe_load(match.group(1))


class SkillFormatTests(unittest.TestCase):
    def setUp(self):
        self.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.meta = frontmatter(self.skill)

    def test_required_fields(self):
        self.assertEqual(self.meta["name"], "protocol-debt-registry")
        self.assertLessEqual(len(self.meta["name"]), 64)
        self.assertLessEqual(len(self.meta["description"]), 1024)

    def test_invocation_documented(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("/protocol-debt-registry", readme)
        self.assertIn("/protocol-debt-registry", self.skill)

    def test_adapters_point_to_skill(self):
        for path in (ROOT / "adapters").iterdir():
            if path.name == "README.md":
                continue
            self.assertIn("protocol-debt-registry/SKILL.md", path.read_text(encoding="utf-8"), path.name)

    def test_no_network_code(self):
        for path in (ROOT / "scripts").glob("*.py"):
            text = path.read_text(encoding="utf-8")
            for banned in ("import requests", "import urllib", "import socket", "import http"):
                self.assertNotIn(banned, text, path.name)

    def test_untested_platforms_not_claimed_tested(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for line in readme.splitlines():
            if line.startswith("| ") and any(n in line for n in ("Codex", "Copilot", "Gemini", "Cursor")):
                self.assertIn("Untested", line)


if __name__ == "__main__":
    unittest.main()
