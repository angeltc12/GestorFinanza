import flet as ft
import os

# Define la ruta relativa del icono dentro de la carpeta 'assets'
# Flet espera que los assets estén en la carpeta definida por 'app.add_assets_dir()'
# Si tu proyecto base está en GestorFinanza/, Flet buscará la carpeta 'assets/' a ese nivel.
ICONO_PATH = "assets/icon.png"

class ApiLogo(ft.Container):
    """
    Widget modular para mostrar el icono de la aplicación.
    """
    def __init__(self, size=40):
        super().__init__(
            # El control que realmente muestra la imagen
            content=ft.Image(
                src=ICONO_PATH,  # Usa la ruta relativa definida arriba
                width=size,
                height=size,
                fit=ft.ImageFit.CONTAIN,
            ),
            # Propiedades del contenedor para el margen o alineación
            margin=ft.margin.only(right=10)
        )