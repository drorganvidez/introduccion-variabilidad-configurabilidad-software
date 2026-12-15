"""Comprueba con flamapy las cifras de las soluciones del test.

Uso: python comprobar.py

Se ejecuta desde la carpeta autoevaluacion. Lee el modelo del gestor
de ../modelos y las propuestas de ../cap11, y escribe las variantes
que necesita en una carpeta temporal. Cada bloque de la salida lleva
el número de la pregunta a la que corresponde. No lo ejecutes antes
de hacer el test, porque la salida contiene las respuestas.
"""
import gc
import logging
import sys
import tempfile
import warnings
from itertools import combinations
from math import comb
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)

from flamapy.interfaces.python.flamapy_feature_model import (  # noqa: E402
    FLAMAFeatureModel)

AQUI = Path(__file__).resolve().parent
GESTOR = AQUI.parent / "modelos" / "gestor-tareas.uvl"
TMP = Path(tempfile.mkdtemp(prefix="autoevaluacion-"))


def modelo(nombre, texto):
    ruta = TMP / nombre
    ruta.write_text(texto, encoding="utf-8")
    return FLAMAFeatureModel(str(ruta))


def gestor(nombre, quitar=(), poner=()):
    """Copia del gestor sin las restricciones de quitar y con las de poner."""
    lineas = GESTOR.read_text(encoding="utf-8").rstrip().splitlines()
    lineas = [x for x in lineas if x.strip() not in quitar]
    lineas += ["    " + r for r in poner]
    ruta = TMP / nombre
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return ruta


def productos(ruta):
    fm = FLAMAFeatureModel(str(ruta))
    return {frozenset(c.get_selected_elements())
            for c in fm.configurations()}


def clasificar(antes, despues):
    if antes == despues:
        return "refactorización"
    if antes < despues:
        return "generalización"
    if despues < antes:
        return "especialización"
    return "arbitraria"


def con(prods, *fs, sin=()):
    return sum(1 for p in prods
               if all(f in p for f in fs) and not any(f in p for f in sin))


def titulo(texto):
    print()
    print(texto)


fm = FLAMAFeatureModel(str(GESTOR))
P = productos(GESTOR)
print("gestor original", len(P), "productos")

titulo("P7. Sensores del reloj")
cabecera = "features\n    Reloj\n"
hijos = ("                    Pulso\n                    Sueno\n"
         "                    Oxigeno\n")
a = modelo("p7a.uvl", cabecera + "        optional\n"
           "            Sensores {abstract}\n                or\n" + hijos)
b = modelo("p7b.uvl", cabecera + "        mandatory\n"
           "            Sensores {abstract}\n                or\n" + hijos)
c = modelo("p7c.uvl", cabecera + "        optional\n"
           "            Pulso\n            Sueno\n            Oxigeno\n")
print("  Sensores opcional con grupo or   ", a.configurations_number())
print("  Sensores obligatoria con grupo or", b.configurations_number())
print("  tres sensores opcionales         ", c.configurations_number())

titulo("P8. Grupo [2..3] con cuatro hijos")
m = modelo("p8.uvl", "include\n    Boolean.group-cardinality\n\n"
           "features\n    Seguro\n        [2..3]\n"
           "            Hogar\n            Coche\n"
           "            Vida\n            Viaje\n")
print("  productos", m.configurations_number())

titulo("P10. Restricciones equivalentes a Telegram => Web | SQLite")
ref = productos(gestor("p10ref.uvl", poner=["Telegram => Web | SQLite"]))
print("  referencia", len(ref), "productos")
for r in ("!Telegram | Web | SQLite", "Telegram & !Web => SQLite",
          "(Telegram => Web) | SQLite", "Telegram => Web & SQLite"):
    otro = productos(gestor("p10.uvl", poner=[r]))
    print(f"  {r:28s} {len(otro):3d} productos, equivalente {otro == ref}")

titulo("P11. Configuraciones del gestor")
for hojas in (["Web", "UsuarioPassword", "JSON", "ES"],
              ["CLI", "OAuth", "JSON", "EN"],
              ["Web", "SQLite", "EN"],
              ["CLI", "Memoria", "ES", "Correo"],
              ["CLI", "Memoria", "EN", "CSV", "PDF"]):
    cerrado = [p for p in P if set(hojas) <= p
               and not (p - set(hojas)) - {
                   "Gestor", "Interfaz", "Persistencia", "Idioma",
                   "Autenticacion", "Notificaciones", "Exportacion"}]
    print(f"  {', '.join(hojas):30s} válida {bool(cerrado)}")

titulo("P14. Gestor con CSV => JSON")
print("  productos", len(productos(gestor("p14.uvl", poner=["CSV => JSON"]))))

titulo("P15. Gestor con la restricción Telegram")
f15 = FLAMAFeatureModel(str(gestor("p15.uvl", poner=["Telegram"])))
print("  productos        ", f15.configurations_number())
print("  muertas          ", f15.dead_features())
print("  falsas opcionales", f15.false_optional_features())

titulo("P16. Gestor con Web, PDF, PDF => !Autenticacion, Notificaciones y Memoria")
f16 = FLAMAFeatureModel(str(gestor("p16.uvl", poner=[
    "Web", "PDF", "PDF => !Autenticacion", "Notificaciones", "Memoria"])))
