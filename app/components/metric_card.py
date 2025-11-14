import reflex as rx


def metric_card(
    title: str, value: rx.Var | str, icon_name: str, border_color_class: str
) -> rx.Component:
    """A card for displaying a single metric."""
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(title, class_name="text-sm font-medium text-gray-400"),
                rx.el.h3(
                    value,
                    class_name="mt-1 text-3xl font-semibold tracking-tight text-white",
                ),
                class_name="flex-1",
            ),
            rx.el.div(
                rx.icon(icon_name, class_name="h-8 w-8 text-gray-500"),
                class_name="flex h-12 w-12 items-center justify-center rounded-full bg-gray-700/50",
            ),
            class_name="flex items-start justify-between",
        ),
        class_name=f"rounded-xl border bg-gray-800/50 p-6 shadow-lg hover:shadow-cyan-500/10 transition-shadow {border_color_class}",
    )