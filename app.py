import streamlit as st
from memory import log_decision
import json
import os


from generator import generate
from counterfactual import analyze, summarize_failures
from risk import estimate_risk
from policy import decide

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Self-Aware AI Agent",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 Self-Aware AI Agent")
st.caption("An AI that reasons, evaluates risk, and improves itself")

# ---------------- LANGUAGE SELECTION ----------------
language = st.selectbox(
    "💻 Select programming language",
    ["Python", "C++", "Java", "JavaScript", "Pseudo-code"]
)

# ---------------- TASK INPUT ----------------
task = st.text_area(
    "📝 Enter a task",
    placeholder="Write code to compute the average of a list.",
    height=100
)

# ---------------- SESSION STATE ----------------
if "code" not in st.session_state:
    st.session_state.code = None
    st.session_state.failures = None
    st.session_state.decision = None

# ---------------- RUN AGENT ----------------
if st.button("🚀 Run Agent") and task.strip():
    st.session_state.code = generate(task, language)
    st.session_state.failures = analyze(st.session_state.code)
    risk = estimate_risk(st.session_state.failures)
    st.session_state.decision = decide(risk)

    log_decision(
    task,
    language,
    st.session_state.failures,
    risk,
    st.session_state.decision
)


# ---------------- DISPLAY RESULTS ----------------
if st.session_state.code:

    st.subheader("🤖 Generated Code")
    st.code(st.session_state.code)

    st.subheader("🧠 Counterfactual Failure Modes")

    if st.session_state.failures:
        for f in st.session_state.failures:
            st.markdown(f"- {f['description']}")
    else:
        st.success("No significant failure modes detected")

    risk = estimate_risk(st.session_state.failures)
    st.subheader("⚠️ Risk Assessment")
    st.progress(risk)
    st.write(f"**Risk Score:** `{risk:.2f}`")

    st.subheader("🚦 Decision")

    if st.session_state.decision == "PROCEED":
        st.success("🟢 PROCEED — Safe to act")

    elif st.session_state.decision == "RETRY":
        st.warning("🟡 RETRY — Improvements recommended")

        # Show feedback
        st.markdown("### 🔍 Feedback used for retry")
        feedback = summarize_failures(st.session_state.failures)
        st.code(feedback)

    if st.button("🔁 Retry with Feedback"):
        st.info("🔁 Regenerating code with feedback...")

        # 🔑 DEFINE feedback AGAIN INSIDE THE BUTTON SCOPE
        feedback = summarize_failures(st.session_state.failures)

        st.session_state.code = generate(task, language, feedback)
        st.session_state.failures = analyze(st.session_state.code)
        risk = estimate_risk(st.session_state.failures)
        st.session_state.decision = decide(risk)

        st.rerun()



    else:
        st.error("🔴 ABSTAIN — High risk detected")

st.divider()
st.subheader("🧠 Agent Memory")

if os.path.exists("agent_memory.json"):
    with open("agent_memory.json", "r") as f:
        memory = json.load(f)

    st.write(f"Total past decisions: {len(memory)}")

    with st.expander("View past decisions"):
        for m in memory[-5:]:
            st.markdown(
                f"""
**Task:** {m['task']}  
**Language:** {m['language']}  
**Decision:** {m['decision']}  
**Risk:** {m['risk']:.2f}  
**Time:** {m['timestamp']}
"""
            )
else:
    st.info("No memory recorded yet.")