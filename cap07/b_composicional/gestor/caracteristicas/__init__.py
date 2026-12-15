"""Cada módulo de este paquete implementa una característica.

El producto lleva las características cuyos módulos están aquí.
Las quita o las pone componer.py al construir el producto.
"""
import importlib
import pkgutil


def instalar_todas(servicio, conf):
    nombres = [m.name for m in pkgutil.iter_modules(__path__)]
    if nombres and conf["persistencia"] == "memoria":
        raise ValueError("las notificaciones necesitan guardar en disco")
    for nombre in nombres:
        modulo = importlib.import_module(f"{__name__}.{nombre}")
        modulo.instalar(servicio)
    return nombres
