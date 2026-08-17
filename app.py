import os
from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

SYSTEM_PROMPT = (
    "You are an educational medicine information assistant. "
    "Give concise, general information. Do not diagnose, prescribe, or recommend "
    "personal medication changes. Encourage the user to consult a qualified healthcare professional."
)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    question = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if not question:
            answer = "Please enter a question."
        elif client is None:
            answer = "GEMINI_API_KEY is not configured. Add it to your .env file."
        else:
            prompt = f"{SYSTEM_PROMPT}\n\nUser question: {question}"
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            answer = response.text

    return render_template("index.html", answer=answer, question=question)

if __name__ == "__main__":
    app.run(debug=True)
