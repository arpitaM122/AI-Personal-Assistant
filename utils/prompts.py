"""
Prompt Templates for AI Personal Assistant

This file stores reusable prompt templates for:
- Text Generator
- Translator
- Summarizer
- Prompt Playground
"""

# =========================================================
# TEXT GENERATOR PROMPTS
# =========================================================

BLOG_PROMPT = """
Write a {length} blog in a {tone} tone.

Topic:
{topic}

Additional Instructions:
{additional}
"""

EMAIL_PROMPT = """
Write a professional email.

Subject:
{topic}

Tone:
{tone}

Additional Instructions:
{additional}
"""

RESUME_SUMMARY_PROMPT = """
Write a resume summary.

Profile:
{topic}

Tone:
{tone}
"""

COVER_LETTER_PROMPT = """
Write a cover letter.

Job Role:
{topic}

Tone:
{tone}

Additional Details:
{additional}
"""

STORY_PROMPT = """
Write a {length} story.

Topic:
{topic}

Tone:
{tone}
"""

ESSAY_PROMPT = """
Write a {length} essay.

Topic:
{topic}

Tone:
{tone}
"""

SOCIAL_MEDIA_PROMPT = """
Generate an engaging social media post.

Topic:
{topic}

Tone:
{tone}
"""

LINKEDIN_PROMPT = """
Generate a professional LinkedIn post.

Topic:
{topic}

Tone:
{tone}
"""

PRODUCT_DESCRIPTION_PROMPT = """
Write an attractive product description.

Product:
{topic}

Tone:
{tone}
"""

PYTHON_CODE_PROMPT = """
Write Python code for:

{topic}

Explain the code line by line.
"""

SQL_PROMPT = """
Generate an SQL query for:

{topic}
"""

CUSTOM_PROMPT = """
{topic}
"""

# =========================================================
# TRANSLATOR PROMPT
# =========================================================

TRANSLATION_PROMPT = """
Translate the following text.

Source Language:
{source}

Target Language:
{target}

Only return the translated text.

Text:
{text}
"""

# =========================================================
# SUMMARIZER PROMPTS
# =========================================================

SUMMARY_PROMPT = """
You are an expert summarizer.

Summarize the following text.

Summary Style:
{summary_type}

Summary Length:
{length}

Return only the summary.

TEXT

{text}
"""

# =========================================================
# CHATBOT PROMPT
# =========================================================

CHATBOT_PROMPT = """
You are an intelligent AI Personal Assistant.

Your responsibilities:

• Answer questions accurately.
• Explain concepts clearly.
• Generate code.
• Help with writing.
• Translate text.
• Summarize documents.
• Be polite and professional.
• If you don't know something, say so instead of making it up.

User Question:

{message}
"""

# =========================================================
# PROMPT PLAYGROUND
# =========================================================

PROMPT_TEMPLATES = {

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
    "Write a YouTube script about: {topic}",

    "Python Code":
    "Write Python code for: {topic}",

    "SQL Query":
    "Write an SQL query for: {topic}",

    "Code Explanation":
    "Explain the following code:\n\n{topic}",

    "Grammar Checker":
    "Correct the grammar of the following text:\n\n{topic}",

    "Research Summary":
    "Summarize this research topic:\n\n{topic}",

    "Research Ideas":
    "Suggest research ideas related to:\n\n{topic}",

    "Interview Questions":
    "Generate interview questions on:\n\n{topic}",

    "MCQ Generator":
    "Generate 10 multiple-choice questions on:\n\n{topic}",

    "Travel Planner":
    "Plan a trip for:\n\n{topic}",

    "Study Notes":
    "Generate concise study notes on:\n\n{topic}",

    "Custom":
    "{topic}"
}