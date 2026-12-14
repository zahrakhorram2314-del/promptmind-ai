"""PromptMind AI — lightweight Streamlit interface."""
import json

import streamlit as st

from promptmind.providers import LocalProvider

st.set_page_config(page_title="PromptMind AI", page_icon="🧠", layout="wide")
st.title("🧠 PromptMind AI")
st.caption("AI Idea & Prompt Intelligence Analyzer | Transparent, API-free MVP")

# The UI depends on the provider contract, not directly on the analysis engine.
provider = LocalProvider()

with st.sidebar:
    st.header("Analysis settings")
    input_type = st.radio("What are you analyzing?", ["Idea", "Prompt"], horizontal=True)
    st.info(
        "Local mode is active. Your text is analyzed by Python rules and is not "
        "sent to an external AI service."
    )

st.subheader("Describe your AI agent")
st.write(
    "Paste an early idea or an existing prompt. PromptMind will score its "
    "structure, identify gaps, and create an editable professional draft."
)
user_text = st.text_area(
    "Your idea or prompt",
    height=240,
    placeholder="Example: I want to build an AI research assistant that helps students compare academic sources...",
)

if st.button("Analyze with PromptMind", type="primary", use_container_width=True):
    try:
        result = provider.analyze(user_text, input_type=input_type)
        st.session_state["analysis"] = result.to_dict()
    except ValueError as exc:
        st.error(str(exc))

result = st.session_state.get("analysis")
if result:
    st.divider()
    st.subheader("Analysis report")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("Structural score", f"{result['score']}/100")
        st.progress(result["score"] / 100)
        st.caption(result["readiness"])
    with col2:
        st.write(result["summary"])
        st.markdown("**Strengths detected**")
        for item in result["strengths"]:
            st.markdown(f"- {item}")

    st.markdown("### Score breakdown")
    st.dataframe(result["criteria"], use_container_width=True, hide_index=True)
    st.markdown("### Improvement opportunities")
    for item in result["findings"]:
        st.markdown(f"- {item}")
    st.markdown("### Professional prompt draft")
    st.text_area("Editable optimized draft", value=result["output"], height=360)
    st.download_button(
        "Download analysis (JSON)",
        data=json.dumps(result, ensure_ascii=False, indent=2),
        file_name="promptmind-analysis.json",
        mime="application/json",
    )
    st.caption(
        "Scores are heuristic indicators, not objective measures of model "
        "performance. Review the draft and test it with representative cases."
    )

st.divider()
st.caption("PromptMind AI · Local Python analysis · No API key required.")
