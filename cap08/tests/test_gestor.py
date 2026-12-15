import pytest

from gestor import config, idioma, persistencia
from gestor.cli import main
from gestor.servicio import ServicioTareas


@pytest.mark.parametrize("tipo", ["memoria", "json", "sqlite"])
def test_ciclo_completo(tipo, tmp_path):
    repo = persistencia.crear(tipo, tmp_path / f"t.{tipo}")
    s = ServicioTareas(repo)
    s.crear("comprar pan")
    s.crear("llamar a Ana")
    s.completar(1)
    s.borrar(2)
    [t] = s.listar()
    assert (t.id, t.titulo, t.hecha) == (1, "comprar pan", True)


@pytest.mark.parametrize("tipo", ["json", "sqlite"])
def test_persiste_entre_ejecuciones(tipo, tmp_path):
    ruta = tmp_path / f"t.{tipo}"
    ServicioTareas(persistencia.crear(tipo, ruta)).crear("a")
    otra = ServicioTareas(persistencia.crear(tipo, ruta))
    assert [t.titulo for t in otra.listar()] == ["a"]


def test_capas_de_configuracion(tmp_path):
    f = tmp_path / "gestor.toml"
    f.write_text('persistencia = "sqlite"\nidioma = "en"\n')
    conf = config.cargar(f, entorno={"GESTOR_IDIOMA": "es"},
                         args={"persistencia": "memoria"})
    assert conf["persistencia"] == "memoria"
    assert conf["idioma"] == "es"


def test_valor_invalido(tmp_path):
    with pytest.raises(ValueError):
        config.cargar(tmp_path / "no", entorno={"GESTOR_IDIOMA": "fr"})


def test_idiomas():
    assert idioma.traductor("en")("creada", id=3) == "Task 3 created"


def test_clave_desconocida(tmp_path):
    f = tmp_path / "gestor.toml"
    f.write_text('persistenica = "sqlite"\n')
    with pytest.raises(ValueError, match="persistenica"):
        config.cargar(f)


def test_cli(tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "flags.json").write_text("{}")
    assert main(["nueva", "regar"]) == 0
    assert main(["--idioma", "en", "hecha", "1"]) == 0
    assert main(["hecha", "9"]) == 1
    main(["lista"])
    salida = capsys.readouterr().out
    assert "Tarea 1 creada" in salida and "[x] 1 regar" in salida
