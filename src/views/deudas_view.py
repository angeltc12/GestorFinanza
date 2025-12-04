# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Archivo: deudas_view.py (CORREGIDO + EXPORTAR EXCEL/PDF)
# =============================================================================

import flet as ft
from datetime import datetime
from src.controllers.deuda_controller import DeudaController
from src.config import COLORS
from src.reports import exportar_excel, exportar_pdf


def deudas_view(page: ft.Page):

    page.scroll = True

    # ==========================================================
    # FILE PICKER (REQUERIDO PARA EXPORTAR ARCHIVOS)
    # ==========================================================
    file_picker = ft.FilePicker()
    page.overlay.append(file_picker)
    page.update()

    # ==========================================================
    # CAMPOS DEL FORMULARIO
    # ==========================================================
    descripcion = ft.TextField(label="Descripción", filled=True, border_radius=10)
    monto_total = ft.TextField(label="Monto total", keyboard_type=ft.KeyboardType.NUMBER,
                               filled=True, border_radius=10)
    monto_pagado = ft.TextField(label="Pagado", value="0", keyboard_type=ft.KeyboardType.NUMBER,
                                filled=True, border_radius=10)
    fecha = ft.TextField(label="Fecha de vencimiento", read_only=True,
                         filled=True, border_radius=10)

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
    # LISTA DE DEUDAS
    # ==========================================================
    lista = ft.Column(spacing=12)

    def cargar():
        lista.controls.clear()
        for d in DeudaController.listar():
            lista.controls.append(tarjeta(d))
        page.update()

    # ==========================================================
    # GUARDAR DEUDA
    # ==========================================================
    def agregar(e):

        if not descripcion.value.strip() or not monto_total.value.strip():
            page.snack_bar = ft.SnackBar(ft.Text("Completa los campos obligatorios"), bgcolor="red")
            page.snack_bar.open = True
            return

        try:
            total = float(monto_total.value)
            pagado = float(monto_pagado.value)
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Montos inválidos"), bgcolor="red")
            page.snack_bar.open = True
            return

        if pagado > total:
            page.snack_bar = ft.SnackBar(ft.Text("Pagado no puede superar el total"), bgcolor="red")
            page.snack_bar.open = True
            return

        DeudaController.crear(descripcion.value, total, pagado, fecha.value)

        descripcion.value = ""
        monto_total.value = ""
        monto_pagado.value = "0"
        fecha.value = ""

        cargar()

        page.snack_bar = ft.SnackBar(ft.Text("Deuda registrada ✔"), bgcolor=COLORS["success"])
        page.snack_bar.open = True

    # ==========================================================
    # ELIMINAR DEUDA
    # ==========================================================
    def eliminar(id_reg):
        DeudaController.eliminar(id_reg)
        cargar()
        page.update()

    # ==========================================================
    # TARJETA DE DEUDA
    # ==========================================================
    def tarjeta(d):

        restante = d["monto_total"] - d["monto_pagado"]

        return ft.Container(
            bgcolor="white",
            padding=12,
            border_radius=10,
            border=ft.border.all(1, COLORS["border"]),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column([
                        ft.Text(d["descripcion"], weight="bold", color=COLORS["warning"]),
                        ft.Text(f"Total: ${d['monto_total']:,.2f}"),
                        ft.Text(f"Pagado: ${d['monto_pagado']:,.2f}", color="green"),
                        ft.Text(f"Restante: ${restante:,.2f}", color="red"),
                        ft.Text(f"Vence: {d['fecha_vencimiento']}", color=COLORS["text_gray"]),
                    ]),
                    ft.IconButton(
                        icon=ft.Icons.DELETE,
                        icon_color=COLORS["danger"],
                        on_click=lambda e: eliminar(d["id"])
                    )
                ]
            )
        )

    # ==========================================================
    # EXPORTAR EXCEL / PDF (FUNCIONAL)
    # ==========================================================

    def descargar_excel(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_excel(ev.path, tipo="Deuda")
                page.snack_bar = ft.SnackBar(
                    ft.Text("Excel generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte Excel",
            file_name="reporte_deudas.xlsx",
            allowed_extensions=["xlsx"]
        )

    def descargar_pdf(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_pdf(ev.path, tipo="Deuda")
                page.snack_bar = ft.SnackBar(
                    ft.Text("PDF generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte PDF",
            file_name="reporte_deudas.pdf",
            allowed_extensions=["pdf"]
        )

    # ==========================================================
    # UI FINAL
    # ==========================================================
    cargar()

    return ft.Column(
        spacing=20,
        controls=[
            ft.Text("Registrar deuda", size=20, weight="bold"),
            descripcion,
            monto_total,
            monto_pagado,
            ft.Row([fecha, boton_fecha]),
            ft.ElevatedButton("Guardar deuda", bgcolor=COLORS["warning"],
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

            ft.Text("Deudas registradas", size=18, weight="bold"),
            lista
        ]
    )
