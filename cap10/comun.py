"""Carga del modelo y prueba de humo de un producto del gestor."""
import logging
import sys
import tempfile
import warnings
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)

from gestor import Producto  # noqa: E402


def cargar(ruta="gestor-tareas.uvl"):
    return FLAMAFeatureModel(ruta)


def seleccionadas(conf):
    if isinstance(conf, (set, frozenset)):
        return set(conf)
    if isinstance(conf, dict):
        return {f for f, v in conf.items() if v}
    return set(conf.get_selected_elements())


def probar(conf):
    """Construye el producto y lo usa. Devuelve None o el error."""
    with tempfile.TemporaryDirectory() as carpeta:
        p = Producto(seleccionadas(conf), carpeta)
        try:
            p.entrar("ana", "secreto")
            p.nueva_tarea("Entregar práctica", date(2026, 12, 15))
            p.nueva_tarea("Revisar notas", date(2027, 1, 8))
            p.exportar()
            return None
        except Exception as e:  # noqa: BLE001
            return f"{type(e).__name__}: {e}"
        finally:
            p.cerrar()
