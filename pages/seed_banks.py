from nicegui import ui

from components.navbar import navbar


@ui.page("/seed_banks")
def seed_banks() -> None:
    navbar()
