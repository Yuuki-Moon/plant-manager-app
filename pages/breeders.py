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

breeder_table_component = None 


@ui.refreshable
def breeder_table() -> None:
    global breeder_table_component
    breeders = get_all_breeders()
    breeder_table_component = ui.table(
    columns=[
        {"name": "id", "label": "ID", "field": "id"},
        {"name": "name", "label": "Name", "field": "name", "sortable": True},
        {"name": "country", "label": "Country", "field": "country", "sortable": True},
    ],
    rows=[b.model_dump() for b in breeders],
    selection="multiple",
    ).classes("w-full")
    table_actions(
        breeder_table_component,
        on_delete=lambda ids: (delete_breeders(ids), breeder_table.refresh()),
        on_edit=lambda data: (update_breeder(data["id"], data["name"], data["country"]), breeder_table.refresh()),
        on_duplicate=lambda bid: (duplicate_breeder(bid), breeder_table.refresh()),
    )


def get_breeder_selection() -> list:
    return breeder_table_component.selected if breeder_table_component else []


def breeder_form() -> None:
    name = ui.input("Name")
    country = ui.input("Country")

    def add_breeder() -> None:
        if not name.value.strip():
            ui.notify("Name is required", type="warning")
            return
        create_breeder(name.value.strip(), country.value.strip())
        breeder_table.refresh()
        name.value = ""
        country.value = ""
        ui.notify("Breeder added", type="positive")

    ui.button("Add breeder", on_click=add_breeder)



@ui.page("/breeders")
def breeders() -> None:
    navbar()
    ui.label("Breeders").classes("text-h5")
    breeder_form()
    breeder_table()

    

    