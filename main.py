import time
import requests
import os
TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, json=payload)

def run():
    while True:
        send_message("🚨 BOT IBB đang chạy OK")
        time.sleep(300)

if __name__ == "__main__":
    run()
