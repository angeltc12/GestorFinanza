# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Framework: Flet 0.28.3
#   Python: 3.12
#   Archivo: config.py
#   Descripción: Configuraciones globales, colores, rutas y constantes del sistema
# =============================================================================

import flet as ft
from datetime import datetime
from pathlib import Path


# ---------------------------
# INFORMACIÓN DEL SISTEMA
# ---------------------------
VERSION = "0.28.3"
APP_TITLE = "Finanzas Modular"
APP_AUTHOR = "Miguel Ángel"
APP_DESCRIPTION = "Gestor financiero modular con Flet"

# ---------------------------
# MODO DE EJECUCIÓN
# ---------------------------
APP_MODE = "development"   # "development" / "production"
DEBUG = True if APP_MODE == "development" else False


# ---------------------------
# PALETA DE COLORES
# ---------------------------
COLORS = {
    "primary": "#1A73E8",
    "danger":  "#D93025",
    "warning": "#F9AB00",
    "success": "#188038",

    "background": "#F1F3F4",
    "card_bg":   "#FFFFFF",
    "text_dark": "#202124",
    "text_gray": "#5F6368",
    "border":    "#DADCE0",
}

# ---------------------------
# ESTILOS GLOBALES
# ---------------------------
SIZES = {
    "padding": 15,
    "radius": 12,
    "card_height": 110,
    "text_title": 24,
    "text_subtitle": 18
}

# ---------------------------
# RUTAS PARA NAVEGACIÓN
# ---------------------------
ROUTES = {
    "dashboard": "/dashboard",
    "ingresos": "/ingresos",
    "gastos": "/gastos",
    "deudas": "/deudas",
    "ahorros": "/ahorros",
    "metas": "/metas",
}

# ---------------------------
# CONFIGURACIÓN DE LA BASE
# ---------------------------
DB_NAME = "finanzas_modular.db"


# ---------------------------
# TEMA GLOBAL PARA FLET
# ---------------------------
def get_theme():
    return ft.Theme(
        color_scheme_seed=COLORS["primary"],
        font_family="Roboto"
    )


# ============================================================================
# SISTEMA DE LOGS PROFESIONAL (AUTO-CREACIÓN + RUTAS ABSOLUTAS)
# ============================================================================
LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_FILE = LOG_DIR / "src.log"

# Crear carpeta logs si no existe
LOG_DIR.mkdir(exist_ok=True)

# Crear archivo si no existe
if not LOG_FILE.exists():
    LOG_FILE.touch()


def log(text: str):
    """
    Sistema de logs profesional.
    - Siempre guarda en logs/src.log.
    - En modo DEBUG también imprime por consola.
    - Usa fechas exactas.
    - A prueba de errores.
    """

    mensaje = f"[LOG {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {text}"

    if DEBUG:
        print(mensaje)

    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(mensaje + "\n")
    except Exception as e:
        print(f"[ERROR-LOG]: No se pudo escribir el log → {e}")
