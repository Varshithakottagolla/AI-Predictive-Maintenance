import reflex as rx
from app.states.base_state import BaseState


def nav_item(item: dict[str, str], current_page: str) -> rx.Component:
    """A single navigation item."""
    is_active = item["name"] == current_page
    return rx.el.a(
        rx.el.div(
            rx.icon(
                item["icon"],
                class_name=rx.cond(
                    is_active,
                    "text-cyan-400",
                    "text-gray-400 group-hover:text-cyan-300",
                ),
            ),
            rx.el.span(
                item["name"],
                class_name=rx.cond(
                    is_active,
                    "text-white font-semibold",
                    "text-gray-300 group-hover:text-white",
                ),
            ),
            class_name=rx.cond(
                is_active,
                "flex items-center gap-3 rounded-lg bg-gray-700 px-3 py-2 transition-all",
                "flex items-center gap-3 rounded-lg px-3 py-2 text-muted-foreground transition-all hover:bg-gray-700/50 group",
            ),
        ),
        href=item["href"],
    )


def sidebar() -> rx.Component:
    """The sidebar component for navigation."""
    return rx.el.aside(
        rx.el.div(
            rx.el.a(
                rx.icon("shield-check", class_name="h-8 w-8 text-cyan-400"),
                rx.el.span("AI P.M.", class_name="sr-only"),
                href="/",
                class_name="flex h-16 shrink-0 items-center justify-center",
            ),
            rx.el.nav(
                rx.foreach(
                    BaseState.nav_items,
                    lambda item: nav_item(item, BaseState.get_current_page),
                ),
                class_name="flex flex-col gap-2 p-2",
            ),
        ),
        class_name="hidden border-r border-gray-700 bg-gray-800/40 md:flex md:flex-col",
    )