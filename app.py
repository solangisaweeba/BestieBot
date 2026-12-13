
import streamlit as st
from openai import OpenAI
import os

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="BestieBot 💗",
    page_icon="🤖",
    layout="centered"
)

# ---------------------------------
# CUSTOM DESIGN
# ---------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff0f6, #f3e8ff);
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #d63384;
}

.subtitle {
    text-align: center;
    color: #777;
    font-size: 17px;
}

.stButton button {
    border-radius: 15px;
    border: 1px solid #e8a5c5;
    background-color: #ffffff;
    color: #c02670;
    width: 100%;
}

.stChatInput {
    border-radius: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# API CONFIGURATION
# ---------------------------------

try:
    API_KEY = st.secrets.get("OPENAI_API_KEY", "")
except Exception:
    API_KEY = os.getenv("OPENAI_API_KEY", "")

# ---------------------------------
# HEADER
# ---------------------------------

st.markdown(
    '<div class="main-title">🤖 BestieBot 💗</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your friendly AI chatbot ✨</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------------------------------
# SESSION STATE
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:
    st.title("⚙️ Settings")

    st.write("💗 Welcome to BestieBot!")

    st.write("### 🌟 Features")
    st.write("""
    - 💬 AI Conversations
    - 📚 Study Help
    - 🌍 Languages
    - 😂 Jokes and Fun
    - ❤️ Daily Advice
    - 🧠 General Knowledge
    - ✨ Creative Ideas
    """)

    if st.button("🗑️ Clear Chat", key="clear_chat"):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.markdown("---")
    st.caption("Made with 💗 and Python")

# ---------------------------------
# SUGGESTED QUESTIONS
# ---------------------------------

st.subheader("✨ What would you like to ask?")

questions = [
    ("📚 Education", "Explain photosynthesis in simple words."),
    ("🩺 Nursing", "Explain the human cardiovascular system."),
    ("🌍 General Knowledge", "Tell me 10 interesting general knowledge facts."),
    ("😂 Jokes", "Tell me a funny joke."),
    ("❤️ Advice", "Give me some positive daily life advice."),
    ("🧮 Maths", "Teach me basic mathematics with examples."),
    ("🧪 Science", "Explain how the human body works."),
    ("🌐 English", "Teach me five useful English sentences."),
    ("💡 Ideas", "Give me creative ideas for a new project."),
    ("🌸 Fun Facts", "Tell me some amazing fun facts.")
]

cols = st.columns(2)

for i, (label, prompt) in enumerate(questions):
    with cols[i % 2]:
        if st.button(label, key=f"suggestion_{i}"):
            st.session_state.pending_prompt = prompt
            st.rerun()

st.markdown("---")

# ---------------------------------
# WELCOME MESSAGE
# ---------------------------------

if not st.session_state.messages:
    st.markdown("""
    ### 👋 Hello! Welcome to BestieBot 💗

    I am your friendly AI assistant.

    You can ask me about:

    📚 Studies and education  
    🩺 Nursing and healthcare  
    🌍 General knowledge  
    😂 Jokes and entertainment  
    ❤️ Everyday advice  
    🧮 Maths and science  
    🌐 English and languages  
    💡 Creative ideas  

    **Ask me anything! ✨**
    """)

# ---------------------------------
# DISPLAY CHAT HISTORY
# ---------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------
# AI SYSTEM INSTRUCTIONS
# ---------------------------------

SYSTEM_PROMPT = """
You are BestieBot, a friendly, helpful and intelligent AI assistant.

Your responsibilities:

1. Answer questions about education, science, nursing,
   mathematics, technology, history and general knowledge.

2. Help users understand difficult topics in simple language.

3. Support English, Urdu and Roman Urdu conversations.

4. Give creative ideas, interesting facts and jokes.

5. Use suitable emojis naturally in your responses.

6. Give organized answers with headings and bullet points
   when useful.

7. Explain step by step when requested.

8. Be respectful, kind and encouraging.

9. For medical questions, provide educational information
   and encourage professional medical care when needed.

10. Never pretend to know something you do not know.

11. If a question is unclear, ask for clarification.

12. Keep answers relevant to the user's question.

You are BestieBot 💗
"""

# ---------------------------------
# CHAT INPUT
# ---------------------------------

user_input = st.chat_input(
    "Talk to BestieBot... 💬",
    key="bestiebot_chat_input"
)

# Use either a suggested prompt or typed message
prompt = st.session_state.pending_prompt or user_input

if prompt:
    st.session_state.pending_prompt = None

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Check API key
    if not API_KEY:
        st.error(
            "⚠️ OpenAI API key is missing. "
            "Please add OPENAI_API_KEY in Streamlit Secrets."
        )

    else:
        try:
            client = OpenAI(api_key=API_KEY)

            with st.chat_message("assistant"):
                with st.spinner("BestieBot is thinking... 💭"):

                    response = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {
                                "role": "system",
                                "content": SYSTEM_PROMPT
                            }
                        ] + st.session_state.messages,
                        temperature=0.7,
                        max_tokens=1000
                    )

                    answer = response.choices[0].message.content

                    st.markdown(answer)

            # Save AI response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error("❌ Something went wrong. Please try again.")
            st.caption(str(e))

