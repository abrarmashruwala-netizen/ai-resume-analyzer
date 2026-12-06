import streamlit as st
from analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer")
st.write("Analyze a resume against a job description using Python, NLP, and transparent rule-based checks.")

with st.sidebar:
    st.header("About")
    st.info("This tool extracts resume text, identifies skills, and estimates job-description similarity. It is an assistive screening tool, not a hiring decision system.")

resume_file = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])
job_description = st.text_area("Paste the job description", height=220, placeholder="Paste the job requirements here...")

if st.button("Analyze Resume", type="primary", disabled=not (resume_file and job_description.strip())):
    with st.spinner("Analyzing your resume..."):
        try:
            result = analyze_resume(resume_file, job_description)
            left, right = st.columns(2)
            left.metric("Keyword match", f"{result['match_score']}%")
            right.metric("Skills found", len(result["matched_skills"]))
            st.subheader("Matched skills")
            st.write(", ".join(result["matched_skills"]) if result["matched_skills"] else "No listed skills found.")
            st.subheader("Skills to consider")
            st.write(", ".join(result["missing_skills"]) if result["missing_skills"] else "No gaps among the skills detected in the job description.")
            st.subheader("Resume text preview")
            st.text(result["resume_text"][:4000])
            st.caption("The score is a text-similarity estimate, not a prediction of hiring success. Review results manually.")
        except Exception as exc:
            st.error(f"Could not analyze this file: {exc}")

st.divider()
st.caption("Built with Python and Streamlit. Your uploaded file is processed during this session and is not intentionally stored by this app.")
