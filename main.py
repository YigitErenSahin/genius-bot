from veri import issuelari_cek
from grafik import grafik_olustur
from analiz import issuelari_analiz_et
from bot import rapor_gonder


def main():
    # 1. Canlı veriyi GitHub API'den çek
    issuelar = issuelari_cek()
    print(f"{len(issuelar)} issue çekildi.")

    # 2. Etiketlere göre grafik çiz
    grafik_yolu = grafik_olustur(issuelar)
    print("Grafik hazır.")

    # 3. Gemini ile 3 maddelik özet al
    ozet = issuelari_analiz_et(issuelar)
    print("Analiz hazır.")

    # 4. Discord'a gönder
    metin = "📊 **Günlük Geliştirici Raporu**\n\n" + ozet
    rapor_gonder(metin, grafik_yolu)


if __name__ == "__main__":
    main()