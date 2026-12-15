import argparse
import os
import sys

from . import config, idioma, persistencia
from .flags import Flags
from .plugins import Plugins, disponibles
from .servicio import ServicioTareas


def construir_parser():
    p = argparse.ArgumentParser(prog="gestor")
    p.add_argument("--persistencia")
    p.add_argument("--ruta")
    p.add_argument("--idioma")
    # El usuario lo da quien ejecuta la orden, así que cualquiera puede
    # hacerse pasar por otro. Basta para probar los flags, pero un flag
    # de permiso real necesita el usuario autenticado.
    p.add_argument("--usuario", default=os.environ.get("USER")
                   or os.environ.get("USERNAME"))
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("nueva").add_argument("titulo")
    sub.add_parser("lista")
    sub.add_parser("hecha").add_argument("id", type=int)
    sub.add_parser("borra").add_argument("id", type=int)
    sub.add_parser("plugins")
    sub.add_parser("activa").add_argument("nombre")
    sub.add_parser("desactiva").add_argument("nombre")
    e = sub.add_parser("exporta")
    e.add_argument("nombre")
    e.add_argument("destino")
    sub.add_parser("flags")
    return p


def main(argv=None):
    a = construir_parser().parse_args(argv)
    try:
        conf = config.cargar(args={"persistencia": a.persistencia,
                                   "ruta": a.ruta, "idioma": a.idioma})
        flags = Flags()
    except ValueError as e:
        print(f"error de configuración. {e}", file=sys.stderr)
        return 2
    t = idioma.traductor(conf["idioma"])
    if flags.activo("solo_lectura") and a.orden in (
            "nueva", "hecha", "borra"):
        print("modo de solo lectura activado", file=sys.stderr)
        return 2
    repo = persistencia.crear(conf["persistencia"], conf["ruta"])
    servicio = ServicioTareas(repo)
    plugins = Plugins()
    for nombre in plugins.ausentes:
        print(f"aviso. el plugin {nombre} figura como activo pero no está "
              "instalado y se ignora. Quítalo con "
              f"python -m gestor desactiva {nombre}", file=sys.stderr)
    try:
        if a.orden == "nueva":
            print(t("creada", id=servicio.crear(a.titulo).id))
        elif a.orden == "hecha":
            print(t("hecha", id=servicio.completar(a.id).id))
        elif a.orden == "borra":
            print(t("borrada", id=servicio.borrar(a.id).id))
        elif a.orden == "plugins":
            for nombre in sorted(disponibles()):
                marca = "*" if nombre in plugins.activos else " "
                print(f"{marca} {nombre}")
        elif a.orden == "activa":
            plugins.activar(a.nombre)
        elif a.orden == "desactiva":
            plugins.desactivar(a.nombre)
        elif a.orden == "exporta":
            flag = f"exportar_{a.nombre}"
            if not flags.activo(flag, a.usuario, defecto=True):
                print(f"{a.nombre} aún no está disponible para "
                      f"{a.usuario}", file=sys.stderr)
                return 2
            plugins.exportar(a.nombre, servicio.listar(), a.destino)
        elif a.orden == "flags":
            for nombre in flags.caducados():
                fecha = flags.flags[nombre]["caduca"]
                print(f"{nombre} caducó el {fecha}, bórralo")
        else:
            tareas = servicio.listar()
            if flags.activo("orden_por_titulo", a.usuario):
                tareas.sort(key=lambda x: x.titulo)
            for x in tareas:
                print(f"[{'x' if x.hecha else ' '}] {x.id} {x.titulo}")
            if not tareas:
                print(t("vacia"))
    except KeyError as e:
        print(t("no_existe", id=e.args[0]), file=sys.stderr)
        return 1
    except LookupError as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
