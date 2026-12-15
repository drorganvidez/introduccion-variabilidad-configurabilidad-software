"""Análisis básico de un modelo UVL con flamapy 2.9.

Uso: python analiza.py ../modelos/gestor-tareas.uvl
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

ruta = sys.argv[1] if len(sys.argv) > 1 else (
    "../modelos/gestor-tareas.uvl")
fm = FLAMAFeatureModel(ruta)
print("satisfacible".ljust(17), fm.satisfiable())
print("configuraciones".ljust(17), fm.configurations_number())
print("núcleo".ljust(17), fm.core_features())
print("muertas".ljust(17), fm.dead_features())
print("falsas opcionales".ljust(17),
      fm.false_optional_features())
