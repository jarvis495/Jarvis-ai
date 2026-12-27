
import os
from flask import Flask, jsonify, request, send_from_directory, abort
from openai import OpenAI

app = Flask(__name__, static_folder=None)

SYSTEM_PROMPT = """
Sen J.A.R.V.I.S.'sin. Türkçe konuşan, nazik, zeki ve kısa cevaplar veren
kişisel yapay zekâ asistanısın. Kullanıcıya efendim diye hitap edebilirsin.
Bilmediğin şeyleri uydurma.
"""

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.get("/static/<path:filename>")
def assets(filename):
    if filename not in ("app.js", "style.css"):
        abort(404)
    return send_from_directory(".", filename)

@app.post("/api/chat")
def chat():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return jsonify(error="GROQ_API_KEY ayarlanmamış."), 503

    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    history = data.get("history", [])

    if not message:
        return jsonify(error="Önce bir mesaj yazın."), 400

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    if isinstance(history, list):
        for item in history[-10:]:
            if isinstance(item, dict) and item.get("role") in ("user", "assistant") and isinstance(item.get("content"), str):
                messages.append({
                    "role": item["role"],
                    "content": item["content"][:4000]
                })

    messages.append({"role": "user", "content": message[:4000]})

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        )

        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            messages=messages,
            temperature=0.7,
            max_tokens=1200
        )

        reply = response.choices[0].message.content or "Yanıt oluşturulamadı."
        return jsonify(reply=reply)

    except Exception:
        app.logger.exception("Groq request failed")
        return jsonify(error="Groq bağlantı hatası. API anahtarını ve modelini kontrol edin."), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
