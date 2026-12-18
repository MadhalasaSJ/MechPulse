
# REST API Specification

## Base URL

http://127.0.0.1:8000

## 1. Root Endpoint

GET /

Purpose: Verify that the API is running.

Response:
```json
{
  "message": "Edge Gateway Observability API",
  "status": "running"
}
```

## 2. Gateway Health

GET /health

Purpose: Check API and database connectivity.

Response:
```json
{
  "api_status": "healthy",
  "database_status": "connected"
}
```

## 3. Device Information

GET /devices

Purpose: Retrieve registered devices and their calculated health status.

Response:
```json
[
  {
    "device_id": "device_001",
    "reported_status": "active",
    "last_seen": "2026-12-18T13:48:11+00:00",
    "health_status": "online"
  }
]
```

Possible health statuses:
- online
- stale
- offline
- unknown

## 4. Device Health Summary

GET /devices/health/summary

Purpose: Retrieve device health statistics.

Response:
```json
{
  "total_devices": 1,
  "health_summary": {
    "online": 1,
    "stale": 0,
    "offline": 0,
    "unknown": 0
  }
}
```

## 5. Sensor Readings

GET /readings

Optional query parameter:
- limit: Number of records (1–1000, default 50).

Purpose: Retrieve historical sensor readings.

## 6. Alerts

GET /alerts

Optional query parameter:
- limit: Number of records (1–1000, default 50).

Purpose: Retrieve recorded threshold alerts.

## Response Codes

| Code | Meaning |
|---|---|
| 200 | Successful request |
| 422 | Invalid query parameters |
| 503 | Database unavailable |
