"""Core functions for the AI Resume Analyzer demo."""
from io import BytesIO
import re
from pypdf import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "java", "javascript", "sql", "excel", "power bi", "tableau",
    "machine learning", "deep learning", "natural language processing", "nlp",
    "data analysis", "data annotation", "llm", "prompt engineering",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "git", "github", "docker", "aws", "azure", "communication",
    "project management", "translation", "transcription", "quality assurance"
]


def extract_text(uploaded_file):
    """Extract text from a PDF, DOCX, or TXT Streamlit upload."""
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        reader = PdfReader(BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        document = Document(BytesIO(data))
        return "\n".join(paragraph.text for paragraph in document.paragraphs)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="replace")
    raise ValueError("Unsupported file type. Please upload PDF, DOCX, or TXT.")


def find_skills(text):
    """Return skills from the built-in demo vocabulary that occur in text."""
    normalized = text.lower()
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9+#])" + re.escape(skill) + r"(?![a-z0-9+#])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(found)


def similarity_score(resume_text, job_description):
    """Calculate TF-IDF cosine similarity between two text samples."""
    if not resume_text.strip() or not job_description.strip():
        return 0
    matrix = TfidfVectorizer(stop_words="english").fit_transform(
        [resume_text, job_description]
    )
    return round(float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0]) * 100)


def analyze_resume(uploaded_file, job_description):
    resume_text = extract_text(uploaded_file)
    if not resume_text.strip():
        raise ValueError("No readable text found. Scanned image-only PDFs need OCR.")
    resume_skills = set(find_skills(resume_text))
    job_skills = set(find_skills(job_description))
    return {
        "resume_text": resume_text,
        "match_score": similarity_score(resume_text, job_description),
        "matched_skills": sorted(resume_skills & job_skills),
        "missing_skills": sorted(job_skills - resume_skills),
    }
