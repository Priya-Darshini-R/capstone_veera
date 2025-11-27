import json
import requests
import streamlit as st

FASTAPI_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="MathCo Hiring Helper",
    layout="wide",
)

# Helpers

def safe_get(d, key, default=None):
    if isinstance(d, dict):
        return d.get(key, default)
    return default


def show_json_pretty(data):
    st.json(data)

# Session state

if "parsed_resume" not in st.session_state:
    st.session_state.parsed_resume = None

if "jd_match" not in st.session_state:
    st.session_state.jd_match = None

if "questions" not in st.session_state:
    st.session_state.questions = None

# Layout: Header + Navigation

col1, col2 = st.columns([1, 3])
with col1:
    st.markdown("### MathCo")
with col2:
    st.markdown("## Hiring Helper")

st.markdown("---")

page = st.radio(
    "Navigate",
    ["Landing Page", "Scores & Summary", "Questions"],
    horizontal=True,
)

# 1️⃣ Landing Page

if page == "Landing Page":
    left, right = st.columns(2)

    with left:
        st.subheader("📄 Upload Resume (PDF / DOCX / TXT)")
        resume_file = st.file_uploader(
            "Upload resume file", type=["pdf", "docx", "txt"], key="resume_uploader"
        )

        if resume_file is not None:
            if st.button("Process Resume"):
                files = {"file": (resume_file.name, resume_file.getvalue())}
                res = requests.post(f"{FASTAPI_URL}/upload_resume/", files=files)

                if res.status_code == 200:
                    data = res.json().get("parsed_resume")
                    st.session_state.parsed_resume = data
                    st.success("Resume parsed successfully!")
                    show_json_pretty(data)
                else:
                    st.error("Backend Error: Unable to parse resume")
                    st.write("Response:", res.text)

    with right:
        st.subheader("💼 Upload Job Description (PDF / DOCX / TXT)")
        jd_file = st.file_uploader(
            "Upload job description", type=["pdf", "docx", "txt"], key="jd_uploader"
        )

        if jd_file is not None:
            if st.button("Process JD"):
                files = {"file": (jd_file.name, jd_file.getvalue())}
                res = requests.post(f"{FASTAPI_URL}/upload_jd/", files=files)

                if res.status_code == 200:
                    data = res.json().get("jd_match")
                    st.session_state.jd_match = data
                    st.success("JD uploaded and matched!")
                    show_json_pretty(data)
                else:
                    st.error("Backend Error: Unable to process JD")
                    st.write("Response:", res.text)

    st.info(
        "Once both Resume and JD are processed, move to the **Scores & Summary** tab."
    )

# 2️⃣ Scores & Summary

elif page == "Scores & Summary":
    jd_match = st.session_state.jd_match

    if not jd_match:
        st.warning(
            "No JD match data found. Please upload both Resume and JD in the **Landing Page** first."
        )
    else:
        st.subheader("📊 Relevance Score")

        relevance_score = safe_get(jd_match, "relevance_score", "N/A")
        st.markdown(f"**Relevance Score:** {relevance_score}")

        st.markdown("### ✅ Match Summary")
        match_summary = safe_get(
            jd_match,
            "match_summary",
            safe_get(jd_match, "explanation", "No summary available."),
        )
        st.write(match_summary)

        st.markdown("### 🧩 Candidate Matched Skills for the Role")
        matched_skills = safe_get(jd_match, "matched_skills", [])
        if matched_skills:
            for s in matched_skills:
                st.markdown(f"- {s}")
        else:
            st.write("No matched skills found in the response.")

        st.markdown("### ⚠️ Missing / Nice-to-have Skills")
        missing_skills = safe_get(jd_match, "missing_skills", [])
        if missing_skills:
            for s in missing_skills:
                st.markdown(f"- {s}")
        else:
            st.write("No missing skills listed in the response.")

        with st.expander("View full JD match JSON"):
            show_json_pretty(jd_match)

# 3️⃣ Questions

elif page == "Questions":
    st.subheader("📝 Generated Interview Questions")

    if st.button("Generate Interview Questions"):
        res = requests.get(f"{FASTAPI_URL}/generate_questions/")

        if res.status_code == 200:
            data = res.json().get("questions")
            st.session_state.questions = data
            st.success("Interview questions generated!")
        else:
            st.error("Backend Error: Unable to generate questions")
            st.write("Response:", res.text)

    questions = st.session_state.questions

    if not questions:
        st.info(
            "Click **Generate Interview Questions** after processing Resume & JD to see the questions here."
        )
    else:
        tech = safe_get(questions, "technical_questions", [])
        behav = safe_get(questions, "behavioral_questions", [])
        scen = safe_get(questions, "scenario_questions", [])

        st.markdown("### ✏ Technical Questions")
        if tech:
            for q in tech:
                st.markdown(f"- {q}")
        else:
            st.write("No technical questions found.")

        st.markdown("### 💬 Behavioral Questions")
        if behav:
            for q in behav:
                st.markdown(f"- {q}")
        else:
            st.write("No behavioral questions found.")

        st.markdown("### 📌 Scenario-based Questions")
        if scen:
            for q in scen:
                st.markdown(f"- {q}")
        else:
            st.write("No scenario questions found.")

        with st.expander("View full questions JSON"):
            show_json_pretty(questions)