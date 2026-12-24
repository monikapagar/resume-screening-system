# AI-Powered Resume Screening and Job Matching System

Upload PDF resumes, compare them with a job description, and see a match score and missing skills.

**Stack:** Python, Streamlit, SQLite, scikit-learn, Pandas, PyMuPDF

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Test
    python -m pytest

## How it works
PyMuPDF extracts the text. TF-IDF and cosine similarity give the score. Skills are matched against a fixed list.

## Limitations
The score measures shared wording, not candidate quality. Skills outside the list are missed. Scanned PDFs are not supported.
