"""Compone un producto con las características elegidas.

Copia el núcleo y solo los módulos de característica pedidos.
Uso: python componer.py DESTINO Correo Telegram ...
"""
import shutil
import sys
from pathlib import Path

ORIGEN = Path(__file__).parent / "gestor"


def componer(destino, elegidas):
    destino = Path(destino) / "gestor"
    shutil.rmtree(destino, ignore_errors=True)
    ignorar = shutil.ignore_patterns("__pycache__")
    shutil.copytree(ORIGEN, destino, ignore=ignorar)
    modulos = {n.lower() for n in elegidas}
    for f in (destino / "caracteristicas").glob("*.py"):
        if f.stem != "__init__" and f.stem not in modulos:
            f.unlink()


if __name__ == "__main__":
    componer(sys.argv[1], sys.argv[2:])
