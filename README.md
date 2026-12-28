# RAG Doküman Asistanı

Bir metin dosyasındaki bilgilere dayanarak Türkçe soruları cevaplayan küçük bir RAG (Retrieval-Augmented Generation) uygulaması. LangChain, FAISS ve Google Gemini kullanır. Ağustos 2026'da katıldığım Roketsan Level Up AI atölyesindeki çalışmaya dayanır.

## Nasıl çalışır

1. `create_vector_db.py` metin dosyasını okur, 600 karakterlik (100 karakter örtüşmeli) parçalara böler, `gemini-embedding-001` ile vektöre çevirir ve FAISS indeksini `faiss_index/` klasörüne kaydeder.
2. `rag.py` soruya en benzer 3 parçayı bulur ve bunları soruyla birlikte `gemini-3.5-flash-lite` modeline verir. Modelden yalnızca bu parçalara göre cevap vermesi, cevap yoksa "Bu bilgi dokümanda bulunmuyor." demesi istenir.

| Dosya | Görev |
|---|---|
| `main.py` | Gemini bağlantısını deneyen basit örnek (RAG içermez) |
| `create_vector_db.py` | Vektör veritabanını oluşturur |
| `rag.py` | Komut satırından alınan soruyu dokümana göre cevaplar |
| `tools.py` | Genel soru ve doküman sorusu için iki LangChain aracı (tool) tanımlar |
| `ornek_dokuman.txt` | Kurgusal örnek doküman |

## Veri

`ornek_dokuman.txt` bu depo için yazılmış, tamamen kurgusal bir metindir. Anlattığı ürün gerçek değildir.

## Çalıştırma

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

`.env.example` dosyasını `.env` adıyla kopyalayıp kendi `GOOGLE_API_KEY` değerinizi yazın. Ardından proje klasöründe:

```
python create_vector_db.py
python rag.py "Sulama vanası en fazla kaç dakika açık kalır?"
```

Kendi UTF-8 metin dosyanızı kullanmak için: `python create_vector_db.py dosyam.txt`

Doküman parçaları ve sorular Google API'sine gönderilir; gizli dokümanlarla kullanmayın.

## İlk sürüme göre değişiklikler

- Workshop'ta kullanılan doküman ve ondan üretilen indeks bu depoya konmadı; yerine kurgusal örnek doküman yazıldı.
- Doküman artık Python değişkeninden değil, metin dosyasından okunuyor.
- Soru kodda sabit değil, komut satırından alınıyor. `rag.py` içe aktarıldığında artık soru çalıştırmıyor.
- Araç adı ve açıklamaları yeni dokümana göre güncellendi.

Parça boyutu, modeller, istem (prompt) ve getirilen parça sayısı değişmedi.

## Sonuçlar

Cevap doğruluğu için ölçüm yapılmadı.

## Sınırlılıklar

- Tek bir düz metin dosyasıyla çalışır; PDF desteği yoktur.
- Sohbet geçmişi tutulmaz, cevapta kaynak parça gösterilmez.
- `tools.py` yalnızca araçları tanımlar; bunları seçip çağıran bir ajan henüz yoktur.
- FAISS indeksi pickle ile yüklenir. Yalnızca kendi oluşturduğunuz `faiss_index` klasörünü kullanın.
