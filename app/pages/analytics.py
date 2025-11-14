import reflex as rx
from app.states.base_state import BaseState, PredictionLog, AnomalyLog
from app.states.analytics_state import AnalyticsState
from app.components.sidebar import sidebar


def shap_chart() -> rx.Component:
    """The SHAP values bar chart."""
    return rx.el.div(
        rx.el.h3(
            "Prediction Explainability (SHAP Values)",
            class_name="text-lg font-semibold text-white mb-4",
        ),
        rx.recharts.bar_chart(
            rx.recharts.bar(data_key="SHAP Value", fill="#22d3ee", radius=[4, 4, 0, 0]),
            rx.recharts.x_axis(data_key="name", stroke="#a1a1aa"),
            rx.recharts.y_axis(stroke="#a1a1aa"),
            rx.recharts.tooltip(cursor=False),
            data=AnalyticsState.shap_data,
            height=300,
            class_name="font-sans",
        ),
        class_name="bg-gray-800/50 p-6 rounded-xl border border-gray-700 shadow-lg",
    )


def weapon_system_overview() -> rx.Component:
    """Placeholder for the weapon system overview."""
    return rx.el.div(
        rx.el.h3(
            "Weapon System Overview", class_name="text-lg font-semibold text-white mb-4"
        ),
        rx.el.div(
            rx.icon("map", class_name="h-16 w-16 text-gray-600"),
            rx.el.p(
                "Conceptual placeholder for dynamic system diagram. Could highlight components based on sensor data or predictions (e.g., missile trajectory, component health).",
                class_name="text-sm text-gray-500 mt-4 text-center",
            ),
            class_name="flex flex-col items-center justify-center h-full text-center p-8 border-2 border-dashed border-gray-700 rounded-lg",
        ),
        class_name="bg-gray-800/50 p-6 rounded-xl border border-gray-700 shadow-lg h-full",
    )


def logs_table(
    title: str, columns: list, data: rx.Var, on_download: rx.event.EventHandler
) -> rx.Component:
    """A generic table for displaying logs."""
    return rx.el.div(
        rx.el.div(
            rx.el.h3(title, class_name="text-lg font-semibold text-white"),
            rx.el.button(
                "Download Logs",
                rx.icon("download", class_name="ml-2 h-4 w-4"),
                on_click=on_download,
                class_name="flex items-center bg-cyan-500 text-white font-semibold py-1 px-3 rounded-lg hover:bg-cyan-600 transition text-sm",
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.foreach(
                            columns,
                            lambda col: rx.el.th(
                                col, class_name="py-2 px-4 text-left font-semibold"
                            ),
                        ),
                        class_name="border-b border-gray-700",
                    )
                ),
                rx.el.tbody(
                    rx.foreach(
                        data,
                        lambda row: rx.el.tr(
                            rx.foreach(
                                row.values(),
                                lambda value: rx.el.td(
                                    value,
                                    class_name="py-2 px-4 text-sm font-mono truncate max-w-xs",
                                ),
                            ),
                            class_name="border-b border-gray-800 hover:bg-gray-700/50",
                        ),
                    )
                ),
                class_name="w-full table-auto",
            ),
            class_name="overflow-x-auto max-h-96 overflow-y-auto rounded-lg border border-gray-700",
        ),
        class_name="bg-gray-800/50 p-6 rounded-xl border border-gray-700 shadow-lg",
    )


def analytics_page() -> rx.Component:
    """The analytics page with charts and logs."""
    return rx.el.div(
        sidebar(),
        rx.el.main(
            rx.el.header(
                rx.el.h1(
                    "Analytics Dashboard",
                    class_name="text-2xl font-bold tracking-tight text-white",
                ),
                class_name="border-b border-gray-700 px-6 py-4",
            ),
            rx.el.div(
                rx.el.div(
                    shap_chart(),
                    weapon_system_overview(),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-8",
                ),
                rx.el.div(
                    logs_table(
                        "Prediction Logs",
                        list(PredictionLog.__annotations__.keys()),
                        BaseState.prediction_logs,
                        AnalyticsState.download_prediction_logs,
                    ),
                    class_name="mt-8",
                ),
                rx.el.div(
                    logs_table(
                        "Anomaly Logs",
                        list(AnomalyLog.__annotations__.keys()),
                        BaseState.anomaly_logs,
                        AnalyticsState.download_anomaly_logs,
                    ),
                    class_name="mt-8",
                ),
                class_name="p-6 space-y-8",
            ),
            class_name="flex-1 overflow-y-auto",
        ),
        class_name="flex min-h-screen w-full bg-gray-900 text-white font-['Inter']",
    )