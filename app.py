
import streamlit as st
from google import genai
from google.genai import types

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="BestieBot 💖",
    page_icon="🤖",
    layout="centered"
)

# ========== CUSTOM DESIGN ==========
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
    border-radius: 18px;
}
</style>
""", unsafe_allow_html=True)

# ========== HEADER ==========
st.title("🤖 BestieBot 💖")
st.markdown(
    '<p class="subtitle">Chat • Learn • Play • Enjoy ✨</p>',
    unsafe_allow_html=True
)

# ========== EXISTING API KEY ==========
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("GEMINI_API_KEY is missing from Streamlit Secrets.")
    st.stop()

if not API_KEY or not str(API_KEY).strip():
    st.error("Your Gemini API key is empty.")
    st.stop()

# ========== GEMINI CLIENT ==========
try:
    client = genai.Client(api_key=API_KEY)
except Exception as e:
    st.error(f"Gemini connection error: {e}")
    st.stop()

MODEL = "gemini-3.8-flash"

SYSTEM_PROMPT = """
You are BestieBot 💖, a friendly, intelligent and helpful AI assistant.

Your features:
- General questions and answers
- Education and homework help
- Nursing and medical study explanations
- Nursing MCQs and quizzes
- Science and mathematics
- English grammar and vocabulary
- Urdu and Roman Urdu conversation
- Jokes, riddles and fun facts
- Motivation and daily quotes
- Games and brain challenges

Rules:
1. Use simple and understandable language.
2. Use suitable emojis.
3. Explain difficult topics step by step.
4. Give correct and honest answers.
5. For MCQs, provide four options.
6. When conducting a quiz, ask one question at a time.
7. Be friendly, respectful and supportive.
8. Medical answers are for educational purposes.
"""

# ========== SESSION MEMORY ==========
if "messages" not in st.session_state:
    st.session_state.messages = []

if "quick_prompt" not in st.session_state:
    st.session_state.quick_prompt = None

# ========== SIDEBAR ==========
with st.sidebar:
    st.title("🌸 BestieBot Menu")

    if st.button("💬 New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("🎯 Explore BestieBot")

    menu = {
        "😂 Funny Jokes": "Tell me 5 funny and clean jokes.",
        "🧠 GK Quiz": "Start a general knowledge quiz with 10 MCQs. Ask one at a time.",
        "🩺 Nursing MCQs": "Give me 10 important nursing MCQs with four options.",
        "📚 Study Help": "Help me study an educational topic.",
        "🔤 English Learning": "Start an English grammar practice session.",
        "🎮 Riddles": "Give me fun riddles one by one.",
        "🌍 Fun Facts": "Tell me 10 amazing educational facts.",
        "💖 Motivation": "Give me an inspiring motivational message.",
        "➗ Maths Practice": "Give me simple mathematics practice questions.",
        "🔬 Science Quiz": "Start a science quiz with MCQs."
    }

    for label, prompt in menu.items():
        if st.button(label, use_container_width=True):
            st.session_state.quick_prompt = prompt
            st.rerun()

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Made with 💖 BestieBot")

# ========== SUGGESTED QUESTIONS ==========
st.subheader("✨ Suggested Questions")

suggestions = [
    "🧠 What is the human brain?",
    "🩺 Give me nursing MCQs",
    "🌍 Tell me interesting facts",
    "😂 Tell me a joke",
    "🔤 Teach me English",
    "🎮 Play a riddle game"
]

cols = st.columns(2)

for i, question in enumerate(suggestions):
    with cols[i % 2]:
        if st.button(question, key=f"question_{i}",
                     use_container_width=True):
            st.session_state.quick_prompt = question
            st.rerun()

# ========== DISPLAY CHAT ==========
st.divider()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ========== GEMINI RESPONSE ==========
def ask_bestiebot(prompt):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    history = []

    for message in st.session_state.messages:
        history.append({
            "role": (
                "user" if message["role"] == "user"
                else "model"
            ),
            "parts": [{"text": message["content"]}]
        })

    try:
        with st.spinner("BestieBot is thinking... 💭"):

            response = client.models.generate_content(
                model=MODEL,
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.8,
                    max_output_tokens=2048
                )
            )

            answer = response.text

            if not answer:
                raise ValueError("Gemini returned an empty response.")

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    except Exception as e:
        st.session_state.messages.pop()

        error = str(e)

        if "API_KEY_INVALID" in error or "INVALID_ARGUMENT" in error:
            st.error("❌ Gemini rejected the API key or request. Check the key and API settings.")

        elif "PERMISSION_DENIED" in error or "403" in error:
            st.error("❌ API permission problem. Check your Google project and API access.")

        elif "NOT_FOUND" in error or "404" in error:
            st.error("❌ Model not found. Check model availability for your API key.")

        elif "RESOURCE_EXHAUSTED" in error or "429" in error:
            st.error("⏳ API usage limit reached. Please try again later.")

        else:
            st.error(f"Something went wrong: {error}")

# ========== QUICK QUESTIONS ==========
if st.session_state.quick_prompt:
    prompt = st.session_state.quick_prompt
    st.session_state.quick_prompt = None
    ask_bestiebot(prompt)

# ========== CHAT INPUT ==========
user_input = st.chat_input("💬 Ask BestieBot anything...")

if user_input:
    ask_bestiebot(user_input)

# ========== FOOTER ==========
st.divider()

st.markdown(
    "<center>💖 BestieBot | Your Learning Partner ✨</center>",
    unsafe_allow_html=True
)
