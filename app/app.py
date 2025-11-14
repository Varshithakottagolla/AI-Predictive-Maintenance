import reflex as rx
from app.states.base_state import BaseState
from app.pages.index import index_page
from app.pages.predict import predict_page
from app.pages.analytics import analytics_page

app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index_page, route="/", on_load=BaseState.update_time)
app.add_page(predict_page, route="/predict")
app.add_page(analytics_page, route="/analytics")