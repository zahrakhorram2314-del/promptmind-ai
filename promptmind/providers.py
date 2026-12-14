"""Provider abstraction for PromptMind AI.

The application depends on this small interface rather than a specific model
vendor. The local provider is the production path for this API-free MVP.
The mock provider is intended for tests and UI development only.
"""
from __future__ import annotations

from typing import Protocol

from promptmind.engine import Analysis, Criterion, analyze


class AnalysisProvider(Protocol):
    """Contract implemented by every PromptMind analysis provider."""

    def analyze(self, text: str, input_type: str = "Prompt") -> Analysis:
        """Return a structured analysis for the supplied text."""
        ...


class LocalProvider:
    """Run PromptMind's transparent, deterministic Python heuristics."""

    name = "local"

    def analyze(self, text: str, input_type: str = "Prompt") -> Analysis:
        return analyze(text, input_type=input_type)


class MockProvider:
    """Return a predictable sample result for tests and interface previews.

    This provider does not analyze the submitted text and must not be used to
    evaluate real prompts or presented as an AI-generated assessment.
    """

    name = "mock"

    def __init__(self, response: Analysis | None = None) -> None:
        self.response = response or Analysis(
            score=60,
            summary="Mock response for interface development only.",
            findings=["This is sample feedback, not an assessment of your input."],
            output="# Mock optimized prompt\nReplace this sample with a real analysis.",
            criteria=[
                Criterion("Clarity & objective", 12),
                Criterion("Context & audience", 10),
                Criterion("Completeness", 14),
                Criterion("Constraints & safety", 12),
                Criterion("Structure & evaluation", 12),
            ],
            strengths=["A sample result is available for UI testing."],
            readiness="Mock result — not evaluated",
            input_type="Prompt",
        )

    def analyze(self, text: str, input_type: str = "Prompt") -> Analysis:
        if not text or not text.strip():
            raise ValueError("Please enter an idea or prompt before running the analysis.")
        return self.response
