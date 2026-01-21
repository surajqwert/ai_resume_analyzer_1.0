import streamlit as st
from utils.pdf_parser import extract_text_from_pdf
from utils.ats import calculate_ats_score
from utils.skill_gap import identify_skill_gaps, generate_suggestions
from utils.bullet_rewriter import rewrite_bullet
from utils.interview_questions import generate_interview_questions
from utils.bullet_extractor import extract_resume_bullets

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI Resume Analyzer")

# --------------------------------------------------
# Session State
# --------------------------------------------------
if "ats_score" not in st.session_state:
    st.session_state.ats_score = None
    st.session_state.matched = set()
    st.session_state.missing = set()

# --------------------------------------------------
# Mode Selection
# --------------------------------------------------
mode = st.radio(
    "Select Mode",
    ["Candidate", "Recruiter"],
    horizontal=True
)

st.divider()

# ==================================================
# ================= CANDIDATE MODE =================
# ==================================================
if mode == "Candidate":

    st.header("👤 Candidate Resume Analysis")

    resume_file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    job_description = st.text_area("Paste Job Description", height=200)

    # --------------------------------------------------
    # AI Resume Bullet Rewriter (ALWAYS VISIBLE)
    # --------------------------------------------------
    st.divider()
    st.subheader("✍️ AI Resume Bullet Rewriter")

    bullet = st.text_area(
        "Paste a resume bullet you want to improve",
        height=100
    )

    rewrite_btn = st.button("✨ Rewrite Bullet")

    if rewrite_btn:
        if not bullet:
            st.warning("Please paste a resume bullet.")
        else:
            rewritten = rewrite_bullet(bullet, job_description)
            st.success("Rewritten Bullet:")
            st.write(rewritten)

    # --------------------------------------------------
    # ATS Analysis Button
    # --------------------------------------------------
    st.divider()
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

            st.session_state.ats_score = ats_score
            st.session_state.matched = matched
            st.session_state.missing = missing

    # --------------------------------------------------
    # ATS Results
    # --------------------------------------------------
    if st.session_state.ats_score is not None:

        st.subheader("📊 ATS Match Score")
        st.progress(int(st.session_state.ats_score))
        st.write(f"**ATS Score:** {st.session_state.ats_score}%")

        st.subheader("✅ Matched Keywords")
        st.write(", ".join(st.session_state.matched) or "None")

        st.subheader("❌ Missing Keywords")
        st.write(", ".join(st.session_state.missing) or "None")

        # --------------------------------------------------
        # Skill Gap Analysis
        # --------------------------------------------------
        st.subheader("🧠 Skill Gap Analysis")

        if st.session_state.missing:
            st.write("❌ **Missing Skills:**")
            st.write(", ".join(st.session_state.missing))

            suggestions = generate_suggestions(st.session_state.missing)
            if suggestions:
                st.subheader("💡 Improvement Suggestions")
                for s in suggestions:
                    st.write("- ", s)
        else:
            st.success("✅ Your resume matches the role very well.")

        # --------------------------------------------------
        # Interview Question Generator
        # --------------------------------------------------
        st.divider()
        st.subheader("🎤 AI Interview Question Generator")

        gen_q_btn = st.button("🧠 Generate Interview Questions")

        if gen_q_btn:
            with st.spinner("Generating interview questions..."):
                questions = generate_interview_questions(
                    job_description,
                    st.session_state.missing
                )

            st.success("Interview Questions Generated")
            st.markdown(questions)

# ==================================================
# ================= RECRUITER MODE =================
# ==================================================
else:

    st.header("🧑‍💼 Recruiter Resume Screening")

    job_description = st.text_area("Paste Job Description", height=200)
    resume_files = st.file_uploader(
        "Upload multiple resumes (PDF)",
        type="pdf",
        accept_multiple_files=True
    )

    analyze_btn = st.button("🔍 Analyze Candidates")

    if analyze_btn:
        if not job_description or not resume_files:
            st.warning("Please add job description and upload resumes.")
        else:
            results = []

            for resume in resume_files:
                resume_text = extract_text_from_pdf(resume)

                score, matched, missing = calculate_ats_score(
                    resume_text,
                    job_description
                )

                results.append({
                    "name": resume.name,
                    "score": score,
                    "missing": missing
                })

            results.sort(key=lambda x: x["score"], reverse=True)

            st.subheader("🏆 Top Matching Candidates")

            for i, r in enumerate(results, start=1):
                st.markdown(f"### {i}. {r['name']}")
                st.progress(int(r["score"]))
                st.write(f"**ATS Score:** {r['score']}%")

                skill_gaps = identify_skill_gaps(r["missing"])
                st.write("🧠 **Skill Gaps:**")
                st.write(", ".join(skill_gaps) if skill_gaps else "None")

                st.divider()

# --------------------------------------------------
# Auto Resume Bullet Improvement
# --------------------------------------------------
st.divider()
st.subheader("✨ AI Auto Resume Improvement")

resume_text = extract_text_from_pdf(resume_file)
bullets = extract_resume_bullets(resume_text)

if bullets:
    st.write("Below are AI-improved resume bullets:")

    for i, bullet in enumerate(bullets, start=1):
        improved = rewrite_bullet(bullet, job_description)

        st.markdown(f"""
        **Original {i}:**  
        {bullet}

        ✅ **Improved {i}:**  
        {improved}
        """)
else:
    st.info("No bullet points detected in resume.")
