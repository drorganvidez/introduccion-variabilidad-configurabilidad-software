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


def test_restriccion_en_las_tres(tmp_path, monkeypatch, capsys,
                                 cargar):
    monkeypatch.chdir(tmp_path)
    preproc.derivar(AQUI / "a_anotativo" / "gestor",
                    tmp_path / "a" / "gestor", ["Correo"])
    componer.componer(tmp_path / "b", ["Correo"])
    monkeypatch.setenv("GESTOR_NOTIFICACIONES", "correo")
    for carpeta in (tmp_path / "a", tmp_path / "b",
                    AQUI / "c_inyeccion"):
        cli = cargar(carpeta)
        assert cli.main(["--persistencia", "memoria", "lista"]) == 2
        assert capsys.readouterr().err == (
            "error de configuración. las notificaciones necesitan "
            "guardar en disco\n")


@pytest.mark.parametrize("toml, canales", [
    ('notificaciones = "correo"', {"correo"}),
    ('notificaciones = "correo, telegram"', {"correo", "telegram"}),
    ('notificaciones = ["telegram"]', {"telegram"}),
])
def test_inyeccion_formatos(toml, canales, tmp_path, monkeypatch, capsys,
                            cargar):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GESTOR_NOTIFICACIONES", raising=False)
    (tmp_path / "gestor.toml").write_text(toml + "\n", "utf-8")
    cli = cargar(AQUI / "c_inyeccion")
    assert canales_en(ejecutar(cli, capsys, ["nueva", "x"])) == canales


@pytest.mark.parametrize("toml", ['notificaciones = ["sms"]',
                                  "notificaciones = 3",
                                  'notificacione = ["correo"]'])
def test_inyeccion_errores(toml, tmp_path, monkeypatch, capsys, cargar):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GESTOR_NOTIFICACIONES", raising=False)
    (tmp_path / "gestor.toml").write_text(toml + "\n", "utf-8")
    cli = cargar(AQUI / "c_inyeccion")
    assert cli.main(["lista"]) == 2
    assert capsys.readouterr().err.startswith("error de configuración.")


def test_nombres_contra_el_modelo(tmp_path):
    with pytest.raises(ValueError, match="¿Querías decir Telegram?"):
        preproc.derivar(AQUI / "a_anotativo" / "gestor",
                        tmp_path / "p" / "gestor", ["telegram"])
    with pytest.raises(ValueError, match="Telgram"):
        preproc.procesar("# #if Telgram\nx\n# #endif\n", set(),
                         preproc.caracteristicas())
    with pytest.raises(ValueError, match="¿Querías decir Correo?"):
        componer.componer(tmp_path / "q", ["Corre"])
    with pytest.raises(ValueError, match="no tiene módulo"):
        componer.componer(tmp_path / "q", ["Web"])
    assert not (tmp_path / "p").exists() and not (tmp_path / "q").exists()


def test_preproc_anidado():
    texto = "a\n# #if X\nb\n# #if Y\nc\n# #endif\n# #endif\nd\n"
    assert preproc.procesar(texto, {"X"}) == "a\nb\nd\n"
    with pytest.raises(SyntaxError):
        preproc.procesar("# #if X\n", {"X"})


def test_medir_funciona():
    r = subprocess.run([sys.executable, str(AQUI / "medir.py")],
                       capture_output=True, text=True, check=True)
    assert "c_inyeccion" in r.stdout
