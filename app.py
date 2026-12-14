"""PromptMind AI — polished, API-free Streamlit experience."""
from __future__ import annotations

import json

import streamlit as st

from promptmind.providers import LocalProvider

st.set_page_config(
    page_title="PromptMind AI | Prompt Intelligence",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
    :root {
      --pm-ink: #172033; --pm-muted: #68748a; --pm-line: #e6eaf2;
      --pm-panel: #ffffff; --pm-bg: #f6f8fc; --pm-violet: #6558d3;
      --pm-teal: #18a999; --pm-blue: #3778d6;
    }
    .stApp { background: radial-gradient(circle at 85% 0%, #ecebff 0, transparent 26%), var(--pm-bg); }
    /* Accessible light theme: darken default Streamlit copy without flattening brand accents. */
    [data-testid="stAppViewContainer"] { color: #202b40; }
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] h4,
    [data-testid="stAppViewContainer"] h5,
    [data-testid="stAppViewContainer"] h6,
    [data-testid="stAppViewContainer"] .stMarkdown p,
    [data-testid="stAppViewContainer"] .stMarkdown li,
    [data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"],
    [data-testid="stAppViewContainer"] label { color: #202b40 !important; }
    [data-testid="stAppViewContainer"] .pm-muted { color: #59667d !important; }
    [data-testid="stAppViewContainer"] .pm-footer { color: #59667d !important; }
    [data-testid="stAppViewContainer"] textarea,
    [data-testid="stAppViewContainer"] input,
    [data-testid="stAppViewContainer"] [data-baseweb="select"] { color: #202b40 !important; }
    [data-testid="stAppViewContainer"] textarea::placeholder,
    [data-testid="stAppViewContainer"] input::placeholder { color: #68748a !important; opacity: 1; }
    /* Preserve deliberately styled brand text, cards, and colored controls. */
    .pm-brand-name, .pm-hero h1, .pm-eyebrow, .pm-chip,
    .pm-card-label, .pm-card-value, .pm-card-note, .pm-section { color: inherit; }
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; color: var(--pm-ink); }
    h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -0.035em; }
    .block-container { max-width: 1180px; padding-top: 2rem; padding-bottom: 3rem; }
    [data-testid="stSidebar"] { background: #10182b; }
    [data-testid="stSidebar"] * { color: #eef2ff !important; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label { color: #eef2ff !important; }
    .pm-brand { display:flex; align-items:center; gap:12px; margin-bottom: 1.4rem; }
    .pm-mark { width:46px; height:46px; border-radius:15px; display:flex; align-items:center; justify-content:center;
      color:white; font-size:23px; background:linear-gradient(135deg,#7467e8,#2c9fbc); box-shadow:0 10px 24px #6558d333; }
    .pm-brand-name { font-family:'Space Grotesk',sans-serif; font-size:1.15rem; font-weight:700; color:#172033; }
    .pm-brand-sub { color:#7b8498; font-size:.78rem; margin-top:1px; }
    .pm-hero { padding: 1.8rem 2rem; border:1px solid #e8e9f7; border-radius:24px;
      background:linear-gradient(115deg,#fff 0%,#f2f1ff 62%,#eaf8f8 100%); margin-bottom:1.3rem; }
    .pm-eyebrow { color:#6558d3; font-weight:700; font-size:.75rem; letter-spacing:.13em; text-transform:uppercase; }
    .pm-hero h1 { font-size: clamp(2rem,4vw,3rem); margin:.35rem 0 .45rem; color:#172033; }
    .pm-hero p { color:#647089; font-size:1rem; max-width:720px; margin:0; line-height:1.65; }
    .pm-chip { display:inline-block; padding:5px 10px; border:1px solid #dcd9ff; background:#f6f4ff;
      color:#5d50c5; border-radius:999px; font-size:.74rem; font-weight:700; margin:0 5px 5px 0; }
    .pm-card { background:#fff; border:1px solid var(--pm-line); border-radius:18px; padding:1.15rem 1.25rem;
      box-shadow:0 5px 20px rgba(27,39,71,.035); height:100%; }
    .pm-card-label { color:#7b8498; font-size:.76rem; font-weight:700; text-transform:uppercase; letter-spacing:.08em; }
    .pm-card-value { font-family:'Space Grotesk',sans-serif; font-size:1.85rem; font-weight:700; color:#172033; margin:.25rem 0; }
    .pm-card-note { color:#758097; font-size:.82rem; }
    .pm-section { font-family:'Space Grotesk',sans-serif; font-size:1.25rem; font-weight:700; margin:1.2rem 0 .7rem; }
    .pm-muted { color:#718097; font-size:.88rem; }
    .pm-footer { border-top:1px solid #e5e9f1; padding-top:1rem; margin-top:2.2rem; color:#8791a5; font-size:.78rem; }
    div.stButton > button[kind="primary"] { border:0; border-radius:12px; min-height:3rem;
      background:linear-gradient(100deg,#6558d3,#3778d6); font-weight:700; box-shadow:0 8px 18px #6558d32b; }
    div.stButton > button { border-radius:11px; }
    div[data-testid="stTextArea"] textarea { border-radius:13px; border-color:#dfe4ee; background:#fff; }
    div[data-testid="stProgress"] > div > div { background:linear-gradient(90deg,#6558d3,#18a999); }
    div[data-testid="stTabs"] button { font-weight:700; }
    .stAlert { border-radius:12px; }
    @media (max-width: 700px) { .pm-hero { padding:1.25rem; } .block-container { padding-left:1rem; padding-right:1rem; } }
    </style>
    """,
    unsafe_allow_html=True,
)

provider = LocalProvider()


def clear_workspace() -> None:
    """Clear the analysis and input before Streamlit recreates the widgets."""
    st.session_state.pop("analysis", None)
    st.session_state.pop("analysis_source", None)
    st.session_state.pop("edited_draft", None)
    st.session_state["promptmind_input"] = "یک تحلیلگر ایده و پرامپت ایجنت‌های هوش مصنوعی بساز. کاربر باید بتواند ایده خام یا پرامپت اولیه ایجنت خود را وارد کند. سیستم باید میزان آمادگی آن را از ۱۰۰ و بر اساس پنج معیار وضوح نقش و شخصیت، دقت هدف و محدوده، ساختار ورودی و خروجی، محدودیت‌ها و محافظ‌های ایمنی، و قابلیت اجرا و آمادگی عملیاتی ارزیابی کند. سپس نقاط قوت، ضعف‌ها، ابهام‌ها و ریسک‌های احتمالی را مشخص کند و یک نسخه حرفه‌ای و ساختاریافته شامل نقش، هدف، گردش کار، ورودی‌ها و خروجی‌ها، محدودیت‌ها، وابستگی به ابزارها و معیارهای ارزیابی ارائه دهد. پاسخ باید به زبان ورودی کاربر باشد. سیستم نباید قابلیت استفاده از ابزار یا API را جعل کند و باید محدودیت‌های تحلیل خود را شفاف توضیح دهد."

with st.sidebar:
    st.markdown(
        '<div style="font-family:Space Grotesk;font-size:1.35rem;font-weight:700;">🧠 PromptMind</div>'
        '<div style="color:#aab5ce;font-size:.78rem;margin:.2rem 0 1.4rem;">PROMPT INTELLIGENCE STUDIO</div>',
        unsafe_allow_html=True,
    )
    st.markdown("#### Workspace")
    input_type = st.radio("Analysis mode", ["Idea", "Prompt"], horizontal=True)
    st.markdown("---")
    st.markdown("#### How it works")
    st.markdown(
        "1. Add an AI-agent idea or prompt.\n"
        "2. Review five structural dimensions.\n"
        "3. Explore gaps and edit the improved draft."
    )
    st.markdown("---")
    st.caption("OFFLINE ENGINE · NO API KEY")
    st.caption("Your text is processed by this app's Python rules and is not sent to an external model.")

st.markdown(
    """
    <div class="pm-brand">
      <div class="pm-mark">✳</div>
      <div><div class="pm-brand-name">PromptMind AI</div>
      <div class="pm-brand-sub">AI Idea & Prompt Intelligence Analyzer</div></div>
    </div>
    <div class="pm-hero">
      <div class="pm-eyebrow">Think clearly · Prompt intentionally</div>
      <h1>Turn rough ideas into<br>structured AI instructions.</h1>
      <p>Evaluate the structure of an AI-agent idea or prompt, uncover missing elements,
      and create a practical draft you can refine and test.</p>
      <div style="margin-top:1rem;">
        <span class="pm-chip">Explainable scoring</span>
        <span class="pm-chip">No external model</span>
        <span class="pm-chip">Editable output</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1.55, 1], gap="large")
with left:
    st.markdown("### Your starting point")
    st.markdown('<div class="pm-muted">Describe what the agent should do, who it serves, and any important boundaries.</div>', unsafe_allow_html=True)
    examples = {
        "Choose an example (optional)": "",
        "AI agent idea & prompt analyzer": "یک تحلیلگر ایده و پرامپت ایجنت‌های هوش مصنوعی بساز. کاربر باید بتواند ایده خام یا پرامپت اولیه ایجنت خود را وارد کند. سیستم باید میزان آمادگی آن را از ۱۰۰ و بر اساس پنج معیار وضوح نقش و شخصیت، دقت هدف و محدوده، ساختار ورودی و خروجی، محدودیت‌ها و محافظ‌های ایمنی، و قابلیت اجرا و آمادگی عملیاتی ارزیابی کند. سپس نقاط قوت، ضعف‌ها، ابهام‌ها و ریسک‌های احتمالی را مشخص کند و یک نسخه حرفه‌ای و ساختاریافته شامل نقش، هدف، گردش کار، ورودی‌ها و خروجی‌ها، محدودیت‌ها، وابستگی به ابزارها و معیارهای ارزیابی ارائه دهد. پاسخ باید به زبان ورودی کاربر باشد. سیستم نباید قابلیت استفاده از ابزار یا API را جعل کند و باید محدودیت‌های تحلیل خود را شفاف توضیح دهد.",
        "Research assistant": "You are an academic research assistant. Your goal is to help university students compare credible sources on a topic. Use only information supplied by the user, distinguish evidence from assumptions, and never invent citations. Return a comparison table with source, claim, evidence, and limitations. Ask for clarification when the research question is unclear.",
        "Customer support agent": "You are a customer support assistant for an online learning platform. Help learners resolve account and course-navigation questions. Do not request passwords or payment details. If the issue involves billing, account security, or personal data, explain the limitation and escalate to a human support representative. Return concise steps and confirm what remains unresolved.",
        "Study-planning agent": "You are a study-planning assistant for university students. Help users turn course deadlines and available study time into a realistic weekly plan. Ask about the exam date, topics, and available time when missing. Avoid making guarantees about grades. Present the plan as a weekly table with review sessions and measurable checkpoints.",
    }
    if "promptmind_input" not in st.session_state:
        # Start with a useful sample so first-time visitors can test the analyzer immediately.
        st.session_state["promptmind_input"] = "یک تحلیلگر ایده و پرامپت ایجنت‌های هوش مصنوعی بساز. کاربر باید بتواند ایده خام یا پرامپت اولیه ایجنت خود را وارد کند. سیستم باید میزان آمادگی آن را از ۱۰۰ و بر اساس پنج معیار وضوح نقش و شخصیت، دقت هدف و محدوده، ساختار ورودی و خروجی، محدودیت‌ها و محافظ‌های ایمنی، و قابلیت اجرا و آمادگی عملیاتی ارزیابی کند. سپس نقاط قوت، ضعف‌ها، ابهام‌ها و ریسک‌های احتمالی را مشخص کند و یک نسخه حرفه‌ای و ساختاریافته شامل نقش، هدف، گردش کار، ورودی‌ها و خروجی‌ها، محدودیت‌ها، وابستگی به ابزارها و معیارهای ارزیابی ارائه دهد. پاسخ باید به زبان ورودی کاربر باشد. سیستم نباید قابلیت استفاده از ابزار یا API را جعل کند و باید محدودیت‌های تحلیل خود را شفاف توضیح دهد."

    def load_selected_example() -> None:
        selected = st.session_state.get("example_choice", "Choose an example (optional)")
        st.session_state["promptmind_input"] = examples[selected]

    st.selectbox(
        "Try a sample",
        list(examples.keys()),
        label_visibility="collapsed",
        key="example_choice",
    )
    st.button("Load selected example", use_container_width=True, on_click=load_selected_example)
    user_text = st.text_area(
        "Idea or prompt",
        key="promptmind_input",
        height=250,
        placeholder="Example: I want to build an AI research assistant that helps students compare academic sources...",
        label_visibility="collapsed",
    )
    st.caption(f"{len(user_text):,} characters · {len(user_text.split()):,} words")
    run_col, clear_col = st.columns([3, 1])
    with run_col:
        analyze_clicked = st.button("✦  Analyze with PromptMind", type="primary", use_container_width=True)
    with clear_col:
        st.button("Clear", use_container_width=True, on_click=clear_workspace)
    if analyze_clicked:
        try:
            result = provider.analyze(user_text, input_type=input_type)
            st.session_state["analysis"] = result.to_dict()
            st.session_state["analysis_source"] = user_text
            st.session_state["edited_draft"] = result.output
        except ValueError as exc:
            st.error(
                "Please enter your idea or prompt (at least 8 characters), or load the built-in example."
                if not user_text.strip() or len(user_text.strip()) < 8
                else str(exc)
            )

with right:
    st.markdown("### What you will get")
    for number, title, detail in [
        ("01", "Structural score", "A five-dimension snapshot of prompt completeness."),
        ("02", "Strengths & gaps", "Signals detected and missing elements to consider."),
        ("03", "Improved draft", "An editable structure with safety and quality checks."),
    ]:
        st.markdown(
            f'<div class="pm-card" style="margin-bottom:.65rem;display:flex;gap:14px;align-items:flex-start;">'
            f'<div style="font-family:Space Grotesk;color:#6558d3;font-weight:700;font-size:1.05rem;">{number}</div>'
            f'<div><div style="font-weight:700;color:#202b40;">{title}</div>'
            f'<div class="pm-card-note">{detail}</div></div></div>',
            unsafe_allow_html=True,
        )
    st.info("**Transparent by design.** This release uses a deterministic bilingual Python engine. It detects explicit structural signals and review flags; it does not perform semantic reasoning or certify agent quality.")

result = st.session_state.get("analysis")
if result:
    st.markdown("---")
    st.markdown('<div class="pm-section">Your analysis report</div>', unsafe_allow_html=True)
    score_col, status_col, findings_col = st.columns([1, 1.15, 1.15], gap="medium")
    with score_col:
        st.markdown(
            f'<div class="pm-card"><div class="pm-card-label">Structural score</div>'
            f'<div class="pm-card-value">{result["score"]}<span style="font-size:1rem;color:#8791a5;"> / 100</span></div>'
            f'<div class="pm-card-note">Heuristic indicator</div></div>',
            unsafe_allow_html=True,
        )
        st.progress(result["score"] / 100)
    with status_col:
        st.markdown(
            f'<div class="pm-card"><div class="pm-card-label">Readiness signal</div>'
            f'<div style="font-weight:700;font-size:1.05rem;margin:.55rem 0;color:#26334a;">{result["readiness"]}</div>'
            f'<div class="pm-card-note">Use this as a starting point for review.</div></div>',
            unsafe_allow_html=True,
        )
    with findings_col:
        st.markdown(
            f'<div class="pm-card"><div class="pm-card-label">Improvement areas</div>'
            f'<div class="pm-card-value">{len(result["findings"])}</div>'
            f'<div class="pm-card-note">Potential gaps identified by local checks</div></div>',
            unsafe_allow_html=True,
        )

    st.write(result["summary"])
    report_tab, draft_tab, method_tab = st.tabs(["📊 Assessment", "✍️ Improved draft", "ⓘ Methodology"])
    with report_tab:
        if result.get("risk_flags"):
            st.error("Review flags detected")
            for flag in result["risk_flags"]:
                st.markdown(f"- {flag}")
        st.markdown("#### Dimension breakdown")
        for item in result["criteria"]:
            label_col, bar_col, value_col = st.columns([1.6, 3.2, .45], vertical_alignment="center")
            label_col.markdown(f"**{item['name']}**")
            bar_col.progress(item["score"] / item["maximum"])
            value_col.markdown(f"**{item['score']}**")
            st.caption(item.get("rationale", ""))
        good_col, gap_col = st.columns(2, gap="large")
        with good_col:
            st.markdown("#### Strengths detected")
            for item in result["strengths"]:
                st.markdown(f"- {item}")
        with gap_col:
            st.markdown("#### Opportunities to improve")
            for item in result["findings"]:
                st.markdown(f"- {item}")
    with draft_tab:
        st.markdown("#### Refine your generated draft")
        st.caption("The draft is a starting template. Complete placeholders and verify that each instruction fits your use case.")
        edited = st.text_area("Editable prompt draft", key="edited_draft", height=420)
        download_col, json_col = st.columns(2)
        with download_col:
            st.download_button(
                "Download prompt (.md)",
                data=edited,
                file_name="promptmind-improved-prompt.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with json_col:
            export_data = dict(result)
            export_data["output"] = edited
            st.download_button(
                "Export report (.json)",
                data=json.dumps(export_data, ensure_ascii=False, indent=2),
                file_name="promptmind-analysis.json",
                mime="application/json",
                use_container_width=True,
            )
    with method_tab:
        st.markdown("#### How the score is calculated")
        st.write("The score follows PromptMind's five official dimensions. Each contributes up to 20 points: Role & Persona Clarity; Goal & Scope Precision; Input/Output Structure; Constraints & Guardrails; Actionability & Execution Readiness.")
        st.dataframe(result["criteria"], use_container_width=True, hide_index=True)
        st.warning(
            "The offline engine detects configured text patterns; it does not perform semantic reasoning, "
            "verify facts, execute tools, or measure live-agent performance. Scores are heuristic indicators, "
            "not expert validation, a safety certification, or deployment approval."
        )
        st.markdown("**Privacy:** In local mode, analysis is performed by the app's Python code. No external model is called.")

st.markdown(
    '<div class="pm-footer">PROMPTMIND AI · Educational prototype · Local rule-based analysis · '
    'Built for transparent prompt design, iterative testing, and responsible AI development.</div>',
    unsafe_allow_html=True,
)
