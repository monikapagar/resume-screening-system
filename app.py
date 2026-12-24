import streamlit as st

import db
import matcher

st.set_page_config(page_title="Resume Screening", layout="wide")
db.init()
st.title("Resume Screening and Job Matching")

title = st.text_input("Job title")
job = st.text_area("Job description", height=200)
files = st.file_uploader("Resumes (PDF)", type="pdf", accept_multiple_files=True)

if st.button("Screen resumes"):
    if not (title.strip() and job.strip() and files):
        st.error("Add a job title, a description and at least one PDF.")
    else:
        job_id = db.add_job(title.strip(), job.strip())
        for file in files:
            try:
                text = matcher.extract_text(file.getvalue())
            except Exception:
                st.warning(f"{file.name}: could not read this PDF.")
                continue
            if not text.strip():
                st.warning(f"{file.name}: no text found (it may be a scanned image).")
                continue
            score, matched, missing = matcher.analyse(text, job)
            db.save_candidate(job_id, file.name, score, matched, missing)
            st.subheader(f"{file.name}: {score}% text similarity")
            st.write("Matched skills: " + (", ".join(matched) or "none"))
            st.write("Missing skills: " + (", ".join(missing) or "none"))

saved = db.results()
if not saved.empty:
    st.subheader("Saved candidates")
    st.dataframe(saved, hide_index=True)
