# Edge Gateway Observability and Device Health Dashboard

A simulation-based IoT edge monitoring system that collects sensor telemetry through MQTT, processes device data at the edge, monitors device connectivity, detects abnormal sensor readings and provides operational insights through an interactive dashboard.

## Features

- Multi-device IoT telemetry simulation
- Local Mosquitto MQTT broker
- Python-based edge gateway
- JSON payload validation and error handling
- Temperature and vibration threshold monitoring
- SQLite-based persistent data storage
- Device online, stale and offline detection
- Automatic device recovery monitoring
- FastAPI REST endpoints
- Interactive Gradio dashboard
- Temperature and vibration visualization
- Gateway event logging
- Fault injection and recovery testing

## System Architecture

```mermaid
flowchart TD
    A["IoT Device Simulator"]
    B["Temperature and Vibration Data"]
    C["Mosquitto MQTT Broker"]
    D["Python Edge Gateway"]
    E["JSON Validation"]
    F["Threshold Monitoring"]
    G["SQLite Database"]
    H["FastAPI REST Backend"]
    I["Gradio Dashboard"]

    A --> B
    B -->|"MQTT Publish"| C
    C -->|"MQTT Subscribe"| D
    D --> E
    E -->|"Valid Data"| F
    E -->|"Rejected Payloads"| G
    F --> G
    G --> H
    H --> I
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Mosquitto | MQTT message broker |
| Paho MQTT | Device communication |
| SQLite | Local data persistence |
| FastAPI | REST API development |
| Gradio | Interactive dashboard |
| Plotly | Sensor data visualization |
| Pandas | Data handling |
| Pytest | Testing framework |

## Project Structure

```text
MechPulse/
├── api/
│   └── main.py
├── assets/
│   ├── dashboard_overview.png
│   ├── temperature_monitoring.png
│   ├── vibration_monitoring.png
│   ├── alerts.png
│   ├── device_stale.png
│   ├── gateway_event_logs.png
│   └── device_offline.png
├── exports/
│   ├── sample_readings.csv
│   ├── sample_alerts.json
│   └── sample_gateway_events.json
├── dashboard/
│   └── app.py
├── database/
│   ├── db.py
│   ├── check_db.py
│   └── iot_monitoring.db
├── docs/
│   ├── architecture.md
│   ├── mqtt_specification.md
│   ├── api_specification.md
│   ├── data_dictionary.md
│   └── fault_injection_report.md
├── simulator.py
├── mqtt_subscriber.py
├── edge_gateway.py
├── export_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Mosquitto MQTT Broker
- Git
- Windows, Linux or macOS

### 1. Clone the Repository

```bash
git clone https://github.com/MadhalasaSJ/MechPulse.git
cd MechPulse
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Mosquitto

Install Mosquitto separately if it is not already installed.

Start the broker and verify that it is listening on port 1883.

The project uses the local MQTT broker at:

```text
localhost:1883
```

## Running the Project

Run each component in a separate terminal with the virtual environment activated.

**Terminal 1: Start the IoT Device Simulator**

```bash
python simulator.py
```

**Terminal 2: Start the Edge Gateway**

```bash
python edge_gateway.py
```

**Terminal 3: Start the FastAPI Backend**

```bash
uvicorn api.main:app --reload
```

**Terminal 4: Start the Gradio Dashboard**

```bash
python dashboard/app.py
```

## Application Access

| Component | URL |
|---|---|
| Gradio Dashboard | http://127.0.0.1:7860 |
| FastAPI Backend | http://127.0.0.1:8000 |
| Swagger API Documentation | http://127.0.0.1:8000/docs |
| Device Health | http://127.0.0.1:8000/devices |
| Health Summary | http://127.0.0.1:8000/devices/health/summary |
| Sensor Readings | http://127.0.0.1:8000/readings |
| Alerts | http://127.0.0.1:8000/alerts |

## Dashboard Screenshots

### 1. Device Health Dashboard

![Device Health Dashboard](assets/dashboard_overview.png)

### 2. Temperature Monitoring

![Temperature Monitoring](assets/temperature_monitoring.png)

### 3. Vibration Monitoring

![Vibration Monitoring](assets/vibration_monitoring.png)

### 4. Alert Monitoring

![Alert Monitoring](assets/alerts.png)

### 5. Stale Device Detection

![Stale Device](assets/device_stale.png)

### 6. Offline Device Detection

![Offline Device](assets/device_offline.png)

## 7. Gateway Event Logs

The gateway records connection events, shutdown events and invalid MQTT messages in SQLite. The following screenshot shows the recorded gateway events during testing.

![Gateway Event Logs](assets/gateway_event_logs.png)

## Fault Injection and Testing

The implementation was verified using simulated device failures and invalid MQTT messages.

| Test Scenario | Expected Behaviour | Result |
|---|---|---|
| Device disconnection | Device transitions to stale/offline | Passed |
| Stale device detection | Identify missing telemetry | Passed |
| Malformed JSON | Reject invalid payload | Passed |
| Missing required fields | Reject incomplete payload | Passed |
| Device recovery | Restore online status | Passed |
| SQLite persistence | Retain readings and events | Passed |
| MQTT broker disconnection | Gateway reconnects after broker restart | Pending |
| Invalid JSON | Payload rejected and logged | Passed |

### Database Verification

During the recorded test session, the database contained:

| Table | Records |
|---|---:|
| Devices | 1 |
| Sensor Readings | 322 |
| Alerts | 50 |
| Gateway Events | 6 |

These are observed test-session counts and not fixed limits.

## Data Exports

The project supports exporting persisted SQLite records for further analysis. 
Exported record counts may differ from the database verification snapshot because exports are generated from the current database state.

| Export File | Description |
|---|---|
| sample_readings.csv | Historical temperature and vibration readings |
| sample_alerts.json | Recorded sensor threshold alerts |
| sample_gateway_events.json | Gateway connection and validation events |

Run `python export_data.py` to regenerate the exports.

## Project Documentation

Detailed technical documentation is available in the `docs/` directory:

- System architecture
- MQTT topic and payload specification
- REST API specification
- SQLite data dictionary
- Fault injection and testing report

## Project Scope

This project follows a zero-cost, simulation-first implementation approach.

It uses synthetic sensor readings and local infrastructure without requiring physical IoT hardware, paid cloud services or external hosting.

The current implementation uses rule-based threshold monitoring and timestamp-based device health classification.
