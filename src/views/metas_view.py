# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Vista: Gestión de Metas (CRUD + Progreso + Exportar Excel/PDF)
# =============================================================================

import flet as ft
from datetime import datetime
from src.controllers.meta_controller import MetaController
from src.config import COLORS
from src.reports import exportar_excel, exportar_pdf


def metas_view(page: ft.Page):

    page.scroll = True

    # ==========================================================
    # FILE PICKER PARA EXPORTACIÓN
    # ==========================================================
    file_picker = ft.FilePicker()
    page.overlay.append(file_picker)
    page.update()

    # ==========================================================
    # CAMPOS DEL FORMULARIO
    # ==========================================================
    titulo = ft.TextField(label="Título de la meta", filled=True, border_radius=10)
    monto_total = ft.TextField(
        label="Monto total",
        keyboard_type=ft.KeyboardType.NUMBER,
        filled=True,
        border_radius=10
    )
    fecha_limite = ft.TextField(
        label="Fecha límite",
        read_only=True,
        filled=True,
        border_radius=10
    )

    # ==========================================================
    # DATE PICKER
    # ==========================================================
    def abrir_calendario(e):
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

    boton_fecha = ft.IconButton(icon=ft.Icons.CALENDAR_MONTH, on_click=abrir_calendario)

    lista = ft.Column(spacing=12)

    # ==========================================================
    # CARGAR METAS
    # ==========================================================
    def cargar():
        lista.controls.clear()
        metas = MetaController.listar()
        for m in metas:
            lista.controls.append(tarjeta_meta(m))
        page.update()

    # ==========================================================
    # AGREGAR META
    # ==========================================================
    def agregar_meta(e):

        if not titulo.value.strip() or not monto_total.value.strip() or not fecha_limite.value.strip():
            page.snack_bar = ft.SnackBar(ft.Text("Completa todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            return

        try:
            monto_f = float(monto_total.value)
        except:
            page.snack_bar = ft.SnackBar(ft.Text("Monto inválido"), bgcolor="red")
            page.snack_bar.open = True
            return

        MetaController.crear(
            titulo.value,
            monto_f,
            fecha_limite.value
        )

        titulo.value = ""
        monto_total.value = ""
        fecha_limite.value = ""
        cargar()

    # ==========================================================
    # ELIMINAR META
    # ==========================================================
    def eliminar(id_meta):
        MetaController.eliminar(id_meta)
        cargar()

    # ==========================================================
    # EDITAR META
    # ==========================================================
    def editar_meta_dialog(meta):

        e_titulo = ft.TextField(value=meta["titulo"], label="Título")
        e_monto = ft.TextField(
            value=str(meta["monto_total"]),
            label="Monto total",
            keyboard_type=ft.KeyboardType.NUMBER
        )
        e_fecha = ft.TextField(value=meta["fecha_limite"], label="Fecha límite")

        def guardar(e):
            try:
                monto_nuevo = float(e_monto.value)
            except:
                page.snack_bar = ft.SnackBar(ft.Text("Monto inválido"), bgcolor="red")
                page.snack_bar.open = True
                return

            MetaController.actualizar(
                meta["id"],
                e_titulo.value,
                monto_nuevo,
                e_fecha.value
            )

            page.dialog.open = False
            cargar()

        page.dialog = ft.AlertDialog(
            title=ft.Text("Editar meta"),
            content=ft.Column([e_titulo, e_monto, e_fecha], tight=True),
            actions=[
                ft.TextButton("Guardar", on_click=guardar),
                ft.TextButton("Cancelar", on_click=lambda e: setattr(page.dialog, "open", False))
            ]
        )
        page.dialog.open = True
        page.update()

    # ==========================================================
    # AGREGAR PROGRESO
    # ==========================================================
    def agregar_progreso_dialog(meta):

        campo_progreso = ft.TextField(
            label="Monto a agregar",
            keyboard_type=ft.KeyboardType.NUMBER
        )

        def guardar(e):
            try:
                monto = float(campo_progreso.value)
            except:
                page.snack_bar = ft.SnackBar(ft.Text("Monto inválido"), bgcolor="red")
                page.snack_bar.open = True
                return

            MetaController.agregar_progreso(meta["id"], monto)
            page.dialog.open = False
            cargar()

        page.dialog = ft.AlertDialog(
            title=ft.Text(f"Agregar ahorro a: {meta['titulo']}"),
            content=campo_progreso,
            actions=[
                ft.TextButton("Guardar", on_click=guardar),
                ft.TextButton("Cancelar", on_click=lambda e: setattr(page.dialog, "open", False))
            ]
        )
        page.dialog.open = True
        page.update()

    # ==========================================================
    # TARJETA DE META
    # ==========================================================
    def tarjeta_meta(m):

        monto_actual = m.get("monto_actual", 0)
        progreso = min(monto_actual / m["monto_total"], 1) if m["monto_total"] > 0 else 0

        return ft.Container(
            bgcolor="white",
            padding=15,
            border_radius=12,
            shadow=ft.BoxShadow(blur_radius=4, spread_radius=1, color="#00000020"),
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(m["titulo"], size=18, weight="bold"),
                            ft.Row([
                                ft.IconButton(icon=ft.Icons.ADD, icon_color=COLORS["success"],
                                              tooltip="Agregar ahorro",
                                              on_click=lambda e, x=m: agregar_progreso_dialog(x)),
                                ft.IconButton(icon=ft.Icons.EDIT, icon_color=COLORS["primary"],
                                              on_click=lambda e, x=m: editar_meta_dialog(x)),
                                ft.IconButton(icon=ft.Icons.DELETE, icon_color=COLORS["danger"],
                                              on_click=lambda e, x=m["id"]: eliminar(x)),
                            ])
                        ]
                    ),

                    ft.Text(f"Meta total: ${m['monto_total']:,.2f}", color=COLORS["text_gray"]),
                    ft.Text(f"Fecha límite: {m['fecha_limite']}", color=COLORS["text_gray"]),

                    ft.ProgressBar(
                        value=progreso,
                        color=COLORS["primary"],
                        bgcolor="#E5E5E5"
                    ),

                    ft.Text(f"{progreso*100:.1f}% completado",
                            weight="bold",
                            color=COLORS["primary"])
                ]
            )
        )

    # ==========================================================
    # EXPORTACIÓN EXCEL / PDF
    # ==========================================================
    def exportar_excel_metas(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_excel(ev.path, tipo="Meta")
                page.snack_bar = ft.SnackBar(
                    ft.Text("Excel generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte Excel",
            file_name="reporte_metas.xlsx",
            allowed_extensions=["xlsx"]
        )

    def exportar_pdf_metas(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_pdf(ev.path, tipo="Meta")
                page.snack_bar = ft.SnackBar(
                    ft.Text("PDF generado ✔" if ok else "No hay datos para exportar"),
                    bgcolor="green" if ok else "red"
                )
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar reporte PDF",
            file_name="reporte_metas.pdf",
            allowed_extensions=["pdf"]
        )

    # ==========================================================
    # FORMULARIO FINAL
    # ==========================================================
    formulario = ft.Column(
        spacing=15,
        controls=[
            ft.Text("Registrar nueva meta", size=20, weight="bold"),
            titulo,
            monto_total,
            ft.Row([fecha_limite, boton_fecha]),
            ft.ElevatedButton("Guardar meta",
                              icon=ft.Icons.SAVE,
                              bgcolor=COLORS["primary"],
                              color="white",
                              height=45,
                              on_click=agregar_meta),

            ft.Row([
                ft.ElevatedButton("Exportar Excel",
                                  icon=ft.Icons.TABLE_VIEW,
                                  bgcolor=COLORS["primary"],
                                  color="white",
                                  on_click=exportar_excel_metas),

                ft.ElevatedButton("Exportar PDF",
                                  icon=ft.Icons.PICTURE_AS_PDF,
                                  bgcolor=COLORS["primary"],
                                  color="white",
                                  on_click=exportar_pdf_metas),
            ], spacing=10),
        ]
    )

    cargar()

    return ft.Column(
        spacing=20,
        controls=[
            formulario,
            ft.Divider(),
            ft.Text("Listado de metas", size=18, weight="bold"),
            lista
        ]
    )
