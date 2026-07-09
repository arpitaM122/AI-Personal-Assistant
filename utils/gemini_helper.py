import os
import google.generativeai as genai
from dotenv import load_dotenv

# -----------------------------------
# Load Environment Variables
# -----------------------------------

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError(
        "Google Gemini API Key not found."
    )

genai.configure(api_key=API_KEY)

# -----------------------------------
# Default Model
# -----------------------------------

MODEL_NAME = "gemini-2.5-flash"

model = genai.GenerativeModel(MODEL_NAME)

# -----------------------------------
# General Generator
# -----------------------------------

def generate_response(

    prompt,

    temperature=0.7

):

    response = model.generate_content(

        prompt,

        generation_config={

            "temperature": temperature

        }

    )

    return response.text


# -----------------------------------
# Chat
# -----------------------------------

def chat(

    message,

    temperature=0.7

):

    prompt = f"""

You are a helpful AI Personal Assistant.

User:

{message}

"""

    return generate_response(

        prompt,

        temperature

    )


# -----------------------------------
# Translator
# -----------------------------------

def translate(

    text,

    source,

    target

):

    prompt = f"""

Translate the following text.

Source Language:

{source}

Target Language:

{target}

Only return translated text.

TEXT

{text}

"""

    return generate_response(prompt)


# -----------------------------------
# Summarizer
# -----------------------------------

def summarize(

    text,

    summary_type="Paragraph",

    length="Medium"

):

    prompt = f"""

Summarize the following text.

Summary Style:

{summary_type}

Summary Length:

{length}

Return only the summary.

TEXT

{text}

"""

    return generate_response(prompt)


# -----------------------------------
# Text Generator
# -----------------------------------

def text_generator(

    prompt,

    temperature=0.7

):

    return generate_response(

        prompt,

        temperature

    )


# -----------------------------------
# Prompt Playground
# -----------------------------------

def prompt_playground(

    prompt,

    temperature=0.7

):

    return generate_response(

        prompt,

        temperature

    )