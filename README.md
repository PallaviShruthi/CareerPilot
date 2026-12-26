# CareerPilot

A placement preparation web app for engineering students.

## Features
- Registration and login with hashed passwords
- Student profile
- Skill gap analysis and weekly study roadmap
- Progress tracking through a REST API
- Resume and job description keyword matching (PDF)
- AI mentor with chat history, using a local Hugging Face model
- Mock interview questions with AI feedback
- Job application tracker

## Tech stack
Python, Flask, MySQL, SQLAlchemy, Bootstrap, JavaScript, PyMuPDF, Ollama

## Setup (Windows)
1. Install Python 3.11, MySQL and Ollama.
2. Create a MySQL database named `careerpilot` and a user with access to it.
3. Run:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ollama pull hf.co/bartowski/Llama-3.2-3B-Instruct-GGUF:Q4_K_M
   ```
4. Create `.env` with `SECRET_KEY`, `DB_USER` and `DB_PASSWORD`.
5. Run `python run.py` and open http://127.0.0.1:5000

## Limitations
- Skill matching is keyword-based.
- Roadmaps currently cover one role (Software Development Engineer).
- Study hour estimates are approximate.
- The local AI model can make mistakes.
- Not yet deployed or covered by automated tests.