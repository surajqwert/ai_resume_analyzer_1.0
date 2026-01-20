import streamlit as st
from utils.pdf_parser import extract_text_from_pdf
from utils.ats import calculate_ats_score
from utils.skill_gap import identify_skill_gaps, generate_suggestions

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI Resume Analyzer")

# -----------------------------
# Initialize session state
# -----------------------------
if "ats_score" not in st.session_state:
    st.session_state.ats_score = None
    st.session_state.matched = set()
    st.session_state.missing = set()

# -----------------------------
# Mode Selection
# -----------------------------
mode = st.radio(
    "Select Mode",
    ["Candidate", "Recruiter"],
    horizontal=True
)

st.divider()

# =====================================================
# CANDIDATE MODE
# =====================================================
if mode == "Candidate":
    st.header("👤 Candidate Resume Analysis")

    # Resume upload + job description
    resume_file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    job_description = st.text_area("Paste Job Description", height=200)

    # -----------------------------
    # Bullet Rewriter (ALWAYS VISIBLE)
    # -----------------------------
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
            from utils.bullet_rewriter import rewrite_bullet
            rewritten = rewrite_bullet(bullet, job_description)
            st.success("Rewritten Bullet:")
            st.write(rewritten)

    # -----------------------------
    # ATS Analysis
    # -----------------------------
    analyze_btn = st.button("🔍 Analyze Resume")

    if analyze_btn:
        if not resume_file or not job_description:
            st.warning("Please upload resume and paste job description.")
        else:
            # Extract resume text
            resume_text = extract_text_from_pdf(resume_file)

            # ATS Score
            ats_score, matched, missing = calculate_ats_score(
                resume_text,
                job_description
            )

            # Save safely in session state
            st.session_state.ats_score = ats_score
            st.session_state.matched = matched
            st.session_state.missing = missing

    # Display results if ATS analysis has been done
    if st.session_state.ats_score is not None:
        st.subheader("📊 ATS Match Score")
        st.progress(int(st.session_state.ats_score))
        st.write(f"**ATS Score:** {st.session_state.ats_score}%")

        st.subheader("✅ Matched Keywords")
        st.write(", ".join(list(st.session_state.matched)[:25]) or "None")

        st.subheader("❌ Missing Keywords")
        st.write(", ".join(list(st.session_state.missing)[:25]) or "None")

        # Skill Gap Analysis
        skill_gaps = identify_skill_gaps(st.session_state.missing)
        suggestions = generate_suggestions(skill_gaps)

        st.subheader("🧠 Skill Gap Analysis")
        if skill_gaps:
            st.write("❌ **Missing Skills:**")
            st.write(", ".join(skill_gaps))

            st.subheader("💡 Improvement Suggestions")
            for s in suggestions:
                    st.write("- ", s)
        else:
            st.success("✅ Your resume matches the role well.")

# =====================================================
# RECRUITER MODE
# =====================================================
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

            results = sorted(results, key=lambda x: x["score"], reverse=True)

            st.subheader("🏆 Top Matching Candidates")

            for i, r in enumerate(results, start=1):
                st.markdown(f"### {i}. {r['name']}")
                st.progress(int(r["score"]))
                st.write(f"**ATS Score:** {r['score']}%")

                skill_gaps = identify_skill_gaps(r["missing"])
                st.write("🧠 **Skill Gaps:**")
                st.write(", ".join(skill_gaps) if skill_gaps else "None")

                st.divider()
