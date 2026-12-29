
import os
import uuid
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
from groq import Groq

from conversation import Conversation

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY not found. Check your .env file.")

app = Flask(__name__)

app.secret_key = os.getenv(
    "FLASK_SECRET_KEY",
    "studybuddy-local-development-key"
)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=2
)

DATABASE_FOLDER = Path(app.instance_path)
DATABASE_FOLDER.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = DATABASE_FOLDER / "chat_history.db"


def get_db():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def get_owner_id():
    if "owner_id" not in session:
        session["owner_id"] = str(uuid.uuid4())

    return session["owner_id"]


def initialize_database():
    connection = get_db()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id TEXT PRIMARY KEY,
            owner_id TEXT NOT NULL,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (chat_id)
                REFERENCES chats(id)
                ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()


def current_time():
    return datetime.now(timezone.utc).isoformat()


def create_chat(owner_id):
    chat_id = str(uuid.uuid4())
    timestamp = current_time()

    connection = get_db()

    connection.execute("""
        INSERT INTO chats (
            id,
            owner_id,
            title,
            created_at,
            updated_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        chat_id,
        owner_id,
        "New Chat",
        timestamp,
        timestamp
    ))

    connection.commit()
    connection.close()

    return chat_id


def get_owned_chat(chat_id, owner_id):
    connection = get_db()

    chat = connection.execute("""
        SELECT *
        FROM chats
        WHERE id = ? AND owner_id = ?
    """, (chat_id, owner_id)).fetchone()

    connection.close()

    return chat


def get_chat_messages(chat_id):
    connection = get_db()

    messages = connection.execute("""
        SELECT role, content, created_at
        FROM messages
        WHERE chat_id = ?
        ORDER BY id ASC
    """, (chat_id,)).fetchall()

    connection.close()

    return [dict(message) for message in messages]


def save_message(chat_id, role, content):
    connection = get_db()
    timestamp = current_time()

    connection.execute("""
        INSERT INTO messages (
            chat_id,
            role,
            content,
            created_at
        )
        VALUES (?, ?, ?, ?)
    """, (chat_id, role, content, timestamp))

    connection.execute("""
        UPDATE chats
        SET updated_at = ?
        WHERE id = ?
    """, (timestamp, chat_id))

    connection.commit()
    connection.close()


def update_chat_title(chat_id, title):
    title = " ".join(title.split())

    if len(title) > 45:
        title = title[:45].rstrip() + "..."

    connection = get_db()

    connection.execute("""
        UPDATE chats
        SET title = ?
        WHERE id = ?
    """, (title or "New Chat", chat_id))

    connection.commit()
    connection.close()


def get_chat_list(owner_id):
    connection = get_db()

    chats = connection.execute("""
        SELECT
            c.id,
            c.title,
            c.created_at,
            c.updated_at,
            COUNT(m.id) AS message_count
        FROM chats c
        LEFT JOIN messages m ON c.id = m.chat_id
        WHERE c.owner_id = ?
        GROUP BY c.id
        ORDER BY c.updated_at DESC
    """, (owner_id,)).fetchall()

    connection.close()

    return [dict(chat) for chat in chats]


def ask_llm(messages):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )

    return response.choices[0].message.content


@app.route("/")
def home():
    get_owner_id()
    return render_template("index.html")


@app.route("/api/chats", methods=["GET"])
def list_chats():
    owner_id = get_owner_id()

    return jsonify({
        "chats": get_chat_list(owner_id)
    })


@app.route("/api/chats", methods=["POST"])
def new_chat():
    owner_id = get_owner_id()
    chat_id = create_chat(owner_id)

    return jsonify({
        "message": "New chat created.",
        "chat_id": chat_id,
        "title": "New Chat"
    }), 201


@app.route("/api/chats/<chat_id>", methods=["GET"])
def open_chat(chat_id):
    owner_id = get_owner_id()

    chat = get_owned_chat(chat_id, owner_id)

    if not chat:
        return jsonify({
            "error": "Chat not found."
        }), 404

    return jsonify({
        "chat": dict(chat),
        "messages": get_chat_messages(chat_id)
    })


@app.route("/api/chats/<chat_id>", methods=["DELETE"])
def delete_chat(chat_id):
    owner_id = get_owner_id()

    chat = get_owned_chat(chat_id, owner_id)

    if not chat:
        return jsonify({
            "error": "Chat not found."
        }), 404

    connection = get_db()

    connection.execute("""
        DELETE FROM chats
        WHERE id = ? AND owner_id = ?
    """, (chat_id, owner_id))

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Chat deleted successfully."
    })


@app.route("/chat", methods=["POST"])
def chat():
    try:
        owner_id = get_owner_id()
        data = request.get_json(silent=True) or {}

        question = data.get("message", "").strip()
        chat_id = data.get("chat_id")

        if not question:
            return jsonify({
                "error": "Please enter a question."
            }), 400

        if not chat_id:
            return jsonify({
                "error": "Please start a new chat."
            }), 400

        chat_record = get_owned_chat(chat_id, owner_id)

        if not chat_record:
            return jsonify({
                "error": "Chat not found."
            }), 404

        existing_messages = get_chat_messages(chat_id)

        if not existing_messages:
            update_chat_title(chat_id, question)

        save_message(chat_id, "user", question)

        conversation = Conversation(max_messages=10)

        recent_messages = get_chat_messages(chat_id)[-10:]

        for message in recent_messages:
            conversation.add_message(
                message["role"],
                message["content"]
            )

        answer = ask_llm(conversation.get_messages())

        if not answer:
            raise RuntimeError("The AI returned an empty response.")

        save_message(chat_id, "assistant", answer)

        return jsonify({
            "reply": answer,
            "chat_id": chat_id,
            "title": get_owned_chat(chat_id, owner_id)["title"]
        })

    except Exception:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": "Sorry, I couldn't get an AI response. Please try again."
        }), 500


initialize_database()


if __name__ == "__main__":
    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000
    )
