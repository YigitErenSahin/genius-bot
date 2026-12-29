# genius-bot

GitHub issue'larını çekip Pandas ile analiz eden, yapay zeka (Gemini) ile özetleyip Discord'a **Günlük Geliştirici Raporu** gönderen Python botu.
(Python ve Yapay Zeka Final Ödevi – Seçenek B: GitHub Issue & Depo Takipçisi)

- GitHub Repo: https://github.com/YigitErenSahin/genius-bot
- YouTube Video: _(video linkini buraya ekleyin)_

## Pipeline

| Adım | Dosya | Açıklama |
|------|-------|----------|
| 1. Veri çek | `veri.py` | GitHub REST API'den `python/cpython` reposunun son 30 açık issue'sunu (PR hariç) canlı çeker |
| 2. İşle/Görselleştir | `grafik.py` | Pandas ile temizler, etiketlere göre `groupby` yapar, filigranlı çubuk grafik (`grafik.png`) çizer |
| 3. LLM analizi | `analiz.py` | Veriyi Gemini API'ye gönderip "en çok zorlanılan 3 konu" özetini alır |
| 4. Bildirim | `bot.py` | Özeti ve grafiği Discord kanalına gönderir |
| Orkestrasyon | `main.py` | Tüm adımları sırayla çalıştırır |

Veri statik/mock değildir; her çalıştırmada canlı API çağrısı yapılır.

## Kurulum

```bash
git clone https://github.com/YigitErenSahin/genius-bot.git
cd genius-bot
python -m venv .venv
.venv\Scripts\activate        # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

`.env.example` dosyasını `.env` olarak kopyalayıp doldurun:

| Değişken | Açıklama |
|----------|----------|
| `GEMINI_API_KEY` | Google AI Studio API anahtarı |
| `DISCORD_TOKEN` | Discord Developer Portal bot token'ı |
| `CHANNEL_ID` | Raporun gönderileceği kanal ID'si |
| `GITHUB_TOKEN` | (Opsiyonel) rate limit için |

## Çalıştırma

```bash
python main.py
```

Tek tek test için: `python veri.py`, `python grafik.py`, `python analiz.py`, `python bot.py`.

## Notlar

- `.env` dosyası `.gitignore` ile repoya yüklenmez; anahtarlarınızı asla commit etmeyin.
