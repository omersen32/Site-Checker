import hashlib
import time
from datetime import datetime
import requests

# === AYARLAR ===
TARGET_URL = "https://github.com/omersen32"  # Takip etmek istediğin URL
CHECK_INTERVAL = 300  # Saniye cinsinden kontrol aralığı (300 saniye = 5 dakika)

# Sitelere bot olmadığımızı göstermek için standart bir User-Agent ekliyoruz
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}

def get_site_hash(url):
    """Sitenin HTML içeriğini çeker ve SHA256 özetini (hash) döner."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()  # 404 veya 500 hatalarında istisna fırlatır

        # Sitedeki dinamik içeriklerden (reklam, saat vb.) etkilenmemek için
        # metin içeriğini temizleyip hash alabilirsin.
        content = response.text.encode("utf-8")
        return hashlib.sha256(content).hexdigest()

    except requests.RequestException as e:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Bağlantı hatası: {e}")
        return None


def monitor_website():
    print(f"🔍 Site takibi başlatıldı: {TARGET_URL}")
    print(f"⏱️ Kontrol aralığı: {CHECK_INTERVAL / 60} dakika\n")

    # İlk kontrol - Başlangıç değerini alıyoruz
    last_hash = get_site_hash(TARGET_URL)

    if not last_hash:
        print(
            "Bağlantı başarısız oldu.URL yi ya da İnternet bağlantısını kontrol edin."
        )
        return

    print("Başlangıç durumu kaydedildi. İzleme aktif\n")

    while True:
        try:
            time.sleep(CHECK_INTERVAL)
            current_hash = get_site_hash(TARGET_URL)

            if current_hash is None:
                continue

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Hash karşılaştırması
            if current_hash != last_hash:
                print(
                    f"🚨 [{current_time}] UYARI: Site güncellendi! ({TARGET_URL})"
                )
                last_hash = current_hash

                # BURAYA BİLDİRİM KODU EKLEYEBİLİRSİN
                # Örn: Telegram mesajı gönderme, e-posta atma veya sesli uyarı.
            else:
                print(f"ℹ️ [{current_time}] Değişiklik yok.")

        except KeyboardInterrupt:
            print("\nTakip kullanıcı tarafından durduruldu.")
            break


if __name__ == "__main__":
    monitor_website()