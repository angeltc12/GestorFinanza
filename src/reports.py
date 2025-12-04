# =============================================================================
#   FINANZAS MODULAR - REPORTES (COMPATIBLE 100% CON ANDROID)
#   Exportación a CSV para ingresos + gastos + ahorros + deudas
#   SIN openpyxl - SIN reportlab
# =============================================================================

import os
import csv
import sys
from datetime import datetime

# Controladores reales del sistema
from src.controllers.ingreso_controller import IngresoController
from src.controllers.gasto_controller import GastoController
from src.controllers.ahorro_controller import AhorroController
from src.controllers.deuda_controller import DeudaController

ES_ANDROID = sys.platform.startswith("android")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORTES_DIR = os.path.join(BASE_DIR, "reportes")
os.makedirs(REPORTES_DIR, exist_ok=True)


# =============================================================================
#   OBTENER TRANSACCIONES
# =============================================================================
def obtener_transacciones(fecha_inicio=None, fecha_fin=None, tipo_filtro=None):

    transacciones = []

    # INGRESOS
    for item in IngresoController.listar():
        transacciones.append({
            "tipo": "Ingreso",
            "descripcion": item["descripcion"],
            "monto": item["monto"],
            "fecha": item["fecha"],
            "categoria": "Ingreso",
        })

    # GASTOS
    for item in GastoController.listar():
        transacciones.append({
            "tipo": "Gasto",
            "descripcion": item["descripcion"],
            "monto": item["monto"],
            "fecha": item["fecha"],
            "categoria": "Gasto",
        })

    # AHORROS
    for item in AhorroController.listar():
        transacciones.append({
            "tipo": "Ahorro",
            "descripcion": item["descripcion"],
            "monto": item["monto_actual"],
            "fecha": item["fecha_limite"] or "Sin fecha",
            "categoria": "Ahorro",
        })

    # DEUDAS
    for item in DeudaController.listar():
        pendiente = item["monto_total"] - item["monto_pagado"]
        transacciones.append({
            "tipo": "Deuda",
            "descripcion": item["descripcion"],
            "monto": pendiente,
            "fecha": item["fecha_vencimiento"],
            "categoria": "Deuda",
        })

    # FILTROS
    if fecha_inicio:
        transacciones = [
            t for t in transacciones
            if t["fecha"] != "Sin fecha" and t["fecha"] >= fecha_inicio
        ]

    if fecha_fin:
        transacciones = [
            t for t in transacciones
            if t["fecha"] != "Sin fecha" and t["fecha"] <= fecha_fin
        ]

    if tipo_filtro:
        transacciones = [t for t in transacciones if t["tipo"] == tipo_filtro]

    transacciones.sort(key=lambda x: x["fecha"], reverse=True)
    return transacciones


# =============================================================================
#   EXPORTAR A CSV (ANDROID + WINDOWS + WEB)
# =============================================================================
def exportar_excel(nombre_archivo, fecha_inicio=None, fecha_fin=None, tipo=None):
    """
    Exporta un archivo CSV compatible en todos los sistemas
    (remplaza exportar_excel tradicional)
    """

    datos = obtener_transacciones(fecha_inicio, fecha_fin, tipo)

    if not datos:
        return None

    # Nombre seguro
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre = f"{nombre_archivo}_{fecha}.csv"

    ruta_archivo = os.path.join(REPORTES_DIR, nombre)

    # Columnas fijas
    columnas = ["tipo", "descripcion", "monto", "fecha", "categoria"]

    # Guardar CSV
    with open(ruta_archivo, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(columnas)

        for t in datos:
            writer.writerow([
                t["tipo"],
                t["descripcion"],
                t["monto"],
                t["fecha"],
                t["categoria"]
            ])

    print(f"[CSV] Generado correctamente: {ruta_archivo}")
    return ruta_archivo


# =============================================================================
#   EXPORTAR PDF (NO COMPATIBLE EN ANDROID)
#     → Para evitar error, dejamos función vacía
# =============================================================================
def exportar_pdf(*args, **kwargs):
    print("[PDF] No disponible en la versión móvil.")
    return None
