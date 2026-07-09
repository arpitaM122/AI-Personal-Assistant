import streamlit as st

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Personal Assistant")

st.markdown("""
Welcome to the **AI Personal Assistant** powered by **Google Gemini**.

### Features

💬 AI Chatbot

✍ AI Text Generator

🌍 AI Translator

📄 AI Summarizer

📝 Prompt Playground

---

### How to Use

Select a page from the **left sidebar**.

Each page performs a different AI task.

Enjoy 🚀
""")

st.sidebar.success("Select a page above.")

st.divider()

col1,col2,col3=st.columns(3)

with col1:
    st.info("💬 Chatbot")

with col2:
    st.info("✍ Text Generator")

with col3:
    st.info("🌍 Translator")

col4,col5=st.columns(2)

with col4:
    st.info("📄 Summarizer")

with col5:
    st.info("📝 Prompt Playground")