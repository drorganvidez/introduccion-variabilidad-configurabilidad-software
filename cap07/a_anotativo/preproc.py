"""Preprocesador mínimo para Python.

Copia un árbol de código y quita los bloques
    # #if EXPRESION
    ...
    # #endif
cuya expresión es falsa con las características elegidas.
Las características elegidas y los nombres de las expresiones se
comprueban contra el modelo UVL del gestor.
Uso: python preproc.py ORIGEN DESTINO Correo Telegram ...
"""
import difflib
import logging
import re
import shutil
import sys
from pathlib import Path

from flamapy.metamodels.fm_metamodel.transformations import UVLReader

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

MATERIAL = Path(__file__).resolve().parents[2]
MODELO = MATERIAL / "modelos" / "gestor-tareas.uvl"
ABRE = re.compile(r"^\s*# #if (.+)$")
CIERRA = re.compile(r"^\s*# #endif\s*$")
NOMBRE = re.compile(r"[A-Za-z_]\w*")


def caracteristicas(modelo=MODELO):
    """Nombres de las características del modelo UVL."""
    logging.disable(logging.WARNING)
    fm = UVLReader(str(modelo)).transform()
    return {f.name for f in fm.get_features()}


def comprobar(nombres, validas):
    """Falla con un mensaje claro si algún nombre no está en el modelo."""
    for n in nombres:
        if n not in validas:
            parecidas = difflib.get_close_matches(n, validas, 1)
            pista = f". ¿Querías decir {parecidas[0]}?" if parecidas else ""
            raise ValueError(f"{n} no es una característica del modelo"
                             f"{pista}")


def evaluar(expresion, elegidas, validas=None):
    nombres = [n for n in NOMBRE.findall(expresion)
               if n not in ("and", "or", "not")]
    if validas is not None:
        comprobar(nombres, validas)
    valores = {n: n in elegidas for n in nombres}
    return eval(expresion, {"__builtins__": {}}, valores)


def procesar(texto, elegidas, validas=None):
    pila, salida = [], []
    for n, linea in enumerate(texto.splitlines(keepends=True), 1):
        if m := ABRE.match(linea):
            try:
                pila.append(evaluar(m.group(1), elegidas, validas))
            except ValueError as e:
                raise ValueError(f"línea {n}, {e}") from None
        elif CIERRA.match(linea):
            if not pila:
                raise SyntaxError(f"#endif sin #if en la línea {n}")
            pila.pop()
        elif all(pila):
            salida.append(linea)
    if pila:
        raise SyntaxError("falta algún #endif")
    return "".join(salida)


def derivar(origen, destino, elegidas, modelo=MODELO):
    origen, destino = Path(origen), Path(destino)
    validas = caracteristicas(modelo)
    comprobar(elegidas, validas)
    if not origen.is_dir():
        raise ValueError(f"no existe la carpeta {origen}")
    textos = {}
    for f in origen.rglob("*.py"):
        if "__pycache__" in f.parts:
            continue
        try:
            textos[f] = procesar(f.read_text("utf-8"), set(elegidas),
                                 validas)
        except (SyntaxError, ValueError) as e:
            raise ValueError(f"{f}: {e}") from None
    shutil.rmtree(destino, ignore_errors=True)
    for f, texto in textos.items():
        nuevo = destino / f.relative_to(origen)
        nuevo.parent.mkdir(parents=True, exist_ok=True)
        nuevo.write_text(texto, "utf-8", newline="\n")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Uso: python preproc.py ORIGEN DESTINO Correo Telegram ...")
    try:
        derivar(sys.argv[1], sys.argv[2], sys.argv[3:])
    except ValueError as e:
        sys.exit(f"error. {e}")
