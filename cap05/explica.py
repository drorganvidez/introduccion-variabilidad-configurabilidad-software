"""Explica por qué mueren las características del gestor modificado.

Uso: python explica.py ../modelos/gestor-muertas.uvl
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

ruta = sys.argv[1] if len(sys.argv) > 1 else (
    "../modelos/gestor-muertas.uvl")
fm = FLAMAFeatureModel(ruta)
print("configuraciones", fm.configurations_number())
for nombre in fm.dead_features():
    print(nombre)
    for causa in fm.explain_dead_feature(nombre):
        print("   ", causa)
