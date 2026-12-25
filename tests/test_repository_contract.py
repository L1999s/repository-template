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

    def test_bla_guidance_requires_scoped_dry_run_and_release_verification(self):
        instructions = (ROOT / ".github" / "copilot-instructions.md").read_text(encoding="utf-8-sig").casefold()
        readme = (ROOT / "README.md").read_text(encoding="utf-8-sig").casefold()
        self.assertIn("proteção opcional de artefactos com bla", instructions)
        self.assertIn("--dry-run", instructions)
        self.assertIn("não apontes para a raiz do repositório", instructions)
        self.assertIn("desativadas por omissão", instructions)
        self.assertIn("bla-agents", readme)
        self.assertIn("staging", readme)

    def test_graphify_guidance_requires_scope_and_semantic_data_consent(self):
        instructions = (ROOT / ".github" / "copilot-instructions.md").read_text(encoding="utf-8-sig").casefold()
        readme = (ROOT / "README.md").read_text(encoding="utf-8-sig").casefold()
        self.assertIn("graphify e grafos de conhecimento", instructions)
        self.assertIn("exige autorização explícita", instructions)
        self.assertIn("não os incluas no git nem os publiques", instructions)
        self.assertIn("graphify-labs/graphify", readme)
        self.assertIn("quando o utilizador o pedir", readme)


if __name__ == "__main__":
    unittest.main()
