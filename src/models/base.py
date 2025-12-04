# =============================================================================
#   FINANZAS MODULAR - ORM simple para SQLite
# =============================================================================

import sqlite3
from src.database import get_connection


class BaseModel:
    table_name = ""
    fields = {}  # dict: nombre → tipo_sql

    @classmethod
    def create_table(cls):
        columnas = ", ".join([f"{nombre} {tipo}" for nombre, tipo in cls.fields.items()])
        sql = f"CREATE TABLE IF NOT EXISTS {cls.table_name} ({columnas});"

        conn = get_connection()
        conn.execute(sql)
        conn.commit()
        conn.close()

    @classmethod
    def insert(cls, **kwargs):
        columnas = ", ".join(kwargs.keys())
        valores = tuple(kwargs.values())
        placeholders = ", ".join(["?"] * len(kwargs))

        sql = f"INSERT INTO {cls.table_name} ({columnas}) VALUES ({placeholders})"

        conn = get_connection()
        conn.execute(sql, valores)
        conn.commit()
        conn.close()

    @classmethod
    def update(cls, id, **kwargs):
        sets = ", ".join([f"{k}=?" for k in kwargs.keys()])
        valores = tuple(kwargs.values()) + (id,)

        sql = f"UPDATE {cls.table_name} SET {sets} WHERE id=?"

        conn = get_connection()
        conn.execute(sql, valores)
        conn.commit()
        conn.close()

    @classmethod
    def delete(cls, id):
        conn = get_connection()
        conn.execute(f"DELETE FROM {cls.table_name} WHERE id=?", (id,))
        conn.commit()
        conn.close()

    @classmethod
    def all(cls):
        conn = get_connection()
        cur = conn.execute(f"SELECT * FROM {cls.table_name}")
        columnas = [desc[0] for desc in cur.description]
        filas = cur.fetchall()
        conn.close()

        return [dict(zip(columnas, fila)) for fila in filas]
