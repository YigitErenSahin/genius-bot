import os
from dotenv import load_dotenv
from google import genai

# .env dosyasındaki GEMINI_API_KEY değerini yükle
load_dotenv()


def issuelari_analiz_et(issuelar, model="gemini-3.5-flash-lite"):
    """Canlı issue başlık ve açıklamalarını Gemini'ye gönderip 3 maddelik özet alır."""
    if not issuelar:
        raise ValueError("Analiz için issue verisi boş olamaz.")

    # API anahtarını .env dosyasından oku
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY .env dosyasında bulunamadı.")

    # Güncel google-genai istemcisini başlat
    client = genai.Client(api_key=api_key)

    # Her issue'nun başlığını ve açıklamasının ilk 400 karakterini tek metinde topla
    satirlar = []
    for i, issue in enumerate(issuelar, start=1):
        baslik = issue.get("baslik", "")
        aciklama = (issue.get("aciklama") or "").strip()[:400]
        if not aciklama:
            aciklama = "Açıklama yok."
        satirlar.append(f"{i}. Başlık: {baslik}\nAçıklama: {aciklama}")

    issue_metni = "\n\n".join(satirlar)

    # Gemini'ye gönderilecek görev metni (prompt)
    prompt = (
        "Aşağıda python/cpython deposundaki son açılan GitHub issue başlıkları ve açıklamaları yer alıyor.\n"
        "Yazılımcıların şu an en çok hangi modülde veya konuda zorlandığını 3 maddede özetle.\n"
        "Cevabı Türkçe, kısa ve anlaşılır yaz.\n\n"
        f"{issue_metni}"
    )

    # Seçilen ücretsiz Gemini modeline isteği gönder
    yanit = client.models.generate_content(
        model=model,
        contents=prompt,
    )

    return (yanit.text or "").strip()


# Dosya doğrudan çalıştırıldığında veri.py'den canlı veri çekerek test et
if __name__ == "__main__":
    from veri import issuelari_cek

    canli_issuelar = issuelari_cek()
    ozet = issuelari_analiz_et(canli_issuelar)
    print("--- GEMINI ANALİZ ÖZETİ ---\n")
    print(ozet)