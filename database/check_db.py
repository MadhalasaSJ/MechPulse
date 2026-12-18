
from database.db import get_connection

with get_connection() as conn:
    cursor = conn.cursor()

    tables = ["devices", "readings", "alerts", "gateway_events"]

    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{table}: {count} records")

    print("\nLatest sensor readings:")

    cursor.execute("""
        SELECT device_id, timestamp, temperature, vibration
        FROM readings
        ORDER BY id DESC
        LIMIT 5
    """)

    for row in cursor.fetchall():
        print(row)

    print("\nLatest alerts:")

    cursor.execute("""
        SELECT device_id, alert_type, temperature, vibration
        FROM alerts
        ORDER BY id DESC
        LIMIT 5
    """)

    for row in cursor.fetchall():
        print(row)
