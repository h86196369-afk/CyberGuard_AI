# CyberGuard AI – Intelligent Cybersecurity Assistant

A bilingual (Arabic/English) educational chatbot built with Python, Streamlit, Gemini API, a JSON knowledge base, and SQLite conversation logging.

## Features
- Answers cybersecurity education questions in Arabic or English.
- Uses a local JSON knowledge base for retrieval.
- Optionally uses Gemini API for flexible natural-language answers.
- Keeps a conversation history in SQLite.
- Includes a simple Streamlit web interface.
- Provides a safe fallback answer when no API key is configured.

## Requirements
- Python 3.10+
- Internet connection for Gemini API mode
- A Gemini API key (optional for local knowledge-base mode)

## Setup (Windows PowerShell)
1. Extract the project ZIP.
2. Open the `CyberGuard_AI` folder in PyCharm or VS Code.
3. Create a virtual environment:
   `python -m venv .venv`
4. Activate it:
   `.\.venv\Scripts\Activate.ps1`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and add your Gemini API key.
7. Run:
   `streamlit run app.py`

## Setup (macOS/Linux)
1. Open a terminal in the project folder.
2. Create and activate a virtual environment:
   `python3 -m venv .venv`
   `source .venv/bin/activate`
3. Install:
   `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your Gemini API key.
5. Run:
   `streamlit run app.py`

## API key
Get a key from Google AI Studio. Keep it private. Never upload `.env` or paste the key into public repositories. The application reads `GEMINI_API_KEY` from the environment. If no key is configured, it uses the local knowledge-base fallback.

## Project structure
- `app.py`: Streamlit interface
- `chatbot.py`: retrieval and AI response logic
- `database.py`: SQLite conversation storage
- `data/knowledge_base.json`: curated cybersecurity knowledge
- `tests/test_cases.json`: manual evaluation cases
- `reports/`: project report
- `presentation/`: presentation

## Limitations
This is an educational prototype, not a security incident response service. Answers can be incomplete or incorrect. Do not submit passwords, private keys, or sensitive personal information. Verify important security decisions with trusted sources or qualified professionals.
