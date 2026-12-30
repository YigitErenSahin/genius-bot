import sys
from veri import issuelari_cek
from grafik import veriyi_isle_ve_grafik_olustur
from analiz import issuelari_analiz_et
from bot import botu_baslat, rapor_gonder

# Windows terminalinde Türkçe/emoji karakter hatası olmaması için UTF-8 ayarı
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def rapor_olustur():
    """Adım 1 -> 2 -> 3 boru hattını çalıştırır ve (metin, grafik_yolu) döndürür."""
    # 1. Canlı veriyi GitHub API'den çek
    issuelar = issuelari_cek()
    print(f"{len(issuelar)} issue çekildi.")

    # 2. Pandas ile işle, grupla ve grafik çiz
    grafik_yolu, pandas_ozet = veriyi_isle_ve_grafik_olustur(issuelar)
    print("Grafik hazır.")
    print(pandas_ozet["ozet_tablo"].head(10).to_string(index=False))

    # 3. İşlenmiş veriyi Gemini'ye gönder, 3 maddelik özet al
    ozet = issuelari_analiz_et(pandas_ozet["islenmis_issuelar"], pandas_ozet)
    print("Analiz hazır.")

    metin = "📊 **Günlük Geliştirici Raporu**\n\n" + ozet
    return metin, grafik_yolu


def main():
    if "--tek-sefer" in sys.argv:
        # Tek seferlik çalıştır, raporu gönder ve çık
        metin, grafik_yolu = rapor_olustur()
        rapor_gonder(metin, grafik_yolu)
        return

    # Varsayılan: Botu sürekli aktif başlat (açılışta + 24 saatte bir + /rapor)
    botu_baslat(rapor_olustur)


if __name__ == "__main__":
    main()
