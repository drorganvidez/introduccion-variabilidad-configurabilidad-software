"""¿Con qué frecuencia una muestra aleatoria de tamaño n contiene
al menos un producto que falla? Se repite con 500 semillas.

Uso: python deteccion.py
"""
import random
import sys
from math import comb

from comun import cargar, probar

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = cargar()
todas = fm.configurations()
falla = {frozenset(c.get_selected_elements()): probar(c) is not None
         for c in todas}
malos = sum(falla.values())
print(f"{malos} de {len(todas)} productos fallan")

for n in (3, 5, 13, 20):
    aciertos = 0
    for semilla in range(500):
        random.seed(semilla)
        m = fm.sampling(n)
        if any(falla[frozenset(f for f, v in c.items() if v)]
               for c in m):
            aciertos += 1
    teoria = 1 - comb(len(todas) - malos, n) / comb(len(todas), n)
    print(f"n={n:2d} detecta en {aciertos}/500 repeticiones,"
          f" teoría {teoria:.3f}")

for semilla in range(5):
    m = fm.covering_array(2, seed=semilla)
    detectan = sum(probar(c) is not None for c in m)
    print(f"covering array semilla {semilla}: {len(m)} productos,"
          f" {detectan} fallan")
