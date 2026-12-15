"""Analiza todos los modelos UVL de una carpeta con flamapy.

Uso
    python analizar_carpeta.py carpeta [segundos]

Para cada fichero .uvl imprime en CSV el número de
características y el de configuraciones. Si el recuento tarda más del límite
(60 segundos por defecto), lo marca como no terminado. La columna exacto
vale no cuando flamapy avisa de que el recuento deja fuera restricciones
que no son booleanas, como las aritméticas sobre atributos. Ese número
no es el de configuraciones válidas del modelo.
"""
import csv
import logging
import multiprocessing as mp
import sys
import warnings
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
logging.disable(logging.WARNING)


def analizar(ruta, cola):
    from flamapy.interfaces.python.flamapy_feature_model import (
        FLAMAFeatureModel)
    try:
        with warnings.catch_warnings(record=True) as avisos:
            warnings.simplefilter("always")
            fm = FLAMAFeatureModel(str(ruta))
            n = len(fm.fm_model.get_features())
            total = fm.configurations_number()
        exacto = not any("not exact" in str(a.message) for a in avisos)
        cola.put((n, total, "si" if exacto else "no"))
    except Exception as e:  # modelo que flamapy no puede leer
        cola.put(("error", type(e).__name__, ""))


def con_limite(ruta, segundos):
    cola = mp.Queue()
    p = mp.Process(target=analizar, args=(ruta, cola))
    p.start()
    p.join(segundos)
    if p.is_alive():
        p.terminate()
        return ("", "no terminado", "")
    return cola.get()


def main():
    carpeta = Path(sys.argv[1])
    segundos = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    salida = csv.writer(sys.stdout)
    salida.writerow(["modelo", "caracteristicas",
                     "configuraciones", "exacto"])
    for ruta in sorted(carpeta.rglob("*.uvl")):
        salida.writerow([ruta.name, *con_limite(ruta, segundos)])


if __name__ == "__main__":
    main()
