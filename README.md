# AI Resume Analyzer

A beginner-friendly Python project that compares a resume with a job description. It extracts text from PDF, DOCX, and TXT files, detects skills from a configurable vocabulary, and calculates a TF-IDF cosine-similarity score.

## Features
- Upload PDF, DOCX, or TXT resumes
- Extract readable resume text
- Identify skills from a configurable vocabulary
- Show matched and missing skills from the job description
- Estimate text similarity with TF-IDF and cosine similarity
- Simple Streamlit web interface

## Tech stack
Python, Streamlit, scikit-learn, pypdf, python-docx.

## Project structure
```text
ai-resume-analyzer/
├── app.py
├── analyzer.py
├── requirements.txt
├── README.md
└── .streamlit/config.toml
```

## Run locally
1. Clone this repository:
   ```bash
   git clone https://github.com/abrarmashruwala-netizen/ai-resume-analyzer.git
   cd ai-resume-analyzer
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   ```
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `streamlit run app.py`

## How the score works
TF-IDF vectorization and cosine similarity estimate textual overlap between the resume and job description. This is not an ATS score, hiring recommendation, or measure of candidate ability. Skill detection depends on the vocabulary in `analyzer.py`.

## Limitations
- Scanned/image-only PDFs are not supported; OCR is not included.
- Skill matching depends on terms in the configured vocabulary.
- Similarity can be affected by wording and formatting.
- Results should support human review, never automated hiring decisions.

## Privacy
The demo processes uploads in the running app session. Do not upload confidential resumes to an untrusted deployment. Review hosting-provider data practices before deployment.

## License
MIT. See [LICENSE](LICENSE).
