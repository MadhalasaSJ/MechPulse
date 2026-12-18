
# MQTT Topic and Payload Specification

## Broker Configuration

- Broker: Mosquitto
- Host: localhost
- Port: 1883
- Protocol: MQTT
- QoS: 1

## Topic Structure

edge/devices/{device_id}/telemetry

Example:

edge/devices/device_001/telemetry

## Message Format

```json
{
  "device_id": "device_001",
  "timestamp": "2026-12-18T13:48:11.983504+00:00",
  "temperature": 70.09,
  "vibration": 0.76,
  "status": "active"
}
```

## Field Definitions

| Field | Data Type | Description |
|---|---|---|
| device_id | String | Unique device identifier |
| timestamp | ISO 8601 | Reading timestamp |
| temperature | Float | Temperature reading |
| vibration | Float | Vibration reading |
| status | String | Device-reported status |

## Subscription

The edge gateway subscribes to:

edge/devices/+/telemetry

The + wildcard allows the gateway to receive telemetry from multiple devices.

## Message Processing

- Validate JSON structure.
- Verify required fields.
- Validate sensor data types.
- Verify device ID against MQTT topic.
- Store valid readings.
- Record rejected messages as gateway events.
