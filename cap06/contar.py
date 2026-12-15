"""Cuenta las configuraciones de un modelo UVL de tres maneras.

Uso: python contar.py [modelo.uvl]
"""
import sys
import time

from comun import cargar

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ruta = sys.argv[1] if len(sys.argv) > 1 else "gestor-tareas.uvl"
fm = cargar(ruta)

print("estimación sin restricciones:",
      fm.estimated_number_of_configurations())
for solver in ("sat", "bdd"):
    t = time.perf_counter()
    n = fm.configurations_number(backend=solver)
    ms = (time.perf_counter() - t) * 1000
    print(f"{solver}: {n} configuraciones en {ms:.1f} ms")

print("configuraciones por número de características:")
for k, n in enumerate(fm.product_distribution()):
    if n:
        print(f"  {k:2d} características: {n}")
