#!/usr/bin/env python3
"""Istanbul Medipol Universitesi duyuru takip botu.

Genel universite duyurulari ve Isletme ve Yonetim Bilimleri Fakultesi
duyurularini periyodik olarak kontrol eder, daha once gorulmemis yeni bir
duyuru bulursa Telegram uzerinden bildirim gonderir.
"""

import json
import logging
import os
import sys
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
STATE_PATH = BASE_DIR / "seen.json"
LOG_PATH = BASE_DIR / "bot.log"

SOURCES = [
    {
        "name": "Genel Duyurular",
        "url": "https://www.medipol.edu.tr/duyurular",
    },
    {
        "name": "Isletme ve Yonetim Bilimleri Fakultesi",
        "url": (
            "https://www.medipol.edu.tr/akademik/fakulteler/"
            "isletme-ve-yonetim-bilimleri-fakultesi/"
            "isletme-ve-yonetim-bilimleri-fakultesi"
        ),
    },
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_PATH, encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
log = logging.getLogger("medipol_bot")


def load_config():
    env_token = os.environ.get("TELEGRAM_BOT_TOKEN")
    env_chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if env_token and env_chat_id:
        return {"telegram_bot_token": env_token, "telegram_chat_id": env_chat_id}

    if not CONFIG_PATH.exists():
        log.error(
            "config.json bulunamadi ve TELEGRAM_BOT_TOKEN/TELEGRAM_CHAT_ID "
            "ortam degiskenleri de tanimli degil. config.example.json "
            "dosyasini config.json olarak kopyalayip token/chat_id gir."
        )
        sys.exit(1)
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def load_state():
    if STATE_PATH.exists():
        with open(STATE_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_state(state):
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def fetch_announcements(source):
    resp = requests.get(source["url"], headers=HEADERS, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")

    items = []
    for title_el in soup.select(".announcements-title"):
        container = title_el.parent
        link_el = container.select_one("a[href]") if container else None
        if link_el is None:
            continue
        href = urljoin(source["url"], link_el["href"])
        title = title_el.get_text(strip=True)

        day_el = container.select_one(".announcements-date-day")
        month_el = container.select_one(".announcements-date-month")
        day = day_el.get_text(strip=True) if day_el else ""
        month = month_el.get_text(strip=True) if month_el else ""

        items.append({"id": href, "title": title, "date": f"{day} {month}".strip(), "url": href})
    return items


def send_telegram_message(config, text):
    token = config["telegram_bot_token"]
    chat_id = config["telegram_chat_id"]
    api_url = f"https://api.telegram.org/bot{token}/sendMessage"
    resp = requests.post(
        api_url,
        data={
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "HTML",
            "disable_web_page_preview": False,
        },
        timeout=20,
    )
    if not resp.ok:
        log.error("Telegram gonderimi basarisiz: %s - %s", resp.status_code, resp.text)
    else:
        log.info("Telegram bildirimi gonderildi.")


def format_message(source_name, item):
    return (
        f"📢 <b>{source_name}</b>\n"
        f"{item['title']}\n"
        f"🗓 {item['date']}\n"
        f"{item['url']}"
    )


def main():
    config = load_config()
    state = load_state()
    state_changed = False

    for source in SOURCES:
        key = source["url"]
        seen_ids = set(state.get(key, []))
        first_run = key not in state

        try:
            items = fetch_announcements(source)
        except Exception:
            log.exception("Kaynak cekilemedi: %s", source["name"])
            continue

        if not items:
            log.warning("%s icin hic duyuru bulunamadi (sayfa yapisi degismis olabilir).", source["name"])
            continue

        new_items = [it for it in items if it["id"] not in seen_ids]

        if first_run:
            log.info(
                "%s ilk calisma: %d mevcut duyuru referans olarak kaydediliyor, bildirim gonderilmiyor.",
                source["name"],
                len(items),
            )
        else:
            for item in reversed(new_items):
                send_telegram_message(config, format_message(source["name"], item))
            if new_items:
                log.info("%s icin %d yeni duyuru bulundu.", source["name"], len(new_items))
            else:
                log.info("%s icin yeni duyuru yok.", source["name"])

        merged_ids = {it["id"] for it in items} | seen_ids
        if merged_ids != seen_ids:
            state[key] = sorted(merged_ids)
            state_changed = True
        else:
            state[key] = sorted(seen_ids)

    if state_changed:
        save_state(state)


if __name__ == "__main__":
    main()
