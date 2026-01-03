import streamlit as st
import requests

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="Explainable Resume Matcher",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# -------------------------
# Global Styling (Minimal & Professional)
# -------------------------
st.markdown("""
<style>
body {
    background-color: #fafafa;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# API Configuration
# -------------------------
API_URL = "http://127.0.0.1:8000"

# -------------------------
# Header
# -------------------------
st.title("Explainable Resume Matcher")
st.caption("AI-powered resume and job description matching system")
st.divider()

# -------------------------
# Input Form
# -------------------------
with st.form("resume_match_form"):
    resume_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    jd_text = st.text_area(
        "Job Description",
        height=180,
        placeholder="Paste the job description here..."
    )

    submit = st.form_submit_button("Match Resume")

# -------------------------
# API Call & Results
# -------------------------
if submit:
    if resume_file is None or not jd_text.strip():
        st.error("Please upload a resume and provide a job description.")
    else:
        try:
            # Upload resume
            files = {
                "file": (resume_file.name, resume_file.getvalue(), "application/pdf")
            }
            upload_response = requests.post(
                f"{API_URL}/upload_resume",
                files=files,
                timeout=60
            )
            upload_response.raise_for_status()

            # Match resume
            match_response = requests.post(
                f"{API_URL}/match",
                params={"jd_text": jd_text},
                timeout=120
            )
            match_response.raise_for_status()

            data = match_response.json()

            # -------------------------
            # Match Summary
            # -------------------------
            st.divider()
            st.subheader("Match Summary")

            col1, col2, col3 = st.columns(3)

            final_score = float(data.get("final_score_percent", 0))
            semantic = float(data.get("semantic_similarity", 0)) * 100
            skill_score = float(data.get("weighted_skill_score", 0)) * 100

            with col1:
                st.metric("Final Match Score", f"{final_score:.1f}%")
                st.progress(min(final_score / 100, 1.0))

            with col2:
                st.metric("Skill Coverage", f"{skill_score:.1f}%")

            with col3:
                st.metric("Semantic Similarity", f"{semantic:.1f}%")

            # -------------------------
            # Skill Analysis
            # -------------------------
            st.divider()
            st.subheader("Skill Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Matching Skills**")
                matching_skills = data.get("matching_skills", [])
                if matching_skills:
                    for skill in matching_skills:
                        st.write("•", skill.capitalize())
                else:
                    st.write("None")

            with col2:
                st.markdown("**Missing Skills**")
                missing_skills = data.get("missing_skills", [])
                if missing_skills:
                    for skill in missing_skills:
                        st.write("•", skill.capitalize())
                else:
                    st.write("None")

            # -------------------------
            # Explanation
            # -------------------------
            st.divider()
            st.subheader("Explanation")

            explanation = data.get("explanation", "")
            if explanation:
                st.write(explanation)
            else:
                st.write("No explanation available.")

            # -------------------------
            # Resume Improvement Suggestions
            # -------------------------
            st.divider()
            st.subheader("Resume Improvement Suggestions")

            suggestions = data.get("resume_improvement_suggestions", [])
            if suggestions:
                for suggestion in suggestions:
                    st.write("•", suggestion)
            else:
                st.write("No suggestions available.")

        except requests.exceptions.RequestException as e:
            st.error("Unable to connect to backend service.")
            st.caption(str(e))
        except Exception as e:
            st.error("An unexpected error occurred.")
            st.caption(str(e))
