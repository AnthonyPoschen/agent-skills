"""Exercise reference discovery through the same CLI used by skill sync."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate-skills.py"


class ReferenceValidation(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.skill = Path(temp.name) / "example"
        self.refs = self.skill / "references"
        self.refs.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text(
            "---\nname: example\ndescription: Exercise a feature.\n---\n"
            "[Guide](./references/guide.md#usage)\n"
        )
        self.guide = self.refs / "guide.md"

    def validate(self):
        return subprocess.run(
            [sys.executable, str(VALIDATOR), "--skill-dir", str(self.skill)],
            capture_output=True, text=True,
        )

    def test_guide_finds_nested_example_relative_to_itself(self):
        example = self.refs / "examples" / "feature.md"
        example.parent.mkdir()
        example.write_text("[Guide](../guide.md)\n")
        self.guide.write_text(
            "## Usage\n[Example](examples/feature.md)\n"
            "```markdown\n[Template](target-project.md)\n```\n"
        )
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_broken_guide_link_names_source_and_target(self):
        self.guide.write_text("[Example](examples/missing.md)\n")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("guide.md", result.stderr)
        self.assertIn("examples/missing.md", result.stderr)

    def test_second_guide_requires_a_direct_link(self):
        self.guide.write_text("[Other](other.md)\n")
        (self.refs / "other.md").write_text("# Other\n")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("references/other.md", result.stderr)
        self.assertIn("SKILL.md", result.stderr)


if __name__ == "__main__":
    unittest.main()
