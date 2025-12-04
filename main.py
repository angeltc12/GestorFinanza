# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Archivo: main.py
# =============================================================================

import flet as ft
import asyncio
from src.database import verificar_bd
from src.config import APP_TITLE, get_theme, log

# Importación de vistas
from src.views.dashboard_view import dashboard_view
from src.views.ingresos_view import ingresos_view
from src.views.gastos_view import gastos_view
from src.views.deudas_view import deudas_view
from src.views.ahorros_view import ahorros_view
from src.views.metas_view import metas_view


def main(page: ft.Page):

    verificar_bd()

    page.title = APP_TITLE
    page.theme = get_theme()

    # ✔ ICONO: PC usa ruta completa, APK usa solo "icon.png"
    # El archivo 'icon.png' se busca en la carpeta definida por assets_dir (src/assets)
    page.window.icon = "icon.png"

    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO

    log("Iniciando aplicación Finanzas Modular...")

    contenido = ft.Column(expand=True)

    # SPLASH INTERNO (PC + APK)
    page.splash = ft.Container(
        bgcolor="black",
        alignment=ft.alignment.center,
        content=ft.Image(
            # ✔ Ruta válida para APK y PC (Flet usa la ruta relativa dentro de assets_dir)
            src="splash.png",
            width=260,
            height=260,
            fit=ft.ImageFit.CONTAIN
        )
    )
    page.update()

    # CAMBIO DE VISTA
    def cambiar_vista(index):

        rutas = [
            "dashboard",
            "ingresos",
            "gastos",
            "deudas",
            "ahorros",
            "metas"
        ]

        ruta = rutas[index]
        log(f"Navegando a {ruta}")

        contenido.controls.clear()

        if ruta == "dashboard":
            vista = dashboard_view(page)
        elif ruta == "ingresos":
            vista = ingresos_view(page)
        elif ruta == "gastos":
            vista = gastos_view(page)
        elif ruta == "deudas":
            vista = deudas_view(page)
        elif ruta == "ahorros":
            vista = ahorros_view(page)
        elif ruta == "metas":
            vista = metas_view(page)

        contenido.controls.append(vista)
        page.update()

    # NAVIGATION BAR
    navbar = ft.NavigationBar(
        selected_index=0,
        indicator_color="#1A73E8",
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Inicio"),
            ft.NavigationBarDestination(icon=ft.Icons.ADD_CARD, label="Ingresos"),
            ft.NavigationBarDestination(icon=ft.Icons.SHOPPING_CART, label="Gastos"),
            ft.NavigationBarDestination(icon=ft.Icons.WARNING, label="Deudas"),
            ft.NavigationBarDestination(icon=ft.Icons.SAVINGS, label="Ahorros"),
            ft.NavigationBarDestination(icon=ft.Icons.FLAG, label="Metas"),
        ],
        on_change=lambda e: cambiar_vista(e.control.selected_index)
    )

    page.add(contenido, navbar)

    # OCULTAR SPLASH Y MOSTRAR DASHBOARD
    async def cargar_dashboard():
        await asyncio.sleep(1.6)
        page.splash = None
        page.update()
        cambiar_vista(0)

    page.run_task(cargar_dashboard)

    log("Aplicación iniciada correctamente.")


if __name__ == "__main__":
    # ✔ IMPLEMENTACIÓN: Esto le indica a Flet que la carpeta 'src/assets'
    # contiene todos los archivos estáticos referenciados (icon.png y splash.png).
    ft.app(target=main, assets_dir="src/assets")