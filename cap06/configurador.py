"""Configurador interactivo mínimo sobre flamapy.

Tras cada decisión propaga sus consecuencias. Una característica
queda forzada si no puede faltar y prohibida si no puede estar.

Uso interactivo:  python configurador.py
Uso por guion:    python configurador.py +Web -OAuth +Telegram

+Caract selecciona una característica y -Caract la rechaza. Un
nombre sin signo se toma como +Caract.
"""
import sys

from comun import cargar

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = cargar()
nombres = sorted(fm.feature_inclusion_probability())


def posible(parcial, f, valor):
    prueba = dict(parcial, **{f: valor})
    return fm.satisfiable_configuration(prueba, full_configuration=False)


def propagar(decisiones):
    """Devuelve las características deducidas por el solver."""
    deducidas = {}
    for f in nombres:
        if f in decisiones:
            continue
        puede_estar = posible(decisiones, f, True)
        puede_faltar = posible(decisiones, f, False)
        if not puede_faltar:
            deducidas[f] = True
        elif not puede_estar:
            deducidas[f] = False
    return deducidas


def informe(decisiones):
    ded = propagar(decisiones)
    restantes = len(fm.filter(dict(decisiones)))
    print(f"  productos compatibles {restantes}")
    print("  forzadas  ", ", ".join(f for f, v in ded.items() if v))
    print("  prohibidas", ", ".join(f for f, v in ded.items()
                                    if not v))


def aplicar(decisiones, orden):
    valor = not orden.startswith("-")
    f = orden.lstrip("+-")
    if f not in nombres:
        print(f"  {f} no existe en el modelo. Escribe +Caract o -Caract"
              " con el nombre exacto, por ejemplo +Web")
    elif not posible(decisiones, f, valor):
        conflicto = fm.configuration_conflict(
            dict(decisiones, **{f: valor}))
        print(f"  imposible, choca con {conflicto}")
    else:
        decisiones[f] = valor


decisiones = {}
ordenes = sys.argv[1:]
print("decisiones vacías")
informe(decisiones)
while True:
    if ordenes:
        orden = ordenes.pop(0)
    elif len(sys.argv) > 1:
        break
    else:
        try:
            orden = input("+Caract, -Caract o fin > ").strip()
        except EOFError:
            print()
            break
    if orden in ("", "fin"):
        break
    print(orden)
    aplicar(decisiones, orden)
    informe(decisiones)
