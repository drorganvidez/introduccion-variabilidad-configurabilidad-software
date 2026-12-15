"""Feature flags leídos de un fichero JSON.

Cada flag tiene un tipo (release, experimento, operacion o
permiso), un estado y, si es temporal, una fecha de caducidad.
Un despliegue gradual activa el flag para un porcentaje
estable de usuarios, calculado con un hash del usuario.
"""
import json
import zlib
from datetime import date
from pathlib import Path

TIPOS = {"release", "experimento", "operacion", "permiso"}


def cubeta(nombre, usuario):
    """Número de 0 a 99, siempre el mismo para un usuario."""
    return zlib.crc32(f"{nombre}:{usuario}".encode()) % 100


class Flags:
    def __init__(self, fichero="flags.json"):
        ruta = Path(fichero)
        texto = ruta.read_text("utf-8") if ruta.exists() else "{}"
        self.flags = json.loads(texto)
        for nombre, f in self.flags.items():
            if f.get("tipo") not in TIPOS:
                raise ValueError(f"tipo no válido en el flag {nombre}")

    def activo(self, nombre, usuario=None, defecto=False):
        f = self.flags.get(nombre)
        if f is None:
            return defecto
        if not f.get("activo", False):
            return False
        if "usuarios" in f:
            return usuario in f["usuarios"]
        if "porcentaje" in f and usuario is None:
            return False
        if "porcentaje" in f:
            return cubeta(nombre, usuario) < f["porcentaje"]
        return True

    def caducados(self, hoy=None):
        hoy = hoy or date.today()
        return sorted(n for n, f in self.flags.items()
                      if "caduca" in f
                      and date.fromisoformat(f["caduca"]) < hoy)
