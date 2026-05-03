import streamlit as st
from modules.ingestion import extract_text_from_pdf
from modules.ingestion import extract_text_from_url
st.title("ERIA - Document Analyzer")

col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if uploaded_file:
        text = extract_text_from_pdf(uploaded_file)
        st.subheader("Extracted Text Preview")
        st.write(text[:2000])
with col2:
    url = st.text_input("Or paste URL")
    if url:
        text = extract_text_from_url(url)
        st.write(text[:2000])