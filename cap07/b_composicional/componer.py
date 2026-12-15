"""Compone un producto con las características elegidas.

Copia el núcleo y solo los módulos de característica pedidos.
Cada característica pedida tiene que existir en el modelo UVL del
gestor y tener su módulo en gestor/caracteristicas.
Uso: python componer.py DESTINO Correo Telegram ...
"""
import difflib
import logging
import shutil
import sys
from pathlib import Path

from flamapy.metamodels.fm_metamodel.transformations import UVLReader

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ORIGEN = Path(__file__).parent / "gestor"
MATERIAL = Path(__file__).resolve().parents[2]
MODELO = MATERIAL / "modelos" / "gestor-tareas.uvl"


def caracteristicas(modelo=MODELO):
    """Nombres de las características del modelo UVL."""
    logging.disable(logging.WARNING)
    fm = UVLReader(str(modelo)).transform()
    return {f.name for f in fm.get_features()}


def comprobar(elegidas, modelo=MODELO):
    """Falla con un mensaje claro si algún nombre no sirve."""
    validas = caracteristicas(modelo)
    modulos = {f.stem for f in (ORIGEN / "caracteristicas").glob("*.py")
               if f.stem != "__init__"}
    for n in elegidas:
        if n not in validas:
            parecidas = difflib.get_close_matches(n, validas, 1)
            pista = f". ¿Querías decir {parecidas[0]}?" if parecidas else ""
            raise ValueError(f"{n} no es una característica del modelo"
                             f"{pista}")
        if n.lower() not in modulos:
            raise ValueError(f"{n} no tiene módulo en "
                             "gestor/caracteristicas")


def componer(destino, elegidas, modelo=MODELO):
    comprobar(elegidas, modelo)
    destino = Path(destino) / "gestor"
    shutil.rmtree(destino, ignore_errors=True)
    ignorar = shutil.ignore_patterns("__pycache__")
    shutil.copytree(ORIGEN, destino, ignore=ignorar)
    modulos = {n.lower() for n in elegidas}
    for f in (destino / "caracteristicas").glob("*.py"):
        if f.stem != "__init__" and f.stem not in modulos:
            f.unlink()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Uso: python componer.py DESTINO Correo Telegram ...")
    try:
        componer(sys.argv[1], sys.argv[2:])
    except ValueError as e:
        sys.exit(f"error. {e}")
