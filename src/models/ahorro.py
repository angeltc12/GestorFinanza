from src.models.base import BaseModel

class Ahorro(BaseModel):
    table_name = "ahorros"
    fields = {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "descripcion": "TEXT NOT NULL",
        "monto_meta": "REAL NOT NULL",
        "monto_actual": "REAL NOT NULL DEFAULT 0",
        "fecha_limite": "TEXT"
    }
