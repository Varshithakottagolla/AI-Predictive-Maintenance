import reflex as rx
import asyncio
from datetime import datetime, timezone
from typing import TypedDict


class PredictionLog(TypedDict):
    timestamp: str
    source: str
    temp: float
    vib: float
    pres: float
    hum: float
    result: str


class AnomalyLog(TypedDict):
    timestamp: str
    type: str
    message: str


class BaseState(rx.State):
    """Base state for the application."""

    total_predictions: int = 0
    failures_warnings: int = 0
    anomalies_logged: int = 0
    model_performance_goal: float = 0.95
    current_time: str = ""
    nav_items: list[dict[str, str]] = [
        {"name": "Home", "href": "/", "icon": "home"},
        {"name": "Predict", "href": "/predict", "icon": "cpu"},
        {"name": "Analytics", "href": "/analytics", "icon": "bar-chart-2"},
    ]
    prediction_logs: list[PredictionLog] = []
    anomaly_logs: list[AnomalyLog] = []

    def _get_timestamp(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    @rx.event
    def log_prediction(
        self, source: str, temp: float, vib: float, pres: float, hum: float, result: str
    ):
        self.prediction_logs.insert(
            0,
            {
                "timestamp": self._get_timestamp(),
                "source": source,
                "temp": temp,
                "vib": vib,
                "pres": pres,
                "hum": hum,
                "result": result,
            },
        )

    @rx.event
    def log_anomaly(self, type: str, message: str):
        self.anomaly_logs.insert(
            0, {"timestamp": self._get_timestamp(), "type": type, "message": message}
        )
        self.anomalies_logged += 1

    @rx.var
    def get_current_page(self) -> str:
        return self.router.page.path.replace("/", "").capitalize() or "Home"

    @rx.event(background=True)
    async def update_time(self):
        while True:
            async with self:
                self.current_time = datetime.now(timezone.utc).strftime(
                    "%Y-%m-%d %H:%M:%S UTC"
                )
            await asyncio.sleep(1)