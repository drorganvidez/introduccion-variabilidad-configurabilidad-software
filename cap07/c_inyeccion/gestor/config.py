"""Lee la configuración por capas.

Cada capa pisa a la anterior. Valores por defecto, fichero
gestor.toml, variables de entorno GESTOR_* y argumentos.
"""
import os
import tomllib
from pathlib import Path

DEFECTO = {"persistencia": "json", "ruta": None, "idioma": "es",
           "notificaciones": []}
VALIDOS = {"persistencia": {"memoria", "json", "sqlite"},
           "idioma": {"es", "en"}}


def cargar(fichero="gestor.toml", entorno=None, args=None):
    conf = dict(DEFECTO)
    ruta = Path(fichero)
    if ruta.exists():
        conf.update(tomllib.loads(ruta.read_text("utf-8")))
    entorno = os.environ if entorno is None else entorno
    for clave in DEFECTO:
        valor = entorno.get("GESTOR_" + clave.upper())
        if valor and clave == "notificaciones":
            conf[clave] = valor.split(",")
        elif valor:
            conf[clave] = valor
    for clave, valor in (args or {}).items():
        if valor is not None:
            conf[clave] = valor
    for clave, permitidos in VALIDOS.items():
        if conf[clave] not in permitidos:
            validos = ", ".join(sorted(permitidos))
            raise ValueError(f"{clave} no admite {conf[clave]!r} "
                             f"({validos})")
    for canal in conf["notificaciones"]:
        if canal not in {"correo", "telegram"}:
            raise ValueError(f"canal de aviso desconocido: {canal}")
    if conf["notificaciones"] and conf["persistencia"] == "memoria":
        raise ValueError("las notificaciones necesitan guardar en disco")
    return conf
