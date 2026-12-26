import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

SYSTEM_PROMPT = """
Sen J.A.R.V.I.S.'sin. Türkçe konuşan, nazik, zeki ve kısa cevaplar veren
kişisel yapay zekâ asistanısın. Kullanıcıya 'efendim' diye hitap edebilirsin
ama her cümlede tekrarlama. Bilmediğin şeyi uydurma.
"""

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return jsonify(error="Sunucuda GROQ_API_KEY ayarlanmamış. Hosting ortam değişkenlerine Groq anahtarını ekleyin."), 503

    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    history = data.get("history", [])
    if not message:
        return jsonify(error="Önce bir mesaj yazın."), 400

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    if isinstance(history, list):
        for item in history[-10:]:
            if not isinstance(item, dict):
                continue
            role = item.get("role")
            content = item.get("content")
            if role in ("user", "assistant") and isinstance(content, str):
                messages.append({"role": role, "content": content[:4000]})
    messages.append({"role": "user", "content": message[:4000]})

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1",
        )
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            messages=messages,
            temperature=0.7,
            max_tokens=1200,
        )
        reply = response.choices[0].message.content or "Şu anda yanıt oluşturamadım. Tekrar dener misiniz?"
        return jsonify(reply=reply)
    except Exception:
        app.logger.exception("Groq request failed")
        return jsonify(error="Groq bağlantısında hata oluştu. API anahtarını, model adını ve Groq kullanım limitlerini kontrol edin."), 502

if __name__ == "__main__":
    # Local testing only. For public access, deploy behind HTTPS with a production server.
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
