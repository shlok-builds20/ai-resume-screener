# AI Resume Screener & Interview Helper

A Streamlit web app powered by Google Gemini API that compares a candidate's PDF resume against a job description to provide a match score, matching/missing skills, interview questions, and resume improvement tips.

## Tech Stack
- Python
- Streamlit
- Google GenAI SDK (`gemini-3.5-flash-lite`)
- pypdf
- python-dotenv

## How to Run Locally
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Add your `GEMINI_API_KEY` inside a `.env` file
5. Run the app: `streamlit run app.py`
