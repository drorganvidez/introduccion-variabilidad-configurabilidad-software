"""Utilidades compartidas por los scripts del capítulo 6."""
import logging
import sys
import warnings

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)


def cargar(ruta="gestor-tareas.uvl"):
    return FLAMAFeatureModel(ruta)


def seleccionadas(conf):
    """Conjunto de características elegidas en una configuración."""
    if isinstance(conf, dict):
        return {f for f, v in conf.items() if v}
    return set(conf.get_selected_elements())


def literales(conf, nombres):
    """Una configuración como conjunto de pares (característica, valor)."""
    sel = seleccionadas(conf)
    return {(f, f in sel) for f in nombres}


def pares_cubiertos(confs, nombres):
    """Todos los pares de literales que aparecen en alguna configuración."""
    cubiertos = set()
    for c in confs:
        lits = sorted(literales(c, nombres))
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                cubiertos.add((lits[i], lits[j]))
    return cubiertos
