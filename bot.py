
import os
import requests

BOT_TOKEN = os.getenv("TG_BOT_TOKEN")
CHANNEL = "@viralworldF"

def send_message(text):
    if not BOT_TOKEN:
        raise RuntimeError("Не задан TG_BOT_TOKEN")

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": CHANNEL,
            "text": text
        },
        timeout=30
    )
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    send_message(
        "Viral Hunter запущен! Система готовится к работе."
    )
    print("Сообщение отправлено!")
