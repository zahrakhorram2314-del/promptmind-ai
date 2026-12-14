import unittest

from promptmind.providers import LocalProvider, MockProvider


class ProviderTests(unittest.TestCase):
    def test_local_provider_returns_real_rule_based_analysis(self):
        result = LocalProvider().analyze(
            "You are a research assistant. Your goal is to help students.",
            input_type="Idea",
        )
        self.assertEqual(result.input_type, "Idea")
        self.assertGreaterEqual(result.score, 0)
        self.assertLessEqual(result.score, 100)

    def test_mock_provider_is_explicitly_labelled(self):
        result = MockProvider().analyze("A sample input")
        self.assertEqual(result.readiness, "Mock result — not evaluated")
        self.assertIn("not an assessment", result.findings[0])

    def test_mock_provider_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            MockProvider().analyze("   ")


if __name__ == "__main__":
    unittest.main()
