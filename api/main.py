
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Query
from database.db import get_connection

app = FastAPI(
    title="Edge Gateway Observability API",
    description="IoT device health and gateway monitoring",
    version="1.1.0"
)

ONLINE_THRESHOLD = 15
STALE_THRESHOLD = 60


def calculate_device_health(last_seen, reported_status):
    if reported_status != "active":
        return "offline"

    try:
        last_seen_time = datetime.fromisoformat(
            last_seen.replace("Z", "+00:00")
        )

        elapsed = (
            datetime.now(timezone.utc) - last_seen_time
        ).total_seconds()

        if elapsed <= ONLINE_THRESHOLD:
            return "online"

        elif elapsed <= STALE_THRESHOLD:
            return "stale"

        return "offline"

    except (ValueError, TypeError, AttributeError):
        return "unknown"


@app.get("/")
def root():
    return {
        "message": "Edge Gateway Observability API",
        "status": "running"
    }


@app.get("/health")
def health():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")

        return {
            "api_status": "healthy",
            "database_status": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )


@app.get("/devices")
def get_devices():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT device_id, status, last_seen
            FROM devices
            ORDER BY device_id
        """).fetchall()

    return [
        {
            "device_id": row[0],
            "reported_status": row[1],
            "last_seen": row[2],
            "health_status": calculate_device_health(
                row[2], row[1]
            )
        }
        for row in rows
    ]


@app.get("/devices/health/summary")
def device_health_summary():
    devices = get_devices()

    summary = {
        "online": 0,
        "stale": 0,
        "offline": 0,
        "unknown": 0
    }

    for device in devices:
        summary[device["health_status"]] += 1

    return {
        "total_devices": len(devices),
        "health_summary": summary
    }


@app.get("/readings")
def get_readings(
    limit: int = Query(default=50, ge=1, le=1000)
):
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT id, device_id, timestamp,
                   temperature, vibration, status
            FROM readings
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [
        {
            "id": r[0],
            "device_id": r[1],
            "timestamp": r[2],
            "temperature": r[3],
            "vibration": r[4],
            "status": r[5]
        }
        for r in rows
    ]


@app.get("/alerts")
def get_alerts(
    limit: int = Query(default=50, ge=1, le=1000)
):
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT id, device_id, timestamp,
                   alert_type, temperature, vibration
            FROM alerts
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [
        {
            "id": r[0],
            "device_id": r[1],
            "timestamp": r[2],
            "alert_type": r[3],
            "temperature": r[4],
            "vibration": r[5]
        }
        for r in rows
    ]
