
import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    raise RuntimeError(
        "GROQ_API_KEY not found. Check your .env file."
    )
app = Flask(__name__)

client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)
def ask_llm(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": (
                    "You are StudyBuddy, a friendly AI study "
                    "assistant for college students. "
                    "Explain concepts in simple words. "
                    "Give examples and guide beginners step by step."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json(silent=True) or {}

        question = data.get("message", "").strip()

        if not question:
            return jsonify({
                "error": "Please enter a question."
            }), 400

        answer = ask_llm(question)

        return jsonify({
            "reply": answer
        })

    except Exception:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": (
                "Sorry, I couldn't get an AI response. "
                "Please check your connection or try again."
            )
        }), 500


if __name__ == "__main__":
    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000
    )
