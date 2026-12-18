
import json
import time
import random
from datetime import datetime, timezone

import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
DEVICE_ID = "device_001"

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=DEVICE_ID
)

client.connect(BROKER, PORT, 60)
client.loop_start()

try:
    while True:
        data = {
            "device_id": DEVICE_ID,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "temperature": round(random.uniform(25, 85), 2),
            "vibration": round(random.uniform(0.1, 5.0), 2),
            "status": "active"
        }

        topic = f"edge/devices/{DEVICE_ID}/telemetry"

        client.publish(topic, json.dumps(data), qos=1)

        print("Published:", data)

        time.sleep(5)

except KeyboardInterrupt:
    print("Simulator stopped.")

finally:
    client.loop_stop()
    client.disconnect()
