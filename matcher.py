"""PDF text extraction, match scoring and missing-skill detection."""
import re

import pymupdf
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ["python", "sql", "java", "javascript", "c++", "html", "css", "react",
          "mysql", "sqlite", "mongodb", "linux", "bash", "git", "docker", "aws",
          "azure", "machine learning", "nlp", "scikit-learn", "pandas", "numpy",
          "streamlit", "flask", "django", "rest api", "oop", "data structures",
          "testing", "debugging", "tcp/ip", "http"]

def extract_text(pdf_bytes):
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
        return "\n".join(page.get_text() for page in doc)

def find_skills(text):
    text = " ".join(text.lower().split())
    return {s for s in SKILLS
            if re.search(rf"(?<![a-z0-9]){re.escape(s)}(?![a-z0-9+])", text)}

def match_score(resume, job):
    """TF-IDF cosine similarity as a percentage."""
    try:
        matrix = TfidfVectorizer(stop_words="english").fit_transform([resume, job])
    except ValueError:  # no usable words
        return 0.0
    return round(float(cosine_similarity(matrix[0], matrix[1])[0, 0]) * 100, 1)

def analyse(resume, job):
    have, need = find_skills(resume), find_skills(job)
    return match_score(resume, job), sorted(need & have), sorted(need - have)
