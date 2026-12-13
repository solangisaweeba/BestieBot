
import streamlit as st
import random

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Talk to BestieBot...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    questions = [
        "How was your day? 💗",
        "What is your biggest dream? 🌟",
        "What is your favourite hobby? 🎨",
        "What makes you happy? 😊",
        "What is your favourite food? 🍕",
        "Where would you like to travel? ✈️",
        "What is your favourite subject? 📚",
        "What motivates you? 💪",
        "What is your favourite movie? 🎬",
        "What makes a good friend? 🫶",
        "What is your future goal? 🌈",
        "What makes you smile? ❤️",
        "What is your favourite song? 🎵",
        "What do you do when you feel bored?",
        "What is one thing you want to learn?"
    ]

    reply = random.choice(questions)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    st.rerun()
import streamlit as st

st.set_page_config(
    page_title="BestieBot",
    page_icon="💬"
)

st.title("💬 BestieBot")
st.caption("Your friendly AI chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Talk to BestieBot...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    reply = "Hey! 💗 Tell me more. I'm here to help!"

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    st.rerun()