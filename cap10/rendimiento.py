"""Mide el tiempo de un uso típico del gestor en una muestra de
productos y ajusta un modelo de influencia lineal.

Uso: python rendimiento.py [n]
Mide 2n productos (80 si no se indica). Aprende con la primera
mitad y valida con la segunda.

Cada producto se ejecuta una vez para calentar y después se mide
REPETICIONES veces, en rondas, y se usa la mediana. Las dos mitades
se miden en las mismas rondas, para que una racha de carga del
ordenador afecte por igual al aprendizaje y a la validación. Los productos
que fallan por el error del capítulo se omiten. Los coeficientes
se ajustan por mínimos cuadrados y el intervalo de cada uno sale
de repetir el ajuste con 1000 remuestreos de los productos.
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

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

OPCIONES = ["Web", "JSON", "SQLite", "Correo", "Telegram",
            "CSV", "PDF", "OAuth", "EN"]
TAREAS = 100
REPETICIONES = 5


def una_vez(sel):
    """Milisegundos que tarda el producto en crear TAREAS tareas
    y exportarlas."""
    with tempfile.TemporaryDirectory() as carpeta:
        p = Producto(sel, carpeta)
        try:
            p.entrar("ana", "secreto")
            t = time.perf_counter()
            for i in range(TAREAS):
                p.nueva_tarea(f"tarea {i}", date(2026, 12, 15))
            p.exportar()
            return (time.perf_counter() - t) * 1000
        finally:
            p.cerrar()


def medir_muestra(muestra):
    """Matriz de diseño, medianas y posición en la muestra de cada
    producto que se ha podido medir."""
    validos, posiciones = [], []
    for k, sel in enumerate(muestra):  # calentamiento, descarta los que fallan
        try:
            una_vez(sel)
        except ValueError:
            continue
        validos.append(sel)
        posiciones.append(k)
    tiempos = [[] for _ in validos]
    for _ in range(REPETICIONES):  # rondas, para repartir el ruido
        for t, sel in zip(tiempos, validos):
            t.append(una_vez(sel))
    X = np.array([[1] + [int(o in sel) for o in OPCIONES]
                  for sel in validos])
    y = np.array([statistics.median(t) for t in tiempos])
    return X, y, np.array(posiciones)


def ajustar(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


fm = cargar()
n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
random.seed(7)
muestra = [{f for f, v in c.items() if v} for c in fm.sampling(2 * n)]
X_todo, y_todo, pos = medir_muestra(muestra)
aprende = pos < n
X, y = X_todo[aprende], y_todo[aprende]
Xp, yp = X_todo[~aprende], y_todo[~aprende]
print(f"aprendizaje {len(y)} productos, validación {len(yp)}")

beta = ajustar(X, y)
azar = np.random.default_rng(0)
remuestreos = []
for _ in range(1000):
    i = azar.integers(0, len(y), len(y))
    remuestreos.append(ajustar(X[i], y[i]))
bajo, alto = np.percentile(remuestreos, [2.5, 97.5], axis=0)
print(f"{'término':10} {'ms':>7}   intervalo del 95 %")
for nombre, b, lo, hi in zip(["base"] + OPCIONES, beta, bajo, alto):
    print(f"{nombre:10} {b:7.1f}   {lo:7.1f} a {hi:7.1f}")

pred = Xp @ beta
err = np.abs(pred - yp) / np.maximum(yp, 1)
print(f"error relativo mediano en validación {np.median(err):.0%}")
