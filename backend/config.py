import os

TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")

FROM_WHATSAPP = os.getenv("FROM_WHATSAPP")
TO_WHATSAPP = os.getenv("TO_WHATSAPP")

CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.8))
ALERT_INTERVAL = int(os.getenv("ALERT_INTERVAL", 30))


def validate_config():
    missing = []
    for key in [
        "TWILIO_SID",
        "TWILIO_TOKEN",
        "FROM_WHATSAPP",
        "TO_WHATSAPP",
    ]:
        if not os.getenv(key):
            missing.append(key)

    if missing:
        raise RuntimeError(
            f"Missing environment variables: {', '.join(missing)}"
        )
