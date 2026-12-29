import os
import sys
import time
from dotenv import load_dotenv
from google import genai

# Windows terminalinde Türkçe/emoji karakter hatası olmaması için UTF-8 ayarı
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# .env dosyasındaki GEMINI_API_KEY değerini yükle
load_dotenv()


def issuelari_analiz_et(islenmis_issuelar, pandas_ozet=None, model="gemini-3.5-flash-lite"):
    """Pandas ile işlenmiş issue verilerini ve etiket özetini Gemini'ye gönderip 3 maddelik özet alır."""
    if not islenmis_issuelar:
        raise ValueError("Analiz için issue verisi boş olamaz.")

    # API anahtarını .env dosyasından oku
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY .env dosyasında bulunamadı.")

    # Güncel google-genai istemcisini başlat
    client = genai.Client(api_key=api_key)

    # Adım 2'den gelen Pandas etiket dağılım özetini prompt'a ekle
    etiket_ozet_metni = ""
    if pandas_ozet and "ozet_tablo" in pandas_ozet:
        tablo = pandas_ozet["ozet_tablo"].head(10).to_string(index=False)
        etiket_ozet_metni = f"Pandas Etiket Dağılımı Özeti (İlk 10):\n{tablo}\n\n"

    # Her issue'nun başlığını, etiketlerini ve açıklamasının ilk 400 karakterini hazırla
    satirlar = []
    for i, issue in enumerate(islenmis_issuelar, start=1):
        baslik = issue.get("baslik", "")
        etiketler = ", ".join(issue.get("etiketler", [])) or "Etiketsiz"
        aciklama = (issue.get("aciklama") or "").strip()[:400] or "Açıklama yok."
        satirlar.append(f"{i}. Başlık: {baslik}\nEtiketler: {etiketler}\nAçıklama: {aciklama}")

    issue_metni = "\n\n".join(satirlar)

    # Yönergedeki (Seçenek B - Adım 3) istem metni
    prompt = (
        "Aşağıdaki GitHub bildirimlerine bakarak, yazılımcıların şu an en çok hangi modülde "
        "veya konuda zorlandığını 3 maddede özetle.\n"
        "Cevabı Türkçe, kısa, net ve yönetici özeti formatında yaz.\n\n"
        f"{etiket_ozet_metni}"
        f"GitHub Bildirimleri (python/cpython):\n{issue_metni}"
    )

    # Gemini'ye isteği gönder, geçici hatalarda (503 vb.) 4 kez dene
    yanit = None
    for deneme in range(4):
        try:
            yanit = client.models.generate_content(model=model, contents=prompt)
            break
        except Exception as hata:
            if deneme == 3:
                raise
            print(f"Gemini hatası, 15 sn sonra tekrar denenecek: {hata}")
            time.sleep(15)

    return (yanit.text or "").strip()


# Dosya doğrudan çalıştırıldığında Adım 1 -> Adım 2 -> Adım 3 akışını canlı test et
if __name__ == "__main__":
    from veri import issuelari_cek
    from grafik import veriyi_isle_ve_grafik_olustur

    canli_issuelar = issuelari_cek()
    _, ozet_bilgi = veriyi_isle_ve_grafik_olustur(canli_issuelar)
    gemini_ozeti = issuelari_analiz_et(ozet_bilgi["islenmis_issuelar"], ozet_bilgi)
    print("--- GEMINI ANALİZ ÖZETİ ---\n")
    print(gemini_ozeti)