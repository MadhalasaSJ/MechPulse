
import json
import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "edge/devices/+/telemetry"


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to MQTT Broker!")
        client.subscribe(TOPIC, qos=1)
        print(f"Subscribed to: {TOPIC}")
    else:
        print("Connection failed:", reason_code)


def on_message(client, userdata, message):
    try:
        data = json.loads(message.payload.decode())

        print("\nReceived Sensor Data")
        print("--------------------")
        print("Topic:", message.topic)
        print("Device:", data["device_id"])
        print("Temperature:", data["temperature"], "°C")
        print("Vibration:", data["vibration"])
        print("Status:", data["status"])

    except (json.JSONDecodeError, KeyError) as error:
        print("Invalid message:", error)


client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id="edge_gateway_subscriber"
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

print("Waiting for device messages...")

client.loop_forever()
