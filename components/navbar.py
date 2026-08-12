from nicegui import ui


def navbar() -> None:
    with ui.header(), ui.tabs():
        with ui.row():
            ui.tab("Canna Manager 🌱").on("click", lambda: ui.navigate.to("/"))
            ui.space()
            ui.tab("Plants").on("click", lambda: ui.navigate.to("/plants"))
            ui.tab("Strains").on("click", lambda: ui.navigate.to("/strains"))
            ui.tab("Breeders").on("click", lambda: ui.navigate.to("/breeders"))
            ui.tab("Seed Banks").on("click", lambda: ui.navigate.to("/seed_banks"))