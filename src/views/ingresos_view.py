# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Archivo: ingresos_view.py (CORREGIDO + EXPORTAR EXCEL/PDF)
# =============================================================================

import flet as ft
from datetime import datetime
from src.controllers.ingreso_controller import IngresoController
from src.config import COLORS
from src.reports import exportar_excel, exportar_pdf


def ingresos_view(page: ft.Page):

    page.scroll = True

    # ==========================================================
    # FILE PICKER (NECESARIO PARA EXPORTAR)
    # ==========================================================
    file_picker = ft.FilePicker()
    page.overlay.append(file_picker)
    page.update()

    # ==========================================================
    # CAMPOS DEL FORMULARIO
    # ==========================================================
    descripcion = ft.TextField(label="Descripción", filled=True, border_radius=10)
    monto = ft.TextField(label="Monto", keyboard_type=ft.KeyboardType.NUMBER,
                         filled=True, border_radius=10)
    fecha = ft.TextField(label="Fecha", read_only=True, filled=True, border_radius=10)

    # ==========================================================
    # DATEPICKER
    # ==========================================================
    def abrir_fecha(e):
        page.open(date_picker)

    def seleccionar_fecha(e):
        if e.control.value:
            fecha.value = e.control.value.strftime("%Y-%m-%d")
            fecha.update()

    date_picker = ft.DatePicker(
        first_date=datetime(2020, 1, 1),
        last_date=datetime(2035, 12, 31),
        on_change=seleccionar_fecha
    )

    boton_fecha = ft.IconButton(icon=ft.Icons.CALENDAR_MONTH, on_click=abrir_fecha)

    # ==========================================================
    # LISTA DE INGRESOS
    # ==========================================================
    lista = ft.Column(spacing=10)

    def cargar_ingresos():
        lista.controls.clear()
        for i in IngresoController.listar():
            lista.controls.append(tarjeta_ingreso(i))
        page.update()

    # ==========================================================
    # GUARDAR INGRESO
    # ==========================================================
    def agregar(e):

        if not descripcion.value.strip() or not monto.value.strip() or not fecha.value.strip():
            page.snack_bar = ft.SnackBar(ft.Text("Completa todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            return

        try:
            m = float(monto.value)
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Monto inválido"), bgcolor="red")
            page.snack_bar.open = True
            return

        IngresoController.crear(descripcion.value, m, fecha.value)

        descripcion.value = ""
        monto.value = ""
        fecha.value = ""

        cargar_ingresos()

        page.snack_bar = ft.SnackBar(ft.Text("Ingreso registrado ✔"), bgcolor=COLORS["success"])
        page.snack_bar.open = True

    # ==========================================================
    # ELIMINAR INGRESO
    # ==========================================================
    def eliminar(id_reg):
        IngresoController.eliminar(id_reg)
        cargar_ingresos()
        page.update()

    # ==========================================================
    # TARJETA DE INGRESO (UI)
    # ==========================================================
    def tarjeta_ingreso(i):
        return ft.Container(
            bgcolor=COLORS["primary"],
            padding=12,
            border_radius=10,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column([
                        ft.Text(i["descripcion"], color="white"),
                        ft.Text(f"${i['monto']:,.2f}", color="white", size=18),
                        ft.Text(i["fecha"], color="white70"),
                    ]),
                    ft.IconButton(
                        icon=ft.Icons.DELETE,
                        icon_color="white",
                        on_click=lambda e: eliminar(i["id"])
                    )
                ]
            )
        )

    # ==========================================================
    # EXPORTAR EXCEL / PDF
    # ==========================================================
    def descargar_excel(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_excel(ev.path, tipo="Ingreso")
                page.snack_bar = ft.SnackBar(
                    ft.Text("Excel generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte Excel",
            file_name="reporte_ingresos.xlsx",
            allowed_extensions=["xlsx"]
        )

    def descargar_pdf(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_pdf(ev.path, tipo="Ingreso")
                page.snack_bar = ft.SnackBar(
                    ft.Text("PDF generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte PDF",
            file_name="reporte_ingresos.pdf",
            allowed_extensions=["pdf"]
        )

    # ==========================================================
    # UI FINAL
    # ==========================================================
    cargar_ingresos()

    return ft.Column(
        spacing=20,
        controls=[
            ft.Text("Registrar ingreso", size=20, weight="bold"),
            descripcion,
            monto,
            ft.Row([fecha, boton_fecha]),
            ft.ElevatedButton("Guardar ingreso", bgcolor=COLORS["primary"],
                              color="white", on_click=agregar),

            ft.Divider(),

            ft.Row([
                ft.ElevatedButton("Exportar Excel",
                                  icon=ft.Icons.TABLE_VIEW,
                                  bgcolor=COLORS["primary"],
                                  color="white",
                                  on_click=descargar_excel),

                ft.ElevatedButton("Exportar PDF",
                                  icon=ft.Icons.PICTURE_AS_PDF,
                                  bgcolor=COLORS["primary"],
                                  color="white",
                                  on_click=descargar_pdf),
            ], spacing=10),

            ft.Text("Historial", size=18, weight="bold"),
            lista
        ]
    )
