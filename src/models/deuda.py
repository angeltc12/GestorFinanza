from src.models.base import BaseModel

class Deuda(BaseModel):
    table_name = "deudas"
    fields = {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "descripcion": "TEXT NOT NULL",
        "monto_total": "REAL NOT NULL",
        "monto_pagado": "REAL NOT NULL DEFAULT 0",
        "fecha_vencimiento": "TEXT NOT NULL"
    }
