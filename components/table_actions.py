from nicegui import ui


def table_actions(table, on_delete, on_edit, on_duplicate) -> None:
    with ui.row():
        ui.button("Select all", on_click=lambda: select_all(table))
        ui.button("Select none", on_click=lambda: select_none(table))
        ui.button("Delete", color="red",
                  on_click=lambda: delete_selected(table, on_delete))
        ui.button("Edit", on_click=lambda: edit_dialog(table, on_edit))
        ui.button("Duplicate",
                  on_click=lambda: duplicate_selected(table, on_duplicate))


def select_all(table) -> None:
    table.selected = list(table.rows)


def select_none(table) -> None:
    table.selected = []


def selected_ids(table) -> list[int]:
    return [row["id"] for row in table.selected]


def delete_selected(table, on_delete) -> None:
    ids = selected_ids(table)
    if ids:
        on_delete(ids)
    else:
        ui.notify("Select at least one row", type="warning")


def duplicate_selected(table, on_duplicate) -> None:
    for id_ in selected_ids(table):
        on_duplicate(id_)


def edit_dialog(table, on_edit) -> None:
    if len(table.selected) != 1:
        ui.notify("Select exactly one row to edit", type="warning")
        return
    row = table.selected[0]
    with ui.dialog() as dialog, ui.card():
        inputs = {}
        for key, value in row.items():
            if key == "id":
                continue
            inputs[key] = ui.input(key, value=str(value))

        def save() -> None:
            on_edit({**row, **{k: inp.value for k, inp in inputs.items()}})
            dialog.close()

        ui.button("Save", on_click=save)
    dialog.open()