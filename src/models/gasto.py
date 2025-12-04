from src.models.base import BaseModel

class Gasto(BaseModel):
    table_name = "gastos"
    fields = {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "descripcion": "TEXT NOT NULL",
        "monto": "REAL NOT NULL",
        "fecha": "TEXT NOT NULL"
    }
