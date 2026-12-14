# PromptMind AI 🧠

**AI Idea & Prompt Intelligence Analyzer** — a Python MVP that reviews AI-agent ideas and prompts, assigns a transparent structural score, identifies missing elements, and produces an editable professional prompt draft.

## What it does

- Accepts either an early-stage agent idea or an existing prompt.
- Scores five dimensions (0–20 each): clarity and objective, context and audience, completeness, constraints and safety, and structure and evaluation.
- Explains detected strengths and improvement opportunities.
- Generates a structured prompt draft with role, objective, context, instructions, safety constraints, output format, and quality checks.
- Exports the analysis as JSON.
- Runs locally without an API key; submitted text is not sent to an external AI service in this release.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Scoring methodology

Each dimension contributes up to 20 points. The current baseline uses transparent keyword and structure heuristics. The completeness score uses input length as only a rough signal; it is not proof of quality. A high score does not guarantee correctness, safety, or production readiness. Use representative test cases and human review before deployment.

## Current limitations

- No language model is called; the first release is deterministic and explainable.
- Semantic understanding, factual verification, adversarial testing, and model-specific prompt evaluation are not implemented yet.
- The optimized draft contains placeholders that the project owner should complete.
- The score is a guidance signal, not a benchmark of agent performance.

## Roadmap

1. Add unit and edge-case tests for the scoring rubric.
2. Add optional Gemini integration behind a provider interface, with explicit user consent and secret management.
3. Compare heuristic and model-assisted assessments on a labeled evaluation set.
4. Add prompt-injection and privacy checks, versioned reports, and multilingual support.

## Project structure

```text
promptmind-ai/
├── app.py
├── promptmind/
│   ├── __init__.py
│   └── engine.py
├── tests/
│   └── test_engine.py
├── requirements.txt
└── .env.example
```

## License

See [LICENSE](LICENSE).
