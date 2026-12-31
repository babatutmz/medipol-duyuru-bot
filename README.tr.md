# Medipol Duyuru Botu

[English](README.md) · **Türkçe**

İstanbul Medipol Üniversitesi'nin iki duyuru sayfasını kontrol edip yeni duyuruları Telegram'dan gönderen bir Python botu.

## Sorun

Üniversitenin duyuru sayfalarını elle takip etmek zaman alıyor ve bir duyuruyu kaçırmak kolay. Bu bot sayfaları benim yerime kontrol ediyor, sadece yeni bir duyuru olduğunda mesaj gönderiyor.

## Nasıl çalışıyor?

1. GitHub Actions botu günde bir kez, 03:17 UTC'de (Türkiye saatiyle 06:17) çalıştırır. Bilgisayarın açık kalması gerekmez.
2. Bot duyuru sayfalarını okur ve daha önce gördüğü duyuruların listesi olan `seen.json` ile karşılaştırır.
3. Yeni duyuruları Telegram'dan gönderir ve repodaki `seen.json` dosyasını günceller.

Takip edilen sayfalar:

- [Genel duyurular](https://www.medipol.edu.tr/duyurular)
- [İşletme ve Yönetim Bilimleri Fakültesi](https://www.medipol.edu.tr/akademik/fakulteler/isletme-ve-yonetim-bilimleri-fakultesi/isletme-ve-yonetim-bilimleri-fakultesi)

**Teknolojiler:** Python, Requests, BeautifulSoup, Telegram Bot API, GitHub Actions

Yapay zekâ araçlarının yardımıyla geliştirildi.

## Kurulum

1. Paketleri kur:
   ```bash
   pip3 install -r requirements.txt
   ```
2. Telegram'da **@BotFather** ile bir bot oluştur (`/newbot`) ve verdiği token'ı not al. Botuna `/start` gönder.
3. `https://api.telegram.org/bot<BOT_TOKEN>/getUpdates` adresini kendi token'ınla aç. `"chat":{"id": ...}` içindeki sayı senin chat ID'n.
4. Örnek dosyayı kopyala, token ve chat ID'ni gir:
   ```bash
   cp config.example.json config.json
   ```
5. Botu çalıştır:
   ```bash
   python3 medipol_bot.py
   ```

`seen.json` yoksa ilk çalıştırma sadece mevcut duyuruları kaydeder, mesaj göndermez.

## GitHub Actions'ta çalıştırma

Değerlerini **Settings → Secrets and variables → Actions** altında `TELEGRAM_BOT_TOKEN` ve `TELEGRAM_CHAT_ID` adlarıyla ekle. Bunları asla koda yazma. `config.json` dosyası `.gitignore` içinde olduğu için GitHub'a gönderilmez.

Çalışma sıklığını değiştirmek için `.github/workflows/duyuru-bot.yml` içindeki `cron: "17 3 * * *"` satırını düzenle. GitHub zamanlanmış çalışmaları biraz geç başlatabilir.

## Yeni sayfa ekleme

`medipol_bot.py` içindeki `SOURCES` listesine yeni bir `{"name": ..., "url": ...}` satırı ekle. Sayfa aynı duyuru şablonunu kullanıyorsa çalışır.
