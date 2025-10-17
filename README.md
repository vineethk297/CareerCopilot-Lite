# CareerCopilot-Lite 🧠
A local AI resume assistant powered by [Ollama](https://ollama.com) and Python.

## Features
- Generates ATS-optimized resume bullets from your resume & job description
- Drafts short, personalized cover letters
- Runs 100% locally (no cloud calls)
- Simple Gradio UI

## Stack
- Ollama (Llama 3.2 3B)
- Python 3.11
- Gradio + Requests + dotenv

## Run locally
```bash
ollama pull llama3.2:3b
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python gradio_app.py
