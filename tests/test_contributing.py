import os
import unittest


class TestContributingGuide(unittest.TestCase):

    def test_contributing_file_exists(self):
        """Verify CONTRIBUTING.md exists in repository root."""
        self.assertTrue(os.path.exists("CONTRIBUTING.md"), "CONTRIBUTING.md file should exist")

    def test_contributing_file_content(self):
        """Verify CONTRIBUTING.md contains required sections."""
        with open("CONTRIBUTING.md", "r", encoding="utf-8") as f:
            content = f.read()

        self.assertGreater(len(content), 0, "CONTRIBUTING.md should not be empty")
        self.assertIn("Contributing", content)
        self.assertIn("Getting Started", content)
        self.assertIn("Pull Requests", content)

    def test_readme_links_contributing(self):
        """Verify README.md links to CONTRIBUTING.md."""
        with open("README.md", "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn("CONTRIBUTING.md", content, "README.md should link to CONTRIBUTING.md")


if __name__ == "__main__":
    unittest.main()
