from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import requests

app = Flask(__name__)
CORS(app)

ARENA_API_KEY = os.environ.get("ARENA_API_KEY")

def ask_arena(message):
    # ▼ 나중에 아레나 API 코드를 여기에 넣습니다
    sk-arena-90ada7513f7c7363fa7cf303f1f45695272a59711863c145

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
