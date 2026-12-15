import csv
import json
from datetime import date

import pytest

from gestor import plugins as modplugins
from gestor.cli import main
from gestor.flags import Flags
from gestor.modelo import Tarea
from gestor.plugins import Plugins

TAREAS = [Tarea(1, "regar", True), Tarea(2, "pagar (luz)")]


@pytest.fixture
def aqui(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_activar_en_ejecucion(aqui):
    p = Plugins()
    with pytest.raises(LookupError):
        p.exportar("csv", TAREAS, "t.csv")
    p.activar("csv")
    p.exportar("csv", TAREAS, "t.csv")
    filas = list(csv.reader(open("t.csv", encoding="utf-8")))
    assert filas[2] == ["2", "pagar (luz)", "0"]
    assert json.loads(open("plugins.json").read()) == ["csv"]
    p.desactivar("csv")
    with pytest.raises(LookupError):
        p.exportar("csv", TAREAS, "t.csv")


def test_estado_sobrevive(aqui):
    Plugins().activar("pdf")
    assert "pdf" in Plugins().activos


def test_pdf_valido(aqui):
    p = Plugins()
    p.activar("pdf")
    p.exportar("pdf", TAREAS, "t.pdf")
    datos = open("t.pdf", "rb").read()
    assert datos.startswith(b"%PDF-1.4") and datos.endswith(b"%%EOF\n")
    xref = int(datos.split(b"startxref\n")[1].split()[0])
    assert datos[xref:xref + 4] == b"xref"
    assert b"pagar \\(luz\\)" in datos


def test_desconocido(aqui):
    with pytest.raises(LookupError):
        Plugins().activar("docx")


def test_entry_point(aqui, monkeypatch):
    class Falso:
        name = "md"

        def load(self):
            import types
            m = types.ModuleType("falso")
            m.exportar = lambda tareas, ruta: open(ruta, "w").write(
                str(len(tareas)))
            return m
    monkeypatch.setattr(modplugins, "entry_points",
                        lambda group: [Falso()])
    p = Plugins()
    p.activar("md")
    p.exportar("md", TAREAS, "t.md")
    assert open("t.md").read() == "2"


def escribir_flags(contenido):
    with open("flags.json", "w", encoding="utf-8") as f:
        json.dump(contenido, f)


def test_porcentaje_estable(aqui):
    escribir_flags({"x": {"tipo": "release", "activo": True,
                          "porcentaje": 30}})
    f = Flags()
    usuarios = [f"u{i}" for i in range(1000)]
    activos = [u for u in usuarios if f.activo("x", u)]
    assert 250 < len(activos) < 350
    assert activos == [u for u in usuarios if Flags().activo("x", u)]


def test_tipos_y_caducidad(aqui):
    escribir_flags({
        "a": {"tipo": "permiso", "activo": True, "usuarios": ["ana"]},
        "b": {"tipo": "release", "activo": True, "caduca": "2026-01-01"},
        "c": {"tipo": "operacion", "activo": False}})
    f = Flags()
    assert f.activo("a", "ana") and not f.activo("a", "luis")
    assert not f.activo("c") and not f.activo("nada")
    assert f.activo("nada", defecto=True)
    assert f.caducados(date(2026, 6, 1)) == ["b"]
    escribir_flags({"z": {"tipo": "otro"}})
    with pytest.raises(ValueError):
        Flags()


def test_cli_flag_y_plugin(aqui, capsys):
    escribir_flags({"exportar_pdf": {"tipo": "permiso", "activo": True,
                                     "usuarios": ["ana"]},
                    "solo_lectura": {"tipo": "operacion",
                                     "activo": False}})
    main(["nueva", "regar"])
    assert main(["--usuario", "ana", "exporta", "pdf", "a.pdf"]) == 1
    main(["activa", "pdf"])
    assert main(["--usuario", "luis", "exporta", "pdf", "a.pdf"]) == 2
    assert main(["--usuario", "ana", "exporta", "pdf", "a.pdf"]) == 0
    main(["plugins"])
    assert "* pdf" in capsys.readouterr().out


def test_solo_lectura(aqui):
    escribir_flags({"solo_lectura": {"tipo": "operacion",
                                     "activo": True}})
    assert main(["nueva", "x"]) == 2
    assert main(["lista"]) == 0


def test_sin_flags_no_arranca(aqui, capsys):
    assert main(["--usuario", "luis", "lista"]) == 2
    assert "flags.json" in capsys.readouterr().err
    (aqui / "flags.json").write_text("{roto")
    assert main(["lista"]) == 2
    assert "no es un JSON válido" in capsys.readouterr().err


def test_clave_mal_escrita(aqui, capsys):
    escribir_flags({})
    (aqui / "gestor.toml").write_text('idoma = "en"\n')
    assert main(["lista"]) == 2
    assert "idoma" in capsys.readouterr().err


def test_plugin_desinstalado(aqui, capsys):
    escribir_flags({})
    (aqui / "plugins.json").write_text('["csv", "fantasma"]')
    assert main(["lista"]) == 0
    err = capsys.readouterr().err
    assert "fantasma" in err and "no está instalado" in err
    assert main(["desactiva", "fantasma"]) == 0
    assert json.loads((aqui / "plugins.json").read_text()) == ["csv"]


def test_pdf_con_euro(aqui):
    p = Plugins()
    p.activar("pdf")
    p.exportar("pdf", [Tarea(1, "pagar 10 €"), Tarea(2, "año 😀")],
               "t.pdf")
    datos = open("t.pdf", "rb").read()
    assert b"pagar 10 \x80" in datos and b"a\xf1o ?" in datos
    longitud = int(datos.split(b"/Length ")[1].split()[0])
    flujo = datos.split(b">>\nstream\n")[1].split(b"\nendstream")[0]
    assert len(flujo) == longitud
