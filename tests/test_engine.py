import unittest
from promptmind.engine import analyze


class AnalyzeTests(unittest.TestCase):
    def test_empty_input_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze("   ")

    def test_result_has_required_contract(self):
        result = analyze("Build an AI study assistant for university students.", "Idea").to_dict()
        for key in ("score", "summary", "findings", "output"):
            self.assertIn(key, result)
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)

    def test_professional_draft_contains_safety_section(self):
        result = analyze("Create an agent that summarizes research papers.")
        self.assertIn("# Constraints and safety", result.output)


if __name__ == "__main__":
    unittest.main()
