"""Clasifica la edición entre dos versiones de un modelo UVL.

Uso
    python comparar.py antes.uvl despues.uvl

Sigue la clasificación de Thüm, Batory y Kästner (ICSE 2009),
que compara los conjuntos de productos de los dos modelos.
Enumera todas las configuraciones, así que solo sirve para
modelos pequeños como el del gestor.
"""
import logging
import sys

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
logging.disable(logging.WARNING)


def seleccionadas(c):
    if isinstance(c, dict):          # muestra de fm.sampling
        return frozenset(f for f, v in c.items() if v)
    return frozenset(c.get_selected_elements())


def productos(ruta):
    fm = FLAMAFeatureModel(ruta)
    return {seleccionadas(c) for c in fm.configurations()}


def clasificar(antes, despues):
    if antes == despues:
        return "refactorización"
    if antes < despues:
        return "generalización"
    if despues < antes:
        return "especialización"
    return "arbitraria"


def main():
    antes, despues = productos(sys.argv[1]), productos(sys.argv[2])
    print(f"productos antes    {len(antes)}")
    print(f"productos después  {len(despues)}")
    print(f"se mantienen       {len(antes & despues)}")
    print(f"se pierden         {len(antes - despues)}")
    print(f"aparecen           {len(despues - antes)}")
    print(f"edición            {clasificar(antes, despues)}")
    perdidos = sorted(antes - despues, key=sorted)[:3]
    for p in perdidos:
        print("  perdido:", ", ".join(sorted(p)))


if __name__ == "__main__":
    main()
