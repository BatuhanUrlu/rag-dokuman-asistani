# RAG Doküman Asistanı

Bir dokümanı okuyup onunla ilgili soruları cevaplayan küçük bir asistan. LangChain, FAISS ve Gemini kullanıyor. Cevap dokümanda yoksa uydurmak yerine "Bu bilgi dokümanda bulunmuyor." diyor.

Ağustos 2026'da katıldığım Roketsan Level Up AI atölyesindeki çalışmaya dayanıyor. Atölyedeki dokümanı koymadım, yerine kurgusal bir örnek var (`ornek_dokuman.txt`).

## Nasıl çalışıyor

1. `create_vector_db.py` dokümanı 600 karakterlik parçalara bölüyor, vektöre çevirip FAISS'e kaydediyor.
2. `rag.py` soruya en yakın 3 parçayı bulup Gemini'ye veriyor. Gemini yalnızca bu parçalara bakarak cevaplıyor.

`tools.py` içinde genel sorular ve doküman soruları için iki LangChain aracı var. `main.py` sadece Gemini bağlantısını deniyor.

## Çalıştırma

```
pip install -r requirements.txt
```

`.env.example` dosyasını `.env` diye kopyalayıp kendi `GOOGLE_API_KEY` değerini yaz. Sonra:

```
python create_vector_db.py
python rag.py "Sulama vanası en fazla kaç dakika açık kalır?"
```

Kendi dosyanla denemek için: `python create_vector_db.py dosyam.txt`

Doküman ve sorular Google'a gönderiliyor, gizli belgelerle kullanma.

## Eksikler

- Sadece düz metin dosyası okuyor, PDF desteği yok.
- Önceki soruları hatırlamıyor.
- Cevapların doğruluğunu ölçmedim.
