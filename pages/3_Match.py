import streamlit as st
import json
from app20 import process_pdf, call_gemini, PROMPT_MATCH

st.title("Resume ↔ JD Matching")

uploaded_file = st.session_state.get("uploaded_file")
job_description = st.session_state.get("job_description")

if not uploaded_file:
    st.error("Please go back and upload a PDF.")
    st.stop()

pdf_image, ocr_text, images = process_pdf(uploaded_file)

st.info("Matching resume with job description...")

try:
    raw = call_gemini(PROMPT_MATCH, job_description, ocr_text, pdf_image)

    try:
        match_json = json.loads(raw)
    except:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        match_json = json.loads(raw[start:end]) if start != -1 else None

    if match_json:
        st.json(match_json)
    else:
        st.error("Unable to parse match JSON.")
        st.code(raw)

except Exception as e:
    st.error(f"Error: {e}")
