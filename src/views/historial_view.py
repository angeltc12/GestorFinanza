# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Vista: Historial General (Ingresos, Gastos, Metas, Ahorros, Deudas)
#   DataTable + Filtros + Exportación PDF/Excel
# =============================================================================

import flet as ft
from datetime import datetime
from src.controllers.ingreso_controller import IngresoController
from src.controllers.gasto_controller import GastoController
from src.controllers.ahorro_controller import AhorroController
from src.controllers.deuda_controller import DeudaController
from src.controllers.meta_controller import MetaController
from src.controllers.categoria_controller import CategoriaController
from src.reports import exportar_excel, exportar_pdf
from src.config import COLORS


def historial_view(page: ft.Page):

    page.scroll = True

    # ======================================================
    # FILE PICKER PARA EXPORTACIÓN
    # ======================================================
    file_picker = ft.FilePicker()
    page.overlay.append(file_picker)
    page.update()

    # ======================================================
    # COMBINAR TODAS LAS TABLAS EN UNA LISTA
    # ======================================================
    def obtener_todas():

        data = []

        # INGRESOS -----------------------------------------
        for r in IngresoController.listar():
            data.append({
                "id": r["id"],
                "tipo": "Ingreso",
                "descripcion": r["descripcion"],
                "monto": r["monto"],
                "fecha": r["fecha"],
                "categoria": r.get("categoria", "—")
            })

        # GASTOS --------------------------------------------
        for r in GastoController.listar():
            data.append({
                "id": r["id"],
                "tipo": "Gasto",
                "descripcion": r["descripcion"],
                "monto": r["monto"],
                "fecha": r["fecha"],
                "categoria": r.get("categoria", "—")
            })

        # AHORROS -------------------------------------------
        for r in AhorroController.listar():
            data.append({
                "id": r["id"],
                "tipo": "Ahorro",
                "descripcion": r["descripcion"],
                "monto": r["monto_actual"],
                "fecha": r.get("fecha_limite", "—"),
                "categoria": "—"
            })

        # DEUDAS --------------------------------------------
        for r in DeudaController.listar():
            data.append({
                "id": r["id"],
                "tipo": "Deuda",
                "descripcion": r["descripcion"],
                "monto": r["monto_total"],
                "fecha": r["fecha_vencimiento"],
                "categoria": "—"
            })

        # METAS ---------------------------------------------
        for r in MetaController.listar():
            data.append({
                "id": r["id"],
                "tipo": "Meta",
                "descripcion": r["titulo"],
                "monto": r["monto_total"],
                "fecha": r["fecha_limite"],
                "categoria": "—"
            })

        # Ordenar por fecha descendente cuando sea posible
        try:
            data.sort(key=lambda x: x["fecha"], reverse=True)
        except:
            pass

        return data

    # Lista base
    lista_original = obtener_todas()
    lista_filtrada = lista_original.copy()

    # ======================================================
    # FILTROS DE LA TABLA
    # ======================================================

    filtro_tipo = ft.Dropdown(
        label="Tipo",
        options=[
            ft.dropdown.Option("Todo"),
            ft.dropdown.Option("Ingreso"),
            ft.dropdown.Option("Gasto"),
            ft.dropdown.Option("Ahorro"),
            ft.dropdown.Option("Deuda"),
            ft.dropdown.Option("Meta")
        ],
        value="Todo",
        filled=True,
        border_radius=10
    )

    filtro_categoria = ft.Dropdown(
        label="Categoría",
        options=[ft.dropdown.Option("Todas")] +
                [ft.dropdown.Option(c["nombre"]) for c in CategoriaController.listar()],
        value="Todas",
        filled=True,
        border_radius=10
    )

    fecha_inicio = ft.TextField(label="Fecha inicio", read_only=True, border_radius=10, filled=True)
    fecha_fin = ft.TextField(label="Fecha fin", read_only=True, border_radius=10, filled=True)

    # Datepicker para intervalo
    def abrir_inicio(e):
        page.open(dp_inicio)

    def abrir_fin(e):
        page.open(dp_fin)

    def seleccionar_inicio(e):
        if e.control.value:
            fecha_inicio.value = e.control.value.strftime("%Y-%m-%d")
            fecha_inicio.update()

    def seleccionar_fin(e):
        if e.control.value:
            fecha_fin.value = e.control.value.strftime("%Y-%m-%d")
            fecha_fin.update()

    dp_inicio = ft.DatePicker(on_change=seleccionar_inicio)
    dp_fin = ft.DatePicker(on_change=seleccionar_fin)

    boton_inicio = ft.IconButton(icon=ft.Icons.CALENDAR_MONTH, on_click=abrir_inicio)
    boton_fin = ft.IconButton(icon=ft.Icons.CALENDAR_MONTH, on_click=abrir_fin)

    # ======================================================
    # DATATABLE
    # ======================================================

    tabla = ft.DataTable(
        border=ft.border.all(1, COLORS["border"]),
        columns=[
            ft.DataColumn(ft.Text("Tipo")),
            ft.DataColumn(ft.Text("Descripción")),
            ft.DataColumn(ft.Text("Monto")),
            ft.DataColumn(ft.Text("Fecha")),
            ft.DataColumn(ft.Text("Categoría")),
        ],
        rows=[]
    )

    def cargar_tabla():

        tabla.rows.clear()

        for item in lista_filtrada:
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(item["tipo"])),
                        ft.DataCell(ft.Text(item["descripcion"])),
                        ft.DataCell(ft.Text(f"${item['monto']:,.2f}")),
                        ft.DataCell(ft.Text(item["fecha"])),
                        ft.DataCell(ft.Text(item["categoria"])),
                    ]
                )
            )

        tabla.update()

    cargar_tabla()

    # ======================================================
    # APLICAR FILTROS
    # ======================================================
    def aplicar_filtros(e=None):
        nonlocal lista_filtrada
        lista_filtrada = lista_original.copy()

        # Filtro por tipo
        if filtro_tipo.value != "Todo":
            lista_filtrada = [x for x in lista_filtrada if x["tipo"] == filtro_tipo.value]

        # Filtro por categoría
        if filtro_categoria.value != "Todas":
            lista_filtrada = [x for x in lista_filtrada if x["categoria"] == filtro_categoria.value]

        # Filtro por fechas
        if fecha_inicio.value and fecha_fin.value:
            lista_filtrada = [
                x for x in lista_filtrada
                if fecha_inicio.value <= x["fecha"] <= fecha_fin.value
            ]

        cargar_tabla()

    filtro_tipo.on_change = aplicar_filtros
    filtro_categoria.on_change = aplicar_filtros

    # ======================================================
    # EXPORTAR ARCHIVOS
    # ======================================================
    def exportar_excel_historial(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_excel(ev.path)
                msg = "Excel generado ✔" if ok else "No hay datos para exportar"
                color = "green" if ok else "red"
                page.snack_bar = ft.SnackBar(ft.Text(msg), bgcolor=color)
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar Excel",
            file_name="historial.xlsx",
            allowed_extensions=["xlsx"]
        )

    def exportar_pdf_historial(e):

        def on_save(ev):
            if ev.path:
                ok = exportar_pdf(ev.path)
                msg = "PDF generado ✔" if ok else "No hay datos para exportar"
                color = "green" if ok else "red"
                page.snack_bar = ft.SnackBar(ft.Text(msg), bgcolor=color)
                page.snack_bar.open = True
                page.update()

        file_picker.on_save = on_save
        file_picker.save_file(
            dialog_title="Guardar PDF",
            file_name="historial.pdf",
            allowed_extensions=["pdf"]
        )

    # ======================================================
    # UI FINAL
    # ======================================================
    return ft.Column(
        spacing=20,
        controls=[
            ft.Text("Historial General de Movimientos", size=22, weight="bold"),

            ft.Row([
                filtro_tipo,
                filtro_categoria,
            ], spacing=10),

            ft.Row([
                fecha_inicio, boton_inicio,
                fecha_fin, boton_fin,
            ], spacing=10),

            ft.ElevatedButton(
                "Aplicar filtros",
                icon=ft.Icons.FILTER_ALT,
                bgcolor=COLORS["primary"],
                color="white",
                on_click=aplicar_filtros
            ),

            ft.Row([
                ft.ElevatedButton(
                    "Exportar Excel",
                    icon=ft.Icons.TABLE_VIEW,
                    bgcolor=COLORS["primary"],
                    color="white",
                    on_click=exportar_excel_historial
                ),
                ft.ElevatedButton(
                    "Exportar PDF",
                    icon=ft.Icons.PICTURE_AS_PDF,
                    bgcolor=COLORS["primary"],
                    color="white",
                    on_click=exportar_pdf_historial
                )
            ]),

            tabla
        ]
    )
