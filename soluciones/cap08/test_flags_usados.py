"""Ejercicio E8.3. Flags consultados frente a flags declarados.

Los flags con nombre literal se buscan en el código con una
expresión regular. Los de exportación se forman con el nombre
del plugin, así que se añaden a partir de los exportadores.
"""
import json
import re
import sys
from pathlib import Path

CAP08 = Path(__file__).parents[2] / "cap08"
sys.path.insert(0, str(CAP08))
from gestor.plugins import disponibles  # noqa: E402

LITERAL = re.compile(r"""\.activo\(\s*["'](\w+)["']""")


def consultados():
    nombres = set()
    for f in (CAP08 / "gestor").rglob("*.py"):
        nombres |= set(LITERAL.findall(f.read_text("utf-8")))
    nombres |= {f"exportar_{p}" for p in disponibles()}
    return nombres


def declarados():
    texto = (CAP08 / "flags.json").read_text("utf-8")
    return set(json.loads(texto))


def test_no_hay_flags_sin_declarar():
    # Los de exportación pueden faltar, porque defecto=True.
    faltan = {n for n in consultados() - declarados()
              if not n.startswith("exportar_")}
    assert faltan == set()


def test_no_hay_flags_huerfanos():
    huerfanos = declarados() - consultados()
    assert huerfanos == set(), (
        f"flags declarados que nadie consulta: {sorted(huerfanos)}. "
        "Si es exportar_md, instala el plugin desde la carpeta cap08 con "
        "pip install ./plugin-markdown")
