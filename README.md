# PromptMind AI 🧠

**AI Idea & Prompt Intelligence Analyzer** — a Python application that reviews the visible structure of AI-agent ideas and prompts, highlights potential gaps, and generates an editable prompt template.

> **Current capability:** PromptMind is an API-free, deterministic prototype. It uses transparent text-pattern and length heuristics. It does not call an LLM, understand meaning, verify facts, or certify an agent as safe or production-ready.

## Product experience

- Modern Streamlit workspace with guided input and sample use cases.
- Idea and prompt analysis modes.
- Five-dimension structural score with visible rationales.
- Separate assessment, editable-draft, and methodology views.
- Markdown prompt export and JSON report export.
- Clear explanation of the rule-based method and its limitations.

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

No external model is configured in this release.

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

GitHub Actions runs the unit-test suite on pushes and pull requests.

## Deployment

A Docker configuration and a Hugging Face Spaces setup guide are included:

- [Deployment guide](DEPLOYMENT.md)
- [Hugging Face Space metadata template](README-HF.md)
- [Dockerfile](Dockerfile)

Hugging Face Spaces can run this Streamlit app through its Docker SDK. See the [official Docker Spaces documentation](https://huggingface.co/docs/hub/spaces-sdks-docker).

## Responsible use, privacy, and limitations

- The app uses deterministic Python rules; it does not send prompts to an external AI model.
- When hosted online, submitted text is processed by the hosting server. Do not enter passwords, personal data, health information, or confidential material.
- The current pattern checks are primarily English-oriented and are not semantic.
- The completeness score uses text length as a rough signal; longer input is not necessarily better.
- Semantic evaluation, factual verification, adversarial testing, and empirical benchmarking are not implemented.
- Generated drafts contain placeholders that must be completed and reviewed.
- A high score is not a safety certification or deployment approval.

## Roadmap

1. Add Persian and multilingual signal coverage with dedicated tests.
2. Replace simplistic completeness heuristics with an evidence-based rubric.
3. Build a labelled evaluation set and measure scoring consistency.
4. Add privacy-aware risk indicators and prompt-injection test cases.
5. Consider an external model provider only when access and intended use comply with the provider's current terms.

## Project structure

```text
promptmind-ai/
├── app.py
├── Dockerfile
├── DEPLOYMENT.md
├── README-HF.md
├── promptmind/
│   ├── __init__.py
│   ├── engine.py
│   └── providers.py
├── tests/
│   ├── test_engine.py
│   └── test_providers.py
└── .github/
    └── workflows/
        └── tests.yml
```

## License

See [LICENSE](LICENSE).
