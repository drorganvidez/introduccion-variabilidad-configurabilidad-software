import subprocess
import sys

import pytest

from conftest import AQUI

sys.path.insert(0, str(AQUI / "a_anotativo"))
sys.path.insert(0, str(AQUI / "b_composicional"))
import componer  # noqa: E402
import preproc  # noqa: E402

COMBINACIONES = [[], ["Correo"], ["Telegram"], ["Correo", "Telegram"]]


def esperado(canales):
    return {c.lower() for c in canales}


def canales_en(salida):
    return {x[1:x.index("]")] for x in salida.splitlines()
            if x.startswith("[") and "]" in x and x[1] != "x"
            and x[1] != " "}


def ejecutar(cli, capsys, args):
    cli.main(["--persistencia", "json"] + args)
    return capsys.readouterr().out


@pytest.mark.parametrize("canales", COMBINACIONES)
def test_anotativo(canales, tmp_path, monkeypatch, capsys, cargar):
    preproc.derivar(AQUI / "a_anotativo" / "gestor",
                    tmp_path / "p" / "gestor", canales)
    monkeypatch.chdir(tmp_path)
    cli = cargar(tmp_path / "p")
    salida = ejecutar(cli, capsys, ["nueva", "x"])
    assert canales_en(salida) == esperado(canales)
    codigo = (tmp_path / "p/gestor/servicio.py").read_text("utf-8")
    assert "#if" not in codigo
    assert ("telegram" in codigo) == ("Telegram" in canales)


@pytest.mark.parametrize("canales", COMBINACIONES)
def test_composicional(canales, tmp_path, monkeypatch, capsys,
                       cargar):
    componer.componer(tmp_path / "p", canales)
    monkeypatch.chdir(tmp_path)
    cli = cargar(tmp_path / "p")
    salida = ejecutar(cli, capsys, ["nueva", "x"])
    assert canales_en(salida) == esperado(canales)


@pytest.mark.parametrize("canales", COMBINACIONES)
def test_inyeccion(canales, tmp_path, monkeypatch, capsys, cargar):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GESTOR_NOTIFICACIONES",
                       ",".join(c.lower() for c in canales))
    cli = cargar(AQUI / "c_inyeccion")
    salida = ejecutar(cli, capsys, ["nueva", "x"])
    assert canales_en(salida) == esperado(canales)


def test_restriccion_en_las_tres(tmp_path, monkeypatch, cargar):
    monkeypatch.chdir(tmp_path)
    preproc.derivar(AQUI / "a_anotativo" / "gestor",
                    tmp_path / "a" / "gestor", ["Correo"])
    componer.componer(tmp_path / "b", ["Correo"])
    monkeypatch.setenv("GESTOR_NOTIFICACIONES", "correo")
    for carpeta in (tmp_path / "a", tmp_path / "b",
                    AQUI / "c_inyeccion"):
        cli = cargar(carpeta)
        try:
            codigo = cli.main(["--persistencia", "memoria", "lista"])
        except (SystemExit, ValueError):
            codigo = 1
        assert codigo != 0


def test_preproc_anidado():
    texto = "a\n# #if X\nb\n# #if Y\nc\n# #endif\n# #endif\nd\n"
    assert preproc.procesar(texto, {"X"}) == "a\nb\nd\n"
    with pytest.raises(SyntaxError):
        preproc.procesar("# #if X\n", {"X"})


def test_medir_funciona():
    r = subprocess.run([sys.executable, str(AQUI / "medir.py")],
                       capture_output=True, text=True, check=True)
    assert "c_inyeccion" in r.stdout
