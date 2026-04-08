import streamlit as st
from pypdf import PdfReader

st.title("🚀 AI Resume Matcher")
st.write("Upload your resume and paste a job ad to see your score.")

# Web Button to Upload Resume
uploaded_file = st.file_uploader("Choose your Resume (PDF)", type="pdf")

# Text Box for Job Ad
job_ad = st.text_area("Paste the Job Description here:")

if uploaded_file and job_ad:
    # Read the PDF
    reader = PdfReader(uploaded_file)
    resume_text = "".join([p.extract_text().lower() for p in reader.pages])
    
    # Skill Bank
    bank = ["python", "sql", "management", "leadership", "excel", "communication"]
    
    # Logic
    required = [s for s in bank if s in job_ad.lower()]
    found = [s for s in required if s in resume_text]
    missing = [s for s in required if s not in found]
    
    # Display Results
    score = (len(found)/len(required)*100) if required else 0
    st.metric("Match Score", f"{round(score)}%")
    st.write(f"✅ **Skills Found:** {', '.join(found)}")
    st.write(f"❌ **Missing Skills:** {', '.join(missing)}")
