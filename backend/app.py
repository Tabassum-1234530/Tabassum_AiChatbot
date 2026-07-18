from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv
import json
import os
import sqlite3

@app.route("/")
def home():
    return "AI Chatbot Backend running!"

def init_db():

    conn = sqlite3.connect("chatbot.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        role TEXT,
        content TEXT
    )
    """)


    conn.commit()
    conn.close()


init_db()

app = Flask(__name__)

CORS(app)

load_dotenv(dotenv_path="key.env")


api_key = os.getenv("OPENROUTER_API_KEY")


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key = api_key
)


@app.route("/chat", methods=["POST"])



def chat():
    user_id = request.json["userId"]
    user_message = request.json["message"]


    user_history = load_history(user_id)


    save_message(
        user_id,
        "user",
        user_message
    )

    user_history.append({
        "role": "user",
        "content": user_message
    })

    system_prompt = {
        "role": "system",
        "content": """
        You are a helpful AI assistant.
        Answer clearly and concisely.
        """
    }
    try:
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[system_prompt] + user_history
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    bot_reply = response.choices[0].message.content


    save_message(
        user_id,
        "assistant",
        bot_reply
    )

    return jsonify({
        "reply": bot_reply
    })



def save_message(user_id, role, content):

    conn = sqlite3.connect("chatbot.db")

    cursor = conn.cursor()

    cursor.execute(

        "INSERT INTO messages (user_id, role, content) VALUES (?, ?, ?)",

        (user_id, role, content)

    )

    conn.commit()

    conn.close()

def load_history(user_id):

    conn = sqlite3.connect("chatbot.db")

    cursor = conn.cursor()

    cursor.execute(

        """SELECT role, content 
        FROM messages WHERE user_id=?
        ORDER BY id DESC
        LIMIT 20""",

        (user_id,)

    )

    rows = cursor.fetchall()

    rows.reverse()

    conn.close()

    history = []

    for role, content in rows:

        history.append({
            "role": role,
            "content": content
        })

    return history

@app.route("/clear/<user_id>", methods=["DELETE"])

def clear_chat(user_id):
    conn = sqlite3.connect("chatbot.db")
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM messages WHERE user_id=?",
        (user_id,)
    )
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Chat cleared"
    })

print(app.url_map)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

