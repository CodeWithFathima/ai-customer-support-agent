
import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #f7f8fc;
}

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e8eaf2;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #475569;
}

.main .block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #5b5ce2, #8585f5);
    padding: 30px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(91, 92, 226, 0.15);
}

.hero h1 {
    color: white;
    font-size: 30px;
    margin-bottom: 8px;
}

.hero p {
    color: #eeeeff;
    font-size: 15px;
    margin-bottom: 0;
}

.status {
    color: #dcfce7;
    font-size: 13px;
    font-weight: 600;
}

.welcome {
    text-align: center;
    padding: 45px 15px 25px 15px;
}

.welcome h2 {
    color: #202544;
    font-size: 27px;
}

.welcome p {
    color: #64748b;
    font-size: 15px;
}

.stButton > button {
    border-radius: 12px;
    border: 1px solid #e0e4f0;
    background: white;
    color: #4246a8;
    padding: 12px;
    transition: 0.2s;
}

.stButton > button:hover {
    border-color: #7778ed;
    background: #f0f0ff;
    color: #4246a8;
}

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #eaecf4;
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 16px;
}

hr {
    border-color: #e8eaf2;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🤖 Support AI")
    st.caption("YOUR INTELLIGENT ASSISTANT")

    st.divider()

    if st.button("＋  New conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.markdown("### 💡 Example questions")

    examples = [
        "How long does standard delivery take?",
        "What is the return policy?",
        "How long does a refund take?",
        "How long does the battery last?"
    ]

    for example in examples:
        if st.button(example, use_container_width=True):
            st.session_state.pending_question = example
            st.rerun()

    st.divider()
    st.caption("Powered by FastAPI • RAG • Groq")


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <div class="status">● AI ASSISTANT ONLINE</div>
    <h1>AI Customer Support Agent</h1>
    <p>Your smart assistant for product information, orders and policies.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- WELCOME SCREEN ----------------
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome">
        <h2>👋 Hello! How can I help you?</h2>
        <p>Ask me a question or choose an example from the sidebar.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- DISPLAY CHAT HISTORY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# ---------------- HANDLE QUESTION ----------------
question = st.chat_input("Type your question here...")

if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None


if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Finding the best answer..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/chat",
                    json={"question": question},
                    timeout=60
                )

                response.raise_for_status()
                answer = response.json()["answer"]

            except requests.exceptions.RequestException:
                answer = "Unable to connect to the server. Please try again."

            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
