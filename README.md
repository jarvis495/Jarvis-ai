# J.A.R.V.I.S. Mobile HUD

Telefon ve tablet tarayıcısında çalışan, Groq API destekli Türkçe JARVIS asistanı.

## Render ile yayınlama

- Bu GitHub deposunu Render'a bağlayın.
- New > Web Service seçin.
- Runtime: Python
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Environment Variables bölümüne `GROQ_API_KEY` ekleyin.
- İsteğe bağlı olarak `GROQ_MODEL` değerini `openai/gpt-oss-20b` yapın.

API anahtarını GitHub dosyalarına veya tarayıcı koduna yazmayın. Anahtar yalnızca hosting ortam değişkenlerinde tutulmalıdır.

Mikrofonla konuşma özelliği tarayıcı desteğine ve HTTPS iznine bağlıdır.
