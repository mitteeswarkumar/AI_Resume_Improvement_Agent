"""
app.py

Main Streamlit application for the AI Resume Improvement Agent.

This file:
1. Sets up the page and sidebar navigation
2. Collects resume input (PDF or pasted text) and target role
3. Runs the 3 AI agents in sequence (Resume Agent -> Skill Agent -> Feedback Agent)
4. Displays a clean results dashboard
"""

import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

from utils.pdf_reader import extract_text_from_pdf
from utils.score_calculator import calculate_resume_score
from utils.role_skills import get_all_roles
from agents.resume_agent import run_resume_agent
from agents.skill_agent import run_skill_agent
from agents.feedback_agent import run_feedback_agent


# ---------------------------------------------------------
# 1. Setup: Load environment variables and configure Gemini
# ---------------------------------------------------------

load_dotenv()  # Load variables from the .env file

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="AI Resume Improvement Agent",
    page_icon="📄",
    layout="wide"
)

# Configure the Gemini client only if the API key exists.
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)


# ---------------------------------------------------------
# 2. Sidebar Navigation
# ---------------------------------------------------------

st.sidebar.title("AI Resume Improvement Agent")
page = st.sidebar.radio("Navigation", ["Home", "Analyze Resume", "About"])


# ---------------------------------------------------------
# 3. Home Page
# ---------------------------------------------------------

def show_home_page():
    st.title("AI Resume Improvement Agent")
    st.subheader("Improve your resume with intelligent AI agent feedback.")

    st.write("")  # small spacing

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍 Resume Analysis")
        st.write("Detect missing and weak resume sections.")

    with col2:
        st.markdown("### 🎯 Skill Gap Detection")
        st.write("Compare your current skills with your target job role.")

    with col3:
        st.markdown("### 💡 Smart Feedback")
        st.write("Get clear suggestions to improve your resume.")

    st.write("")
    if st.button("Analyze My Resume"):
        st.session_state["go_to_analyze"] = True
        st.rerun()


# ---------------------------------------------------------
# 4. Analyze Resume Page
# ---------------------------------------------------------

def show_analyze_page():
    st.title("Analyze Resume")

    # ---- Check API key first ----
    if not GEMINI_API_KEY:
        st.error(
            "⚠️ GEMINI_API_KEY is missing. Please create a `.env` file "
            "(see `.env.example`) and add your Gemini API key before continuing."
        )
        return

    # ---- Step 1: Resume Input ----
    st.markdown("### Step 1: Resume Input")
    input_option = st.radio(
        "Choose how you want to provide your resume:",
        ["Upload Resume PDF", "Paste Resume Text"]
    )

    resume_text = ""

    if input_option == "Upload Resume PDF":
        uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])
        if uploaded_file is not None:
            with st.spinner("Extracting text from PDF..."):
                resume_text = extract_text_from_pdf(uploaded_file)
            if resume_text:
                st.success("✅ Resume text extracted successfully!")
            else:
                st.error(
                    "❌ Could not extract text from this PDF. "
                    "It might be a scanned image. Please try pasting the text instead."
                )
    else:
        resume_text = st.text_area("Paste your resume text here:", height=300)

    # ---- Step 2: Select Target Role ----
    st.markdown("### Step 2: Select Target Role")
    role_options = ["Select Target Role"] + get_all_roles()
    target_role = st.selectbox("Target Role", role_options)

    # ---- Step 3: Analyze Button ----
    st.markdown("### Step 3: Analyze")

    if st.button("Analyze Resume"):
        # Validate inputs
        if not resume_text or not resume_text.strip():
            st.warning("⚠️ Please upload a PDF or paste your resume text first.")
            return

        if target_role == "Select Target Role":
            st.warning("⚠️ Please select a target role.")
            return

        with st.spinner("Running AI agents... this may take a few seconds ⏳"):
            # --- Agent 1: Resume Agent ---
            resume_data = run_resume_agent(resume_text)

            # --- Agent 2: Skill Agent (uses Resume Agent output) ---
            skill_data = run_skill_agent(resume_data, target_role)

            # --- Agent 3: Feedback Agent (uses both previous outputs) ---
            feedback_data = run_feedback_agent(resume_data, skill_data)

            # --- Score Calculation (plain Python logic, not AI) ---
            score_data = calculate_resume_score(resume_data)

        # Save results in session state so they persist after rerun
        st.session_state["resume_data"] = resume_data
        st.session_state["skill_data"] = skill_data
        st.session_state["feedback_data"] = feedback_data
        st.session_state["score_data"] = score_data
        st.session_state["analysis_done"] = True

    # ---- Show Results Dashboard if analysis is complete ----
    if st.session_state.get("analysis_done"):
        show_results_dashboard(
            st.session_state["resume_data"],
            st.session_state["skill_data"],
            st.session_state["feedback_data"],
            st.session_state["score_data"]
        )


