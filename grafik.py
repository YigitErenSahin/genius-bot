import matplotlib
matplotlib.use("Agg")  # Pencere açmadan doğrudan PNG dosyasına çizim yap

import matplotlib.pyplot as plt
import pandas as pd


def grafik_olustur(issuelar, dosya_yolu="grafik.png"):
    """Issue listesini Pandas ile etiketlere göre gruplar ve çubuk grafik kaydeder."""
    if not issuelar:
        raise ValueError("Grafik çizmek için issue verisi boş olamaz.")

    # Canlı issue listesini Pandas DataFrame'e aktar
    df = pd.DataFrame(issuelar)

    # Bir issue'da birden fazla etiket olabileceği için her etiketi ayrı satıra aç
    df_etiketler = df.explode("etiketler")

    # Etiketi olmayan issue'ları "Etiketsiz" olarak doldur
    df_etiketler["etiketler"] = df_etiketler["etiketler"].fillna("Etiketsiz")

    # Etiketlere göre groupby yap, sayıları büyükten küçüğe sırala ve ilk 10'u al
    etiket_sayilari = (
        df_etiketler.groupby("etiketler")["numara"]
        .count()
        .sort_values(ascending=False)
        .head(10)
    )

    # Çubuk grafiği oluştur
    plt.figure(figsize=(10, 6))
    cubuklar = plt.bar(etiket_sayilari.index, etiket_sayilari.values, color="#3776AB")

    # Grafik başlığı ve eksen isimleri
    plt.title("python/cpython - Son 30 Issue Etiket Dağılımı (İlk 10)", fontsize=13, fontweight="bold")
    plt.xlabel("Etiketler", fontsize=11)
    plt.ylabel("Issue Sayısı", fontsize=11)

    # Uzun etiket isimlerinin üst üste binmemesi için x eksenini hafif eğ
    plt.xticks(rotation=35, ha="right")
    plt.ylim(0, etiket_sayilari.max() + 2)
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

    # Kenar boşluklarını düzenle, PNG olarak kaydet ve belleği temizle
    plt.tight_layout()
    plt.savefig(dosya_yolu, dpi=150)
    plt.close()

    return dosya_yolu


# Dosya doğrudan çalıştırıldığında veri.py'den canlı veri çekerek test et
if __name__ == "__main__":
    from veri import issuelari_cek

    canli_issuelar = issuelari_cek()
    cikti = grafik_olustur(canli_issuelar)
    print(f"Grafik başarıyla oluşturuldu: {cikti}")