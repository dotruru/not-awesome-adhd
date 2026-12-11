"""Docs contract: the list only links to checked sources, and the experience form warns that issues are public."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKED = "".join(p.read_text() for p in (ROOT / "sources").glob("factcheck-*.md"))


class RepoDocs(unittest.TestCase):
    def test_list_links_only_to_checked_sources(self):
        urls = re.findall(r"\((https?://[^)\s]+)\)", (ROOT / "list.md").read_text())
        self.assertGreater(len(urls), 5)
        for u in urls:
            self.assertIn(u, CHECKED, f"{u} was never fact-checked")

    def test_experience_form_warns_issues_are_public(self):
        form = (ROOT / ".github/ISSUE_TEMPLATE/add-my-experience.yml").read_text().lower()
        self.assertIn("issues are public", form)
        self.assertIn("leave out names, places", form)

    def test_number_form_asks_for_a_source(self):
        form = (ROOT / ".github/ISSUE_TEMPLATE/number-is-wrong.yml").read_text().lower()
        self.assertIn("source", form)
        self.assertRegex(form, r"required:\s*true")

    def test_contributing_names_both_files(self):
        text = (ROOT / "CONTRIBUTING.md").read_text()
        self.assertIn("index.html", text)
        self.assertIn("steps/", text)
        self.assertIn("python3 tools/check_sync.py", text)


if __name__ == "__main__":
    unittest.main()
