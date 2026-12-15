import argparse
import sys

from . import caracteristicas, config, idioma, persistencia
from .servicio import ServicioTareas


def construir_parser():
    p = argparse.ArgumentParser(prog="gestor")
    p.add_argument("--persistencia")
    p.add_argument("--ruta")
    p.add_argument("--idioma")
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("nueva").add_argument("titulo")
    sub.add_parser("lista")
    sub.add_parser("hecha").add_argument("id", type=int)
    sub.add_parser("borra").add_argument("id", type=int)
    return p


def main(argv=None):
    a = construir_parser().parse_args(argv)
    try:
        conf = config.cargar(args={"persistencia": a.persistencia,
                                   "ruta": a.ruta, "idioma": a.idioma})
    except ValueError as e:
        print(f"error de configuración. {e}", file=sys.stderr)
        return 2
    t = idioma.traductor(conf["idioma"])
    repo = persistencia.crear(conf["persistencia"], conf["ruta"])
    servicio = ServicioTareas(repo)
    try:
        caracteristicas.instalar_todas(servicio, conf)
    except ValueError as e:
        print(f"error de configuración. {e}", file=sys.stderr)
        return 2
    try:
        if a.orden == "nueva":
            print(t("creada", id=servicio.crear(a.titulo).id))
        elif a.orden == "hecha":
            print(t("hecha", id=servicio.completar(a.id).id))
        elif a.orden == "borra":
            print(t("borrada", id=servicio.borrar(a.id).id))
        else:
            tareas = servicio.listar()
            for x in tareas:
                print(f"[{'x' if x.hecha else ' '}] {x.id} {x.titulo}")
            if not tareas:
                print(t("vacia"))
    except KeyError as e:
        print(t("no_existe", id=e.args[0]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
