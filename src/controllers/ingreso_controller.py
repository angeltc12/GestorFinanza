from src.models.ingreso import Ingreso


class IngresoController:

    @staticmethod
    def crear(descripcion, monto, fecha):
        Ingreso.insert(
            descripcion=descripcion,
            monto=monto,
            fecha=fecha
        )
        return {"ok": True}

    @staticmethod
    def listar():
        return Ingreso.all()

    @staticmethod
    def eliminar(id_registro):
        Ingreso.delete(id_registro)

    @staticmethod
    def actualizar(id_registro, descripcion, monto, fecha):
        Ingreso.update(
            id_registro,
            descripcion=descripcion,
            monto=monto,
            fecha=fecha
        )
