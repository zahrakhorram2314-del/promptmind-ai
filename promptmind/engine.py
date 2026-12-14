"""Rule-based analysis engine for AI-agent ideas and prompts.

This first version is deterministic and works without an API key. It is an
MVP baseline; later versions can add an LLM-backed reviewer behind this API.
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class Criterion:
    name: str
    score: int
    maximum: int = 20
    rationale: str = ""


@dataclass
class Analysis:
    score: int
    summary: str
    findings: list[str]
    output: str
    criteria: list[Criterion]
    strengths: list[str]
    readiness: str
    input_type: str

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        # Stable top-level keys for integrations and challenge evaluators.
        return {
            "score": data["score"],
            "summary": data["summary"],
            "findings": data["findings"],
            "output": data["output"],
            "criteria": data["criteria"],
            "strengths": data["strengths"],
            "readiness": data["readiness"],
            "input_type": data["input_type"],
        }


SIGNALS = {
    "role": (r"\b(you are|act as|role:|your role)\b", "A clear role or expertise is defined."),
    "goal": (r"\b(goal|objective|task|purpose|your job|you should)\b", "The desired goal or task is stated."),
    "context": (r"\b(context|background|for whom|audience|user)\b", "Relevant context or audience is included."),
    "constraints": (r"\b(must|must not|never|avoid|constraint|limit|within)\b", "Constraints or boundaries are specified."),
    "format": (r"\b(format|json|table|bullet|structure|schema|output)\b", "The expected output format is described."),
    "examples": (r"\b(example|sample|few-shot|illustration)\b", "An example or reference is provided."),
    "evaluation": (r"\b(evaluate|criteria|success|quality|score|verify|test)\b", "Success criteria or verification are mentioned."),
    "safety": (r"\b(privacy|consent|safety|risk|sensitive|human approval|escalate)\b", "Safety, privacy, or escalation is considered."),
}


def _has(text: str, pattern: str) -> bool:
    return re.search(pattern, text, flags=re.IGNORECASE) is not None


def _build_findings(text: str, words: list[str], signals: dict[str, bool]) -> list[str]:
    findings: list[str] = []
    if len(words) < 25:
        findings.append("The input is brief. Add context, intended users, and a concrete success condition.")
    if not signals["role"]:
        findings.append("The agent's role and area of responsibility are not explicit.")
    if not signals["goal"]:
        findings.append("State one primary objective and the task the agent must complete.")
    if not signals["context"]:
        findings.append("Describe the target user, operating context, and relevant background.")
    if not signals["constraints"]:
        findings.append("Add boundaries: what the agent must do, must avoid, and when it should ask for clarification.")
    if not signals["format"]:
        findings.append("Specify a predictable response format, such as headings, a table, or JSON fields.")
    if not signals["evaluation"]:
        findings.append("Define measurable quality criteria and how the result should be checked.")
    if not signals["safety"]:
        findings.append("Consider privacy, safety, uncertainty handling, and when human review is required.")
    if len(text) > 1800:
        findings.append("The input is long; group instructions under clear headings and remove repetition.")
    return findings or ["No major structural gaps were detected by the baseline checks. Validate with realistic test cases."]


def _professional_prompt(text: str, input_type: str) -> str:
    source = text.strip()
    return f"""# Role\nYou are a specialized AI agent responsible for: [define the agent's role and domain].\n\n# Objective\n{source}\n\n# Context and intended users\n- Intended users: [specify the primary audience]\n- Operating context: [describe where and when the agent is used]\n- Available information and tools: [list permitted inputs and tools]\n\n# Instructions\n1. Identify the user's actual goal before acting.\n2. Break complex work into clear, verifiable steps.\n3. Distinguish facts, assumptions, and recommendations.\n4. Do not invent sources, memories, capabilities, or completed actions.\n5. If essential information is missing, state the uncertainty and ask only for what is needed.\n\n# Constraints and safety\n- Protect personal and confidential information; request only necessary data.\n- Follow applicable policies and the permissions of connected tools.\n- Require human confirmation before consequential external actions.\n- Do not claim a task succeeded until its result has been verified.\n\n# Output format\nReturn: (1) concise result, (2) reasoning or evidence summary, (3) assumptions and limitations, and (4) recommended next step. Use structured headings.\n\n# Quality checks\nBefore responding, verify relevance, completeness, factual consistency, instruction compliance, and output format.\n\n# Input classification\nThis draft was generated from a {input_type.lower()} and contains placeholders that must be completed before production use.\n"""


def analyze(text: str, input_type: str = "Prompt") -> Analysis:
    """Analyze an idea or prompt using transparent heuristic checks."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Please enter an idea or prompt before running the analysis.")
    if len(cleaned) < 8:
        raise ValueError("Please provide at least 8 characters so the analysis has enough context.")

    words = re.findall(r"\b[\w'-]+\b", cleaned)
    signals = {key: _has(cleaned, pattern) for key, (pattern, _) in SIGNALS.items()}
    length_score = 20 if len(words) >= 45 else 15 if len(words) >= 25 else 9 if len(words) >= 12 else 4
    role_goal = 20 if signals["role"] and signals["goal"] else 12 if signals["role"] or signals["goal"] else 5
    context_score = 20 if signals["context"] else 8
    control_score = 20 if signals["constraints"] and signals["safety"] else 13 if signals["constraints"] or signals["safety"] else 5
    output_score = 20 if signals["format"] and signals["evaluation"] else 13 if signals["format"] or signals["evaluation"] else 5

    criteria = [
        Criterion("Clarity & objective", role_goal, rationale="Checks whether the role and primary goal are explicit."),
        Criterion("Context & audience", context_score, rationale="Checks for user, background, and operating context."),
        Criterion("Completeness", length_score, rationale="Uses input detail as a rough completeness signal; length alone does not guarantee quality."),
        Criterion("Constraints & safety", control_score, rationale="Checks for boundaries, privacy, safety, and human oversight."),
        Criterion("Structure & evaluation", output_score, rationale="Checks for output format and success or verification criteria."),
    ]
    score = sum(item.score for item in criteria)
    findings = _build_findings(cleaned, words, signals)
    strengths = [description for key, (_, description) in SIGNALS.items() if signals[key]]
    readiness = "Ready for prototype testing" if score >= 80 else "Needs refinement before testing" if score >= 55 else "Early concept — clarify the fundamentals"
    summary = f"The {input_type.lower()} received {score}/100 using transparent structural heuristics. {readiness}."
    return Analysis(
        score=score,
        summary=summary,
        findings=findings,
        output=_professional_prompt(cleaned, input_type),
        criteria=criteria,
        strengths=strengths or ["The input provides a starting point to develop."],
        readiness=readiness,
        input_type=input_type,
    )
