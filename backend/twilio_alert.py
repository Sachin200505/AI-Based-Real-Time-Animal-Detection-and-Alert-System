from twilio.rest import Client
import time
from config import FROM_WHATSAPP, TO_WHATSAPP
import os
account_sid = os.getenv("TWILIO_SID")
auth_token = os.getenv("TWILIO_TOKEN")

client = Client(account_sid, auth_token)
last_sent = {}

def send_alert(animal, confidence, status):
    now = time.time()

    if animal in last_sent and now - last_sent[animal] < 30:
        return

    message = client.messages.create(
        from_=FROM_WHATSAPP,
        to=TO_WHATSAPP,
        body=f"""⚠️ Animal Detected
Animal: {animal}
Confidence: {confidence:.2f}
Status: {status}
"""
    )

    last_sent[animal] = now
    print("Alert sent:", message.sid)
