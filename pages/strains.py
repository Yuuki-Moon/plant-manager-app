from nicegui import ui

from components.navbar import navbar


@ui.page("/strains")
def strains() -> None:
    navbar()
