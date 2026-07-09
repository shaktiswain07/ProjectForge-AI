# 🚀 ProjectForge AI

ProjectForge AI is an AI-powered software project generator that helps developers create complete project blueprints, including:

- Project Idea & Description
- Tech Stack
- Folder Structure
- Development Roadmap
- GitHub README
- Resume Description

Built with Flask, Groq AI, HTML, CSS, and JavaScript.

## Setup

1. **Get a free Groq API key**
   Go to https://console.groq.com/keys, sign in, and create a key.

2. **Install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Add your key**
   Open `.env` (already created from `.env.example`) and paste your key:
   ```
   GROQ_API_KEY=your_actual_key_here
   ```

4. **Run it**
   ```bash
   python app.py
   ```
   Visit http://127.0.0.1:5000

## How it flows

```
index.html "Generate Project" button
        ↓
GET /generator  →  generator.html (the input form)
        ↓
POST /generate  →  services/ai_service.py builds a prompt (prompts/prompt.py)
        ↓
Groq API (llama-3.3-70b-versatile) returns a structured JSON project
        ↓
result.html renders it: tech stack, features, folder structure,
roadmap, README, resume description
```

## Notes

- If `GROQ_API_KEY` is missing or invalid, the generator page will show
  an inline error instead of crashing.
- Model can be changed via the `GROQ_MODEL` env var (see `.env.example`).
