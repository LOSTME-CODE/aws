import streamlit as st
import json
from app20 import process_pdf, call_gemini, PROMPT_ATS

st.title("ATS Score & Format Check")

uploaded_file = st.session_state.get("uploaded_file")
job_description = st.session_state.get("job_description")

if not uploaded_file:
    st.error("Please go back and upload a PDF.")
    st.stop()

pdf_image, ocr_text, images = process_pdf(uploaded_file)

st.info("Generating ATS Score...")

try:
    ats_raw = call_gemini(PROMPT_ATS, job_description, ocr_text, pdf_image)

    try:
        ats_json = json.loads(ats_raw)
    except:
        start = ats_raw.find("{")
        end = ats_raw.rfind("}") + 1
        ats_json = json.loads(ats_raw[start:end]) if start != -1 else None

    if ats_json:
        st.json(ats_json)
    else:
        st.error("Unable to parse ATS JSON.")
        st.code(ats_raw)

except Exception as e:
    st.error(f"Error: {e}")
