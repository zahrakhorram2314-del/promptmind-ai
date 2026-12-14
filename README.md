# PromptMind AI 🧠

**Offline AI-agent idea and prompt analysis studio.** PromptMind uses deterministic, bilingual (Persian/English) Python rules to inspect explicit prompt-design signals, explain potential gaps, flag selected risk patterns, and generate an editable structured prompt template.

> **Capability statement:** This release is not an LLM and does not perform semantic reasoning. It does not understand intent reliably, verify factual claims, execute agents, or certify safety. Its scores represent detected text evidence under a documented rubric.

## Highlights

- Persian and English signal detection with normalization for common Persian character variants.
- Five transparent scoring dimensions, each capped at 20 points.
- Twelve structural signal categories: role, goal, audience, context, inputs, constraints, format, examples, evaluation, safety, uncertainty, and human oversight.
- Explainable findings: each criterion states which textual signals were detected.
- Selected risk-pattern flags for instruction-conflict language, requests to reveal hidden instructions, credential mentions, and certain high-stakes claims.
- Prompt-draft generation that wraps the original brief as untrusted source material.
- Editable output with Markdown and JSON export.
- Offline execution: no API key and no outbound model request.

## Scoring rubric

| Dimension | Evidence inspected | Maximum |
|---|---|---:|
| Clarity & objective | Role and goal signals | 20 |
| Context & audience | Audience and operating context | 20 |
| Completeness | Inputs and examples | 20 |
| Constraints & safety | Boundaries, safety, uncertainty, human oversight | 20 |
| Structure & evaluation | Output format and evaluation criteria | 20 |
| **Total** | **Five equally weighted dimensions** | **100** |

A signal is counted only when a configured pattern is found. Absence of a pattern does not prove that the concept is absent; it may be expressed in different words. Likewise, a detected keyword does not prove that a requirement is meaningful or correctly implemented.

## Architecture

- `promptmind/engine.py`: normalization, language heuristic, signal detection, scoring, selected risk patterns, findings, and prompt-draft generation.
- `promptmind/providers.py`: provider protocol, local implementation, and clearly labelled mock implementation.
- `app.py`: Streamlit UI; it consumes the provider contract.
- `tests/`: automated regression tests.
- `.github/workflows/tests.yml`: CI test workflow.
- `Dockerfile`: container runtime for supported Docker hosts.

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

## Responsible use and limitations

- The engine is deterministic and offline; no external model is called.
- The language detector is a lightweight character-ratio heuristic, not a full language-identification model.
- Pattern matching can miss paraphrases and can produce false positives. Risk flags are review prompts, not security detection or proof of an attack.
- Scores are not calibrated against a labelled expert dataset yet. Do not compare scores as if they were validated quality measurements.
- The generated prompt is a template. Complete placeholders, review the output, and test with representative benign and adversarial examples.
- Hosted deployments process input on the hosting server. Do not enter credentials, personal data, health information, or confidential material into public demos.

## Evaluation roadmap

1. Build a human-reviewed Persian/English benchmark with positive, negative, and ambiguous examples.
2. Measure precision, recall, and false-positive rates for every signal and risk rule.
3. Add adversarial cases for prompt injection, quoted instructions, and credential leakage.
4. Evaluate score consistency across paraphrases and equivalent Persian/English prompts.
5. Version the rubric and publish known limitations with each release.

## License

See [LICENSE](LICENSE).
