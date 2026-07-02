import streamlit as st
from main import get_answer

st.set_page_config(
    page_title="agroOneAi",
    page_icon="🌿",
    layout="wide"
)

# Bootstrap CDN
st.markdown("""
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<div class="container mt-4">
    <div class="card shadow-lg p-4">
        <h1 class="text-center text-primary"> 🌿agriOneAI Chatbot</h1>
        <p class="text-center text-secondary">
            Ask anything about your spare  Agriculture catalogue.
        </p>
    </div>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask anything about Agriculture...")

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Searching..."):
        answer = get_answer(question)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)

st.markdown("""
<div class="container mt-5">
    <div class="alert alert-info text-center">
        <strong>Powered by:</strong> Groq • LangChain • Supabase • Sentence Transformers
    </div>
</div>
""", unsafe_allow_html=True)