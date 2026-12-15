"""Lista los modelos UVL de un directorio con características muertas.

Uso: python muertas.py <directorio>

Recorre el directorio de forma recursiva. Los modelos que no admiten
ningún producto, en los que todas las características están muertas,
y los que flamapy no consigue leer se informan aparte y no detienen
el recorrido.
"""
import logging
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

logging.disable(logging.WARNING)


def analiza(directorio):
    con_muertas, vacios, ilegibles = [], [], []
    for ruta in sorted(Path(directorio).rglob("*.uvl")):
        try:
            fm = FLAMAFeatureModel(str(ruta))
            if not fm.satisfiable(backend="auto"):
                vacios.append(ruta)
                continue
            muertas = fm.dead_features(backend="auto")
        except Exception as error:
            ilegibles.append((ruta, error))
            continue
        if muertas:
            con_muertas.append((ruta, muertas))
    return con_muertas, vacios, ilegibles


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("uso: python muertas.py <directorio>", file=sys.stderr)
        sys.exit(2)
    directorio = sys.argv[1]
    con_muertas, vacios, ilegibles = analiza(directorio)
    for ruta, muertas in con_muertas:
        print(f"{ruta}  {', '.join(muertas)}")
    for ruta in vacios:
        print(f"{ruta}  no admite ningún producto")
    for ruta, error in ilegibles:
        print(f"no se pudo leer {ruta}  {error}", file=sys.stderr)
    print(f"{len(con_muertas)} modelos con características muertas")
