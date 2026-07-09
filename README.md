# 🤖 AI Personal Assistant

An AI-powered Personal Assistant built using **Streamlit** and **Google Gemini API**. This application provides an interactive chatbot along with multiple AI-powered utilities such as text generation, translation, summarization, and prompt engineering through a clean and user-friendly interface.

---

## 🚀 Features

### 💬 AI Chatbot
- Interactive chat interface
- Real-time AI responses using Gemini
- Chat history
- Clear conversation
- Download chat history

### ✍️ AI Text Generator
- Blog Generator
- Professional Email Generator
- Resume Summary
- Cover Letter Generator
- Story Writer
- Essay Generator
- Social Media Post Generator
- LinkedIn Post Generator
- Product Description Generator
- Python Code Generator
- SQL Query Generator
- Custom Prompt Generator

### 🌍 AI Translator
- Supports multiple languages
- Translate text using Gemini
- Language detection
- Download translated text

### 📄 AI Summarizer
- Paragraph Summary
- Bullet Point Summary
- Executive Summary
- One-Line Summary
- Key Highlights
- Adjustable Summary Length
- Download Summary

### 📝 Prompt Playground
- 20+ Ready-made Prompt Templates
- Custom Prompt Editor
- Prompt Preview
- AI Response Generation
- Download Generated Output

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- python-dotenv

---

## 📂 Project Structure

```
AI-Personal-Assistant/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
├── .gitignore
│
├── assets/
│   └── style.css
│
├── pages/
│   ├── chatbot.py
│   ├── text_generator.py
│   ├── translator.py
│   ├── summarizer.py
│   └── prompt_playground.py
│
└── utils/
    ├── gemini_helper.py
    ├── chat_history.py
    └── prompts.py
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Personal-Assistant.git
```

### 2. Navigate to the Project

```bash
cd AI-Personal-Assistant
```

### 3. Create a Virtual Environment (Optional)

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Gemini API

Create a file named **`.env`** in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

You can obtain a free API key from Google AI Studio.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser at:

```
http://localhost:8501
```

---

## 📸 Application Modules

- 🤖 AI Chatbot
- ✍️ AI Text Generator
- 🌍 AI Translator
- 📄 AI Summarizer
- 📝 Prompt Playground

---

## 📦 Dependencies

- streamlit
- google-generativeai
- python-dotenv

Install manually if needed:

```bash
pip install streamlit google-generativeai python-dotenv
```

---

## 📈 Future Enhancements

- PDF Summarization
- Voice-based Chatbot
- Image Captioning
- OCR-based Translation
- Speech-to-Text
- Text-to-Speech
- Multi-turn Conversation Memory
- Dark/Light Theme Toggle

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
