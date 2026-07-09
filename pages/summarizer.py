import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# -----------------------------------
# Load Environment Variables
# -----------------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("Google API Key not found.")
    st.stop()

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------------
# Page Config
# -----------------------------------

st.set_page_config(
    page_title="AI Summarizer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Text Summarizer")

st.caption(
    "Summarize long articles, reports, essays and documents using Gemini AI."
)

# -----------------------------------
# Sidebar
# -----------------------------------

st.sidebar.header("Summary Settings")

summary_type = st.sidebar.selectbox(

    "Summary Style",

    [

        "Paragraph",

        "Bullet Points",

        "Executive Summary",

        "One Line",

        "Key Highlights"

    ]

)

length = st.sidebar.select_slider(

    "Summary Length",

    options=[

        "Very Short",

        "Short",

        "Medium",

        "Detailed"

    ],

    value="Medium"

)

temperature = st.sidebar.slider(

    "Creativity",

    0.0,

    1.0,

    0.2,

    0.1

)

# -----------------------------------
# Text Input
# -----------------------------------

text = st.text_area(

    "Paste your text",

    height=320,

    placeholder="Paste article, report or any long text..."

)

# -----------------------------------
# Prompt
# -----------------------------------

def build_prompt():

    return f"""

You are an expert summarizer.

Summarize the following text.

Summary Type:

{summary_type}

Summary Length:

{length}

Return only the summary.

TEXT

{text}

"""

# -----------------------------------
# Generate Summary
# -----------------------------------

if st.button("✨ Generate Summary"):

    if text.strip() == "":

        st.warning("Please enter some text.")

    else:

        with st.spinner("Generating Summary..."):

            response = model.generate_content(

                build_prompt(),

                generation_config={

                    "temperature": temperature

                }

            )

            summary = response.text

            st.success("Summary Generated Successfully")

            st.subheader("Summary")

            st.write(summary)

            st.download_button(

                "⬇ Download Summary",

                summary,

                file_name="summary.txt"

            )

# -----------------------------------
# Word Statistics
# -----------------------------------

st.divider()

if text:

    input_words = len(text.split())

    st.metric(

        "Input Words",

        input_words

    )

# -----------------------------------
# Quick Actions
# -----------------------------------

st.sidebar.markdown("---")

st.sidebar.info(

"""

Supported Summary Types

• Paragraph

• Bullet Points

• Executive Summary

• Key Highlights

• One Line

"""

)