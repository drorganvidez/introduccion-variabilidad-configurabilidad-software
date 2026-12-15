"""Lista los modelos UVL de un directorio con características muertas.

Uso: python muertas.py <directorio>

Recorre el directorio de forma recursiva. Los modelos que flamapy
no consigue leer se informan aparte y no detienen el recorrido.
"""
import logging
import sys
from pathlib import Path

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

logging.disable(logging.WARNING)


def analiza(directorio):
    con_muertas, ilegibles = [], []
    for ruta in sorted(Path(directorio).rglob("*.uvl")):
        try:
            muertas = FLAMAFeatureModel(str(ruta)).dead_features(
                backend="auto")
        except Exception as error:
            ilegibles.append((ruta, error))
            continue
        if muertas:
            con_muertas.append((ruta, muertas))
    return con_muertas, ilegibles


if __name__ == "__main__":
    directorio = sys.argv[1] if len(sys.argv) > 1 else "."
    con_muertas, ilegibles = analiza(directorio)
    for ruta, muertas in con_muertas:
        print(f"{ruta}  {', '.join(muertas)}")
    for ruta, error in ilegibles:
        print(f"no se pudo leer {ruta}  {error}", file=sys.stderr)
    print(f"{len(con_muertas)} modelos con características muertas")
