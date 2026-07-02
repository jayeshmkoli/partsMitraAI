import os
import streamlit as st
from main import get_answer
from ingest import ingest_pdf
from voice import get_voice_input, text_to_speech
# Language Code -> Language Name
LANGUAGE_NAMES = {
    "en": "English",
    "hi": "Hindi",
    "mr": "Marathi",
    "ta": "Tamil"
}
st.set_page_config(
    page_title="PartsMitra AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- CSS --------------------
st.markdown("""
<style>
.main {
    background-color:#f5f7fa;
}

.block-container{
    padding-top:2rem;
}

.header{
    text-align:center;
    padding:20px;
    border-radius:12px;
    background:linear-gradient(90deg,#0052D4,#4364F7,#6FB1FC);
    color:white;
    margin-bottom:20px;
}

.stButton>button{
    width:55px;
    height:55px;
    border-radius:50%;
    font-size:24px;
}

.stTextInput input{
    height:55px;
    border-radius:30px;
    font-size:18px;
}

footer{
    visibility:hidden;
}
</style>
""", unsafe_allow_html=True)

# -------------------- Sidebar --------------------

with st.sidebar:

    st.image(
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRfNpCeEoDKLqpngTLxtIgUaLX3hXXQy2kFtin5utwq5fvI7_pZAt2fHSo&s=10",
        width=90
    )

    st.title("🌿 PartsMitra AI")

    st.markdown("---")

    # Upload PDF
    st.subheader("📄 Upload Catalogue")

    uploaded_file = st.file_uploader(
        "Drag & Drop PDF",
        type=["pdf"]
    )

    if uploaded_file:

        st.success(f"Selected: {uploaded_file.name}")

        if st.button("📤 Upload PDF"):

            os.makedirs("uploads", exist_ok=True)

            file_path = os.path.join(
                "uploads",
                uploaded_file.name
            )

            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            with st.spinner("Processing PDF..."):

                message = ingest_pdf(file_path)

            st.success(message)

    st.markdown("---")

    # Voice Language
    st.subheader("🌐 Voice Settings")

    LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "Tamil": "ta"
}

    language_name = st.selectbox(
    "🌐 Select Language",
    list(LANGUAGES.keys())
)

    language = LANGUAGES[language_name]

    st.markdown("---")

    st.subheader("⚙ Tech Stack")

    st.markdown("""
- 🧠 Groq Llama 3.3
- 🔗 LangChain
- 🗄️ Supabase
- 📄 PyPDF Loader
- 🔍 Sentence Transformers
- ⚡ Streamlit
""")

    st.markdown("---")

    if st.button("🗑️ Clear Chat", key="clear_chat"):
        st.session_state.messages = []
        st.rerun()

# -------------------- Header --------------------

st.markdown("""
<div class="header">
<h1>🚗 PartsMitra AI Assistant</h1>
<h4>Ask anything about your Spare Parts Catalogue</h4>
</div>
""", unsafe_allow_html=True)

# -------------------- Chat History --------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- Chat Input ----------------

col1, col2, col3 = st.columns([12,1,1])

if "question" not in st.session_state:
    st.session_state.question = ""

with col1:
    question = st.text_input(
        "Question",
        value=st.session_state.question,
        placeholder="Ask anything about your spare parts...",
        label_visibility="collapsed",
        key="text_question"
    )

# with col2:
#     mic_clicked = st.button("🎤", key="mic_button")

with col3:
    send_clicked = st.button("➤", key="send_button")

# Mic Button
with col2:
    if st.button("🎤", key="mic_button"):
        st.session_state.record = True

# Show recorder only after clicking mic
voice_text = None

if st.session_state.get("record", False):
    voice_text = get_voice_input(language)

    if voice_text:
        st.session_state.question = voice_text
        st.session_state.record = False
        st.rerun()

# Send Button
if send_clicked and question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching..."):

            answer = get_answer(question = question,language =language)

            st.write(answer)

            audio = text_to_speech(answer,language)

            st.audio(audio,autoplay=True)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )
# st.markdown("---")

st.caption("© 2026 PartsMitra AI | Powered by Groq + LangChain + Supabase")