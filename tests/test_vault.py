from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.check_vault import validate


class VaultTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("index.md", self.note("Home", "[[Concepts/Example|Example]]"))
        self.write("Concepts/Example.md", self.note("Example", "[[Sources/Video]]"))
        self.write("Sources/Video.md", self.note("Video", "", "url: https://example.com\naccessed: 2026-11-29\n"))

    def note(self, title, body, extra=""):
        return f"---\ntitle: {title}\naliases: []\ntags:\n  - example\nvisibility: public\npublish: true\n{extra}---\n{body}\n"

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_obsidian_multiline_properties_and_wikilinks(self):
        self.assertEqual([], validate(self.root, "public"))

    def test_rejects_private_content_and_raw_captures(self):
        self.write("index.md", self.note("Home", "").replace("visibility: public", "visibility: private"))
        self.write("Attachments/raw.vtt", "WEBVTT\n")
        errors = "\n".join(validate(self.root, "public"))
        self.assertIn("visibility must be public", errors)
        self.assertIn("raw transcripts", errors)

    def test_broken_and_ambiguous_wikilinks_and_escape(self):
        self.write("index.md", self.note("Home", "[[Absent]] [[Example]] [[../outside]]"))
        self.write("Maps/Example.md", self.note("Another example", ""))
        errors = "\n".join(validate(self.root, "public"))
        self.assertIn("broken link: Absent", errors)
        self.assertIn("ambiguous link: Example", errors)
        self.assertIn("link leaves the vault", errors)

    def test_rejects_duplicate_publication_properties(self):
        self.write("index.md", self.note("Home", "", "publish: false\n"))
        self.assertTrue(any("duplicate property" in error for error in validate(self.root, "public")))

    def test_ignores_template_examples_and_code_links(self):
        self.write("Templates/Concept.md", "[[{{title}}]]")
        self.write("index.md", self.note("Home", "```\n[[Missing]]\n```"))
        self.assertEqual([], validate(self.root, "public"))

    def test_vault_relative_note_names_can_contain_dots_and_spaces(self):
        self.write("Concepts/API 1.2.md", self.note("API 1.2", "[[Sources/Video#Original|Source]]"))
        self.write("index.md", self.note("Home", "[[Concepts/API 1.2|Versioned note]]"))
        self.assertEqual([], validate(self.root, "public"))


if __name__ == "__main__":
    unittest.main()
