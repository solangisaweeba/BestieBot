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