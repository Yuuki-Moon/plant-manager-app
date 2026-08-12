from nicegui import ui


def navbar() -> None:
    with ui.header(), ui.tabs() as tabs:
        one = ui.tab("Home")
        two = ui.tab("Plants")
    with ui.tab_panels(tabs, value=one).classes("w-full"):
        with ui.tab_panel(one):
            ui.label("Home page content")
        with ui.tab_panel(two):
            ui.label("Plants page content")
