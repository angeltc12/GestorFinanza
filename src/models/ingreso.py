from src.models.base import BaseModel

class Ingreso(BaseModel):
    table_name = "ingresos"
    fields = {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "descripcion": "TEXT NOT NULL",
        "monto": "REAL NOT NULL",
        "fecha": "TEXT NOT NULL"
    }
