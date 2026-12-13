
import streamlit as st
from google import genai

st.title("🤖 BestieBot Test")

try:
    api_key = st.secrets["GEMINI_API_KEY"]

    client = genai.Client(api_key=api_key)

    st.success("API key found ✅")

    if st.button("Test Gemini Connection 🚀"):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Hello BestieBot!"
        )

        st.success("Gemini connected! 🎉")
        st.write(response.text)

except Exception as e:
    st.error("Gemini Error:")
    st.code(str(e))