# ---------------------------------------------------------
# 5. Results Dashboard
# ---------------------------------------------------------

def show_results_dashboard(resume_data, skill_data, feedback_data, score_data):
    st.markdown("---")
    st.header("📊 Resume Improvement Report")

    # --- 1. Overall Resume Score ---
    total_score = score_data["total_score"]
    st.subheader(f"Resume Score: {total_score}/100")
    st.progress(total_score / 100)

    with st.expander("See score breakdown"):
        for section, points in score_data["breakdown"].items():
            st.write(f"- **{section}**: {points} points")

    st.markdown("---")

    # Use tabs to organize the rest of the report
    tab1, tab2, tab3, tab4 = st.tabs(
        ["Strengths & Weaknesses", "Missing Sections", "Skill Gap Analysis", "Suggestions & Next Steps"]
    )

    # --- 2 & 3. Strengths and Weak Sections ---
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### ✅ Resume Strengths")
            strengths = feedback_data.get("strengths", [])
            if strengths:
                for item in strengths:
                    st.write(f"- {item}")
            else:
                st.write("No strengths detected.")

        with col2:
            st.markdown("#### ⚠️ Weak Sections")
            weaknesses = feedback_data.get("weaknesses", [])
            if weaknesses:
                for item in weaknesses:
                    st.write(f"- {item}")
            else:
                st.write("No major weaknesses detected.")

    # --- 4. Missing Sections ---
    with tab2:
        st.markdown("#### 🚫 Missing Sections")
        missing_sections = feedback_data.get("missing_sections") or resume_data.get("sections_missing", [])
        if missing_sections:
            for item in missing_sections:
                st.write(f"- {item}")
        else:
            st.write("Great! No important sections are missing.")

    # --- 5. Skill Gap Analysis ---
    with tab3:
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("#### 💻 Current Skills")
            current_skills = skill_data.get("current_skills", [])
            if current_skills:
                for skill in current_skills:
                    st.write(f"- {skill}")
            else:
                st.write("No skills detected.")

        with col2:
            st.markdown("#### ❌ Missing Skills")
            missing_skills = skill_data.get("missing_skills", [])
            if missing_skills:
                for skill in missing_skills:
                    st.write(f"- {skill}")
            else:
                st.write("No missing skills! Great job.")

        with col3:
            st.markdown("#### ⭐ Recommended Skills")
            recommended_skills = skill_data.get("recommended_skills", [])
            if recommended_skills:
                for skill in recommended_skills:
                    st.write(f"- {skill}")
            else:
                st.write("No recommendations at this time.")

        st.metric("Skill Match with Target Role", f"{skill_data.get('match_percentage', 0)}%")

    # --- 6 & 7. Suggestions and Next Steps ---
    with tab4:
        st.markdown("#### 💡 AI Improvement Suggestions")
        suggestions = feedback_data.get("suggestions", [])
        if suggestions:
            for index, suggestion in enumerate(suggestions, start=1):
                st.write(f"{index}. {suggestion}")
        else:
            st.write("No suggestions available.")

        st.markdown("#### 🚀 Recommended Next Steps")
        next_steps = feedback_data.get("next_steps", [])
        if next_steps:
            for index, step in enumerate(next_steps, start=1):
                st.write(f"**Priority {index}:** {step}")
        else:
            st.write("No next steps available.")


# ---------------------------------------------------------
# 6. About Page
# ---------------------------------------------------------

def show_about_page():
    st.title("About This Project")
    st.write(
        """
        **AI Resume Improvement Agent** is a beginner-friendly AI Agents project
        built to help engineering students improve their resumes using
        intelligent, sequential AI agents.

        ### How it works
        This app uses **3 simple AI agents** that work one after another:

        1. **Resume Agent** – Reads the resume and extracts structured information
           (contact details, sections, skills, projects, etc.)
        2. **Skill Agent** – Compares the extracted skills with the skills required
           for your selected target job role.
        3. **Feedback Agent** – Combines the results from both agents above and
           generates simple, actionable feedback.

        ### Technology Used
        - **Frontend:** Streamlit
        - **Backend:** Python
        - **AI Model:** Google Gemini API
        - **PDF Processing:** pypdf
        - **Score Calculation:** Plain Python logic (not AI-generated, fully transparent)

        Built for the Kaggle AI Agents Hackathon 🚀
        """
    )


# ---------------------------------------------------------
# 7. Page Routing
# ---------------------------------------------------------

if st.session_state.get("go_to_analyze"):
    page = "Analyze Resume"
    st.session_state["go_to_analyze"] = False

if page == "Home":
    show_home_page()
elif page == "Analyze Resume":
    show_analyze_page()
elif page == "About":
    show_about_page()
