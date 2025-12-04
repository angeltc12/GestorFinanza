# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Widget: DateField (Entrada de fecha + botón calendario)
# =============================================================================

import flet as ft
from datetime import datetime


class DateField(ft.Row):

    def __init__(self, label="Fecha", on_change=None):

        self.campo = ft.TextField(
            label=label,
            read_only=True,
            filled=True,
            expand=True,
            border_radius=10,
        )

        self.picker = ft.DatePicker(
            first_date=datetime(2020, 1, 1),
            last_date=datetime(2035, 12, 31),
            on_change=lambda e: self._actualizar_fecha(e, on_change),
        )

        super().__init__(
            controls=[
                self.campo,
                ft.IconButton(
                    icon=ft.Icons.CALENDAR_MONTH,
                    on_click=lambda e: self._abrir_picker(e)
                )
            ]
        )

    def _abrir_picker(self, e):
        e.page.open(self.picker)

    def _actualizar_fecha(self, e, callback):

        self.campo.value = e.control.value

        if callback:
            callback(self.campo.value)

        self.update()

    @property
    def value(self):
        return self.campo.value

    @value.setter
    def value(self, new_value):
        self.campo.value = new_value
        self.update()
