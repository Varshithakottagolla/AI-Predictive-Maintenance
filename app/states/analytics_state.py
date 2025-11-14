import reflex as rx
import csv
from io import StringIO
from app.states.base_state import BaseState


class AnalyticsState(rx.State):
    """State for the analytics page."""

    shap_data: list[dict[str, float | str]] = [
        {"name": "Temperature", "SHAP Value": 0.32},
        {"name": "Vibration", "SHAP Value": 0.25},
        {"name": "Pressure", "SHAP Value": 0.18},
        {"name": "Humidity", "SHAP Value": 0.11},
    ]

    def _create_csv_from_logs(
        self, logs: list[dict], filename: str
    ) -> rx.event.EventSpec:
        if not logs:
            return rx.toast.error("No logs to download.")
        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=logs[0].keys())
        writer.writeheader()
        writer.writerows(logs)
        csv_data = output.getvalue().encode("utf-8")
        return rx.download(data=csv_data, filename=filename)

    @rx.event
    async def download_prediction_logs(self):
        """Downloads prediction logs as a CSV file."""
        base_state = await self.get_state(BaseState)
        return self._create_csv_from_logs(
            base_state.prediction_logs, "prediction_logs.csv"
        )

    @rx.event
    async def download_anomaly_logs(self):
        """Downloads anomaly logs as a CSV file."""
        base_state = await self.get_state(BaseState)
        return self._create_csv_from_logs(base_state.anomaly_logs, "anomaly_logs.csv")