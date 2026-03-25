import streamlit as st
from text_extracter import extract_text_pypdf2
from ai_analyzer import analyze_resume_with_ai
import re

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# 🔥 Sidebar
st.sidebar.title("📌 Navigation")
option = st.sidebar.radio(
    "Go to",
    ["Resume Analysis", "Job Match"]
)

st.sidebar.info("AI Resume Analyzer\nBuilt with Streamlit 🚀")

# 🔥 Main Title
st.title("📄 AI Resume Analyzer")

# -------------------------------
# 🧠 PAGE 1: RESUME ANALYSIS
# -------------------------------
if option == "Resume Analysis":

    st.header("📊 Analyze Your Resume")

    pdf = st.file_uploader("Upload your resume", type="pdf")

    if pdf is not None:
        st.success("✅ File uploaded successfully")

        if st.button("🚀 Analyze Resume"):
            with st.spinner("Analyzing your resume..."):
                text = extract_text_pypdf2(pdf)
                result = analyze_resume_with_ai(text)

            st.subheader("📊 AI Report")

            # Extract ATS score
            match = re.search(r"ATS Score:\s*(\d+)", result)
            if match:
                score = int(match.group(1))
                st.progress(score)
                st.write(f"### ATS Score: {score}%")

            st.markdown(result)

# -------------------------------
# 🎯 PAGE 2: JOB MATCHING
# -------------------------------
elif option == "Job Match":

    st.header("🎯 Match Resume with Job")

    pdf = st.file_uploader("Upload your resume", type="pdf", key="job_pdf")

    job_desc = st.text_area("Paste Job Description")

    if pdf is not None and job_desc:
        if st.button("🔍 Match Now"):
            with st.spinner("Matching resume with job..."):
                text = extract_text_pypdf2(pdf)

                # Combine resume + job description
                combined_text = f"""
                Resume:
                {text[:2000]}

                Job Description:
                {job_desc}
                """

                result = analyze_resume_with_ai(combined_text)

            st.subheader("📊 Match Report")

            st.markdown(result)