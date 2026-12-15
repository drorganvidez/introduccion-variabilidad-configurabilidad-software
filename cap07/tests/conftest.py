import importlib
import sys
from pathlib import Path

import pytest

AQUI = Path(__file__).parent.parent


@pytest.fixture
def cargar(monkeypatch):
    """Importa el paquete gestor que hay en una carpeta dada."""
    def _cargar(carpeta):
        for nombre in list(sys.modules):
            if nombre == "gestor" or nombre.startswith("gestor."):
                del sys.modules[nombre]
        monkeypatch.syspath_prepend(str(carpeta))
        return importlib.import_module("gestor.cli")
    yield _cargar
    for nombre in list(sys.modules):
        if nombre == "gestor" or nombre.startswith("gestor."):
            del sys.modules[nombre]
