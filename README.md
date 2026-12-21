# WelBot — AI Chatbot

A local-first, rule-based intent chatbot built with Python and Streamlit. It includes 14 documented intents, phrase normalization, typo-tolerant matching, a short contextual follow-up, fallback handling, session history, and reset.

## Setup
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit. No API key is needed.

## Tests
From this folder run `python -m pytest -q`. Intent phrases and responses are in `intents.json`.
