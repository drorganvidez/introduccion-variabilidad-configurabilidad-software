"""Preprocesador mínimo para Python.

Copia un árbol de código y quita los bloques
    # #if EXPRESION
    ...
    # #endif
cuya expresión es falsa con las características elegidas.
Uso: python preproc.py ORIGEN DESTINO Correo Telegram ...
"""
import re
import shutil
import sys
from pathlib import Path

ABRE = re.compile(r"^\s*# #if (.+)$")
CIERRA = re.compile(r"^\s*# #endif\s*$")
NOMBRE = re.compile(r"[A-Za-z_]\w*")


def evaluar(expresion, elegidas):
    valores = {n: n in elegidas for n in NOMBRE.findall(expresion)
               if n not in ("and", "or", "not")}
    return eval(expresion, {"__builtins__": {}}, valores)


def procesar(texto, elegidas):
    pila, salida = [], []
    for n, linea in enumerate(texto.splitlines(keepends=True), 1):
        if m := ABRE.match(linea):
            pila.append(evaluar(m.group(1), elegidas))
        elif CIERRA.match(linea):
            if not pila:
                raise SyntaxError(f"#endif sin #if en la línea {n}")
            pila.pop()
        elif all(pila):
            salida.append(linea)
    if pila:
        raise SyntaxError("falta algún #endif")
    return "".join(salida)


def derivar(origen, destino, elegidas):
    origen, destino = Path(origen), Path(destino)
    shutil.rmtree(destino, ignore_errors=True)
    for f in origen.rglob("*.py"):
        if "__pycache__" in f.parts:
            continue
        nuevo = destino / f.relative_to(origen)
        nuevo.parent.mkdir(parents=True, exist_ok=True)
        texto = procesar(f.read_text("utf-8"), set(elegidas))
        nuevo.write_text(texto, "utf-8", newline="\n")


if __name__ == "__main__":
    derivar(sys.argv[1], sys.argv[2], sys.argv[3:])
