# Medipol Announcement Bot

**English** · [Türkçe](README.tr.md)

A Python bot that checks two Istanbul Medipol University announcement pages and sends new posts to Telegram.

## The problem

Checking the university's announcement pages by hand takes time, and it is easy to miss something. This bot checks them for me and sends a message only when there is a new announcement.

## How it works

1. GitHub Actions runs the bot once a day at 03:17 UTC (06:17 in Türkiye), so no computer has to stay on.
2. The bot reads the announcement pages and compares them with `seen.json`, the list of announcements it has already seen.
3. New announcements are sent to Telegram, and `seen.json` is updated in the repository.

Pages it checks:

- [General announcements](https://www.medipol.edu.tr/duyurular)
- [Faculty of Business and Management Sciences](https://www.medipol.edu.tr/akademik/fakulteler/isletme-ve-yonetim-bilimleri-fakultesi/isletme-ve-yonetim-bilimleri-fakultesi)

**Tech:** Python, Requests, BeautifulSoup, Telegram Bot API, GitHub Actions

Built with the help of AI tools.

## Setup

1. Install the packages:
   ```bash
   pip3 install -r requirements.txt
   ```
2. Create a bot with **@BotFather** on Telegram (`/newbot`) and note the token. Send `/start` to your bot.
3. Open `https://api.telegram.org/bot<BOT_TOKEN>/getUpdates` with your own token. The number in `"chat":{"id": ...}` is your chat ID.
4. Copy the example file and enter your token and chat ID:
   ```bash
   cp config.example.json config.json
   ```
5. Run the bot:
   ```bash
   python3 medipol_bot.py
   ```

If `seen.json` does not exist, the first run only saves the current announcements and sends no message.

## Run it on GitHub Actions

Add your values as `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` under **Settings → Secrets and variables → Actions**. Never write them in the code. `config.json` is in `.gitignore`, so it is not sent to GitHub.

To change how often it runs, edit the `cron: "17 3 * * *"` line in `.github/workflows/duyuru-bot.yml`. GitHub may start scheduled runs a little late.

## Add another page

Add a new `{"name": ..., "url": ...}` entry to the `SOURCES` list in `medipol_bot.py`. It works if the page uses the same announcement template.
