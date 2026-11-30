import os

import requests
from dotenv import load_dotenv

load_dotenv()

bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
chat_id = os.getenv("TELEGRAM_CHAT_ID")

if not bot_token:
    raise RuntimeError("TELEGRAM_BOT_TOKEN must be set in the environment.")
if not chat_id:
    raise RuntimeError("TELEGRAM_CHAT_ID must be set in the environment.")

response = requests.post(
    f"https://api.telegram.org/bot{bot_token}/sendMessage",
    data={"chat_id": chat_id, "text": "Hello Dina"},
    timeout=15,
)
response.raise_for_status()
