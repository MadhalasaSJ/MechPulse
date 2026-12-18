
# Edge Gateway Observability and Device Health Dashboard

## System Architecture

```mermaid
flowchart TD
    A[IoT Device Simulator]
    B[Temperature and Vibration Data]
    C[Mosquitto MQTT Broker]
    D[Python Edge Gateway]
    E[JSON Validation]
    F[Rule-Based Threshold Monitoring]
    G[SQLite Database]
    H[FastAPI REST Backend]
    I[Gradio Dashboard]

    A --> B
    B -->|MQTT Publish| C
    C -->|MQTT Subscribe| D
    D --> E
    E -->|Valid Data| F
    E -->|Invalid Data| G
    F --> G
    G --> H
    H --> I
```

## Architecture Components

| Component | Responsibility |
|---|---|
| Device Simulator | Generates synthetic sensor readings |
| Mosquitto | Handles MQTT messaging |
| Edge Gateway | Receives and processes messages |
| JSON Validator | Validates incoming payloads |
| Threshold Monitoring | Identifies abnormal readings |
| SQLite | Stores readings, alerts and events |
| FastAPI | Exposes monitoring REST endpoints |
| Gradio | Displays device health and sensor data |

## Data Flow

1. The simulator generates temperature and vibration readings.
2. Sensor readings are published using MQTT.
3. Mosquitto distributes messages to the edge gateway.
4. The gateway validates and processes incoming messages.
5. Valid readings and alerts are stored in SQLite.
6. FastAPI retrieves stored information.
7. Gradio presents device health, historical readings and alerts.