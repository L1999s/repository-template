from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class RepositoryContractTests(unittest.TestCase):
    def test_readme_documents_features_improvements_and_quick_start(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8-sig").casefold()
        self.assertRegex(readme, r"(?m)^# .+")
        self.assertTrue(any(term in readme for term in ("features", "funcionalidades")))
        self.assertTrue(any(term in readme for term in ("latest improvements", "últimas melhorias")))
        self.assertTrue(any(term in readme for term in ("quick start", "início rápido")))

    def test_copilot_instructions_require_ci_on_push_and_pull_request(self):
        instructions = (ROOT / ".github" / "copilot-instructions.md").read_text(encoding="utf-8-sig").casefold()
        self.assertIn("ci", instructions)
        self.assertIn("push", instructions)
        self.assertIn("pull request", instructions)


if __name__ == "__main__":
    unittest.main()
