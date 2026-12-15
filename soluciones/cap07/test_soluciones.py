import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).parent
MATERIAL = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
import trazabilidad  # noqa: E402

MODELO = MATERIAL / "modelos" / "gestor-tareas.uvl"
CARAC = MATERIAL / "cap07/b_composicional/gestor/caracteristicas"


def test_hijas():
    texto = MODELO.read_text("utf-8")
    assert trazabilidad.hijas(texto, "Notificaciones") == [
        "Correo", "Telegram"]
    assert trazabilidad.hijas(texto, "Persistencia") == [
        "Memoria", "JSON", "SQLite"]


def test_trazabilidad(tmp_path):
    assert trazabilidad.comprobar(MODELO, CARAC) == ([], [])
    copia = tmp_path / "c"
    shutil.copytree(CARAC, copia)
    (copia / "telegram.py").unlink()
    (copia / "sms.py").write_text("")
    assert trazabilidad.comprobar(MODELO, copia) == (
        ["telegram"], ["sms"])


def test_trazabilidad_orden():
    script = str(AQUI / "trazabilidad.py")
    r = subprocess.run([sys.executable, script], capture_output=True,
                       text=True, encoding="utf-8")
    assert r.returncode == 1 and r.stderr.startswith("Uso:")
    r = subprocess.run([sys.executable, script, str(MODELO), str(CARAC)],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0 and r.stdout.startswith("todo cuadra")


def test_correo_con_idioma(capsys):
    import correo_con_idioma as c
    from types import SimpleNamespace
    servicio = SimpleNamespace(oyentes=[])
    c.instalar(servicio, {"idioma": "en"})
    tarea = SimpleNamespace(id=1, titulo="water", hecha=False)
    servicio.oyentes[0]("creada", tarea)
    assert capsys.readouterr().out == "[correo] New task 1. water\n"
