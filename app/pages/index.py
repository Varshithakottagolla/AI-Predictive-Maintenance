import reflex as rx
from app.states.base_state import BaseState
from app.components.metric_card import metric_card
from app.components.sidebar import sidebar


def index_page() -> rx.Component:
    """The home page of the predictive maintenance dashboard."""
    return rx.el.div(
        sidebar(),
        rx.el.div(
            rx.el.header(
                rx.el.h1(
                    "AI Powered Predictive Maintenance for Weapon Systems",
                    class_name="text-2xl font-bold tracking-tight text-white",
                ),
                rx.el.div(
                    rx.icon("clock", class_name="h-5 w-5 text-gray-400"),
                    rx.el.p(
                        BaseState.current_time,
                        class_name="text-sm text-gray-400 font-mono",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="flex items-center justify-between border-b border-gray-700 p-6",
            ),
            rx.el.main(
                rx.el.div(
                    rx.el.h2(
                        "System Health & Performance Metrics",
                        class_name="mb-6 text-xl font-semibold text-gray-200",
                    ),
                    rx.el.div(
                        metric_card(
                            "Total Predictions Logged",
                            BaseState.total_predictions.to_string(),
                            "database",
                            "border-cyan-500/50",
                        ),
                        metric_card(
                            "Failures/Warnings Predicted",
                            BaseState.failures_warnings.to_string(),
                            "alert-triangle",
                            "border-red-500/50",
                        ),
                        metric_card(
                            "Anomalies Logged (Sensor)",
                            BaseState.anomalies_logged.to_string(),
                            "activity",
                            "border-yellow-500/50",
                        ),
                        metric_card(
                            "Model Performance Goal",
                            f"{BaseState.model_performance_goal * 100}%",
                            "target",
                            "border-green-500/50",
                        ),
                        class_name="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4",
                    ),
                    class_name="p-6",
                ),
                class_name="flex-1",
            ),
        ),
        class_name="flex min-h-screen w-full bg-gray-900 text-white font-['Inter']",
    )