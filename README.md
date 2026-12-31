# Medipol Duyuru Botu

A Python bot that checks two Istanbul Medipol University announcement pages
and sends new posts to Telegram. It runs once a day on GitHub Actions, so no
computer has to stay on. Built with the help of AI tools.

**Tech:** Python, Requests, BeautifulSoup, Telegram Bot API, GitHub Actions

---

Istanbul Medipol Universitesi genel duyurular sayfasini ve Isletme ve Yonetim
Bilimleri Fakultesi duyurular sayfasini gunde bir kez kontrol edip yeni bir
duyuru cikinca Telegram'a mesaj gonderir.

Takip edilen kaynaklar:
- https://www.medipol.edu.tr/duyurular
- https://www.medipol.edu.tr/akademik/fakulteler/isletme-ve-yonetim-bilimleri-fakultesi/isletme-ve-yonetim-bilimleri-fakultesi

## Kurulum

1. Bagimliliklari kur:
   ```bash
   pip3 install -r requirements.txt
   ```

2. Telegram botu olustur:
   - Telegram'da **@BotFather**'a git, `/newbot` yaz, adini ver.
   - Sana bir **token** verecek (ornek: `123456789:AAExxxxxxx`). Bunu not al.
   - Botunla bir sohbet baslat (botun kullanici adina tikla, "Baslat" / `/start` gonder).
   - Chat ID'ni ogrenmek icin tarayicida su adrese git (BOT_TOKEN'i kendi tokenin ile degistir):
     `https://api.telegram.org/bot<BOT_TOKEN>/getUpdates`
     Donen JSON icinde `"chat":{"id": ...}` alanindaki sayi senin chat_id'in.

3. `config.example.json` dosyasini `config.json` olarak kopyala ve kendi
   token / chat_id degerlerini gir:
   ```bash
   cp config.example.json config.json
   ```

4. Ilk calistirma (mevcut duyurulari referans olarak kaydeder, bildirim
   GONDERMEZ — sadece baslangic durumunu olusturur):
   ```bash
   python3 medipol_bot.py
   ```

5. Sonraki calistirmalarda sadece yeni duyurular icin Telegram bildirimi
   gonderilir. `seen.json` dosyasi zaten gorulmus duyurularin listesini
   tutar; silinirse bir sonraki calismada tekrar "ilk calisma" moduna doner.

## Otomatik calisma (GitHub Actions)

Bot, bilgisayar kapaliyken de calismasi icin GitHub Actions uzerinde
zamanlanmis olarak calisiyor: https://github.com/babatutmz/medipol-duyuru-bot

- `.github/workflows/duyuru-bot.yml` gunde bir kez, 03:17 UTC'de
  (Turkiye saatiyle 06:17, `17 3 * * *`)
  GitHub'in kendi sunucularinda botu calistirir.
- Telegram token/chat_id, repodaki **Settings → Secrets and variables →
  Actions** altinda `TELEGRAM_BOT_TOKEN` ve `TELEGRAM_CHAT_ID` secret'lari
  olarak saklanir (repoya duz metin olarak yazilmaz).
- Her calisma sonunda gorulen duyurularin listesi (`seen.json`) otomatik
  olarak repoya commit'lenir, boylece durum calismalar arasinda korunur.
- Calisma gecmisini ve loglarini repo sayfasindaki **Actions** sekmesinden
  izleyebilirsin. Manuel tetiklemek icin Actions → Medipol Duyuru Botu →
  "Run workflow" ya da:
  ```bash
  gh workflow run duyuru-bot.yml
  ```

### Kontrol araligini degistirme

`.github/workflows/duyuru-bot.yml` icindeki `cron: "17 3 * * *"` satirini
degistirip (ornegin 6 saatte bir icin `17 */6 * * *`) commit + push et;
degisiklik bir sonraki calismada devreye girer.

Not: GitHub Actions cron zamanlamalari "en erken bu zamanda" calisir, yogun
saatlerde birkac dakika gecikme olabilir — kritik olmayan bildirimler icin
sorun degildir.

### Yerel/manuel calistirma (istege bagli)

Bilgisayarinda test etmek istersen `config.json` dosyasini olusturup
(`cp config.example.json config.json`, sonra token/chat_id gir) su komutu
calistirabilirsin:

```bash
python3 medipol_bot.py
```

`config.json` `.gitignore` icinde oldugu icin GitHub'a hic gonderilmez.

## Yeni bir fakulte/kaynak eklemek

`medipol_bot.py` icindeki `SOURCES` listesine `{"name": ..., "url": ...}`
seklinde yeni bir sozluk eklemek yeterli; sayfa ayni Drupal duyuru
sablonunu (`.announcements-title` / `.announcements-date-day` /
`.announcements-date-month`) kullaniyorsa otomatik calisir.
