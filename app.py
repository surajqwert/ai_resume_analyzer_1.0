import streamlit as st
from utils.pdf_parser import (
    extract_text_from_pdf,
    extract_text_from_multiple_pdfs
)
from utils.ats import calculate_ats_score


st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("📄 AI Resume Analyzer")

mode = st.radio(
    "Select Mode",
    ["Candidate", "Recruiter"],
    horizontal=True
)

st.divider()

if mode == "Candidate":
    st.header("👤 Candidate Resume Analysis")

    resume_file = st.file_uploader(
        "Upload your resume (PDF)",
        type="pdf"
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=200
    )

    analyze_btn = st.button("🔍 Analyze Resume")

    if analyze_btn:
        if not resume_file or not job_description:
            st.warning("Please upload resume and paste job description.")
        else:
            resume_text = extract_text_from_pdf(resume_file)

            ats_score, matched, missing = calculate_ats_score(
                resume_text,
                job_description
            )

            st.subheader("📊 ATS Match Score")
            st.progress(int(ats_score))
            st.write(f"**ATS Score:** {ats_score}%")

            st.subheader("✅ Matched Keywords")
            st.write(", ".join(list(matched)[:25]) or "None")

            st.subheader("❌ Missing Keywords")
            st.write(", ".join(list(missing)[:25]) or "None")

else:
    st.header("🧑‍💼 Recruiter Resume Screening")

    job_description = st.text_area(
        "Paste Job Description",
        height=200
    )

    resume_files = st.file_uploader(
        "Upload multiple resumes (PDF)",
        type="pdf",
        accept_multiple_files=True
    )

    analyze_btn = st.button("🔍 Analyze Candidates")

    if analyze_btn:
        if not resume_files or not job_description:
            st.warning("Please upload resumes and paste job description.")
        else:
            resume_texts = extract_text_from_multiple_pdfs(resume_files)

            st.subheader("📄 Resume ATS Scores")

            for filename, text in resume_texts.items():
                score, matched, missing = calculate_ats_score(
                    text,
                    job_description
                )

                with st.expander(f"{filename} — ATS Score: {score}%"):
                    st.write("✅ **Matched Keywords:**")
                    st.write(", ".join(list(matched)[:20]) or "None")

                    st.write("❌ **Missing Keywords:**")
                    st.write(", ".join(list(missing)[:20]) or "None")
