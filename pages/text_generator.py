import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# -----------------------------------
# Load API Key
# -----------------------------------
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------------
# Page Config
# -----------------------------------

st.set_page_config(
    page_title="AI Text Generator",
    page_icon="✍️",
    layout="wide"
)

st.title("✍️ AI Text Generator")

st.write(
    "Generate blogs, emails, stories, resumes, social media posts, code and much more."
)

# -----------------------------------
# Sidebar
# -----------------------------------

st.sidebar.header("Generation Settings")

tone = st.sidebar.selectbox(
    "Tone",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Creative",
        "Casual",
        "Persuasive",
        "Technical"
    ]
)

length = st.sidebar.selectbox(
    "Output Length",
    [
        "Short",
        "Medium",
        "Long"
    ]
)

temperature = st.sidebar.slider(
    "Creativity",
    0.0,
    1.0,
    0.7,
    0.1
)

# -----------------------------------
# Generator Type
# -----------------------------------

generator = st.selectbox(

    "Choose Generator",

    [

        "Blog"

        ,"Professional Email"

        ,"Resume Summary"

        ,"Cover Letter"

        ,"Story"

        ,"Essay"

        ,"Social Media Post"

        ,"LinkedIn Post"

        ,"Product Description"

        ,"Python Code"

        ,"SQL Query"

        ,"Custom Prompt"

    ]

)

topic = st.text_input(
    "Enter Topic"
)

additional = st.text_area(
    "Additional Instructions (Optional)"
)

# -----------------------------------
# Prompt Builder
# -----------------------------------

def build_prompt():

    if generator == "Blog":

        return f"""
Write a {length} blog in a {tone} tone.

Topic:

{topic}

Additional Instructions:

{additional}
"""

    elif generator == "Professional Email":

        return f"""
Write a {tone} professional email.

Subject:

{topic}

Additional Instructions:

{additional}
"""

    elif generator == "Resume Summary":

        return f"""
Write a resume summary.

Profile:

{topic}

Tone:

{tone}
"""

    elif generator == "Cover Letter":

        return f"""
Write a cover letter.

Job Role:

{topic}

Tone:

{tone}

Additional Details:

{additional}
"""

    elif generator == "Story":

        return f"""
Write a {length} story.

Topic:

{topic}

Tone:

{tone}
"""

    elif generator == "Essay":

        return f"""
Write an essay.

Topic:

{topic}

Tone:

{tone}

Length:

{length}
"""

    elif generator == "Social Media Post":

        return f"""
Generate an engaging social media post.

Topic:

{topic}

Tone:

{tone}
"""

    elif generator == "LinkedIn Post":

        return f"""
Generate a professional LinkedIn post.

Topic:

{topic}

Tone:

{tone}
"""

    elif generator == "Product Description":

        return f"""
Write an attractive product description.

Product:

{topic}

Tone:

{tone}
"""

    elif generator == "Python Code":

        return f"""
Write Python code for:

{topic}

Explain the code.
"""

    elif generator == "SQL Query":

        return f"""
Generate SQL query.

Task:

{topic}
"""

    else:

        return topic

# -----------------------------------
# Generate Button
# -----------------------------------

if st.button("🚀 Generate"):

    if topic == "":

        st.warning("Please enter a topic.")

    else:

        with st.spinner("Generating..."):

            prompt = build_prompt()

            response = model.generate_content(

                prompt,

                generation_config={
                    "temperature": temperature
                }

            )

            output = response.text

            st.success("Generated Successfully")

            st.markdown("## Output")

            st.write(output)

            st.download_button(

                "⬇ Download",

                output,

                file_name="generated_text.txt"

            )

            st.code(output)

# -----------------------------------
# Prompt Preview
# -----------------------------------

st.divider()

with st.expander("View Generated Prompt"):

    st.code(build_prompt())

# -----------------------------------
# Tips
# -----------------------------------

st.info(
"""
Tips:

• Be specific.

• Add context.

• Mention target audience.

• Mention word limit.

• Mention output format.
"""
)