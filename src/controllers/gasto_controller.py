from src.models.gasto import Gasto


class GastoController:

    @staticmethod
    def crear(descripcion, monto, fecha):
        Gasto.insert(
            descripcion=descripcion,
            monto=monto,
            fecha=fecha
        )

    @staticmethod
    def listar():
        return Gasto.all()

    @staticmethod
    def eliminar(id_registro):
        Gasto.delete(id_registro)

    @staticmethod
    def actualizar(id_registro, descripcion, monto, fecha):
        Gasto.update(
            id_registro,
            descripcion=descripcion,
            monto=monto,
            fecha=fecha
        )
