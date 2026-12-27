from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app)

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

def ask_ai(message):
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY,
    }
    body = {
        "systemInstruction": {"parts": [{"text": "너는 친절한 챗봇이야. 한국어로 짧고 쉽게 대답해."}]},
        "contents": [{"role": "user", "parts": [{"text": message}]}],
        "generationConfig": {"maxOutputTokens": 300},
    }
    res = requests.post(GEMINI_URL, headers=headers, json=body, timeout=60)
    res.raise_for_status()
    return res.json()["candidates"][0]["content"]["parts"][0]["text"]

@app.route("/")
def home():
    return "server is running"

@app.route("/chat")
def chat():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify({"answer": "질문이 비어 있어요."})
    try:
        answer = ask_ai(q)
    except Exception as e:
        print("ERROR:", e)
        answer = "잠시 후 다시 시도해 주세요."
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
