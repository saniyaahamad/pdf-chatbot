import streamlit as st
from pypdf import PdfReader

st.title("Chat with your PDF")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:
    pdf_reader = PdfReader(uploaded_file)
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()

    st.success("PDF loaded successfully!")

    question = st.text_input("Ask a question about the PDF")

    if question:
        sentences = text.split(".")

        found = False
        for sentence in sentences:
            if question.lower() in sentence.lower():
                st.write("Answer:", sentence)
                found = True
                break

        if not found:
            st.write("Answer not found in the document.")