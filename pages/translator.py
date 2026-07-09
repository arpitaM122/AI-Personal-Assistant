import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# ----------------------------
# Load Gemini API Key
# ----------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("Google Gemini API Key not found.")
    st.stop()

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Translator",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 AI Translator")
st.caption("Translate text into multiple languages using Google Gemini")

# ----------------------------
# Languages
# ----------------------------

languages = [
    "English",
    "Hindi",
    "Odia",
    "Bengali",
    "Telugu",
    "Tamil",
    "Kannada",
    "Malayalam",
    "Marathi",
    "Gujarati",
    "Punjabi",
    "Urdu",
    "French",
    "German",
    "Spanish",
    "Italian",
    "Portuguese",
    "Russian",
    "Japanese",
    "Chinese",
    "Korean",
    "Arabic"
]

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Source Language",
        languages,
        index=0
    )

with col2:
    target = st.selectbox(
        "Target Language",
        languages,
        index=1
    )

# ----------------------------
# Swap Languages
# ----------------------------

if st.button("🔄 Swap Languages"):
    source, target = target, source
    st.rerun()

# ----------------------------
# Input Text
# ----------------------------

text = st.text_area(
    "Enter Text",
    height=220
)

temperature = st.sidebar.slider(
    "Creativity",
    0.0,
    1.0,
    0.3,
    0.1
)

# ----------------------------
# Translate
# ----------------------------

if st.button("🌍 Translate"):

    if text.strip() == "":
        st.warning("Please enter text.")
    else:

        prompt = f"""
Translate the following text.

Source Language:
{source}

Target Language:
{target}

Only return the translated text.

Text:

{text}
"""

        with st.spinner("Translating..."):

            response = model.generate_content(
                prompt,
                generation_config={
                    "temperature": temperature
                }
            )

            translated = response.text

            st.success("Translation Completed")

            st.subheader("Translated Text")

            st.write(translated)

            st.download_button(
                "⬇ Download Translation",
                translated,
                file_name="translation.txt"
            )

# ----------------------------
# Detect Language
# ----------------------------

st.divider()

st.subheader("🔍 Detect Language")

detect_text = st.text_area(
    "Paste text to detect language",
    key="detect"
)

if st.button("Detect"):

    if detect_text.strip() == "":
        st.warning("Enter text.")
    else:

        detect_prompt = f"""
Identify the language of this text.

Return only the language name.

Text:

{detect_text}
"""

        response = model.generate_content(detect_prompt)

        st.success(response.text)

# ----------------------------
# Translation Tips
# ----------------------------

st.sidebar.markdown("---")

st.sidebar.info(
"""
Tips

• Enter complete sentences.

• Avoid abbreviations.

• Supports Indian and international languages.

• Best results with grammatical text.
"""
)