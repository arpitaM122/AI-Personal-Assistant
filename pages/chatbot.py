import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# -------------------------------
# Load Environment Variables
# -------------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("Gemini API Key not found.")
    st.stop()

genai.configure(api_key=API_KEY)

# -------------------------------
# Page Config
# -------------------------------

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Personal Assistant")
st.caption("Powered by Google Gemini")

# -------------------------------
# Sidebar
# -------------------------------

st.sidebar.header("Settings")

temperature = st.sidebar.slider(
    "Creativity",
    0.0,
    1.0,
    0.7,
    0.1
)

model_name = st.sidebar.selectbox(
    "Gemini Model",
    [
        "gemini-2.5-flash",
        "gemini-2.5-pro"
    ]
)

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# -------------------------------
# Session State
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------
# Display Previous Chats
# -------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# -------------------------------
# Chat Input
# -------------------------------

prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # -------------------------------
    # Gemini
    # -------------------------------

    try:

        model = genai.GenerativeModel(model_name)

        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": temperature
            }
        )

        answer = response.text

    except Exception as e:

        answer = f"Error: {e}"

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    with st.chat_message("assistant"):

        st.markdown(answer)

# -------------------------------
# Download Conversation
# -------------------------------

conversation = ""

for msg in st.session_state.messages:

    conversation += f"{msg['role'].upper()}:\n"

    conversation += msg["content"]

    conversation += "\n\n"

st.sidebar.download_button(

    "⬇ Download Chat",

    conversation,

    file_name="chat_history.txt"

)

# -------------------------------
# Footer
# -------------------------------

st.sidebar.markdown("---")

st.sidebar.info(

    "AI Personal Assistant\n\n"
    "Powered by Google Gemini"

)