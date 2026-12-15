"""Construye un modelo con k copias independientes del gestor y
compara el tiempo de contar con SAT y con un BDD.

Uso: python replicar.py k
"""
import sys
import time

from comun import cargar

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

PLANTILLA = open("gestor-tareas.uvl", encoding="utf-8").read()


def copia(i):
    cuerpo = PLANTILLA.split("features", 1)[1]
    arbol, restr = cuerpo.split("constraints")
    nombres = ["Gestor", "Interfaz", "CLI", "Web", "Persistencia",
               "Memoria", "JSON", "SQLite", "Idioma", "ES", "EN",
               "Autenticacion", "UsuarioPassword", "OAuth",
               "Notificaciones", "Correo", "Telegram",
               "Exportacion", "CSV", "PDF"]
    for n in sorted(nombres, key=len, reverse=True):
        arbol = arbol.replace(n, f"{n}{i}")
        restr = restr.replace(n, f"{n}{i}")
    arbol = "\n".join("        " + l for l in arbol.strip("\n").split("\n"))
    return arbol, restr.strip()


k = int(sys.argv[1]) if len(sys.argv) > 1 else 3
partes = [copia(i) for i in range(1, k + 1)]
uvl = "features\n    Familia\n        mandatory\n"
uvl += "\n".join(a for a, _ in partes)
uvl += "\n\nconstraints\n"
uvl += "\n".join("    " + l.strip() for _, r in partes
                 for l in r.split("\n") if l.strip())
salida = f"familia-{k}.uvl"
open(salida, "w", encoding="utf-8").write(uvl + "\n")

fm = cargar(salida)
for solver in ("bdd", "sat"):
    if solver == "sat" and k > 2:
        print("sat: se omite, enumeraría", 288 ** k, "productos")
        continue
    t = time.perf_counter()
    n = fm.configurations_number(backend=solver)
    s = time.perf_counter() - t
    print(f"{solver}: {n} configuraciones en {s:.2f} s")
print("288 elevado a", k, "=", 288 ** k)
