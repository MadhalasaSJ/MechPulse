
# SQLite Data Dictionary

Database: iot_monitoring.db

## Table 1: devices

Stores registered device information and latest reported status.

| Column | Type | Description |
|---|---|---|
| device_id | TEXT | Primary key |
| status | TEXT | Reported device status |
| last_seen | TEXT | Last received timestamp |

## Table 2: readings

Stores incoming sensor measurements.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| device_id | TEXT | Device identifier |
| timestamp | TEXT | Reading timestamp |
| temperature | REAL | Temperature value |
| vibration | REAL | Vibration value |
| status | TEXT | Reported device status |

## Table 3: alerts

Stores threshold-based alerts.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| device_id | TEXT | Device identifier |
| timestamp | TEXT | Alert timestamp |
| alert_type | TEXT | Alert classification |
| temperature | REAL | Temperature at alert |
| vibration | REAL | Vibration at alert |

## Table 4: gateway_events

Stores gateway activity and rejected messages.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| timestamp | TEXT | Event timestamp |
| event_type | TEXT | Event classification |
| description | TEXT | Event details |

## Data Retention

Sensor readings, alerts and gateway events are persisted locally using SQLite.

Data remains available after application shutdown and restart.
