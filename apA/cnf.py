"""El gestor de tareas en CNF, contado por fuerza bruta.

Construye las 38 cláusulas de la tabla del apéndice A y recorre
las 2^20 asignaciones posibles. Debe imprimir 288.

Uso: python cnf.py
"""
import sys
from itertools import product

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

VARIABLES = ("G I CLI Web P M J S D ES EN "
             "A U O N C T X CSV PDF").split()


def no(v):
    return "-" + v


def clausulas():
    cs = [["G"]]
    for hijo in ["I", "P", "D"]:            # obligatorias
        cs += [[no(hijo), "G"], [no("G"), hijo]]
    for hijo in ["A", "N", "X"]:            # opcionales
        cs.append([no(hijo), "G"])
    alternativos = {"I": ["CLI", "Web"], "P": ["M", "J", "S"],
                    "D": ["ES", "EN"], "A": ["U", "O"]}
    ors = {"N": ["C", "T"], "X": ["CSV", "PDF"]}
    for padre, hijos in {**alternativos, **ors}.items():
        cs.append([no(padre)] + hijos)
        cs += [[no(h), padre] for h in hijos]
    for hijos in alternativos.values():
        for i, a in enumerate(hijos):
            for b in hijos[i + 1:]:
                cs.append([no(a), no(b)])
    cs += [[no("Web"), "A"], [no("N"), no("M")],
           [no("O"), "Web"]]                 # restricciones
    return cs


def cumple(literal, asignacion):
    if literal.startswith("-"):
        return not asignacion[literal[1:]]
    return asignacion[literal]


def cuenta(cs):
    total = 0
    for valores in product([False, True], repeat=len(VARIABLES)):
        a = dict(zip(VARIABLES, valores))
        if all(any(cumple(l, a) for l in c) for c in cs):
            total += 1
    return total


if __name__ == "__main__":
    cs = clausulas()
    print(len(cs), "cláusulas")
    print(cuenta(cs), "configuraciones")
