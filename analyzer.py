"""Resume text extraction and job-description comparison."""
from io import BytesIO
import re
from pypdf import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ["python", "java", "javascript", "sql", "excel", "power bi", "tableau",
"machine learning", "deep learning", "natural language processing", "nlp",
"data analysis", "data annotation", "llm", "prompt engineering", "pandas",
"numpy", "scikit-learn", "tensorflow", "pytorch", "git", "github", "docker",
"aws", "azure", "translation", "transcription", "quality assurance",
"project management"]

def extract_text(uploaded_file):
    """Extract text from an uploaded PDF, DOCX, or TXT file."""
    name, data = uploaded_file.name.lower(), uploaded_file.getvalue()
    if name.endswith(".pdf"):
        return "\n".join(page.extract_text() or "" for page in PdfReader(BytesIO(data)).pages)
    if name.endswith(".docx"):
        return "\n".join(p.text for p in Document(BytesIO(data)).paragraphs)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="replace")
    raise ValueError("Unsupported file type.")

def find_skills(text):
    """Find known skill terms in text (case-insensitive)."""
    return sorted(skill for skill in SKILLS if re.search(
        r"(?<![a-z0-9+#])" + re.escape(skill) + r"(?![a-z0-9+#])", text.lower()))

def similarity_score(resume_text, job_description):
    """Return TF-IDF cosine similarity as a percentage."""
    if not resume_text.strip() or not job_description.strip():
        return 0
    matrix = TfidfVectorizer(stop_words="english").fit_transform([resume_text, job_description])
    return round(float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0]) * 100)

def analyze_resume(uploaded_file, job_description):
    resume_text = extract_text(uploaded_file)
    if not resume_text.strip():
        raise ValueError("No readable text found. Scanned PDFs require OCR.")
    resume_skills, job_skills = set(find_skills(resume_text)), set(find_skills(job_description))
    return {"resume_text": resume_text,
            "match_score": similarity_score(resume_text, job_description),
            "matched_skills": sorted(resume_skills & job_skills),
            "missing_skills": sorted(job_skills - resume_skills)}
