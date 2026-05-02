import streamlit as st
from app20 import process_pdf, call_gemini, PROMPT_SUMMARY

st.title("Resume Summary")

uploaded_file = st.session_state.get("uploaded_file")
job_description = st.session_state.get("job_description")

if not uploaded_file:
    st.error("Please go back and upload a PDF.")
    st.stop()

# Process resume
pdf_image, ocr_text, images = process_pdf(uploaded_file)

st.info("Generating resume summary...")

try:
    result = call_gemini(PROMPT_SUMMARY, job_description, ocr_text, pdf_image)
    st.subheader("Summary")
    st.write(result)
except Exception as e:
    st.error(f"Error: {e}")
