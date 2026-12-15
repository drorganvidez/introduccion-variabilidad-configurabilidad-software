"""Explica por qué un modelo no admite ningún producto.

Uso: python diagnostico.py ../modelos/gestor-vacio.uvl

Imprime un conflicto mínimo, calculado con QuickXPlain, y todos los
diagnósticos mínimos, cada uno en una línea.
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)

ruta = sys.argv[1] if len(sys.argv) > 1 else (
    "../modelos/gestor-vacio.uvl")
fm = FLAMAFeatureModel(ruta)
if fm.satisfiable():
    print("el modelo admite productos, no hay nada que explicar")
    sys.exit()
print("conflicto")
for parte in fm.explain_void_model():
    print("   ", parte)
print("diagnósticos")
for diagnostico in fm.minimal_corrections():
    print("   ", "  y  ".join(diagnostico))
