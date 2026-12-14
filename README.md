# PromptMind AI 🧠

**AI Idea & Prompt Intelligence Analyzer** — a Python application that reviews the visible structure of AI-agent ideas and prompts, highlights potential gaps, and generates an editable prompt template.

> **Current capability:** PromptMind is an API-free, deterministic prototype. It uses transparent text-pattern and length heuristics. It does not call an LLM, understand meaning, verify facts, or certify an agent as safe or production-ready.

## Product experience

The Streamlit interface includes:
- A responsive, modern workspace with a guided input flow and sample use cases.
- Idea and prompt analysis modes.
- A five-dimension structural score with visible rationales.
- Separate assessment, editable-draft, and methodology views.
- Markdown prompt export and JSON report export.
- A clear local-processing notice and explicit explanation of scoring limitations.

## What it evaluates

Each dimension contributes up to 20 points:

1. **Clarity & objective** — presence of role and task signals.
2. **Context & audience** — presence of user, audience, or background signals.
3. **Completeness** — approximate input length as a weak proxy for detail.
4. **Constraints & safety** — presence of boundaries and safety-related signals.
5. **Structure & evaluation** — presence of output-format and evaluation signals.

The score is a structural indicator only. It is not a measure of model capability, factual accuracy, security, or real-world performance.

## Architecture

The Streamlit interface depends on a provider contract rather than calling the analysis engine directly:

- `LocalProvider`: runs the transparent, deterministic Python analysis engine.
- `MockProvider`: supplies a clearly labelled sample result for interface development and tests. It does not analyze submitted content.
- `AnalysisProvider`: a Python protocol defining the shared provider interface.

This separation keeps the interface independent from any specific model vendor. No external model is configured in this release.

## Run locally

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

A GitHub Actions workflow runs the unit-test suite on pushes and pull requests.

## Responsible-use and privacy notes

- The current LocalProvider processes text using local Python rules and does not send it to an external model.
- Do not treat the heuristic score as a safety or quality guarantee.
- Review generated drafts, complete placeholders, and test prompts with representative scenarios before using them in a real system.
- Avoid entering confidential or sensitive information into public demos.

## Current limitations

- No language model is called.
- The current pattern checks are primarily English-oriented and are not semantic.
- The completeness score uses text length as a rough signal; longer input is not necessarily better.
- Semantic evaluation, factual verification, adversarial testing, and empirical benchmarking are not implemented.
- Generated drafts contain placeholders that must be completed and reviewed.

## Roadmap

1. Add Persian and multilingual signal coverage with dedicated tests.
2. Replace simplistic completeness heuristics with a more evidence-based rubric.
3. Build a labelled evaluation set and measure scoring consistency.
4. Add privacy-aware risk indicators and prompt-injection test cases.
5. Consider an external model provider only when access and intended use comply with the provider's current terms.

## Project structure

```text
promptmind-ai/
├── app.py
├── promptmind/
│   ├── __init__.py
│   ├── engine.py
│   └── providers.py
├── tests/
│   ├── test_engine.py
│   └── test_providers.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── requirements.txt
└── .env.example
```

## License

See [LICENSE](LICENSE).
