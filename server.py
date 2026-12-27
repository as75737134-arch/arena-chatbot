from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app)

ARENA_API_KEY = os.environ.get("ARENA_API_KEY")
ARENA_URL = "https://api.arena.ai/v1/chat/completions"

def ask_arena(message):
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + str(ARENA_API_KEY),
    }
    body = {
        "model": "arena-auto",
        "messages": [{"role": "user", "content": message}],
    }
    res = requests.post(ARENA_URL, headers=headers, json=body, timeout=60)
    res.raise_for_status()
    return res.json()["choices"][0]["message"]["content"]

@app.route("/")
def home():
    return "server is running"

@app.route("/chat")
def chat():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify({"answer": "질문이 비어 있어요."})
    try:
        answer = ask_arena(q)
    except Exception as e:
        print("ERROR:", e)
        answer = "잠시 후 다시 시도해 주세요."
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
