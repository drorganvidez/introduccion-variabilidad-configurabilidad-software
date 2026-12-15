"""Compara muestras aleatorias uniformes con una muestra 2-wise.

Uso: python muestrear.py
"""
import random
import statistics
import sys

from comun import cargar, pares_cubiertos

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = cargar()
todas = fm.configurations()
nombres = sorted(fm.feature_inclusion_probability())
validos = pares_cubiertos(todas, nombres)
print("configuraciones válidas:", len(todas))
print("características:", len(nombres))
print("pares de literales posibles en teoría:",
      4 * len(nombres) * (len(nombres) - 1) // 2)
print("pares válidos (aparecen en algún producto):", len(validos))

par = fm.t_wise_sampling(2)
print("\nmuestra 2-wise de flamapy:", len(par), "configuraciones")
print("cobertura 2-wise:",
      len(pares_cubiertos(par, nombres)) / len(validos))
print("cobertura 3-wise de esa misma muestra:",
      round(fm.coverage(par, 3), 3))

print("\nmuestras aleatorias uniformes, 200 repeticiones")
for n in (5, 13, 30, 60):
    cob = []
    for semilla in range(200):
        random.seed(semilla)
        m = fm.sampling(n)
        cob.append(len(pares_cubiertos(m, nombres)) / len(validos))
    print(f"  n={n:2d} cobertura media {statistics.mean(cob):.3f}"
          f"  mínima {min(cob):.3f}"
          f"  completas {sum(c == 1 for c in cob)}/200")
