import reflex as rx
import asyncio
import logging
from datetime import datetime, timezone
from typing import TypedDict, Literal
from app.states.base_state import BaseState


class Notification(TypedDict):
    timestamp: str
    type: Literal["info", "warning", "failure"]
    title: str
    message: str


class PredictionState(rx.State):
    """State for the prediction page."""

    temperature: str = "40"
    vibration: str = "0.2"
    pressure: str = "100"
    humidity: str = "50"
    prediction_result: str = ""
    is_predicting: bool = False
    notifications: list[Notification] = []

    def _get_timestamp(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    def _add_notification(
        self, type: Literal["info", "warning", "failure"], title: str, message: str
    ):
        self.notifications.insert(
            0,
            {
                "timestamp": self._get_timestamp(),
                "type": type,
                "title": title,
                "message": message,
            },
        )

    @rx.event
    async def reset_inputs(self):
        """Resets the form inputs and prediction result."""
        self.temperature = "40"
        self.vibration = "0.2"
        self.pressure = "100"
        self.humidity = "50"
        self.prediction_result = ""
        self.is_predicting = False
        self._add_notification(
            "info", "Inputs Cleared", "Form has been reset to default values."
        )

    def _handle_prediction_logic(self, base_state: BaseState, form_data: dict):
        base_state.total_predictions += 1
        try:
            temp = float(form_data.get("temperature", 0))
            vib = float(form_data.get("vibration", 0))
            pres = float(form_data.get("pressure", 0))
            hum = float(form_data.get("humidity", 0))
        except (ValueError, TypeError) as e:
            logging.exception(f"Error: {e}")
            self.prediction_result = "Error: Invalid Inputs"
            self._add_notification(
                "failure", "Input Error", "Please ensure all inputs are valid numbers."
            )
            self.is_predicting = False
            return
        if temp > 100.0:
            anomaly_message = f"High Temperature {temp}\\°C detected!"
            base_state.log_anomaly("Temperature", anomaly_message)
            self._add_notification("warning", "Anomaly Detected", anomaly_message)
        if vib > 0.6:
            anomaly_message = f"High Vibration {vib}g detected!"
            base_state.log_anomaly("Vibration", anomaly_message)
            self._add_notification("warning", "Anomaly Detected", anomaly_message)
        if pres > 150.0:
            anomaly_message = f"High Pressure {pres} psi detected!"
            base_state.log_anomaly("Pressure", anomaly_message)
            self._add_notification("warning", "Anomaly Detected", anomaly_message)
        inputs_str = f"T:{temp},V:{vib},P:{pres},H:{hum}"
        if temp > 150.0 or vib > 0.8 or pres > 200.0:
            result = "Warning: High Risk of Failure"
            self.prediction_result = result
            base_state.failures_warnings += 1
            self._add_notification(
                "failure", "Prediction: High Risk", f"Inputs ({inputs_str})"
            )
        else:
            result = "No Failure Detected"
            self.prediction_result = result
            self._add_notification(
                "info", "Prediction: Nominal", f"Inputs ({inputs_str})"
            )
        base_state.log_prediction("System", temp, vib, pres, hum, result)

    @rx.event
    async def handle_prediction(self, form_data: dict):
        """Handles the prediction logic when the form is submitted."""
        self.is_predicting = True
        self.prediction_result = ""
        yield
        await asyncio.sleep(1)
        base_state = await self.get_state(BaseState)
        self._handle_prediction_logic(base_state, form_data)
        self.is_predicting = False

    @rx.event
    def remove_notification(self, notification: Notification):
        self.notifications.remove(notification)