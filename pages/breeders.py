from nicegui import ui

from components.navbar import navbar
from components.table_actions import table_actions
from repositories.breeder_repo import (
    create_breeder,
    delete_breeders,
    duplicate_breeder,
    get_all_breeders,
    update_breeder,
)

breeder_table_component = {"table": None}


@ui.refreshable
def breeder_table() -> None:
    breeders = get_all_breeders()
    breeder_table_component["table"] = ui.table(
        columns=[
            {"name": "id", "label": "ID", "field": "id"},
            {"name": "name", "label": "Name", "field": "name", "sortable": True},
            {"name": "country", "label": "Country", "field": "country", "sortable": True},
            {"name": "website", "label": "Website", "field": "website", "sortable": False},
        ],
        rows=[b.model_dump() for b in breeders],
        selection="multiple",
    ).classes("w-full")


def get_breeder_selection() -> list:
    table = breeder_table_component["table"]
    return table.selected if table else []


def breeder_form() -> None:
    with ui.dialog() as dialog, ui.card().classes('q-pa-md'):
        ui.label("New breeder").classes("text-h6")
        name = ui.input("Name")
        country = ui.input("Country")
        website = ui.input("Website")

        def add_breeder() -> None:
            if not name.value.strip():
                ui.notify("Name is required", type="warning")
                return
            create_breeder(name.value.strip(), country.value.strip(), website.value.strip())
            breeder_table.refresh()
            name.value = ""
            country.value = ""
            website.value = ""
            ui.notify("Breeder added", type="positive")
            dialog.close()

        with ui.row():
            ui.button("Add breeder", on_click=add_breeder)
            ui.button("Cancel", on_click=dialog.close).props("flat")

    ui.button("New breeder", icon="add", color="green", on_click=dialog.open)


@ui.page("/breeders")
def breeders() -> None:
    navbar()
    ui.label("Breeders").classes("text-h5")
    with ui.row():
        breeder_form()
        table_actions(
            lambda: breeder_table_component["table"],
            on_delete=lambda ids: (delete_breeders(ids), breeder_table.refresh()),
            on_edit=lambda data: (update_breeder(data["id"], data["name"], data["country"]), breeder_table.refresh()),
            on_duplicate=lambda bid: (duplicate_breeder(bid), breeder_table.refresh()),
        )
    breeder_table()

    

    