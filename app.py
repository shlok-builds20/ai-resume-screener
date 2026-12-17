import os
import streamlit as st
from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="AI Resume Screener", page_icon="📄")
st.title("AI Resume Screener & Interview Helper")

resume_file = st.file_uploader("Apna Resume (PDF) upload karo", type=["pdf"])
job_desc = st.text_area("Job Description yahan paste karo", height=180)

if st.button("Analyze Karo"):
    if not api_key:
        st.error(".env file me GEMINI_API_KEY nahi mili bhai!")
    elif not resume_file or not job_desc.strip():
        st.warning("Pehle PDF resume aur Job Description dono daalo!")
    else:
        reader = PdfReader(resume_file)
        resume_text = ""
        for page in reader.pages:
            resume_text += page.extract_text() or ""

        client = genai.Client(api_key=api_key)
        prompt = f"""
        Tum ek experienced technical recruiter ho. Is resume aur job description ko compare karo:
        1. Match percentage batao
        2. Kaunse skills match ho rahe hain
        3. Kaunse skills missing hain (skill gaps)
        4. 5 tailored interview questions banao
        5. Resume sudharne ke 3 practical tips do

        Resume:
        {resume_text}

        Job Description:
        {job_desc}
        """

        with st.spinner("AI resume analyze kar raha hai..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            st.markdown(response.text)