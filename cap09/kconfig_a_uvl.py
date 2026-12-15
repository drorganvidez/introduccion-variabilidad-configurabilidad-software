"""Traduce un Kconfig sencillo a un modelo UVL.

Uso
    python kconfig_a_uvl.py Kconfig Raiz > modelo.uvl

Reglas de traducción
- cada choice es una característica obligatoria con un grupo
  alternative, colgada de la raíz o del símbolo del que depende
- cada config bool o tristate es una característica opcional,
  colgada del símbolo del que depende si es uno solo
- cualquier otra dependencia y cada select pasan a restricciones
- las opciones int, string y hex se ignoran y se avisa de ellas

No entiende source, if, menu ni macros. Sirve para ficheros
pequeños como el del gestor, no para el kernel completo.
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


class Nodo:
    def __init__(self, nombre, tipo):
        self.nombre, self.tipo = nombre, tipo
        self.depende, self.selecciona = None, []
        self.eleccion = None      # choice que lo contiene
        self.hijos = []


def identificador(texto):
    return re.sub(r"\W+", "_", texto.strip()).strip("_")


def leer(ruta):
    nodos, actual, eleccion = {}, None, None
    contador = 0
    for linea in open(ruta, encoding="utf-8"):
        s = linea.strip()
        if s.startswith("choice"):
            contador += 1
            eleccion = Nodo(f"Eleccion{contador}", "choice")
            nodos[eleccion.nombre] = actual = eleccion
        elif s == "endchoice":
            eleccion = actual = None
        elif m := re.match(r"(?:menu)?config\s+(\w+)", s):
            actual = Nodo(m.group(1), None)
            actual.eleccion = eleccion
            nodos[actual.nombre] = actual
        elif actual is None:
            continue
        elif m := re.match(r"prompt\s+\"(.*)\"", s):
            if actual.tipo == "choice":
                del nodos[actual.nombre]
                actual.nombre = identificador(m.group(1))
                nodos[actual.nombre] = actual
        elif m := re.match(r"(bool|tristate|int|string|hex)\b", s):
            actual.tipo = m.group(1)
        elif m := re.match(r"depends\s+on\s+(.+)", s):
            actual.depende = m.group(1).strip()
        elif m := re.match(r"select\s+(\w+)", s):
            actual.selecciona.append(m.group(1))
    return nodos


def expresion(texto):
    return texto.replace("&&", "&").replace("||", "|")


def traducir(nodos, raiz):
    restricciones, ignoradas = [], []
    arbol = Nodo(raiz, "raiz")
    for n in nodos.values():
        if n.tipo in ("int", "string", "hex"):
            ignoradas.append(n.nombre)
            continue
        if n.eleccion is not None:
            n.eleccion.hijos.append(n)
            if n.depende:
                restricciones.append(f"{n.nombre} => "
                                     f"{expresion(n.depende)}")
        elif n.depende in nodos:
            nodos[n.depende].hijos.append(n)
        else:
            arbol.hijos.append(n)
            if n.depende:
                restricciones.append(f"{n.nombre} => "
                                     f"{expresion(n.depende)}")
        for s in n.selecciona:
            restricciones.append(f"{n.nombre} => {s}")
    return arbol, restricciones, ignoradas


def escribir(n, nivel, salida):
    sangria = "    " * nivel
    salida.append(f"{sangria}{n.nombre}")
    if n.tipo == "choice":
        salida.append(f"{sangria}    alternative")
        for h in n.hijos:
            escribir(h, nivel + 2, salida)
        return
    obligatorios = [h for h in n.hijos if h.tipo == "choice"]
    opcionales = [h for h in n.hijos if h.tipo != "choice"]
    for grupo, hijos in (("mandatory", obligatorios),
                         ("optional", opcionales)):
        if hijos:
            salida.append(f"{sangria}    {grupo}")
            for h in hijos:
                escribir(h, nivel + 2, salida)


def main():
    nodos = leer(sys.argv[1])
    raiz = sys.argv[2] if len(sys.argv) > 2 else "Raiz"
    arbol, restricciones, ignoradas = traducir(nodos, raiz)
    salida = ["features"]
    escribir(arbol, 1, salida)
    if restricciones:
        salida.append("")
        salida.append("constraints")
        salida += [f"    {r}" for r in restricciones]
    print("\n".join(salida))
    for nombre in ignoradas:
        print(f"aviso: {nombre} no es booleana y se ignora",
              file=sys.stderr)


if __name__ == "__main__":
    main()
