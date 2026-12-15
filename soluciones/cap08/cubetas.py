"""Ejercicio E8.2. Reparto de mil usuarios entre cubetas."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).parents[2] / "cap08"))
from gestor.flags import cubeta  # noqa: E402

USUARIOS = [f"usuario{i}" for i in range(1000)]


def con_flag(porcentaje, nombre="exportar_pdf"):
    return {u for u in USUARIOS if cubeta(nombre, u) < porcentaje}


if __name__ == "__main__":
    a, b = con_flag(20), con_flag(50)
    print(f"20 %: {len(a)} usuarios, 50 %: {len(b)} usuarios")
    print("todos los del 20 % siguen en el 50 %:", a <= b)
