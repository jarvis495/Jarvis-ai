J.A.R.V.I.S. MOBILE HUD — GROQ SÜRÜMÜ

Bu paket, telefon/tablet tarayıcısında açılabilen Flask tabanlı JARVIS arayüzüdür.
Yapay zekâ bağlantısı Groq API üzerinden yapılır. API anahtarı yalnızca sunucuda tutulur;
HTML/JavaScript içine koymayın ve kimseyle paylaşmayın.

KURULUM (Python çalıştırabilen bir sunucuda):
1. Python 3.10+ kurun.
2. Bu klasörde: pip install -r requirements.txt
3. Sunucunun/hosting'in Environment Variables (Ortam Değişkenleri) bölümüne şunları ekleyin:
   GROQ_API_KEY = Groq sitesinden aldığınız gizli anahtar
   GROQ_MODEL = openai/gpt-oss-20b
4. Uygulamayı başlatın: gunicorn app:app
   Yerel deneme için: python app.py
5. Hosting'in verdiği HTTPS adresini telefon/tablet tarayıcısından açın.

MODEL NOTU:
Varsayılan model openai/gpt-oss-20b olarak ayarlanmıştır. Groq hesabınızda kullanılabilir
modeller ve ücretsiz plan limitleri değişebilir. Gerekirse GROQ_MODEL değerini Groq'un
Models sayfasında hesabınız için etkin görünen bir model kimliğiyle değiştirin.

ÖNEMLİ:
- Groq API ücretsiz kullanım kotası/limitleri sunabilir; limitler modele ve hesaba göre değişir.
- API anahtarınızı bu sohbet dahil hiçbir yere yapıştırmayın.
- Bu ZIP tek başına internette yayınlanmış bir site değildir; Python destekli hosting gerekir.
- Ses tanıma Android Chrome'da HTTPS üzerinden ve tarayıcı desteği varsa çalışır.
- Chat ekranı, mikrofon ve sesli yanıt arayüzü önceki tasarımla aynıdır.