print("  satisfacible", f16.satisfiable())
print("  un conflicto mínimo")
for parte in f16.explain_void_model():
    print("   ", parte)
diags = f16.minimal_corrections()
print("  diagnósticos", len(diags), "de tamaños",
      sorted({len(d) for d in diags}))
for d in diags:
    print("   ", "  y  ".join(d))
originales = ["Web => Autenticacion", "Notificaciones => !Memoria",
              "OAuth => Web"]
nuevas = ["Web", "PDF", "PDF => !Autenticacion", "Notificaciones",
          "Memoria"]
todas = originales + nuevas
insatisfacibles = []
for n in range(1, len(todas) + 1):
    for sub in combinations(todas, n):
        if any(set(m) <= set(sub) for m in insatisfacibles):
            continue
        ruta = gestor("p16sub.uvl", quitar=originales, poner=list(sub))
        if not FLAMAFeatureModel(str(ruta)).satisfiable():
            insatisfacibles.append(sub)
print("  conflictos mínimos entre las ocho restricciones",
      len(insatisfacibles))
for m in insatisfacibles:
    print("   ", " ; ".join(m))

titulo("P18. Configurador con +CLI +Telegram")
print("  productos compatibles", con(P, "CLI", "Telegram"))

titulo("P25. Garantías de una muestra 2-wise")
print("  productos con CLI y sin Autenticacion", con(P, "CLI",
                                                  sin=["Autenticacion"]))
print("  productos con CLI y OAuth            ", con(P, "CLI", "OAuth"))
print("  productos sin Web y sin Memoria      ", con(P, sin=["Web", "Memoria"]))
print("  productos con SQLite, Telegram y EN  ", con(P, "SQLite", "Telegram",
                                                  "EN"))
sin_triple = [s for s in range(10)
              if not any({"SQLite", "Telegram", "EN"}
                         <= set(x.get_selected_elements())
                         for x in fm.covering_array(2, seed=s))]
print("  semillas 0 a 9 de covering_array sin ese trío", sin_triple)

titulo("P26. Fallo con Web y PDF")
malos = con(P, "Web", "PDF")
print("  productos que fallan", malos)
for n in (5, 13):
    print(f"  n={n:2d} probabilidad", round(1 - comb(288 - malos, n)
                                         / comb(288, n), 3))

titulo("P27. Predicción del modelo de influencia")
beta = {"base": -2.7, "JSON": 76.6, "EN": 4.8, "Correo": 6.3, "CSV": 2.4}
print("  CLI, JSON, EN, Correo y CSV", round(sum(beta.values()), 1), "ms")

titulo("P28. Tres ediciones del gestor 1.4.0")
for nombre, quitar, poner in (
        ("añadir PDF => Web", (), ["PDF => Web"]),
        ("quitar OAuth => Web", ["OAuth => Web"], []),
        ("Web => Autenticacion por Web => UsuarioPassword | OAuth",
         ["Web => Autenticacion"], ["Web => UsuarioPassword | OAuth"])):
    despues = productos(gestor("p28.uvl", quitar, poner))
    print(f"  {nombre}\n    {len(despues)} productos, pierde "
          f"{len(P - despues)}, gana {len(despues - P)}, "
          f"{clasificar(P, despues)}")

titulo("P29. covering_array del gestor con varias semillas")
for s in range(5):
    ca = fm.covering_array(2, seed=s)
    print(f"  semilla {s}", len(ca), "productos, cobertura",
          fm.coverage(ca, 2))

titulo("P30. La muestra 2-wise de la versión 1 frente a la propuesta PostgreSQL")
v2 = FLAMAFeatureModel(str(AQUI.parent / "cap11" / "gestor-v2-postgresql.uvl"))
vieja = fm.t_wise_sampling(2)
nueva = v2.t_wise_sampling(2)
print("  productos de la versión 2", v2.configurations_number())
print("  muestra 2-wise de la versión 1", len(vieja), "productos")
print("  cobertura de pares de esa muestra en la versión 2",
      round(v2.coverage(vieja, 2), 3))
print("  muestra 2-wise nueva", len(nueva), "productos, cobertura",
      v2.coverage(nueva, 2))


def pares(confs, nombres):
    vistos = set()
    for x in confs:
        sel = set(x.get_selected_elements())
        lits = sorted((f, f in sel) for f in nombres)
        vistos.update(combinations(lits, 2))
    return vistos


nombres = sorted(v2.feature_inclusion_probability())
validos = pares(v2.configurations(), nombres)
faltan = validos - pares(vieja, nombres)
print("  pares válidos de la versión 2", len(validos))
print("  pares que la muestra vieja no cubre", len(faltan))
print("  todos llevan PostgreSQL seleccionada",
      all(("PostgreSQL", True) in p for p in faltan))

titulo("Criterio de nivel. Aprobar un nivel de seis preguntas de opción "
       "múltiple con cuatro opciones contestando al azar")
for minimo in (4, 5):
    p = sum(comb(6, k) * 0.25 ** k * 0.75 ** (6 - k)
            for k in range(minimo, 7))
    print(f"  al menos {minimo} de 6", round(p, 4))

# La biblioteca dd escribe un aviso inofensivo si sus diagramas se liberan
# mientras Python se cierra. Se liberan aquí, antes de terminar.
del a, b, c, m, f15, f16, fm, v2
gc.collect()
