from src.models.base import BaseModel

class Notificacion(BaseModel):
    table_name = "notificaciones"
    fields = {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "tipo": "TEXT NOT NULL",
        "mensaje": "TEXT NOT NULL",
        "fecha": "TEXT NOT NULL"
    }
