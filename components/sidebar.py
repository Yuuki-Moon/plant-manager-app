from nicegui import ui


class ToggleButton(ui.button):

    def __init__(self, *args, **kwargs) -> None:
        self._state = False
        self._on_change = kwargs.pop('on_change', None)   # ← intercept here
        super().__init__(*args, **kwargs)
        self.on('click', self.toggle)

    def toggle(self) -> None:
        self._state = not self._state
        self.update()
        if self._on_change is not None:
            self._on_change(self._state)

    def update(self) -> None:
        with self.props.suspend_updates():
            self.props(f'icon={"undo" if self._state else "menu"}')
        super().update()


def sidebar() -> None:
    ui.colors(accent='#6AD4DD')
   
    with ui.page_sticky(position="top-left"):
        with ui.row():
            card = ui.card().classes('w-64 p-4 shadow-lg bg-white').set_visibility(False)
            with card:
                ui.label('Painel Flutuante').classes('font-bold text-lg')

            ToggleButton(icon='menu', on_change=lambda state: card.set_visibility(state)).props('fab color=accent')