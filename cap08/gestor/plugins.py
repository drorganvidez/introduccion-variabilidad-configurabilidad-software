"""Descubre exportadores y los activa o desactiva en ejecución.

Un exportador es un módulo con una función exportar(tareas, ruta).
Los hay de dos procedencias. Los del paquete gestor.exportadores
y los que instala cualquier paquete que declare un entry point
en el grupo gestor.exportadores. La lista de activos se guarda en
un fichero JSON, de modo que se cambia sin tocar el código.
"""
import json
import pkgutil
from functools import partial
from importlib import import_module
from importlib.metadata import entry_points
from pathlib import Path

from . import exportadores

GRUPO = "gestor.exportadores"


def disponibles():
    """Cómo cargar cada exportador, sin importarlo aún."""
    cargadores = {}
    for m in pkgutil.iter_modules(exportadores.__path__):
        ruta = f"{exportadores.__name__}.{m.name}"
        cargadores[m.name] = partial(import_module, ruta)
    for ep in entry_points(group=GRUPO):
        cargadores.setdefault(ep.name, ep.load)
    return cargadores


class Plugins:
    def __init__(self, estado="plugins.json"):
        self.estado = Path(estado)
        self.activos = {}
        self.ausentes = []  # activos en el fichero pero no instalados
        if self.estado.exists():
            for nombre in json.loads(self.estado.read_text("utf-8")):
                try:
                    self.activar(nombre, guardar=False)
                except (LookupError, ImportError):
                    self.ausentes.append(nombre)

    def activar(self, nombre, guardar=True):
        cargadores = disponibles()
        if nombre not in cargadores:
            raise LookupError(f"no hay ningún exportador {nombre}")
        self.activos[nombre] = cargadores[nombre]()
        if guardar:
            self._guardar()

    def desactivar(self, nombre):
        self.activos.pop(nombre, None)
        self._guardar()

    def exportar(self, nombre, tareas, ruta):
        if nombre not in self.activos:
            raise LookupError(f"el exportador {nombre} no está activo")
        self.activos[nombre].exportar(tareas, ruta)

    def _guardar(self):
        nombres = sorted(self.activos)
        self.estado.write_text(json.dumps(nombres), "utf-8")
