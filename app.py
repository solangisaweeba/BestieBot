
import streamlit as st
import google.generativeai as genai

st.set_page_config(
    page_title="BestieBot 💗",
    page_icon="💗",
    layout="centered"
)

st.title("💗 BestieBot")
st.subheader("Your friendly AI companion ✨")
st.write("Ask me anything! I'm here to help 😊")

# API KEY
api_key = st.secrets.get("GEMINI_API_KEY", "")

if not api_key:
    st.error("⚠️ API Key missing! Please add GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel("gemini-2.0-flash")
except Exception as e:
    st.error(f"Model error: {e}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Suggested questions
st.markdown("### 💬 Try asking:")
questions = [
    "Tell me a joke 😂",
    "Give me study tips 📚",
    "Motivate me 🌸",
    "Tell me an interesting fact 🤩",
    "Help me with English ✍️"
]

for question in questions:
    if st.button(question, key=question):
        st.session_state.pending_question = question

# User input
prompt = st.chat_input("Type your message here... 💌")

if "pending_question" in st.session_state:
    prompt = st.session_state.pop("pending_question")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("BestieBot is thinking... 💭"):
            try:
                history = [
                    {
                        "role": "user" if m["role"] == "user" else "model",
                        "parts": [m["content"]]
                    }
                    for m in st.session_state.messages[:-1]
                ]

                chat = model.start_chat(history=history)
                response = chat.send_message(prompt)
                answer = response.text

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()
