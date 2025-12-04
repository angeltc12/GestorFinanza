import flet as ft
import os

# Define la ruta relativa de la imagen de inicio dentro de la carpeta 'assets'
# Asume que Flet buscará en una carpeta 'assets/' a nivel de la raíz del proyecto.
SPLASH_PATH = "assets/splash.png"

class SplashImage(ft.Container):
    """
    Widget modular para mostrar la imagen de la pantalla de inicio (splash screen).
    """
    def __init__(self, height=300):
        super().__init__(
            # El control que realmente muestra la imagen
            content=ft.Image(
                src=SPLASH_PATH,  # Usa la ruta relativa definida arriba
                height=height,    # Usa la altura que se le pase
                width=ft.FLEXIBLE, # Hace que la imagen se adapte al ancho disponible
                fit=ft.ImageFit.CONTAIN, # Ajusta la imagen dentro del contenedor
            ),
            # Propiedades del contenedor
            alignment=ft.alignment.center, # Centra la imagen dentro de este contenedor
            expand=True # Permite que el contenedor ocupe el máximo espacio posible
        )

# Si quieres que la imagen siempre ocupe todo el espacio de la ventana:
# class FullScreenSplash(SplashImage):
#     def __init__(self):
#         super().__init__(height=None) # Pasa None o un valor grande si quieres full height