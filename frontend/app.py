import streamlit as st
import requests

st.set_page_config(
    page_title="AI Production RAG",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Production RAG System")

st.markdown(
    """
    Ask questions about company policies,
    onboarding procedures and technical documentation.
    """
)

query = st.text_input(
    "Enter your question:"
)

if st.button("Ask"):

    if query.strip():

        with st.spinner("Searching knowledge base..."):

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/query",
                    json={"query": query}
                )

                result = response.json()

                st.success("Response Generated")

                st.subheader("Answer")
                st.write(result["answer"])

                st.subheader("Model")
                st.write(result["model"])

                st.subheader("Latency")
                st.write(f"{result['latency']} seconds")

                st.subheader("Sources")

                for source in result["sources"]:
                    st.write(f"• {source}")

            except Exception as e:

                st.error(f"Error: {e}")