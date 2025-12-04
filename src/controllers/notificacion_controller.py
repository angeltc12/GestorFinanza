from src.models.notificacion import Notificacion


class NotificacionController:

    @staticmethod
    def crear(tipo, mensaje, fecha):
        Notificacion.insert(
            tipo=tipo,
            mensaje=mensaje,
            fecha=fecha
        )

    @staticmethod
    def listar():
        return Notificacion.all()
