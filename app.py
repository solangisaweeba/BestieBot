
import streamlit as st
from google import genai

st.title("🤖 BestieBot Connection Test")

try:
    api_key = st.secrets["GEMINI_API_KEY"]

    if not api_key.strip():
        st.error("API key is empty!")
        st.stop()

    client = genai.Client(api_key=api_key)

    st.success("Secret found successfully! ✅")

    if st.button("Test Gemini Connection 🚀"):
        with st.spinner("Testing Gemini..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents="Say Hello BestieBot!"
            )

        st.success("Gemini connected successfully! 🎉")
        st.write(response.text)

except Exception as e:
    st.error("Connection failed:")
    st.code(str(e))
