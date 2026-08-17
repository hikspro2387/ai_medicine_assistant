# AI Medicine Assistant

A small Flask web application that sends a user's medicine-related question to
the Gemini API and displays the generated response.

## Setup
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your Gemini API key.

## Run
```bash
python app.py
```

Open the local address shown by Flask in your browser.

## Important
This is an educational AI assistant. It should not be presented as a substitute for
a doctor or pharmacist, and medication decisions should be verified by a qualified professional.
