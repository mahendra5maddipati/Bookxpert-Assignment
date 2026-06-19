import streamlit as st
from src.query import query_rag

st.set_page_config(
    page_title="Document Q&A Bot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Document Q&A Bot")
st.write("Ask questions about your documents.")

question = st.text_input(
    "Enter your question"
)

if st.button("Ask"):

    if question:

        with st.spinner("Searching documents..."):

            result = query_rag(question)

        st.subheader("Answer")
        st.write(result["answer"])

        st.subheader("Sources")

        for citation in result["citations"]:
            st.write(f"• {citation}")