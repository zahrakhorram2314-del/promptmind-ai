# PromptMind AI 🧠

**Offline AI-agent idea and prompt evaluation studio.** PromptMind uses deterministic bilingual Python rules to inspect explicit design signals, explain potential gaps, flag selected risk patterns, and generate an editable agent blueprint.

> **Capability statement:** This release is not an LLM and does not perform semantic reasoning. It does not understand intent reliably, verify factual claims, execute agents, or certify safety. Scores are heuristic indicators based on configured text patterns, not expert judgments.

## Official evaluation rubric

PromptMind scores five dimensions, each worth up to 20 points:

| Dimension | What the offline engine checks | Maximum |
|---|---|---:|
| Role & Persona Clarity | Explicit role/persona/expertise signals | 20 |
| Goal & Scope Precision | Goal, mission, and scope-boundary signals | 20 |
| Input/Output Structure | Input/source and output-format signals | 20 |
| Constraints & Guardrails | Constraints, safety/privacy, and failure-handling signals | 20 |
| Actionability & Execution Readiness | Workflow, evaluation, tool dependencies, audience, and examples | 20 |
| **Total** | **Five official dimensions** | **100** |

The engine reports detected and missing textual signals for each dimension. A missing pattern does not prove a requirement is absent; it may be expressed differently. A detected keyword does not prove that the requirement is meaningful or sufficient.

## Features

- Persian and English text normalization and signal detection.
- Five official scoring dimensions with explainable evidence.
- Twelve-plus structural signals covering role, goal, scope, inputs, output format, constraints, safety, failure handling, workflow, evaluation, tools, audience, and examples.
- Selected risk-review flags for instruction-conflict wording, hidden-instruction disclosure requests, credential mentions, and certain high-stakes claims.
- Structured agent blueprint generation with workflow, guardrails, tool dependencies, and output contract.
- Editable output with Markdown and JSON export.
- Offline execution: no API key and no outbound model request.

## Architecture

- `promptmind/engine.py`: normalization, signal detection, scoring, risk flags, findings, and blueprint generation.
- `promptmind/providers.py`: provider protocol, local implementation, and clearly labelled mock implementation.
- `app.py`: Streamlit UI.
- `tests/`: automated regression tests.
- `.github/workflows/tests.yml`: CI workflow.
- `Dockerfile`: container configuration.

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

## Limitations and responsible use

- The engine is deterministic and offline; no external model is called.
- Pattern matching can miss paraphrases and produce false positives.
- Risk flags are review prompts, not security detection or proof of an attack.
- Scores are not calibrated against a labelled expert dataset. They must not be presented as validated quality measurements.
- The generated blueprint contains placeholders. Complete, review, and test them before use.
- Tool dependencies are documented as fields to complete; the local engine does not actually call web search, APIs, databases, or external tools.
- Hosted deployments process input on the hosting server. Do not enter credentials, personal data, health information, or confidential material into public demos.

## Evaluation roadmap

1. Build a human-reviewed Persian/English benchmark with positive, negative, and ambiguous examples.
2. Measure precision, recall, and false-positive rates for every signal and risk rule.
3. Add adversarial cases for prompt injection, quoted instructions, and credential leakage.
4. Evaluate score consistency across paraphrases and equivalent Persian/English prompts.
5. Version the rubric and publish known limitations with each release.

## License

See [LICENSE](LICENSE).
