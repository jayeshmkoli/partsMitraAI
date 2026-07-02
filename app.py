import streamlit as st
from main import get_answer

st.set_page_config(
    page_title="PartsMitra AI",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.block-container {
    padding-top: 2rem;
}

.header {
    text-align:center;
    padding:20px;
    border-radius:12px;
    background:linear-gradient(90deg,#0052D4,#4364F7,#6FB1FC);
    color:white;
    margin-bottom:20px;
}

.chat-user{
    background:#DCF8C6;
    padding:12px;
    border-radius:10px;
}

.chat-bot{
    background:#F1F0F0;
    padding:12px;
    border-radius:10px;
}

footer {
    visibility:hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.image(
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRfNpCeEoDKLqpngTLxtIgUaLX3hXXQy2kFtin5utwq5fvI7_pZAt2fHSo&s=10",
        width=80
    )

    st.title("PartsMitra AI")

    st.markdown("---")

    st.markdown("""
### Tech Stack

- 🧠 Groq (Llama 3.3 70B)
- 🔗 LangChain
- 🗄️ Supabase Vector DB
- 📄 PDF Loader
- 🔍 Sentence Transformers
- ⚡ Streamlit
""")

    st.markdown("---")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------- Header ----------
st.markdown("""
<div class="header">
<h1>🚗 PartsMitra AI Assistant</h1>
<h4>Ask anything about your Spare Parts Catalogue</h4>
</div>
""", unsafe_allow_html=True)

# ---------- Chat History ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- Chat Input ----------
question = st.chat_input("Ask your question...")

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching Parts Catalogue..."):

            answer = get_answer(question)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )

st.markdown("---")

st.caption("© 2026 PartsMitra AI | Powered by Groq + LangChain + Supabase")