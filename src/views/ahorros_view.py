# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Archivo: ahorros_view.py (CORREGIDO + EXPORTACIÓN EXCEL/PDF FUNCIONAL)
# =============================================================================

import flet as ft
from datetime import datetime
from src.controllers.ahorro_controller import AhorroController
from src.config import COLORS
from src.reports import exportar_excel, exportar_pdf


def ahorros_view(page: ft.Page):

    page.scroll = True

    # =====================================================================
    # FILE PICKER PARA EXPORTAR (NECESARIO PARA GUARDAR ARCHIVOS)
    # =====================================================================
    file_picker = ft.FilePicker()
    page.overlay.append(file_picker)
    page.update()

    # =====================================================================
    # CAMPOS DEL FORMULARIO
    # =====================================================================
    descripcion = ft.TextField(
        label="Descripción del ahorro",
        filled=True,
        border_radius=10,
    )

    monto_meta = ft.TextField(
        label="Meta a alcanzar",
        keyboard_type=ft.KeyboardType.NUMBER,
        filled=True,
        border_radius=10,
    )

    monto_actual = ft.TextField(
        label="Monto actual ahorrado",
        keyboard_type=ft.KeyboardType.NUMBER,
        filled=True,
        border_radius=10,
        value="0"
    )

    fecha_limite = ft.TextField(
        label="Fecha límite (opcional)",
        read_only=True,
        filled=True,
        border_radius=10,
    )

    # =====================================================================
    # DATE PICKER
    # =====================================================================
    def abrir_fecha(e):
        page.open(date_picker)

    def fecha_seleccionada(e):
        if e.control.value:
            fecha_limite.value = e.control.value.strftime("%Y-%m-%d")
            fecha_limite.update()

    date_picker = ft.DatePicker(
        first_date=datetime(2020, 1, 1),
        last_date=datetime(2035, 12, 31),
        on_change=fecha_seleccionada
    )

    boton_fecha = ft.IconButton(
        icon=ft.Icons.CALENDAR_MONTH,
        on_click=abrir_fecha
    )

    lista = ft.Column(spacing=12)

    # =====================================================================
    # CARGAR AHORROS
    # =====================================================================
    def cargar_ahorros():
        lista.controls.clear()
        data = AhorroController.listar()

        for a in data:
            lista.controls.append(tarjeta_ahorro(a))

        page.update()

    # =====================================================================
    # AGREGAR AHORRO
    # =====================================================================
    def agregar_ahorro(e):

        if not descripcion.value.strip() or not monto_meta.value.strip():
            page.snack_bar = ft.SnackBar(ft.Text("Completa los campos obligatorios"), bgcolor="red")
            page.snack_bar.open = True
            return

        try:
            meta = float(monto_meta.value)
            actual = float(monto_actual.value)
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Monto inválido"), bgcolor="red")
            page.snack_bar.open = True
            return

        if actual > meta:
            page.snack_bar = ft.SnackBar(ft.Text("Ahorrado no puede superar la meta"), bgcolor="red")
            page.snack_bar.open = True
            return

        AhorroController.crear(
            descripcion.value,
            meta,
            actual,
            fecha_limite.value
        )

        descripcion.value = ""
        monto_meta.value = ""
        monto_actual.value = "0"
        fecha_limite.value = ""

        cargar_ahorros()

        page.snack_bar = ft.SnackBar(ft.Text("Ahorro registrado ✔"), bgcolor=COLORS["success"])
        page.snack_bar.open = True

    # =====================================================================
    # ELIMINAR AHORRO
    # =====================================================================
    def eliminar_ahorro(id_reg):
        AhorroController.eliminar(id_reg)
        cargar_ahorros()

    # =====================================================================
    # EDITAR AHORRO
    # =====================================================================
    def editar_ahorro_dialog(a):

        edit_desc = ft.TextField(value=a["descripcion"], label="Descripción")
        edit_meta = ft.TextField(value=str(a["monto_meta"]), label="Meta", keyboard_type=ft.KeyboardType.NUMBER)
        edit_actual = ft.TextField(value=str(a["monto_actual"]), label="Ahorrado",
                                   keyboard_type=ft.KeyboardType.NUMBER)
        edit_fecha = ft.TextField(value=a["fecha_limite"], label="Fecha límite")

        def guardar(e):
            try:
                meta_nueva = float(edit_meta.value)
                actual_nuevo = float(edit_actual.value)
            except:
                page.snack_bar = ft.SnackBar(ft.Text("Montos inválidos"), bgcolor="red")
                page.snack_bar.open = True
                return

            if actual_nuevo > meta_nueva:
                page.snack_bar = ft.SnackBar(ft.Text("El ahorrado excede la meta"), bgcolor="red")
                page.snack_bar.open = True
                return

            AhorroController.actualizar(
                a["id"],
                descripcion=edit_desc.value,
                monto_meta=meta_nueva,
                monto_actual=actual_nuevo,
                fecha_limite=edit_fecha.value
            )

            page.dialog.open = False
            cargar_ahorros()

        page.dialog = ft.AlertDialog(
            title=ft.Text("Editar ahorro"),
            content=ft.Column(
                controls=[edit_desc, edit_meta, edit_actual, edit_fecha],
                tight=True
            ),
            actions=[
                ft.TextButton("Guardar", on_click=guardar),
                ft.TextButton("Cancelar",
                              on_click=lambda e: setattr(page.dialog, "open", False)),
            ]
        )

        page.dialog.open = True
        page.update()

    # =====================================================================
    # TARJETA DE AHORRO – UI
    # =====================================================================
    def tarjeta_ahorro(a):

        progreso = 0
        if a["monto_meta"] > 0:
            progreso = min(a["monto_actual"] / a["monto_meta"], 1)

        return ft.Container(
            bgcolor="white",
            padding=15,
            border_radius=12,
            border=ft.border.all(1, COLORS["border"]),
            shadow=ft.BoxShadow(blur_radius=4, spread_radius=1, color="#00000020"),
            content=ft.Column(
                spacing=5,
                controls=[

                    ft.Text(a["descripcion"], size=16, weight="bold", color=COLORS["success"]),

                    ft.Text(f"Meta: ${a['monto_meta']:,.2f}", size=14),
                    ft.Text(f"Ahorrado: ${a['monto_actual']:,.2f}", size=14, color="green"),

                    ft.Text(f"Progreso: {progreso*100:.1f}%", size=16, weight="bold",
                            color=COLORS["primary"]),

                    ft.ProgressBar(
                        value=progreso,
                        color=COLORS["success"],
                        bgcolor="#DDDDDD",
                        height=10
                    ),

                    ft.Text(f"Fecha límite: {a['fecha_limite'] or 'Sin fecha'}", size=13,
                            color=COLORS["text_gray"]),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.IconButton(
                                icon=ft.Icons.EDIT,
                                icon_color=COLORS["primary"],
                                on_click=lambda e, x=a: editar_ahorro_dialog(x)
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                icon_color=COLORS["danger"],
                                on_click=lambda e, x=a["id"]: eliminar_ahorro(x)
                            ),
                        ]
                    )
                ]
            )
        )

    # =====================================================================
    # EXPORTACIÓN EXCEL / PDF (FUNCIONAL)
    # =====================================================================

    def descargar_excel(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_excel(ev.path)
                page.snack_bar = ft.SnackBar(
                    ft.Text("Excel generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte Excel",
            file_name="reporte_ahorros.xlsx",
            allowed_extensions=["xlsx"]
        )

    def descargar_pdf(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_pdf(ev.path)
                page.snack_bar = ft.SnackBar(
                    ft.Text("PDF generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte PDF",
            file_name="reporte_ahorros.pdf",
            allowed_extensions=["pdf"]
        )

    # =====================================================================
    # FORMULARIO + BOTONES EXPORTAR
    # =====================================================================
    formulario = ft.Column(
        spacing=15,
        controls=[
            ft.Text("Registrar nuevo ahorro", size=20, weight="bold"),
            descripcion,
            monto_meta,
            monto_actual,
            ft.Row([fecha_limite, boton_fecha], spacing=10),
            ft.ElevatedButton(
                "Guardar ahorro",
                icon=ft.Icons.SAVE,
                bgcolor=COLORS["success"],
                color="white",
                height=45,
                on_click=agregar_ahorro
            ),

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
            ], spacing=10)
        ]
    )

    cargar_ahorros()

    return ft.Column(
        spacing=20,
        controls=[
            formulario,
            ft.Text("Ahorros registrados", size=18, weight="bold"),
            lista
        ]
    )
