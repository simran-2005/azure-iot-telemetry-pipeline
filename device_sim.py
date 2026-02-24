import json
import random
import time
from datetime import datetime, timezone
import os

from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv



load_dotenv()



CONNECTION_STRING = os.getenv("IOTHUB_DEVICE_CONNECTION_STRING")


if not CONNECTION_STRING:
    raise ValueError("Missing IOTHUB_DEVICE_CONNECTION_STRING in .env")


DEVICE_ID = "sim-device-01"
CO_ALERT_THRESHOLD = 900  # ppm

#15 seconds => ~5,760 messages/day (below 8,000/day limit)
SEND_INTERVAL_SEC = 15



def build_payload() -> dict:
    temperature_c = round(random.uniform(18.0, 35.0), 2)
    humidity_pct = round(random.uniform(30.0, 85.0), 2)

    # Force occasional spikes so you actually see alert=true sometimes
    if random.random() < 0.15:
        co_ppm = round(random.uniform(950.0, 1400.0), 1)
    else:
        co_ppm = round(random.uniform(200.0, 850.0), 1)

    payload = {
        "deviceId": DEVICE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperature_c": temperature_c,
        "humidity_pct": humidity_pct,
        "co_ppm": co_ppm,
        "alert": co_ppm > CO_ALERT_THRESHOLD,
    }
    return payload



def main() -> None:
    if "PASTE_DEVICE_CONNECTION_STRING_HERE" in CONNECTION_STRING:
        raise ValueError("Paste your device connection string into CONNECTION_STRING first.")

    client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)
    print("Connected to IoT Hub. Sending telemetry... (Ctrl+C to stop)")

    try:
        while True:
            payload = build_payload()

            msg = Message(json.dumps(payload))
            msg.content_type = "application/json"
            msg.content_encoding = "utf-8"
            msg.custom_properties["messageType"] = "telemetry"

            client.send_message(msg)
            print("Sent:", payload)

            time.sleep(SEND_INTERVAL_SEC)

    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        client.shutdown()


if __name__ == "__main__":
    main()