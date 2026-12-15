"""Ejercicio E7.4. Comprueba la trazabilidad entre modelo y módulos.

Uso: python trazabilidad.py MODELO.uvl CARPETA_CARACTERISTICAS
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

GRUPOS = {"mandatory", "optional", "alternative", "or"}


def hijas(uvl, padre):
    """Características que cuelgan, a cualquier nivel, de padre."""
    lineas = [x for x in uvl.splitlines() if x.strip()]
    encontradas, sangria = [], None
    for linea in lineas:
        nivel = len(linea) - len(linea.lstrip())
        nombre = linea.split()[0].strip('"')
        if sangria is None:
            if nombre == padre:
                sangria = nivel
            continue
        if nivel <= sangria or nombre == "constraints":
            break
        if nombre not in GRUPOS:
            encontradas.append(nombre)
    return encontradas


def comprobar(modelo, carpeta, padre="Notificaciones"):
    esperadas = {n.lower() for n in hijas(
        Path(modelo).read_text("utf-8"), padre)}
    modulos = {f.stem for f in Path(carpeta).glob("*.py")
               if f.stem != "__init__"}
    return sorted(esperadas - modulos), sorted(modulos - esperadas)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python trazabilidad.py MODELO.uvl "
                 "CARPETA_CARACTERISTICAS")
    modelo, carpeta = sys.argv[1:3]
    for ruta in (Path(modelo), Path(carpeta)):
        if not ruta.exists():
            sys.exit(f"error. no existe {ruta}")
    sin_modulo, sin_caracteristica = comprobar(modelo, carpeta)
    for n in sin_modulo:
        print(f"falta el módulo de la característica {n}")
    for n in sin_caracteristica:
        print(f"el módulo {n} no corresponde a ninguna característica")
    if not sin_modulo and not sin_caracteristica:
        print("todo cuadra. Cada hija de Notificaciones tiene su módulo "
              "y no sobra ninguno")
    sys.exit(1 if sin_modulo or sin_caracteristica else 0)
