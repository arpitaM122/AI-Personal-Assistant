import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# -----------------------------------
# Load API Key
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
    page_title="Prompt Playground",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Prompt Playground")

st.caption(
    "Experiment with ready-made AI prompts or create your own."
)

# -----------------------------------
# Prompt Templates
# -----------------------------------

templates = {

"Professional Email":
"Write a professional email regarding: {topic}",

"Resume Summary":
"Write a resume summary for: {topic}",

"Cover Letter":
"Write a cover letter for: {topic}",

"Blog":
"Write a blog about: {topic}",

"Essay":
"Write an essay on: {topic}",

"Story":
"Write a creative story about: {topic}",

"Poem":
"Write a poem about: {topic}",

"LinkedIn Post":
"Write a professional LinkedIn post about: {topic}",

"Instagram Caption":
"Write an engaging Instagram caption about: {topic}",

"YouTube Script":
"Write a YouTube video script about: {topic}",

"Python Code":
"Write Python code for: {topic}",

"SQL Query":
"Write an SQL query for: {topic}",

"Code Explanation":
"Explain the following code: {topic}",

"Grammar Checker":
"Correct the grammar of the following text: {topic}",

"Research Summary":
"Summarize this research topic: {topic}",

"Research Ideas":
"Suggest research ideas related to: {topic}",

"Interview Questions":
"Generate interview questions on: {topic}",

"MCQ Generator":
"Generate 10 MCQs on: {topic}",

"Travel Planner":
"Plan a trip for: {topic}",

"Study Notes":
"Generate concise study notes on: {topic}",

"Custom":
"{topic}"

}

# -----------------------------------
# Sidebar
# -----------------------------------

st.sidebar.header("Settings")

temperature = st.sidebar.slider(

"Creativity",

0.0,

1.0,

0.7,

0.1

)

# -----------------------------------
# Template Selection
# -----------------------------------

template = st.selectbox(

"Choose Prompt",

list(templates.keys())

)

topic = st.text_input(

"Enter Topic"

)

extra = st.text_area(

"Additional Instructions (Optional)"

)

# -----------------------------------
# Build Prompt
# -----------------------------------

if template == "Custom":

    prompt = topic

else:

    prompt = templates[template].format(

        topic=topic

    )

    if extra:

        prompt += f"\n\nAdditional Instructions:\n{extra}"

# -----------------------------------
# Prompt Preview
# -----------------------------------

st.subheader("Prompt Preview")

st.code(prompt)

# -----------------------------------
# Generate
# -----------------------------------

if st.button("🚀 Run Prompt"):

    if topic.strip() == "":

        st.warning("Please enter a topic.")

    else:

        with st.spinner("Generating..."):

            response = model.generate_content(

                prompt,

                generation_config={

                    "temperature": temperature

                }

            )

            output = response.text

            st.success("Generated Successfully")

            st.subheader("AI Response")

            st.write(output)

            st.download_button(

                "⬇ Download",

                output,

                file_name="output.txt"

            )

# -----------------------------------
# Example Prompts
# -----------------------------------

with st.expander("💡 Sample Prompt Ideas"):

    st.markdown("""

- Explain Machine Learning in simple terms.

- Generate Python code for Binary Search.

- Translate English to Hindi.

- Write a cover letter for a Data Scientist.

- Create interview questions on SQL.

- Summarize Artificial Intelligence.

- Write a LinkedIn post on internships.

- Generate a blog on Generative AI.

- Create study notes for DBMS.

- Write a motivational speech.

""")

# -----------------------------------
# Footer
# -----------------------------------

st.sidebar.markdown("---")

st.sidebar.info(
"""
Prompt Playground

✔ 20+ Ready-made Prompts

✔ Custom Prompt

✔ Prompt Preview

✔ Download Output

✔ Gemini Powered
"""
)