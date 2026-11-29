import datetime
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "validate_registry.py"
sys.path.insert(0, str(ROOT / "scripts"))
import validate_registry as v  # noqa: E402

TODAY = datetime.date(2026, 11, 29)

BASE = {
    "id": "TEST-01",
    "assumption": "input text cannot reach the privileged call",
    "boundary": "layer a -> layer b",
    "origin": "external caller",
    "interpretation": "treated as data",
    "invoked_authority": "privileged call",
    "status": "unverified",
    "evidence_level": "B",
    "ladder_rung": "reachable",
    "owner": "someone",
    "review_by": "2027-01-31",
    "compensating_control": None,
}


def run(entry, **changes):
    item = dict(BASE)
    item.update(changes)
    return v.check_entry(item, TODAY)


class ValidatorTests(unittest.TestCase):
    def test_valid_entry(self):
        errors, _ = run({})
        self.assertEqual(errors, [])

    def test_missing_owner_is_error(self):
        item = dict(BASE)
        del item["owner"]
        errors, _ = v.check_entry(item, TODAY)
        self.assertTrue(any("owner" in e for e in errors))

    def test_expired_supported_is_error(self):
        errors, _ = run({}, status="supported", review_by="2026-01-01", evidence_level="A")
        self.assertTrue(any("review_by has passed" in e for e in errors))

    def test_expired_unverified_is_warning(self):
        errors, warnings = run({}, review_by="2026-01-01")
        self.assertEqual(errors, [])
        self.assertTrue(any("passed" in w for w in warnings))

    def test_demonstrated_needs_oracle_and_level_a(self):
        errors, _ = run({}, ladder_rung="demonstrated", evidence_level="B")
        self.assertTrue(any("oracle" in e for e in errors))
        self.assertTrue(any("evidence_level A" in e for e in errors))

    def test_supported_on_level_c_is_error(self):
        errors, _ = run({}, status="supported", evidence_level="C")
        self.assertTrue(any("level C" in e for e in errors))

    def test_unknown_field_is_error(self):
        errors, _ = run({}, extra="x")
        self.assertTrue(any("unknown field" in e for e in errors))

    def test_bad_enum_is_error(self):
        errors, _ = run({}, ladder_rung="exploited")
        self.assertTrue(any("ladder_rung" in e for e in errors))


class ExampleFilesTests(unittest.TestCase):
    def test_examples_validate(self):
        for path in sorted((ROOT / "examples").glob("*.yaml")):
            with self.subTest(path=path.name):
                result = subprocess.run(
                    [sys.executable, "-I", str(SCRIPT), str(path), "--today", "2026-11-29"],
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_bad_file_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.yaml"
            bad.write_text("not: a list", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-I", str(SCRIPT), str(bad)], capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
