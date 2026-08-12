from nicegui import ui

from components.navbar import navbar
from components.sidebar import sidebar


@ui.page("/plants")
def plants() -> None:
    navbar()
    sidebar()
