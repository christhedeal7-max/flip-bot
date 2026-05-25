import os
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

message = """
🔥 Rhein-Main Flip Bot aktiv

Suche läuft jetzt nach:
- Wohnungen unter 120k
- Rhein-Main +20 km
- Flip-Potenzial
"""

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

payload = {
    "chat_id": CHAT_ID,
    "text": message
}

requests.post(url, data=payload)

print("Nachricht gesendet.")
