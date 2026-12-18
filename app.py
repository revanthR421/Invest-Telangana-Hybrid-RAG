
import streamlit as st
from rag_pipeline import answer_question

# Page configuration
st.set_page_config(
    page_title="Telangana Summit RAG",
    page_icon="🏛️",
    layout="wide"
)

# Title
st.title("🏛️ Telangana Summit AI Assistant")

st.caption(
    "Ask questions about Telangana Global Summit 2026 "
    "using AI-powered document search."
)

st.divider()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("About Project")

    st.write(
        "This application uses Retrieval-Augmented Generation (RAG) "
        "to answer questions from Telangana Summit documents."
    )

    st.subheader("Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - Google Gemini
    - HuggingFace Embeddings
    - FAISS
    - BM25
    - Hybrid Retrieval
    """)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            st.caption(
                "Source Pages: " +
                ", ".join(map(str, message["sources"]))
            )

# Chat input
question = st.chat_input(
    "Ask about Telangana Summit investments, sectors, projects..."
)

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Searching documents and generating answer..."):

            try:
                answer, sources = answer_question(question)

                st.markdown(answer)

                st.caption(
                    "Source Pages: " +
                    ", ".join(map(str, sources))
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")
