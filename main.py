import logging
import os
import sys
import time

import requests

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

REQUEST_TIMEOUT = 10  # seconds (connect and read)
HEARTBEAT_INTERVAL = 300  # seconds

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("bot")


def _redact(text):
    # requests puts the full URL, bot token included, in its error messages.
    return str(text).replace(TOKEN, "***") if TOKEN else str(text)


def send_message(text):
    """Send a Telegram message. Returns True on success, False on failure."""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    try:
        response = requests.post(url, json=payload, timeout=REQUEST_TIMEOUT)
    except requests.RequestException as exc:
        log.error("Telegram request failed: %s", _redact(exc))
        return False

    try:
        data = response.json()
    except ValueError:
        data = {}

    if not response.ok or not data.get("ok"):
        description = data.get("description") or response.text[:200]
        log.error("Telegram API error %s: %s", response.status_code, _redact(description))
        return False

    return True


def run():
    while True:
        send_message("🚨 BOT IBB đang chạy OK")
        time.sleep(HEARTBEAT_INTERVAL)


if __name__ == "__main__":
    missing = [name for name, value in (("TOKEN", TOKEN), ("CHAT_ID", CHAT_ID)) if not value]
    if missing:
        log.error("Missing environment variable(s): %s", ", ".join(missing))
        sys.exit(1)
    try:
        run()
    except KeyboardInterrupt:
        log.info("Stopped")
