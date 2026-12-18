
import requests
import gradio as gr
import pandas as pd
import plotly.express as px

API_BASE = "http://127.0.0.1:8000"


def fetch_data():
    devices = requests.get(
        f"{API_BASE}/devices", timeout=5
    ).json()

    summary = requests.get(
        f"{API_BASE}/devices/health/summary", timeout=5
    ).json()

    readings = requests.get(
        f"{API_BASE}/readings?limit=100", timeout=5
    ).json()

    alerts = requests.get(
        f"{API_BASE}/alerts?limit=20", timeout=5
    ).json()

    return devices, summary, readings, alerts


def refresh_dashboard():
    try:
        devices, summary, readings, alerts = fetch_data()

        health = summary["health_summary"]

        overview = f"""
# Edge Gateway Observability Dashboard

| Metric | Count |
|---|---:|
| Total Devices | {summary['total_devices']} |
| Online | {health['online']} |
| Stale | {health['stale']} |
| Offline | {health['offline']} |
| Total Alerts Displayed | {len(alerts)} |
"""

        device_df = pd.DataFrame(devices)

        readings_df = pd.DataFrame(readings)

        alerts_df = pd.DataFrame(alerts)

        if not readings_df.empty:
            readings_df["timestamp"] = pd.to_datetime(
                readings_df["timestamp"]
            )
            readings_df = readings_df.sort_values("timestamp")

            temperature_fig = px.line(
                readings_df,
                x="timestamp",
                y="temperature",
                color="device_id",
                title="Temperature Monitoring",
                markers=True
            )

            temperature_fig.update_layout(
                xaxis_title="Time",
                yaxis_title="Temperature (°C)"
            )

            vibration_fig = px.line(
                readings_df,
                x="timestamp",
                y="vibration",
                color="device_id",
                title="Vibration Monitoring",
                markers=True
            )

            vibration_fig.update_layout(
                xaxis_title="Time",
                yaxis_title="Vibration"
            )

        else:
            temperature_fig = px.line(
                title="No temperature readings available"
            )

            vibration_fig = px.line(
                title="No vibration readings available"
            )

        return (
            overview,
            device_df,
            readings_df,
            alerts_df,
            temperature_fig,
            vibration_fig
        )

    except Exception as error:
        message = f"Dashboard error: {error}"

        return (
            message,
            pd.DataFrame(),
            pd.DataFrame(),
            pd.DataFrame(),
            px.line(title="Data unavailable"),
            px.line(title="Data unavailable")
        )


with gr.Blocks(title="Edge Gateway Observability") as demo:

    gr.Markdown(
        "# Edge Gateway Observability and Device Health Dashboard"
    )

    gr.Markdown(
        "Real-time IoT monitoring through MQTT, FastAPI and SQLite."
    )

    refresh_button = gr.Button(
        "Refresh Dashboard",
        variant="primary"
    )

    overview = gr.Markdown()

    with gr.Tab("Device Health"):
        device_table = gr.Dataframe(
            label="Registered Devices",
            interactive=False
        )

    with gr.Tab("Sensor Readings"):
        readings_table = gr.Dataframe(
            label="Recent Sensor Readings",
            interactive=False
        )

        temperature_chart = gr.Plot(
            label="Temperature"
        )

        vibration_chart = gr.Plot(
            label="Vibration"
        )

    with gr.Tab("Alerts"):
        alerts_table = gr.Dataframe(
            label="Recent Alerts",
            interactive=False
        )

    outputs = [
        overview,
        device_table,
        readings_table,
        alerts_table,
        temperature_chart,
        vibration_chart
    ]

    refresh_button.click(
        fn=refresh_dashboard,
        inputs=[],
        outputs=outputs
    )

    demo.load(
        fn=refresh_dashboard,
        inputs=[],
        outputs=outputs
    )


if __name__ == "__main__":
    demo.launch()
