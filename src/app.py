import streamlit as st
import pandas as pd
import pdfplumber
from preprocess import preprocess
from skill_extraction import SKILLS_DB, build_matcher, extract_skills
from similarity_scoring import rank_resumes

st.title("Resume Screening System")
uploaded_jd = st.text_area("1. Paste Job Description")
uploaded_files = st.file_uploader("2. Upload Resumes", accept_multiple_files=True, type=["pdf", "txt"])

if st.button("Rank Candidates") and uploaded_jd and uploaded_files:
    raw_resumes = {}
    for uploaded_file in uploaded_files:
        if uploaded_file.name.endswith(".pdf"):
            with pdfplumber.open(uploaded_file) as pdf:
                text = "".join([page.extract_text() or "" for page in pdf.pages])
            raw_resumes[uploaded_file.name] = text
        else:
            raw_resumes[uploaded_file.name] = uploaded_file.read().decode("utf-8", errors="ignore")

    clean_resumes = {f: preprocess(t) for f, t in raw_resumes.items()}
    clean_jd = preprocess(uploaded_jd)

    ranked = rank_resumes(clean_jd, clean_resumes)
    matcher = build_matcher(SKILLS_DB)
    jd_skills = extract_skills(uploaded_jd, matcher)

    results = []
    for filename, score in ranked:
        resume_skills = extract_skills(raw_resumes[filename], matcher)
        matched = jd_skills & resume_skills
        missing = jd_skills - resume_skills
        results.append({
            "Candidate": filename,
            "Match Score (%)": round(score * 100, 2),
            "Matched Skills": ", ".join(sorted(matched)),
            "Missing Skills": ", ".join(sorted(missing))
        })

    df = pd.DataFrame(results)
    st.dataframe(df)