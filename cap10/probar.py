"""Prueba el gestor con tres estrategias.

Uso:
  python probar.py todas            prueba los 288 productos
  python probar.py 2wise            prueba una muestra 2-wise
  python probar.py aleatoria N      N productos al azar, uniforme
"""
import random
import sys
import time

from comun import cargar, probar, seleccionadas

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = cargar()
modo = sys.argv[1] if len(sys.argv) > 1 else "2wise"
if modo == "todas":
    muestra = fm.configurations()
elif modo == "2wise":
    muestra = fm.t_wise_sampling(2)
else:
    random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
    muestra = fm.sampling(int(sys.argv[2]))

t = time.perf_counter()
fallos, sanos = [], []
for conf in muestra:
    error = probar(conf)
    if error:
        fallos.append((sorted(seleccionadas(conf)), error))
    else:
        sanos.append(seleccionadas(conf))
s = time.perf_counter() - t
print(f"{len(muestra)} productos probados en {s:.1f} s,"
      f" {len(fallos)} fallan")
for conf, error in fallos[:3] if modo == "todas" else fallos:
    print(" ", error)
    print("   ", " ".join(conf))
if fallos:
    comunes = set.intersection(*(set(c) for c, _ in fallos))
    sospechosas = sorted(comunes - set(fm.core_features()))
    print("comunes a todos los fallos, sin contar el núcleo:")
    print("   ", " ".join(sospechosas))
    print("productos sanos que contienen cada una:")
    print("   ", "  ".join(f"{f} {sum(f in c for c in sanos)}"
                           for f in sospechosas))
