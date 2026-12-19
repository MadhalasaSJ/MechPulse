
import sqlite3
import csv
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "iot_monitoring.db"
EXPORT_DIR = BASE_DIR / "exports"

EXPORT_DIR.mkdir(exist_ok=True)

def export_csv(connection, table_name, output_file):
    cursor = connection.cursor()
    cursor.execute(f"SELECT * FROM {table_name}")

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)

    print(f"Exported {len(rows)} records to {output_file.name}")


def export_json(connection, table_name, output_file):
    cursor = connection.cursor()
    cursor.execute(f"SELECT * FROM {table_name}")

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    data = [dict(zip(columns, row)) for row in rows]

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, default=str)

    print(f"Exported {len(rows)} records to {output_file.name}")


def main():
    if not DB_PATH.exists():
        print(f"Database not found: {DB_PATH}")
        return

    connection = sqlite3.connect(DB_PATH)

    try:
        export_csv(
            connection,
            "readings",
            EXPORT_DIR / "sample_readings.csv"
        )

        export_json(
            connection,
            "alerts",
            EXPORT_DIR / "sample_alerts.json"
        )

        export_json(
            connection,
            "gateway_events",
            EXPORT_DIR / "sample_gateway_events.json"
        )

        print("\nAll exports completed successfully.")

    finally:
        connection.close()


if __name__ == "__main__":
    main()
