import streamlit as st
from utils.gemini_client import ask_gemini

st.set_page_config(
    page_title="Gemini Test",
    page_icon="🤖"
)

st.title("🤖 Gemini API Test")

prompt = st.text_area(
    "Enter your prompt",
    value="Suggest a healthy breakfast for a 22-year-old male."
)

if st.button("Ask Gemini"):
    with st.spinner("Generating response..."):
        response = ask_gemini(prompt)

    st.success("Response received!")
    st.write(response)