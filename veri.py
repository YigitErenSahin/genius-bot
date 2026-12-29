import os
import requests
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri yükle
load_dotenv()


def issuelari_cek(depo="python/cpython", adet=30):
    """GitHub REST API'den son açılan issue'ları (PR hariç) canlı olarak çeker."""
    url = f"https://api.github.com/repos/{depo}/issues"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "genius-bot",
    }

    # .env içinde GITHUB_TOKEN varsa isteğe ekle (zorunlu değil)
    github_token = os.getenv("GITHUB_TOKEN")
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"

    issuelar = []
    sayfa = 1

    # İstenen sayıya ulaşana kadar sayfa sayfa veri çek
    while len(issuelar) < adet and sayfa <= 5:
        parametreler = {
            "state": "open",      # sadece açık issue'lar
            "sort": "created",    # açılma tarihine göre
            "direction": "desc",  # en yeniden eskiye
            "per_page": 100,      # PR'lar elenecek, o yüzden fazla çek
            "page": sayfa,
        }
        yanit = requests.get(url, headers=headers, params=parametreler, timeout=15)
        yanit.raise_for_status()  # HTTP hatasında programı durdur
        veriler = yanit.json()

        if not veriler:
            break

        for madde in veriler:
            # Pull request'ler de bu adresten gelir, onları atla
            if "pull_request" in madde:
                continue

            issuelar.append({
                "numara": madde.get("number"),
                "baslik": madde.get("title", ""),
                "aciklama": (madde.get("body") or "").strip(),
                "etiketler": [etiket["name"] for etiket in madde.get("labels", [])],
                "tarih": madde.get("created_at", ""),
                "url": madde.get("html_url", ""),
            })

            if len(issuelar) == adet:
                break

        sayfa += 1

    return issuelar


if __name__ == "__main__":
    sonuc = issuelari_cek()
    print(f"Toplam çekilen gerçek issue sayısı (PR hariç): {len(sonuc)}\n")

    for i, issue in enumerate(sonuc[:5], start=1):
        etiketler = ", ".join(issue["etiketler"]) or "Etiketsiz"
        print(f"{i}. #{issue['numara']} - {issue['baslik']}")
        print(f"   Etiketler: {etiketler}")
        print(f"   Tarih: {issue['tarih']}\n")
