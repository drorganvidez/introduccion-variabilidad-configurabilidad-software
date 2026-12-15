"""Lee la configuración por capas.

Cada capa pisa a la anterior. Valores por defecto, fichero
gestor.toml, variables de entorno GESTOR_* y argumentos.
"""
import os
import tomllib
from pathlib import Path

DEFECTO = {"persistencia": "json", "ruta": None, "idioma": "es"}
VALIDOS = {"persistencia": {"memoria", "json", "sqlite"},
           "idioma": {"es", "en"}}


def cargar(fichero="gestor.toml", entorno=None, args=None):
    conf = dict(DEFECTO)
    ruta = Path(fichero)
    if ruta.exists():
        leido = tomllib.loads(ruta.read_text("utf-8"))
        desconocidas = sorted(set(leido) - set(DEFECTO))
        if desconocidas:
            raise ValueError(f"{ruta} no admite la clave "
                             f"{desconocidas[0]!r} "
                             f"({', '.join(sorted(DEFECTO))})")
        conf.update(leido)
    entorno = os.environ if entorno is None else entorno
    for clave in DEFECTO:
        valor = entorno.get("GESTOR_" + clave.upper())
        if valor:
            conf[clave] = valor
    for clave, valor in (args or {}).items():
        if valor is not None:
            conf[clave] = valor
    for clave, permitidos in VALIDOS.items():
        if conf[clave] not in permitidos:
            validos = ", ".join(sorted(permitidos))
            raise ValueError(f"{clave} no admite {conf[clave]!r} "
                             f"({validos})")
    return conf
