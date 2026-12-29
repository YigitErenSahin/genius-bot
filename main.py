from veri import issuelari_cek
from grafik import veriyi_isle_ve_grafik_olustur
from analiz import issuelari_analiz_et
from bot import rapor_gonder


def main():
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

    # 4. Discord'a gönder
    metin = "📊 **Günlük Geliştirici Raporu**\n\n" + ozet
    rapor_gonder(metin, grafik_yolu)


if __name__ == "__main__":
    main()