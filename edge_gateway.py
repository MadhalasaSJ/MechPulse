
import json
import math
from datetime import datetime

import paho.mqtt.client as mqtt

from database.db import (
    initialize_db,
    save_reading,
    save_alert,
    save_event
)

BROKER = "localhost"
PORT = 1883
TOPIC = "edge/devices/+/telemetry"

TEMP_LIMIT = 80.0
VIBRATION_LIMIT = 4.5


def validate_data(data):
    required = [
        "device_id",
        "timestamp",
        "temperature",
        "vibration",
        "status"
    ]

    if not isinstance(data, dict):
        return False, "Payload must be a JSON object"

    for field in required:
        if field not in data:
            return False, f"Missing field: {field}"

    if not isinstance(data["device_id"], str) or not data["device_id"]:
        return False, "Invalid device ID"

    for field in ["temperature", "vibration"]:
        value = data[field]

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return False, f"Invalid {field} value"

        if not math.isfinite(value):
            return False, f"Non-finite {field} value"

    if data["status"] not in ["active", "inactive"]:
        return False, "Invalid device status"

    if not isinstance(data["timestamp"], str):
        return False, "Invalid timestamp"

    try:
        datetime.fromisoformat(
            data["timestamp"].replace("Z", "+00:00")
        )
    except ValueError:
        return False, "Invalid timestamp"

    return True, "Valid"


def process_data(data):
    alerts = []

    if data["temperature"] > TEMP_LIMIT:
        alerts.append("HIGH TEMPERATURE")

    if data["vibration"] > VIBRATION_LIMIT:
        alerts.append("HIGH VIBRATION")

    return alerts


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Edge Gateway connected to MQTT broker")

        client.subscribe(TOPIC, qos=1)

        print("Monitoring topic:", TOPIC)

        save_event(
            "CONNECTION",
            "Edge gateway connected to MQTT broker"
        )

    else:
        print("Connection failed:", reason_code)


def on_message(client, userdata, message):
    try:
        data = json.loads(message.payload.decode("utf-8"))

        valid, result = validate_data(data)

        if not valid:
            print("REJECTED:", result)
            save_event("INVALID_MESSAGE", result)
            return

        expected_device = message.topic.split("/")[2]

        if data["device_id"] != expected_device:
            print("REJECTED: Device ID does not match topic")
            save_event(
                "INVALID_MESSAGE",
                "Device ID does not match MQTT topic"
            )
            return

        # Store valid sensor readings
        save_reading(data)

        alerts = process_data(data)

        print("\nDevice:", data["device_id"])
        print("Temperature:", data["temperature"])
        print("Vibration:", data["vibration"])
        print("Validation:", result)

        if alerts:
            for alert in alerts:
                save_alert(data, alert)
                print("ALERT:", alert)
        else:
            print("Health check: NORMAL")

    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        print("REJECTED: Invalid message format:", error)

        save_event("INVALID_MESSAGE", str(error))

    except Exception as error:
        print("Gateway processing error:", error)


# Initialize database before starting gateway
initialize_db()

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="edge_gateway"
)

client.on_connect = on_connect
client.on_message = on_message

print("Starting Edge Gateway...")

try:
    client.connect(BROKER, PORT, 60)
    client.loop_forever()

except KeyboardInterrupt:
    print("\nEdge Gateway stopped.")

finally:
    client.disconnect()
    save_event("SHUTDOWN", "Edge gateway stopped")
    print("Gateway disconnected.")
