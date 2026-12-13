
import streamlit as st
import google.generativeai as genai
import random

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="BestieBot 💖",
    page_icon="🤖",
    layout="wide"
)

# ========== DESIGN ==========
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#fff0f6,#f3e8ff);
}
h1 {
    color: #d63384;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #8e44ad;
    font-size: 18px;
}
.stButton button {
    border-radius: 20px;
    border: 1px solid #e879b5;
    background-color: #fff0f6;
}
</style>
""", unsafe_allow_html=True)

# ========== HEADER ==========
st.title("🤖 BestieBot 💖")
st.markdown(
    '<p class="subtitle">Your AI Friend | Learn • Chat • Play • Enjoy ✨</p>',
    unsafe_allow_html=True
)

st.write("Welcome! Ask me anything. Let's make learning fun! 🌸")

# ========== API KEY ==========
try:
    API_KEY = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    API_KEY = ""

if not API_KEY:
    st.error("⚠️ GEMINI_API_KEY missing. Add it in Streamlit Secrets.")
    st.stop()

genai.configure(api_key=API_KEY)

# ========== MODEL ==========
MODEL_NAME = "gemini-2.5-flash"

system_prompt = """
You are BestieBot 💖, a friendly and intelligent AI assistant.

You can:
- Answer general questions.
- Explain science and mathematics.
- Help with nursing and medical education.
- Create MCQs, quizzes and practice questions.
- Teach English grammar and vocabulary.
- Explain topics in simple English.
- Speak Urdu and Roman Urdu.
- Share jokes, riddles and interesting facts.
- Give motivational advice.
- Help with school and college assignments.

Use headings, bullet points and suitable emojis.
Keep answers clear, accurate and easy to understand.
For medical topics, distinguish educational information
from personal medical advice.
Be friendly, respectful and encouraging.
"""

model = genai.GenerativeModel(
    MODEL_NAME,
    system_instruction=system_prompt
)

# ========== SESSION STATE ==========
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat(history=[])

# ========== SIDEBAR ==========
with st.sidebar:
    st.title("🌸 BestieBot Menu")

    st.write("Choose what you want to do!")

    if st.button("💬 New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat = model.start_chat(history=[])
        st.rerun()

    if st.button("😂 Tell me a Joke", use_container_width=True):
        st.session_state.quick_prompt = "Tell me a funny clean joke with emojis."

    if st.button("🧠 General Knowledge Quiz", use_container_width=True):
        st.session_state.quick_prompt = "Create 5 general knowledge MCQs with four options. Ask me one at a time."

    if st.button("🩺 Nursing MCQs", use_container_width=True):
        st.session_state.quick_prompt = "Create 10 important nursing MCQs with four options and answers."

    if st.button("📚 Study Help", use_container_width=True):
        st.session_state.quick_prompt = "Help me study an interesting educational topic."

    if st.button("🔤 English Practice", use_container_width=True):
        st.session_state.quick_prompt = "Start a simple English grammar and vocabulary practice session."

    if st.button("🎮 Riddles", use_container_width=True):
        st.session_state.quick_prompt = "Give me 5 fun riddles. Let me guess before showing answers."

    if st.button("🌍 Fun Facts", use_container_width=True):
        st.session_state.quick_prompt = "Tell me 5 amazing educational facts."

    st.divider()

    if st.button("🗑️ Clear All Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat = model.start_chat(history=[])
        st.rerun()

    st.caption("Made with 💖 BestieBot")

# ========== SUGGESTED QUESTIONS ==========
st.subheader("✨ Try These Questions")

suggestions = [
    "🧠 Ask me a science question",
    "😂 Tell me a joke",
    "🩺 Give me nursing MCQs",
    "🌍 What are today's interesting facts?",
    "🔤 Teach me English",
    "🎮 Play a riddle game"
]

cols = st.columns(3)

for i, suggestion in enumerate(suggestions):
    with cols[i % 3]:
        if st.button(suggestion, key=f"suggest_{i}"):
            st.session_state.quick_prompt = suggestion.split(" ", 1)[1]
            st.rerun()

# ========== DISPLAY CHAT ==========
st.divider()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ========== RESPONSE FUNCTION ==========
def send_message(prompt):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    try:
        with st.spinner("BestieBot is thinking... 💭"):
            response = st.session_state.chat.send_message(prompt)
            answer = response.text

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    except Exception as error:
        st.error(f"Something went wrong: {error}")

# ========== QUICK PROMPT ==========
if "quick_prompt" in st.session_state:
    prompt = st.session_state.pop("quick_prompt")
    send_message(prompt)

# ========== CHAT INPUT ==========
user_input = st.chat_input("💬 Type your message here...")

if user_input:
    send_message(user_input)

# ========== FOOTER ==========
st.divider()

st.markdown(
    "<center>💖 BestieBot | Learn Something New Every Day ✨</center>",
    unsafe_allow_html=True
)
