# src/controllers/categoria_controller.py
from src.database import Database

class CategoriaController:

    @staticmethod
    def listar():
        db = Database()
        query = "SELECT * FROM categorias ORDER BY nombre ASC"
        return db.consultar(query)

    @staticmethod
    def crear(nombre, tipo):
        db = Database()
        query = "INSERT INTO categorias (nombre, tipo) VALUES (?, ?)"
        db.ejecutar(query, (nombre, tipo))

    @staticmethod
    def actualizar(id_cat, nombre, tipo):
        db = Database()
        query = "UPDATE categorias SET nombre=?, tipo=? WHERE id=?"
        db.ejecutar(query, (nombre, tipo, id_cat))

    @staticmethod
    def eliminar(id_cat):
        db = Database()
        query = "DELETE FROM categorias WHERE id=?"
        db.ejecutar(query, (id_cat,))
