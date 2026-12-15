"""Mide cuánto código toca cada variante respecto al gestor base.

Para cada variante cuenta los ficheros del núcleo modificados,
las líneas añadidas y quitadas en ellos y las líneas de los
ficheros nuevos. Las líneas en blanco no cuentan.
Uso: python medir.py
"""
import difflib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

AQUI = Path(__file__).parent
BASE = AQUI.parent / "gestor" / "gestor"
VARIANTES = ["a_anotativo", "b_composicional", "c_inyeccion"]


def lineas(f):
    return [x for x in f.read_text("utf-8").splitlines() if x.strip()]


def medir(variante):
    raiz = AQUI / variante / "gestor"
    tocados, mas, menos, nuevas, anot = [], 0, 0, 0, 0
    for f in sorted(raiz.rglob("*.py")):
        rel = f.relative_to(raiz)
        if "__pycache__" in rel.parts:
            continue
        actual = lineas(f)
        anot += sum("# #if" in x or "# #endif" in x for x in actual)
        base = BASE / rel
        if not base.exists():
            nuevas += len(actual)
            continue
        diff = list(difflib.ndiff(lineas(base), actual))
        a = sum(d.startswith("+ ") for d in diff)
        q = sum(d.startswith("- ") for d in diff)
        if a or q:
            tocados.append(str(rel))
            mas, menos = mas + a, menos + q
    return tocados, mas, menos, nuevas, anot


if __name__ == "__main__":
    print(f"{'variante':16} {'núcleo':>6} {'+':>4} {'-':>4} "
          f"{'nuevas':>6} {'anot.':>5}")
    medidas = {v: medir(v) for v in VARIANTES}
    for v, (tocados, mas, menos, nuevas, anot) in medidas.items():
        print(f"{v:16} {len(tocados):>6} {mas:>4} {menos:>4} "
              f"{nuevas:>6} {anot:>5}")
    print("ficheros del núcleo que cambian")
    for v, (tocados, *_) in medidas.items():
        print(f"  {v:16} {', '.join(tocados)}")
