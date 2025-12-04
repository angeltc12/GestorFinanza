# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Archivo: database.py
#   Descripción: Manejador general de SQLite para todo el proyecto
# =============================================================================

import sqlite3
from pathlib import Path

# Ruta absoluta compatible con Windows, Linux, Android y Flet
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "finanzas_modular.db"


# -------------------------------
# CONEXIÓN GENERAL
# -------------------------------
def get_connection():
    """
    Retorna una conexión SQLite.
    Siempre usa la ruta absoluta DB_PATH.
    """
    return sqlite3.connect(DB_PATH)


# -------------------------------
# CREAR TODAS LAS TABLAS
# -------------------------------
def crear_todas_las_tablas():
    """
    Importa todos los modelos y ejecuta create_table()
    de forma automática.
    """
    from src.models import (
        Ingreso,
        Gasto,
        Deuda,
        Ahorro,
        Meta,
        Notificacion
    )

    modelos = [Ingreso, Gasto, Deuda, Ahorro, Meta, Notificacion]

    for modelo in modelos:
        modelo.create_table()

    print("✔ Todas las tablas han sido creadas correctamente.")


# -------------------------------
# VERIFICAR BASE DE DATOS
# -------------------------------
def verificar_bd():
    """
    Verifica si existe la base antes de iniciar la src.
    Si no existe, la crea automáticamente.
    """
    if not DB_PATH.exists():
        print("⚠ No existe la base de datos, creando...")
        crear_todas_las_tablas()
    else:
        print("✔ Base de datos encontrada:", DB_PATH)
