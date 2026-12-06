import streamlit as st
from analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer")
st.write("Compare a resume with a job description using Python and NLP.")
with st.sidebar:
    st.header("About")
    st.info("Assistive text analysis only. This tool does not make hiring decisions.")
resume_file = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])
job_description = st.text_area("Paste the job description", height=220)
if st.button("Analyze Resume", type="primary", disabled=not (resume_file and job_description.strip())):
    try:
        with st.spinner("Analyzing..."):
            result = analyze_resume(resume_file, job_description)
        a, b = st.columns(2)
        a.metric("Text similarity", f"{result['match_score']}%")
        b.metric("Matched skills", len(result["matched_skills"]))
        st.subheader("Matched skills")
        st.write(", ".join(result["matched_skills"]) or "No matching skills detected.")
        st.subheader("Skills to consider")
        st.write(", ".join(result["missing_skills"]) or "No missing skills detected from the built-in vocabulary.")
        with st.expander("Extracted resume text"):
            st.text(result["resume_text"][:5000])
        st.caption("Similarity is a text-overlap estimate, not an ATS score or hiring recommendation.")
    except Exception as exc:
        st.error(f"Analysis failed: {exc}")
st.caption("Text-based PDF, DOCX, and TXT are supported. Scanned PDFs need OCR, which is not included.")
