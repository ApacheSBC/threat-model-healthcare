import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate import ROOT, validate


class DocumentationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for path in ROOT.rglob("*.md"):
            dest = self.root / path.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dest)
        self.addCleanup(self.temp.cleanup)

    def change(self, path, old, new):
        p = self.root / path
        content = p.read_text()
        self.assertIn(old, content)
        p.write_text(content.replace(old, new, 1))

    def test_reference_passes(self):
        self.assertIn("31 threat scenarios", validate(self.root))

    def test_wrong_score_rejected(self):
        self.change("templates/risk-register.md", "| 4 | 5 | 20 | Critical |", "| 4 | 5 | 21 | Critical |")
        with self.assertRaisesRegex(ValueError, "score is not"):
            validate(self.root)

    def test_mismatched_priority_rejected(self):
        self.change("templates/stride-threats.md", "TB1/TB2 | High | Critical |", "TB1/TB2 | High | Medium |")
        with self.assertRaisesRegex(ValueError, "priority mismatch"):
            validate(self.root)

    def test_missing_control_rejected(self):
        p = self.root / "templates/control-mapping.md"
        p.write_text("\n".join(line for line in p.read_text().splitlines() if not line.startswith("| I1 |")))
        with self.assertRaisesRegex(ValueError, "control row"):
            validate(self.root)

    def test_broken_link_rejected(self):
        self.change("README.md", "(reports/threat-model-report.md)", "(reports/missing.md)")
        with self.assertRaisesRegex(ValueError, "broken link"):
            validate(self.root)

    def test_unclosed_diagram_rejected(self):
        p = self.root / "diagrams/architecture2.md"
        p.write_text(p.read_text().replace("\n```\n", "\n", 1))
        with self.assertRaisesRegex(ValueError, "unclosed fenced block"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
