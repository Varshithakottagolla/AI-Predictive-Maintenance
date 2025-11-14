import reflex as rx
from app.states.prediction_state import PredictionState, Notification
from app.components.sidebar import sidebar


def input_field(
    label: str,
    name: str,
    value: rx.Var,
    on_change: rx.event.EventHandler,
    placeholder: str,
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-medium text-gray-300 mb-2"),
        rx.el.input(
            name=name,
            type="number",
            step="any",
            default_value=value,
            on_change=on_change,
            placeholder=placeholder,
            class_name="w-full bg-gray-700 border-gray-600 text-white rounded-lg px-3 py-2 focus:ring-cyan-500 focus:border-cyan-500 transition",
            required=True,
        ),
        class_name="w-full",
    )


def notification_card(notification: Notification) -> rx.Component:
    color_classes = rx.match(
        notification["type"],
        ("info", "bg-blue-900/50 border-blue-500/50"),
        ("warning", "bg-yellow-900/50 border-yellow-500/50"),
        ("failure", "bg-red-900/50 border-red-500/50"),
        "bg-gray-700/50 border-gray-600",
    )
    icon_name = rx.match(
        notification["type"],
        ("info", "info"),
        ("warning", "alert-triangle"),
        ("failure", "shield-alert"),
        "bell",
    )
    text_color = rx.match(
        notification["type"],
        ("info", "text-blue-300"),
        ("warning", "text-yellow-300"),
        ("failure", "text-red-300"),
        "text-gray-300",
    )
    return rx.el.div(
        rx.el.div(
            rx.icon(icon_name, class_name=f"h-5 w-5 {text_color}"),
            rx.el.div(
                rx.el.h4(
                    notification["title"], class_name=f"font-semibold {text_color}"
                ),
                rx.el.p(notification["message"], class_name="text-sm text-gray-400"),
                rx.el.p(
                    notification["timestamp"],
                    class_name="text-xs text-gray-500 mt-1 font-mono",
                ),
                class_name="flex-1",
            ),
            rx.el.button(
                rx.icon("x", class_name="h-4 w-4"),
                on_click=lambda: PredictionState.remove_notification(notification),
                class_name="text-gray-400 hover:text-white transition-colors",
                variant="ghost",
                size="1",
            ),
            class_name="flex items-start gap-4",
        ),
        class_name=f"w-full p-4 rounded-lg border shadow-md {color_classes}",
    )


def predict_page() -> rx.Component:
    """The page for making predictions."""
    return rx.el.div(
        sidebar(),
        rx.el.main(
            rx.el.header(
                rx.el.h1(
                    "Predict Failure",
                    class_name="text-2xl font-bold tracking-tight text-white",
                ),
                class_name="border-b border-gray-700 px-6 py-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "Sensor Inputs",
                            class_name="text-lg font-semibold text-white mb-4",
                        ),
                        rx.el.form(
                            rx.el.div(
                                input_field(
                                    "Temperature (°C)",
                                    "temperature",
                                    PredictionState.temperature,
                                    PredictionState.set_temperature,
                                    "e.g., 85.5",
                                ),
                                input_field(
                                    "Vibration (g)",
                                    "vibration",
                                    PredictionState.vibration,
                                    PredictionState.set_vibration,
                                    "e.g., 0.75",
                                ),
                                input_field(
                                    "Pressure (psi)",
                                    "pressure",
                                    PredictionState.pressure,
                                    PredictionState.set_pressure,
                                    "e.g., 160",
                                ),
                                input_field(
                                    "Humidity (%)",
                                    "humidity",
                                    PredictionState.humidity,
                                    PredictionState.set_humidity,
                                    "e.g., 60",
                                ),
                                class_name="grid grid-cols-1 gap-6",
                            ),
                            rx.el.div(
                                rx.el.button(
                                    rx.cond(
                                        PredictionState.is_predicting,
                                        rx.el.span(
                                            "Predicting...",
                                            class_name="flex items-center gap-2",
                                        ),
                                        "Predict Failure",
                                    ),
                                    rx.icon(
                                        rx.cond(
                                            PredictionState.is_predicting,
                                            "loader-circle",
                                            "cpu",
                                        ),
                                        class_name=rx.cond(
                                            PredictionState.is_predicting,
                                            "animate-spin",
                                            "",
                                        ),
                                    ),
                                    type="submit",
                                    disabled=PredictionState.is_predicting,
                                    class_name="w-full flex items-center justify-center gap-2 bg-cyan-500 text-white font-semibold py-2 px-4 rounded-lg hover:bg-cyan-600 transition disabled:opacity-50 disabled:cursor-not-allowed",
                                ),
                                rx.el.button(
                                    "Reset Inputs",
                                    on_click=PredictionState.reset_inputs,
                                    type="button",
                                    class_name="w-full bg-gray-600 text-gray-200 font-semibold py-2 px-4 rounded-lg hover:bg-gray-700 transition",
                                ),
                                class_name="mt-8 grid grid-cols-1 md:grid-cols-2 gap-4",
                            ),
                            on_submit=PredictionState.handle_prediction,
                        ),
                        rx.cond(
                            PredictionState.prediction_result,
                            rx.el.div(
                                rx.text(PredictionState.prediction_result),
                                class_name=rx.cond(
                                    PredictionState.prediction_result.contains(
                                        "Warning"
                                    ),
                                    "mt-6 p-4 w-full text-center font-semibold rounded-lg bg-red-500/20 text-red-400 border border-red-500/30",
                                    "mt-6 p-4 w-full text-center font-semibold rounded-lg bg-green-500/20 text-green-400 border border-green-500/30",
                                ),
                            ),
                        ),
                        class_name="bg-gray-800/50 p-8 rounded-xl border border-gray-700 shadow-lg",
                    ),
                    class_name="w-full max-w-2xl",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "Notifications",
                            class_name="text-lg font-semibold text-white mb-4",
                        ),
                        rx.el.div(
                            rx.cond(
                                PredictionState.notifications.length() > 0,
                                rx.foreach(
                                    PredictionState.notifications, notification_card
                                ),
                                rx.el.div(
                                    rx.el.p(
                                        "No new notifications.",
                                        class_name="text-gray-500",
                                    ),
                                    class_name="flex items-center justify-center h-full text-center p-8 border-2 border-dashed border-gray-700 rounded-lg",
                                ),
                            ),
                            class_name="space-y-4 max-h-[80vh] overflow-y-auto p-1",
                        ),
                        class_name="bg-gray-800/50 p-6 rounded-xl border border-gray-700 shadow-lg h-full",
                    ),
                    class_name="w-full max-w-md",
                ),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-8 p-6",
            ),
            class_name="flex-1",
        ),
        class_name="flex min-h-screen w-full bg-gray-900 text-white font-['Inter']",
    )