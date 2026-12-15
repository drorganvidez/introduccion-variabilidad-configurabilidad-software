"""Mide el tiempo de un uso típico del gestor en una muestra de
productos y ajusta un modelo de influencia lineal.

Uso: python rendimiento.py [tamaño_muestra]
Los productos que fallan por el error del capítulo se omiten.
"""
import random
import statistics
import sys
import tempfile
import time
from datetime import date

import numpy as np

from comun import cargar
from gestor import Producto

OPCIONES = ["Web", "JSON", "SQLite", "Correo", "Telegram",
            "CSV", "PDF", "OAuth", "EN"]


def medir(sel, tareas=100, repeticiones=3):
    tiempos = []
    for _ in range(repeticiones):
        with tempfile.TemporaryDirectory() as carpeta:
            p = Producto(sel, carpeta)
            try:
                p.entrar("ana", "secreto")
                t = time.perf_counter()
                for i in range(tareas):
                    p.nueva_tarea(f"tarea {i}", date(2026, 12, 15))
                p.exportar()
                tiempos.append(time.perf_counter() - t)
            finally:
                p.cerrar()
    return statistics.median(tiempos) * 1000


def medir_muestra(muestra):
    filas, ms = [], []
    for c in muestra:
        sel = {f for f, v in c.items() if v}
        try:
            ms.append(medir(sel))
        except ValueError:
            continue
        filas.append([1] + [int(o in sel) for o in OPCIONES])
    return np.array(filas), np.array(ms)


fm = cargar()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
random.seed(7)
muestra = fm.sampling(2 * n)
X, y = medir_muestra(muestra[:n])
Xp, yp = medir_muestra(muestra[n:])
print(f"aprendizaje {len(y)} productos, validación {len(yp)}")

beta, *_ = np.linalg.lstsq(X, y, rcond=None)
print(f"{'término':10} {'ms':>8}")
for nombre, b in zip(["base"] + OPCIONES, beta):
    print(f"{nombre:10} {b:8.1f}")

pred = Xp @ beta
err = np.abs(pred - yp) / np.maximum(yp, 1)
print(f"error relativo mediano en validación {np.median(err):.0%}")
