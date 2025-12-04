# =============================================================================
#   FINANZAS MODULAR - v0.28.3
#   Controlador: MetaController (ROBUSTO Y COMPLETO)
# =============================================================================

from src.models.meta import Meta # Asume que esta clase existe y maneja la DB
import traceback

class MetaController:
    """Maneja la lógica de negocio y las interacciones CRUD para las Metas."""

    @staticmethod
    def crear(titulo, monto_total, fecha_limite):
        """Crea una nueva meta e inicializa el monto actual a cero."""
        try:
            Meta.insert(
                titulo=titulo,
                monto_total=monto_total,
                monto_actual=0,          # progreso inicial
                fecha_limite=fecha_limite
            )
        except Exception as e:
            print(f"ERROR: Fallo al crear la meta. {traceback.format_exc()}")
            raise e # Lanza el error para que la vista lo muestre en el SnackBar

    @staticmethod
    def listar():
        """Devuelve todas las metas guardadas."""
        try:
            return Meta.all()
        except Exception as e:
            print(f"ERROR: Fallo al listar las metas. {traceback.format_exc()}")
            # Devolver lista vacía si falla la lectura para evitar que la vista crashee
            return []

    @staticmethod
    def eliminar(id_registro):
        """Elimina una meta por su ID."""
        try:
            Meta.delete(id_registro)
        except Exception as e:
            print(f"ERROR: Fallo al eliminar la meta. {traceback.format_exc()}")
            raise e

    @staticmethod
    def actualizar(id_registro, titulo, monto_total, fecha_limite):
        """Actualiza los campos principales de una meta."""
        try:
            Meta.update(
                id_registro,
                titulo=titulo,
                monto_total=monto_total,
                fecha_limite=fecha_limite
            )
        except Exception as e:
            print(f"ERROR: Fallo al actualizar la meta. {traceback.format_exc()}")
            raise e

    # ----------------------------------------
    # AGREGAR PROGRESO (Lógica de acumulación)
    # ----------------------------------------
    @staticmethod
    def agregar_progreso(id_meta, monto_sumar):
        """Suma el monto_sumar al monto_actual de la meta, forzando el límite al monto total."""
        try:
            # 1. Obtener el estado actual de la meta
            meta = Meta.get(id_meta)
            if not meta or monto_sumar <= 0:
                return

            monto_total = meta["monto_total"]

            # 2. Calcular el nuevo monto, asegurando que no exceda el total
            nuevo_monto = meta["monto_actual"] + monto_sumar
            monto_actualizado = min(nuevo_monto, monto_total)

            # 3. Actualizar la base de datos
            Meta.update(
                id_meta,
                monto_actual=monto_actualizado
            )
        except Exception as e:
            print(f"ERROR: Fallo al agregar progreso. {traceback.format_exc()}")
            raise e