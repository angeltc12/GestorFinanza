from src.models.ahorro import Ahorro


class AhorroController:

    @staticmethod
    def crear(descripcion, monto_meta, monto_actual, fecha_limite):
        Ahorro.insert(
            descripcion=descripcion,
            monto_meta=monto_meta,
            monto_actual=monto_actual,
            fecha_limite=fecha_limite
        )

    @staticmethod
    def listar():
        return Ahorro.all()

    @staticmethod
    def eliminar(id_registro):
        Ahorro.delete(id_registro)

    @staticmethod
    def actualizar(id_registro, descripcion, monto_meta, monto_actual, fecha_limite):
        Ahorro.update(
            id_registro,
            descripcion=descripcion,
            monto_meta=monto_meta,
            monto_actual=monto_actual,
            fecha_limite=fecha_limite
        )
