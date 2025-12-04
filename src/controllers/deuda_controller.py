from src.models.deuda import Deuda


class DeudaController:

    @staticmethod
    def crear(descripcion, monto_total, monto_pagado, fecha_vencimiento):
        Deuda.insert(
            descripcion=descripcion,
            monto_total=monto_total,
            monto_pagado=monto_pagado,
            fecha_vencimiento=fecha_vencimiento
        )

    @staticmethod
    def listar():
        return Deuda.all()

    @staticmethod
    def eliminar(id_registro):
        Deuda.delete(id_registro)

    @staticmethod
    def actualizar(id_registro, descripcion, monto_total, monto_pagado, fecha_vencimiento):
        Deuda.update(
            id_registro,
            descripcion=descripcion,
            monto_total=monto_total,
            monto_pagado=monto_pagado,
            fecha_vencimiento=fecha_vencimiento
        )
