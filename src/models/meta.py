from src.models.base import BaseModel

class Meta(BaseModel):
    table_name = "metas"
    fields = {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "titulo": "TEXT NOT NULL",
        "monto_total": "REAL NOT NULL",
        "monto_actual": "REAL NOT NULL DEFAULT 0",
        "fecha_limite": "TEXT NOT NULL"
    }
