
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "iot_monitoring.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_db():
    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS devices (
                device_id TEXT PRIMARY KEY,
                status TEXT,
                last_seen TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT,
                timestamp TEXT,
                temperature REAL,
                vibration REAL,
                status TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT,
                timestamp TEXT,
                alert_type TEXT,
                temperature REAL,
                vibration REAL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS gateway_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                event_type TEXT,
                description TEXT
            )
        """)

    print("SQLite database initialized.")


def save_reading(data):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO readings
            (device_id, timestamp, temperature, vibration, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            data["device_id"],
            data["timestamp"],
            data["temperature"],
            data["vibration"],
            data["status"]
        ))

        conn.execute("""
            INSERT INTO devices (device_id, status, last_seen)
            VALUES (?, ?, ?)
            ON CONFLICT(device_id) DO UPDATE SET
                status = excluded.status,
                last_seen = excluded.last_seen
        """, (
            data["device_id"],
            data["status"],
            data["timestamp"]
        ))


def save_alert(data, alert_type):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO alerts
            (device_id, timestamp, alert_type, temperature, vibration)
            VALUES (?, ?, ?, ?, ?)
        """, (
            data["device_id"],
            data["timestamp"],
            alert_type,
            data["temperature"],
            data["vibration"]
        ))


def save_event(event_type, description):
    from datetime import datetime, timezone

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO gateway_events
            (timestamp, event_type, description)
            VALUES (?, ?, ?)
        """, (
            datetime.now(timezone.utc).isoformat(),
            event_type,
            description
        ))


if __name__ == "__main__":
    initialize_db()
