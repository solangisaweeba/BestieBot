
import streamlit as st
from google import genai
from google.genai import types

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="BestieBot 🤖",
    page_icon="💖",
    layout="centered"
)

# ---------------- DESIGN ----------------
st.title("💖 BestieBot")
st.caption("Your friendly AI assistant 🤖✨")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff0f6, #f3e8ff);
}
[data-testid="stChatMessage"] {
    border-radius: 15px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- API KEY ----------------
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    st.error("🔑 API key missing! Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets.")
    st.stop()

if not api_key or not str(api_key).strip():
    st.error("🔑 API key is empty. Add your valid key in Streamlit Secrets.")
    st.stop()

# ---------------- GEMINI CLIENT ----------------
try:
    client = genai.Client(api_key=str(api_key).strip())
except Exception as e:
    st.error(f"Gemini setup error: {e}")
    st.stop()

MODEL_NAME = "gemini-3.8-flash"

# ---------------- CHAT HISTORY ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙️ Settings")
    st.write("💬 BestieBot Chat")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.write("✨ Ask me anything!")
    st.write("📚 Study help")
    st.write("💡 Ideas")
    st.write("✍️ Writing")
    st.write("🌍 General knowledge")

# ---------------- WELCOME ----------------
if not st.session_state.messages:
    st.info("👋 Hello! I'm BestieBot. What would you like to talk about?")

# ---------------- SHOW OLD MESSAGES ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------
prompt = st.chat_input("Type your message here... 💬")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking... 💭"):
            try:
                conversation = []

                for msg in st.session_state.messages:
                    role = "user" if msg["role"] == "user" else "model"
                    conversation.append(
                        types.Content(
                            role=role,
                            parts=[types.Part.from_text(text=msg["content"])]
                        )
                    )

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=conversation,
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "You are BestieBot, a friendly, helpful and respectful AI assistant. "
                            "Give clear, useful answers. Match the user's language when possible. "
                            "Use simple explanations and suitable emojis."
                        ),
                        temperature=0.7,
                        max_output_tokens=2048
                    )
                )

                answer = response.text

                if not answer:
                    answer = "Sorry, I couldn't generate a reply. Please try again."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error("⚠️ Gemini connection failed.")
                st.code(str(e))
                st.caption(
                    "If the error says API_KEY_INVALID, check your Google API key "
                    "in Streamlit Secrets."
                )
