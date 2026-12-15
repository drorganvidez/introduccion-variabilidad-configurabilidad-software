"""Las tres variantes de Persistencia del modelo."""
import json
import sqlite3
from pathlib import Path

from .modelo import Tarea


class Memoria:
    def __init__(self):
        self._tareas = {}

    def guardar(self, tarea):
        self._tareas[tarea.id] = tarea

    def borrar(self, id):
        self._tareas.pop(id, None)

    def todas(self):
        return sorted(self._tareas.values(), key=lambda t: t.id)

    def siguiente_id(self):
        return max(self._tareas, default=0) + 1


class JSON(Memoria):
    def __init__(self, ruta):
        super().__init__()
        self._ruta = Path(ruta)
        if self._ruta.exists():
            datos = json.loads(self._ruta.read_text("utf-8"))
            for d in datos:
                self._tareas[d["id"]] = Tarea(**d)

    def _volcar(self):
        datos = [t.__dict__ for t in self.todas()]
        texto = json.dumps(datos, ensure_ascii=False, indent=2)
        self._ruta.write_text(texto, "utf-8")

    def guardar(self, tarea):
        super().guardar(tarea)
        self._volcar()

    def borrar(self, id):
        super().borrar(id)
        self._volcar()


class SQLite:
    def __init__(self, ruta):
        self._con = sqlite3.connect(ruta)
        self._con.execute(
            "CREATE TABLE IF NOT EXISTS tarea (id INTEGER "
            "PRIMARY KEY, titulo TEXT, hecha INTEGER)")

    def guardar(self, tarea):
        self._con.execute(
            "INSERT OR REPLACE INTO tarea VALUES (?, ?, ?)",
            (tarea.id, tarea.titulo, int(tarea.hecha)))
        self._con.commit()

    def borrar(self, id):
        self._con.execute("DELETE FROM tarea WHERE id = ?", (id,))
        self._con.commit()

    def todas(self):
        filas = self._con.execute(
            "SELECT id, titulo, hecha FROM tarea ORDER BY id")
        return [Tarea(i, t, bool(h)) for i, t, h in filas]

    def siguiente_id(self):
        fila = self._con.execute("SELECT MAX(id) FROM tarea")
        return (fila.fetchone()[0] or 0) + 1


def crear(tipo, ruta=None):
    if tipo == "memoria":
        return Memoria()
    if tipo == "json":
        return JSON(ruta or "tareas.json")
    if tipo == "sqlite":
        return SQLite(ruta or "tareas.db")
    raise ValueError(f"persistencia desconocida: {tipo}")
