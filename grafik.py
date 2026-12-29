import sys
from datetime import datetime
import matplotlib
matplotlib.use("Agg")  # Pencere açmadan doğrudan PNG dosyasına çizim yap

import matplotlib.pyplot as plt
import pandas as pd

# Windows terminalinde Türkçe/emoji karakter hatası olmaması için UTF-8 ayarı
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def veriyi_isle_ve_grafik_olustur(issuelar, dosya_yolu="grafik.png"):
    """
    Ham issue verisini Pandas DataFrame'e aktarır, filtreler, etiketlere göre
    gruplar, özet tablo çıkarır ve Matplotlib çubuk grafiğini kaydeder.
    """
    if not issuelar:
        raise ValueError("Grafik çizmek için issue verisi boş olamaz.")

    # 1. Ham veriyi Pandas DataFrame'e aktar
    df = pd.DataFrame(issuelar)

    # 2. Pandas ile filtreleme: yinelenen kayıtları ve boş başlıklı satırları ele
    df_temiz = df.drop_duplicates(subset=["numara"]).copy()
    df_temiz = df_temiz[
        df_temiz["baslik"].notna() & (df_temiz["baslik"].str.strip() != "")
    ].copy()

    if df_temiz.empty:
        raise ValueError("Filtreleme sonrası geçerli issue verisi kalmadı.")

    # Etiketli ve etiketsiz issue sayılarını hesapla
    etiketli_sayisi = int((df_temiz["etiketler"].apply(len) > 0).sum())
    etiketsiz_sayisi = len(df_temiz) - etiketli_sayisi

    # 3. Çoklu etiketleri ayrı satırlara aç ve etiketi olmayanları "Etiketsiz" yap
    df_etiketler = df_temiz.explode("etiketler")
    df_etiketler["etiketler"] = df_etiketler["etiketler"].fillna("Etiketsiz")

    # 4. Etiketlere göre groupby yap ve özet tablo (DataFrame) oluştur
    etiket_sayilari = (
        df_etiketler.groupby("etiketler")["numara"]
        .count()
        .sort_values(ascending=False)
    )

    ozet_df = etiket_sayilari.reset_index()
    ozet_df.columns = ["Etiket", "Issue Sayısı"]
    ozet_df["Oran (%)"] = (ozet_df["Issue Sayısı"] / len(df_temiz) * 100).round(1)

    # Grafik için en sık kullanılan ilk 10 etiketi al
    ilk_10 = etiket_sayilari.head(10)

    # 5. Matplotlib ile çubuk grafik çiz
    plt.figure(figsize=(10, 6))
    cubuklar = plt.bar(ilk_10.index, ilk_10.values, color="#3776AB")

    plt.title(
        f"python/cpython - Son {len(df_temiz)} Issue Etiket Dağılımı (İlk 10)",
        fontsize=13,
        fontweight="bold",
    )
    plt.xlabel("Etiketler", fontsize=11)
    plt.ylabel("Issue Sayısı", fontsize=11)
    plt.xticks(rotation=35, ha="right")
    plt.ylim(0, ilk_10.max() + 2)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    # Her çubuğun üstüne sayısal değerini yaz
    for cubuk in cubuklar:
        yukseklik = cubuk.get_height()
        plt.text(
            cubuk.get_x() + cubuk.get_width() / 2,
            yukseklik + 0.15,
            str(int(yukseklik)),
            ha="center",
            va="bottom",
            fontsize=10,
        )

    # Grafiğin sağ alt köşesine tarih ve proje filigranı ekle
    bugun = datetime.now().strftime("%d.%m.%Y")
    plt.figtext(
        0.99,
        0.01,
        f"genius-bot | python/cpython | {bugun}",
        ha="right",
        fontsize=8,
        color="gray",
        alpha=0.7,
    )

    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(dosya_yolu, dpi=150)
    plt.close()

    # Sonraki adımlar (LLM ve Bot) için Pandas özet bilgilerini döndür
    pandas_ozet = {
        "toplam_issue": len(df_temiz),
        "etiketli_issue": etiketli_sayisi,
        "etiketsiz_issue": etiketsiz_sayisi,
        "benzersiz_etiket": int(len(etiket_sayilari)),
        "en_sik_etiket": str(etiket_sayilari.index[0]),
        "en_sik_sayi": int(etiket_sayilari.iloc[0]),
        "ozet_tablo": ozet_df,
        "islenmis_issuelar": df_temiz.to_dict(orient="records"),
    }

    return dosya_yolu, pandas_ozet


# Dosya doğrudan çalıştırıldığında canlı veriyle test et
if __name__ == "__main__":
    from veri import issuelari_cek

    canli_issuelar = issuelari_cek()
    cikti, ozet = veriyi_isle_ve_grafik_olustur(canli_issuelar)

    print(
        f"Toplam işlenen issue: {ozet['toplam_issue']} "
        f"(Etiketli: {ozet['etiketli_issue']}, Etiketsiz: {ozet['etiketsiz_issue']})"
    )
    print(f"En sık etiket: {ozet['en_sik_etiket']} ({ozet['en_sik_sayi']} adet)\n")
    print("--- PANDAS GROUPBY ÖZET TABLOSU (İLK 10) ---")
    print(ozet["ozet_tablo"].head(10).to_string(index=False))
    print(f"\nGrafik başarıyla oluşturuldu: {cikti}")