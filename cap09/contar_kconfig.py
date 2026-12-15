"""Cuenta las opciones de un fichero Kconfig o de un árbol entero.

Uso
    python contar_kconfig.py Kconfig
    python contar_kconfig.py ruta/al/kernel

Es un recuento por patrones, sin evaluar macros ni ficheros
incluidos con source. Basta para hacerse una idea del tamaño.
"""
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ENTRADA = re.compile(r"^\s*(?:menu)?config\s+(\w+)")
TIPO = re.compile(r"^\s*(?:def_)?(bool|tristate|string|int|hex)\b")
OTROS = {
    "choice": re.compile(r"^\s*choice\s*$"),
    "depends on": re.compile(r"^\s*depends\s+on\s"),
    "select": re.compile(r"^\s*select\s"),
    "imply": re.compile(r"^\s*imply\s"),
}


def ficheros(ruta):
    ruta = Path(ruta)
    if ruta.is_file():
        return [ruta]
    return [f for f in ruta.rglob("Kconfig*") if f.is_file()]


def contar(ruta):
    simbolos, tipos, otros = set(), Counter(), Counter()
    entradas = 0
    lista = ficheros(ruta)
    for f in lista:
        texto = f.read_text(encoding="utf-8", errors="replace")
        for linea in texto.splitlines():
            m = ENTRADA.match(linea)
            if m:
                entradas += 1
                simbolos.add(m.group(1))
                continue
            m = TIPO.match(linea)
            if m:
                tipos[m.group(1)] += 1
            for nombre, patron in OTROS.items():
                if patron.match(linea):
                    otros[nombre] += 1
    return len(lista), entradas, simbolos, tipos, otros


def main():
    n, entradas, simbolos, tipos, otros = contar(sys.argv[1])
    print(f"ficheros Kconfig   {n}")
    print(f"entradas config    {entradas}")
    print(f"simbolos distintos {len(simbolos)}")
    for t in ("bool", "tristate", "string", "int", "hex"):
        print(f"  {t:<16} {tipos[t]}")
    for nombre in OTROS:
        print(f"{nombre:<18} {otros[nombre]}")


if __name__ == "__main__":
    main()
