# Medipol Duyuru Botu

Istanbul Medipol Universitesi genel duyurular sayfasini ve Isletme ve Yonetim
Bilimleri Fakultesi duyurular sayfasini periyodik kontrol edip yeni bir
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

## Otomatik / periyodik calisma (macOS launchd)

`~/Library/LaunchAgents/com.aliyilmaz.medipolduyurubot.plist` dosyasi
hazirlandi; her 30 dakikada bir botu otomatik calistirir. Aktif etmek icin:

```bash
launchctl load ~/Library/LaunchAgents/com.aliyilmaz.medipolduyurubot.plist
```

Durdurmak icin:

```bash
launchctl unload ~/Library/LaunchAgents/com.aliyilmaz.medipolduyurubot.plist
```

Loglar:
- `bot.log` — botun kendi log kaydi (basari/hata detaylari)
- `launchd.out.log` / `launchd.err.log` — launchd ciktisi

## Kontrol araligini degistirme

`com.aliyilmaz.medipolduyurubot.plist` icindeki `StartInterval` degeri
saniye cinsindendir (1800 = 30 dakika). Degistirdikten sonra:

```bash
launchctl unload ~/Library/LaunchAgents/com.aliyilmaz.medipolduyurubot.plist
launchctl load ~/Library/LaunchAgents/com.aliyilmaz.medipolduyurubot.plist
```

## Yeni bir fakulte/kaynak eklemek

`medipol_bot.py` icindeki `SOURCES` listesine `{"name": ..., "url": ...}`
seklinde yeni bir sozluk eklemek yeterli; sayfa ayni Drupal duyuru
sablonunu (`.announcements-title` / `.announcements-date-day` /
`.announcements-date-month`) kullaniyorsa otomatik calisir.
