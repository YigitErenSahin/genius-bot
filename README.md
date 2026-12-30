# 🤖 genius-bot — GitHub Issue & Depo Takipçisi

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-LLM-4285F4?logo=google&logoColor=white)
![Discord.py](https://img.shields.io/badge/discord.py-Bot-5865F2?logo=discord&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub-REST%20API-181717?logo=github&logoColor=white)

`genius-bot`, açık kaynaklı bir GitHub deposundaki güncel **issue**'ları (varsayılan: `python/cpython`) canlı olarak çeken, **Pandas** ile temizleyip etiket dağılımını çıkaran, **Matplotlib** ile filigranlı çubuk grafik oluşturan, **Google Gemini** ile yönetici özeti üreten ve tüm çıktıyı **Discord** kanalına **Günlük Geliştirici Raporu** olarak gönderen uçtan uca bir veri boru hattı (pipeline) projesidir.

> Bu proje, **Python ve Yapay Zeka Final Ödevi** kapsamında **Seçenek B: GitHub Issue & Depo Takipçisi** senaryosu olarak geliştirilmiştir.

| Bağlantı | Adres |
|----------|-------|
| 🔗 **GitHub Deposu** | https://github.com/YigitErenSahin/genius-bot |
| 🎥 **YouTube Açıklama Videosu** |https://youtu.be/uxA5toYP1Qw |

---

## 📑 İçindekiler

1. [Projenin Amacı ve Senaryo](#projenin-amacı-ve-senaryo)
2. [Sistem Mimarisi ve Veri Akışı (Pipeline)](#sistem-mimarisi-ve-veri-akışı-pipeline)
3. [Proje Dosya Yapısı](#proje-dosya-yapısı)
4. [Modüllerin Detaylı İncelemesi](#modüllerin-detaylı-incelemesi)
5. [Kullanılan Teknolojiler ve Kütüphaneler](#kullanılan-teknolojiler-ve-kütüphaneler)
6. [Kurulum ve Ortam Değişkenleri](#kurulum-ve-ortam-değişkenleri)
7. [API Anahtarı ve Discord Bot Kurulum Rehberi](#api-anahtarı-ve-discord-bot-kurulum-rehberi)
8. [Çalıştırma ve Test](#çalıştırma-ve-test)
9. [Örnek Discord Rapor Çıktısı](#örnek-discord-rapor-çıktısı)
10. [Özelleştirme](#özelleştirme)
11. [Güvenlik ve Gizlilik](#güvenlik-ve-gizlilik)
12. [Sorun Giderme (Sık Karşılaşılan Hatalar)](#sorun-giderme-sık-karşılaşılan-hatalar)
13. [Geliştiriciler / Ekip](#geliştiriciler--ekip)

---

## Projenin Amacı ve Senaryo

Yazılım geliştirme ekiplerinin büyük ve aktif depolardaki hata bildirimlerini, özellik taleplerini ve geliştiricilerin zorlandığı alanları manuel takip etmesi zaman alır. `genius-bot` bu süreci otomatikleştirerek **Seçenek B: GitHub Issue & Depo Takipçisi** senaryosundaki 4 adımlı mimariyi uygular:

1. **Veri Çekme:** GitHub REST API üzerinden son açılan 30 gerçek issue (Pull Request'ler elenerek) dinamik olarak alınır.
2. **Veri İşleme & Görselleştirme:** Pandas DataFrame ile temizleme ve etiket bazlı gruplama (`groupby`) yapılır; en sık görülen ilk 10 etiket Matplotlib çubuk grafiğine (`grafik.png`) aktarılır.
3. **LLM Analizi:** İşlenmiş veriler ve Pandas etiket dağılım tablosu Google Gemini API'ye gönderilerek geliştiricilerin en çok hangi modül veya konuda zorlandığı 3 maddede özetlenir.
4. **Bildirim:** Üretilen Türkçe yönetici özeti ve filigranlı grafik Discord botu üzerinden belirlenen kanala otomatik olarak iletilir.

> **Dinamik Veri İlkesi:** Projede hiçbir statik dosya veya elle yazılmış örnek (mock) veri kullanılmaz. Her çalıştırmada veriler doğrudan canlı GitHub REST API çağrısıyla çekilir.

---

## Sistem Mimarisi ve Veri Akışı (Pipeline)

```mermaid
flowchart LR
    M["main.py<br/>(Orkestrasyon)"] --> A["1. veri.py<br/>(GitHub REST API)"]
    A -->|"Son 30 issue (PR hariç)"| B["2. grafik.py<br/>(Pandas + Matplotlib)"]
    B -->|"pandas_ozet + islenmis_issuelar"| C["3. analiz.py<br/>(Google Gemini API)"]
    B -->|"grafik.png"| D["4. bot.py<br/>(discord.py)"]
    C -->|"3 maddelik Türkçe özet"| D
    D --> E["Discord Kanalı<br/>(Günlük Geliştirici Raporu)"]
```

| Adım | Dosya | Ana Fonksiyon | Girdi | Çıktı |
|------|-------|---------------|-------|-------|
| **1. Veri Çekme** | `veri.py` | `issuelari_cek()` | Repo adı (`python/cpython`), adet (`30`), opsiyonel `GITHUB_TOKEN` | Gerçek issue sözlüklerinden oluşan liste |
| **2. İşleme & Görselleştirme** | `grafik.py` | `veriyi_isle_ve_grafik_olustur()` | Ham issue listesi, `dosya_yolu="grafik.png"` | `(dosya_yolu, pandas_ozet)` ve filigranlı PNG grafik |
| **3. LLM Analizi** | `analiz.py` | `issuelari_analiz_et()` | `islenmis_issuelar`, `pandas_ozet`, `model` | 3 maddelik Türkçe yönetici özeti (`str`) |
| **4. Bildirim** | `bot.py` | `botu_baslat()` / `rapor_gonder()` | Rapor üretici fonksiyonu veya hazır metin/grafik | Sürekli aktif bot (24 saatte bir otomatik + `/rapor`) veya tek seferlik gönderim |
| **Orkestrasyon** | `main.py` | `rapor_olustur()` / `main()` | `.env` yapılandırması ve opsiyonel `--tek-sefer` bayrağı | Varsayılan olarak kalıcı botu başlatma veya tek seferlik rapor |

---

## Proje Dosya Yapısı

```text
genius-bot/
├── main.py             # Tüm 4 adımlı boru hattını sırayla çalıştıran giriş noktası
├── veri.py             # GitHub REST API'den canlı issue verisi çeken modül
├── grafik.py           # Pandas veri işleme/gruplama ve Matplotlib grafik modülü
├── analiz.py           # Google Gemini API ile 3 maddelik Türkçe özet üreten modül
├── bot.py              # Discord kanalına rapor ve grafik gönderen bot modülü
├── requirements.txt    # Gerekli Python kütüphaneleri
├── .env.example        # Ortam değişkenleri için örnek şablon
├── .gitignore          # .env, __pycache__, sanal ortam ve *.png hariç tutma kuralları
├── README.md           # Proje dokümantasyonu
├── .env                # (Yerel - Git'e yüklenmez) Gizli API anahtarları ve bot token'ı
└── grafik.png          # (Çalışma anında oluşur - Git'e yüklenmez) Üretilen çubuk grafik
```

---

## Modüllerin Detaylı İncelemesi

### 1. `veri.py` — Canlı Veri Çekme

- **Fonksiyon:** `issuelari_cek(depo="python/cpython", adet=30)`
- **Uç Nokta:** `https://api.github.com/repos/{depo}/issues`
- **İstek Başlıkları:** `Accept: application/vnd.github+json`, `User-Agent: genius-bot` ve `.env` dosyasında tanımlıysa `Authorization: Bearer <GITHUB_TOKEN>`
- **Sorgu Parametreleri:** `state="open"`, `sort="created"`, `direction="desc"`, `per_page=100`, `page=sayfa` (en fazla 5 sayfa taranır)
- **PR Filtreleme:** GitHub `/issues` uç noktası Pull Request'leri de döndürdüğü için `"pull_request" in madde` kontrolüyle PR kayıtları atlanır ve yalnızca gerçek issue'lar toplanır.
- **Hata ve Zaman Aşımı Yönetimi:** İsteklerde `timeout=15` saniye sınırı ve HTTP hatalarında programı durduran `yanit.raise_for_status()` kullanılır.
- **Çekilen 6 Alan:** Her issue için `numara`, `baslik`, `aciklama`, `etiketler`, `tarih` ve `url` alanları saklanır.

### 2. `grafik.py` — Pandas Veri İşleme ve Görselleştirme

- **Fonksiyon:** `veriyi_isle_ve_grafik_olustur(issuelar, dosya_yolu="grafik.png")`
- **Başsız (Headless) Çizim:** `matplotlib.use("Agg")` ayarıyla masaüstü penceresi açmadan doğrudan PNG dosyası üretir. Windows terminalinde Türkçe karakter/emoji hatasını önlemek için `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` uygulanır.
- **Veri Temizleme:**
  - Ham liste `pd.DataFrame(issuelar)` ile DataFrame'e dönüştürülür.
  - `drop_duplicates(subset=["numara"])` ile yinelenen kayıtlar elenir.
  - Başlığı boş veya `None` olan satırlar filtrelenir.
- **Gruplama ve Oran Hesabı:**
  - Etiketli ve etiketsiz issue sayıları hesaplanır.
  - Çoklu etiket listeleri `explode("etiketler")` ile ayrı satırlara açılır, etiketi olmayanlar `fillna("Etiketsiz")` olarak işaretlenir.
  - `groupby("etiketler")["numara"].count().sort_values(ascending=False)` ile frekans dağılımı çıkarılır.
  - `Etiket`, `Issue Sayısı` ve `Oran (%)` sütunlarından oluşan özet DataFrame hazırlanır (oranlar toplam temiz issue sayısına göre yüzde 1 ondalık hassasiyetle hesaplanır).
- **Grafik Tasarımı:**
  - En sık kullanılan ilk 10 etiket `#3776AB` renginde çubuk grafik olarak çizilir (`figsize=(10, 6)`, `dpi=150`).
  - Her çubuğun üzerine sayısal değeri yazılır; X ekseni etiketleri 35° döndürülür ve Y ekseninde kesikli ızgara kullanılır.
  - Sağ alt köşeye `genius-bot | python/cpython | GG.AA.YYYY` biçiminde proje ve tarih filigranı eklenir.
- **Dönüş Değeri (`pandas_ozet`):** Sonraki modüller için `toplam_issue`, `etiketli_issue`, `etiketsiz_issue`, `benzersiz_etiket`, `en_sik_etiket`, `en_sik_sayi`, `ozet_tablo` ve `islenmis_issuelar` anahtarlarını barındıran sözlük döndürülür.

### 3. `analiz.py` — Google Gemini LLM Analizi

- **Fonksiyon:** `issuelari_analiz_et(islenmis_issuelar, pandas_ozet=None, model="gemini-3.5-flash-lite")`
- **İstemci:** Güncel `google-genai` SDK üzerinden `genai.Client(api_key=api_key)` kullanılır. Anahtar `.env` içindeki `GEMINI_API_KEY` değişkeninden okunur; eksikse açıklayıcı `ValueError` fırlatılır.
- **İstem (Prompt) Yapısı:**
  - `pandas_ozet["ozet_tablo"].head(10)` ile Pandas etiket dağılım tablosu isteme eklenir.
  - Her issue için başlık, etiketler ve açıklamanın ilk 400 karakteri (boşsa `"Açıklama yok."`) düzenlenerek metne dahil edilir.
  - Modelden yazılımcıların en çok hangi modülde veya konuda zorlandığını Türkçe, kısa, net ve yönetici özeti formatında **3 maddede** özetlemesi istenir.
- **Yeniden Deneme (Retry) Mekanizması:** Geçici API hatalarında (ör. `503 Service Unavailable`) istek **15 saniye arayla toplam 4 kez** denenir; son denemede hata devam ederse yükseltilir.
- **Model Notu:** Varsayılan model adı `gemini-3.5-flash-lite`'dır. Google hesabınızda/bölgenizde farklı bir model gerekirse fonksiyon parametresindeki veya çağrıdaki model adını `gemini-2.5-flash` gibi geçerli bir Gemini modeliyle güncelleyebilirsiniz.
- **UTF-8 Desteği:** Windows terminalinde çıktı sorunlarını önlemek için `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` ayarı bulunur.

### 4. `bot.py` — Discord Bildirim Botu

- **Fonksiyonlar:**
  - `botu_baslat(rapor_uretici, saat_araligi=24)`: Botu sürekli çevrimiçi tutar (`commands.Bot(command_prefix="!", intents=discord.Intents.default())`; ayrıcalıklı Message Content Intent gerekmez).
  - `rapor_gonder(metin, grafik_yolu=None)`: Tek seferlik rapor gönderip oturumu kapatan geriye dönük uyumlu yardımcı fonksiyondur.
- **Zamanlanmış Otomatik Görev:** `@tasks.loop(hours=saat_araligi)` ile açılışta ve ardından her 24 saatte bir hedef kanala otomatik rapor gönderir; hatalar yakalanıp loglanır ve döngü kesilmez.
- **Anlık Slash Komutu (`/rapor`):** `@bot.tree.command(name="rapor")` ile kullanıcılar diledikleri anda canlı rapor isteyebilir (`defer(thinking=True)` + `followup.send`).
- **Eşzamanlılık ve Bloklama Koruması:** Senkron boru hattı `asyncio.to_thread(rapor_uretici)` içinde çalıştırılarak Discord bağlantısı canlı tutulur; `asyncio.Lock` ile aynı anda iki raporun `grafik.png` dosyasını ezmesi engellenir.
- **Mesaj ve Dosya Gönderimi:**
  - `fetch_channel(kanal_id)` ile hedef kanal alınır; Discord'un 2000 karakter sınırına uyum için `metin[:2000]` kırpması uygulanır.
  - `grafik_yolu` verilmişse `discord.File(grafik_yolu)` ile grafik dosyası mesaja eklenir.
  - `on_ready` içinde bot durumu `python/cpython issues` izliyor olarak ayarlanır ve slash komutları senkronize edilir.

### 5. `main.py` — Orkestrasyon

- **Fonksiyonlar:**
  - `rapor_olustur()`: Sırasıyla `issuelari_cek()` → `veriyi_isle_ve_grafik_olustur(issuelar)` → `issuelari_analiz_et(pandas_ozet["islenmis_issuelar"], pandas_ozet)` adımlarını çalıştırır ve `📊 **Günlük Geliştirici Raporu**\n\n` başlığıyla `(metin, grafik_yolu)` döndürür.
  - `main()`: Varsayılan olarak `botu_baslat(rapor_olustur)` çağrısıyla botu sürekli aktif başlatır. `--tek-sefer` argümanı verilirse tek bir rapor üretip `rapor_gonder(metin, grafik_yolu)` ile gönderir ve çıkar.
- Her adımda terminale kısa durum bilgisi ve ilk 10 etiket özet tablosunu yazdırır.

---

## Kullanılan Teknolojiler ve Kütüphaneler

Bağımlılıklar `requirements.txt` dosyasında listelenmiştir:

| Paket | Kullanım Amacı |
|-------|----------------|
| `requests` | GitHub REST API'ye canlı HTTP GET istekleri gönderme |
| `pandas` | Issue verilerini DataFrame'e aktarma, temizleme, `explode`, `groupby` ve oran hesabı |
| `matplotlib` | Başsız (`Agg`) modda filigranlı çubuk grafik (`grafik.png`) üretme |
| `python-dotenv` | Gizli API anahtarlarını `.env` dosyasından ortam değişkeni olarak yükleme |
| `google-genai` | Güncel Google Gemini SDK ile LLM analizi ve 3 maddelik özet oluşturma |
| `discord.py` | Discord bot istemcisi üzerinden kanala metin raporu ve PNG ekini gönderme |

---

## Kurulum ve Ortam Değişkenleri

### Ön Koşullar

- **Python 3.10+**
- **Git**
- Bir **Google Gemini API anahtarı**
- Bir **Discord Bot Token** ve botun erişebildiği bir **Kanal ID**

### 1. Depoyu Klonlayın

```bash
git clone https://github.com/YigitErenSahin/genius-bot.git
cd genius-bot
```

### 2. Sanal Ortam Oluşturun ve Aktifleştirin

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Bağımlılıkları Kurun

```bash
pip install -r requirements.txt
```

### 4. `.env` Dosyasını Oluşturun

Proje kök dizinindeki `.env.example` dosyasını `.env` olarak kopyalayın:

- **Windows (PowerShell / CMD):** `copy .env.example .env`
- **Linux / macOS:** `cp .env.example .env`

Ardından `.env` dosyasını kendi anahtarlarınızla doldurun:

```env
DISCORD_TOKEN=discord_bot_tokeniniz
CHANNEL_ID=discord_kanal_idniz
GEMINI_API_KEY=gemini_api_anahtariniz
# Opsiyonel (rate limit için)
GITHUB_TOKEN=
```

| Değişken | Zorunlu mu? | Açıklama |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Evet | Google AI Studio üzerinden alınan Gemini API anahtarı |
| `DISCORD_TOKEN` | Evet | Discord Developer Portal'da oluşturulan botun gizli token'ı |
| `CHANNEL_ID` | Evet | Raporun gönderileceği Discord metin kanalının sayısal ID'si |
| `GITHUB_TOKEN` | Hayır | Açık depolar için zorunlu değildir; yüksek istek limitine (rate limit) takılmamak için eklenebilir |

---

## API Anahtarı ve Discord Bot Kurulum Rehberi

### Google Gemini API Anahtarı
1. [Google AI Studio](https://aistudio.google.com/) adresine giriş yapın.
2. **Get API key** → **Create API key** adımlarını izleyerek anahtarınızı kopyalayın.
3. `.env` dosyasındaki `GEMINI_API_KEY` değerine yapıştırın.

### Discord Bot Token ve Kanal ID
1. [Discord Developer Portal](https://discord.com/developers/applications) sayfasında **New Application** ile yeni bir uygulama oluşturun.
2. Sol menüden **Bot** sekmesine geçip **Reset Token** (veya kopyalama) ile token'ı alın ve `.env` dosyasındaki `DISCORD_TOKEN` alanına yazın.
3. **OAuth2 → URL Generator** bölümünde `bot` ve `/rapor` slash komutu için `applications.commands` kapsamlarını (scopes), bot izinlerinde ise **Send Messages** ve **Attach Files** izinlerini seçin.
4. Oluşan davet bağlantısını tarayıcıda açıp botu hedef Discord sunucunuza ekleyin.
5. Discord uygulamasında **Kullanıcı Ayarları → Gelişmiş → Geliştirici Modu**'nu açın.
6. Raporun düşmesini istediğiniz kanala sağ tıklayıp **Kanal Kimliğini Kopyala (Copy Channel ID)** seçeneğini kullanın ve `.env` dosyasındaki `CHANNEL_ID` alanına yapıştırın.

---

## Çalıştırma ve Test

### Sürekli Aktif Bot Modu (Varsayılan)

```bash
python main.py
```

*(Windows'ta `python` komutu tanınmıyorsa `py main.py` kullanabilirsiniz.)*

Bot çevrimiçi kalır, açılışta ve her 24 saatte bir hedef kanala otomatik rapor gönderir. Discord kanalında `/rapor` yazarak istediğiniz anda canlı rapor üretebilirsiniz. Kapatmak için terminalde `Ctrl + C` tuşlarına basın.

### Tek Seferlik Çalıştırma

```bash
python main.py --tek-sefer
```

Tek bir rapor üretip Discord kanalına gönderir ve botu kapatır.

Örnek terminal çıktısı:

```text
Bot çevrimiçi: genius-bot#1234 (ID: ...)
1 slash komutu '...' sunucusuna senkronize edildi.
30 issue çekildi.
Grafik hazır.
      Etiket  Issue Sayısı  Oran (%)
   type-bug            14      46.7
   ...
Analiz hazır.
Otomatik rapor gönderildi. (Sonraki rapor 24 saat sonra)
```

### Modülleri Tek Tek Bağımsız Test Etme

Her dosya `if __name__ == "__main__":` bloğuna sahiptir ve ayrı ayrı çalıştırılarak doğrulanabilir:

```bash
python veri.py    # GitHub API'den canlı 30 issue çeker ve ilk 5'ini yazdırır
python grafik.py  # Canlı veriyle Pandas özet tablosu ve grafik.png üretir
python analiz.py  # Adım 1 -> 2 -> 3 akışını çalıştırıp Gemini özetini yazdırır
python bot.py     # Botu sürekli aktif başlatıp rapor akışına bağlar
```

---

## Örnek Discord Rapor Çıktısı

Bot başarıyla çalıştığında hedef Discord kanalına aşağıdaki düzende bir mesaj ve ek olarak `grafik.png` görseli düşer:

> 📊 **Günlük Geliştirici Raporu**
>
> 1. **[Modül / Konu 1]:** Güncel issue'larda öne çıkan ilk teknik problem alanı ve kısa yönetici değerlendirmesi.
> 2. **[Modül / Konu 2]:** Etiket dağılımı ve açıklamalar ışığında geliştiricilerin zorlandığı ikinci ana başlık.
> 3. **[Modül / Konu 3]:** Önceliklendirilmesi önerilen üçüncü konu veya hata grubu.
>
> 📎 **Ek dosya:** `grafik.png` *(Son 30 açık issue için ilk 10 etiket dağılımı çubuk grafiği, sağ altta `genius-bot | python/cpython | GG.AA.YYYY` filigranı ile)*

---

## Özelleştirme

Farklı bir açık kaynak GitHub deposunu veya farklı sayıda issue'yu izlemek için `veri.py` dosyasındaki `issuelari_cek` fonksiyonunun varsayılan parametrelerini değiştirebilirsiniz:

```python
def issuelari_cek(depo="python/cpython", adet=30):
```

Örneğin `facebook/react` deposunun son 50 issue'sunu izlemek için `main.py` içinde şu şekilde çağrılabilir:

```python
issuelar = issuelari_cek(depo="facebook/react", adet=50)
```

> Not: `grafik.py` grafik başlığı ve filigranı ile `analiz.py` istem metninde `python/cpython` ifadesi yer alır; farklı bir repo seçerseniz bu etiketleri de aynı repo adıyla güncelleyebilirsiniz.

---

## Güvenlik ve Gizlilik

- `.env` dosyası `.gitignore` içinde hariç tutulmuştur; `DISCORD_TOKEN`, `GEMINI_API_KEY` ve opsiyonel `GITHUB_TOKEN` değerlerini **asla GitHub'a commit etmeyin**.
- Çalışma anında üretilen `*.png` dosyaları (ör. `grafik.png`) da `.gitignore` kuralı nedeniyle repoya eklenmez.
- Ödev teslimi öncesinde GitHub deposunun **Public (Herkese Açık)** ve YouTube videosunun **Liste Dışı (Unlisted)** veya **Genel (Public)** olduğundan emin olun.

---

## Sorun Giderme (Sık Karşılaşılan Hatalar)

| Hata / Durum | Olası Neden ve Çözüm |
|--------------|----------------------|
| `GEMINI_API_KEY .env dosyasında bulunamadı.` | `.env` dosyasının `main.py` ile aynı klasörde olduğundan ve anahtarın doğru yazıldığından emin olun. |
| Gemini model bulunamadı veya `503` / kota hatası | `analiz.py` içindeki `model="gemini-3.5-flash-lite"` değerini `gemini-2.5-flash` gibi hesabınızda aktif bir modelle değiştirin. Geçici hatalarda kod otomatik olarak 15 sn arayla 4 kez tekrar dener. |
| `Improper token has been passed` (Discord) | `DISCORD_TOKEN` hatalı, boş veya yenilenmiş olabilir; Developer Portal'dan kontrol edin. |
| `Missing Access` / `403 Forbidden` (Discord) | Bot ilgili sunucuya eklenmemiş veya kanalı görüntüleme, **Send Messages** / **Attach Files** izinlerine sahip değildir. |
| `403 Client Error: rate limit exceeded` (GitHub) | Kimlik doğrulamasız saatlik GitHub API limiti dolmuş olabilir. `.env` dosyasına kişisel bir `GITHUB_TOKEN` ekleyin. |
| `python` komutu tanınmıyor (Windows) | `python` yerine `py main.py` kullanın veya Python'u `PATH` ortam değişkenine ekleyin. |
| Terminalde Türkçe karakter / emoji hatası | `grafik.py` ve `analiz.py` içinde UTF-8 `reconfigure` etkindir. PowerShell'de gerekirse çalıştırmadan önce `chcp 65001` yazabilirsiniz. |

---

## Geliştiriciler / Ekip

| Ad Soyad | GitHub 
|----------|--------|
| Yiğit Eren Şahin | [@YigitErenSahin](https://github.com/YigitErenSahin) 
| Bertu Usta       | [@bertuusta](https://github.com/bertuusta) 


---

<p align="center">
  <em>Python ve Yapay Zeka Final Ödevi — Seçenek B: GitHub Issue & Depo Takipçisi</em>
</p>
