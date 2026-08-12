from nicegui import ui

from components.navbar import navbar


@ui.page("/")
def index() -> None:
    navbar()
