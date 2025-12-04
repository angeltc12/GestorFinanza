# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Vista: Gestión de Categorías (Ingreso / Gasto)
# =============================================================================

import flet as ft
from src.controllers.categoria_controller import CategoriaController
from src.config import COLORS


def categorias_view(page: ft.Page):

    page.scroll = True

    # ============================================
    # CAMPOS DEL FORMULARIO
    # ============================================
    nombre = ft.TextField(
        label="Nombre de categoría",
        filled=True,
        border_radius=10
    )

    tipo = ft.Dropdown(
        label="Tipo de categoría",
        border_radius=10,
        filled=True,
        options=[
            ft.dropdown.Option("Ingreso"),
            ft.dropdown.Option("Gasto"),
        ]
    )

    lista = ft.Column(spacing=12)

    # ============================================
    # CARGAR CATEGORÍAS
    # ============================================
    def cargar():
        lista.controls.clear()

        for c in CategoriaController.listar():
            lista.controls.append(tarjeta_categoria(c))

        page.update()

    # ============================================
    # GUARDAR NUEVA CATEGORÍA
    # ============================================
    def agregar_categoria(e):

        if not nombre.value.strip() or not tipo.value:
            page.snack_bar = ft.SnackBar(ft.Text("Completa todos los campos"), bgcolor="red")
            page.snack_bar.open = True
            return

        CategoriaController.crear(nombre.value, tipo.value)
        nombre.value = ""
        tipo.value = None

        cargar()

        page.snack_bar = ft.SnackBar(ft.Text("Categoría registrada ✔"), bgcolor=COLORS["success"])
        page.snack_bar.open = True

    # ============================================
    # EDITAR CATEGORÍA
    # ============================================
    def editar_dialog(cat):

        e_nombre = ft.TextField(value=cat["nombre"], label="Nombre")
        e_tipo = ft.Dropdown(
            label="Tipo",
            options=[
                ft.dropdown.Option("Ingreso"),
                ft.dropdown.Option("Gasto"),
            ],
            value=cat["tipo"]
        )

        def guardar(e):
            if not e_nombre.value.strip():
                return

            CategoriaController.actualizar(cat["id"], e_nombre.value, e_tipo.value)
            page.dialog.open = False
            cargar()

        page.dialog = ft.AlertDialog(
            title=ft.Text("Editar categoría"),
            content=ft.Column([e_nombre, e_tipo], tight=True),
            actions=[
                ft.TextButton("Guardar", on_click=guardar),
                ft.TextButton("Cancelar",
                              on_click=lambda e: setattr(page.dialog, "open", False))
            ]
        )
        page.dialog.open = True
        page.update()

    # ============================================
    # ELIMINAR CATEGORÍA
    # ============================================
    def eliminar(id_cat):
        CategoriaController.eliminar(id_cat)
        cargar()

    # ============================================
    # TARJETA VISUAL
    # ============================================
    def tarjeta_categoria(c):

        color_tipo = COLORS["success"] if c["tipo"] == "Ingreso" else COLORS["danger"]

        return ft.Container(
            bgcolor="white",
            border_radius=10,
            padding=12,
            border=ft.border.all(1, COLORS["border"]),
            shadow=ft.BoxShadow(blur_radius=4, spread_radius=1, color="#00000020"),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[

                    ft.Column([
                        ft.Text(c["nombre"], size=16, weight="bold"),
                        ft.Text(c["tipo"], color=color_tipo)
                    ]),

                    ft.Row([
                        ft.IconButton(
                            icon=ft.Icons.EDIT,
                            icon_color=COLORS["primary"],
                            on_click=lambda e, x=c: editar_dialog(x)
                        ),
                        ft.IconButton(
                            icon=ft.Icons.DELETE,
                            icon_color=COLORS["danger"],
                            on_click=lambda e, x=c["id"]: eliminar(x)
                        )
                    ])
                ]
            )
        )

    # ============================================
    # LAYOUT FINAL
    # ============================================
    cargar()

    return ft.Column(
        spacing=20,
        controls=[
            ft.Text("Gestión de Categorías", size=22, weight="bold"),
            nombre,
            tipo,
            ft.ElevatedButton(
                "Guardar categoría",
                icon=ft.Icons.SAVE,
                bgcolor=COLORS["primary"],
                color="white",
                on_click=agregar_categoria
            ),
            ft.Divider(),
            ft.Text("Listado de categorías creadas", size=18, weight="bold"),
            lista
        ]
    )
2