"""Gestor de tareas configurable, versión mínima para el capítulo 10.

Un producto se construye a partir de un conjunto de características
del modelo gestor-tareas.uvl. Este código contiene a propósito un
fallo de interacción. Encuéntralo con las pruebas antes de leer la
solución.
"""
import csv
import io
import json
import os
import sqlite3
import sys
from dataclasses import dataclass
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

TEXTOS = {
    "ES": {"nueva": "Nueva tarea", "vence": "vence el"},
    "EN": {"nueva": "New task", "vence": "due on"},
}


@dataclass
class Tarea:
    titulo: str
    vence: date


# ------------------------------------------------------ persistencia
class Memoria:
    def __init__(self, carpeta):
        self.tareas = []

    def guardar(self, tarea):
        self.tareas.append(tarea)
        return tarea

    def todas(self):
        return list(self.tareas)


class JSON:
    def __init__(self, carpeta):
        self.ruta = os.path.join(carpeta, "tareas.json")
        if not os.path.exists(self.ruta):
            self._escribir([])

    def _escribir(self, filas):
        with open(self.ruta, "w", encoding="utf-8") as f:
            json.dump(filas, f)

    def guardar(self, tarea):
        with open(self.ruta, encoding="utf-8") as f:
            filas = json.load(f)
        filas.append([tarea.titulo, tarea.vence.isoformat()])
        self._escribir(filas)
        return Tarea(tarea.titulo,
                     date.fromisoformat(filas[-1][1]))

    def todas(self):
        with open(self.ruta, encoding="utf-8") as f:
            return [Tarea(t, date.fromisoformat(v))
                    for t, v in json.load(f)]


class SQLite:
    def __init__(self, carpeta):
        ruta = os.path.join(carpeta, "tareas.db")
        self.con = sqlite3.connect(ruta)
        self.con.execute("CREATE TABLE IF NOT EXISTS tareas"
                         " (id INTEGER PRIMARY KEY,"
                         " titulo TEXT, vence TEXT)")

    def guardar(self, tarea):
        cur = self.con.execute(
            "INSERT INTO tareas (titulo, vence) VALUES (?, ?)",
            (tarea.titulo, tarea.vence.isoformat()))
        self.con.commit()
        fila = self.con.execute(
            "SELECT titulo, vence FROM tareas WHERE id = ?",
            (cur.lastrowid,)).fetchone()
        return Tarea(*fila)

    def todas(self):
        filas = self.con.execute(
            "SELECT titulo, vence FROM tareas ORDER BY id")
        return [Tarea(*f) for f in filas]

    def cerrar(self):
        self.con.close()


# ---------------------------------------------------- notificaciones
class Correo:
    def __init__(self, textos):
        self.t, self.enviados = textos, []

    def avisar(self, tarea):
        texto = (f"{self.t['nueva']}. {tarea.titulo}"
                 f" {self.t['vence']} {tarea.vence}")
        self.enviados.append(texto)


class Telegram:
    def __init__(self, textos):
        self.t, self.enviados = textos, []

    def avisar(self, tarea):
        texto = (f"*{tarea.titulo}* {self.t['vence']}"
                 f" {tarea.vence:%d/%m}")
        self.enviados.append(texto)


# -------------------------------------------------------- exportación
def a_csv(tareas):
    salida = io.StringIO()
    w = csv.writer(salida)
    w.writerow(["titulo", "vence"])
    for t in tareas:
        w.writerow([t.titulo, str(t.vence)])
    return salida.getvalue()


def a_pdf(tareas):
    # Un PDF de verdad necesitaría una biblioteca. Basta con el texto.
    lineas = [f"{t.titulo} ... {t.vence}" for t in tareas]
    return "%PDF-simulado\n" + "\n".join(lineas)


# ---------------------------------------------------------- producto
class Producto:
    def __init__(self, caracteristicas, carpeta):
        c = set(caracteristicas)
        self.c = c
        idioma = "ES" if "ES" in c else "EN"
        self.textos = TEXTOS[idioma]
        clase = {"Memoria": Memoria, "JSON": JSON, "SQLite": SQLite}
        nombre = next(n for n in clase if n in c)
        self.almacen = clase[nombre](carpeta)
        self.avisos = [cls(self.textos)
                       for n, cls in (("Correo", Correo),
                                      ("Telegram", Telegram))
                       if n in c]
        self.sesion = None

    def entrar(self, usuario, secreto):
        if "Autenticacion" not in self.c:
            return True
        metodo = "OAuth" if "OAuth" in self.c else "UsuarioPassword"
        self.sesion = (metodo, usuario) if secreto else None
        return self.sesion is not None

    def nueva_tarea(self, titulo, vence):
        if "Web" in self.c and self.sesion is None:
            raise PermissionError("hay que iniciar sesión")
        guardada = self.almacen.guardar(Tarea(titulo, vence))
        for aviso in self.avisos:
            aviso.avisar(guardada)
        return guardada

    def exportar(self):
        tareas = self.almacen.todas()
        salida = {}
        if "CSV" in self.c:
            salida["csv"] = a_csv(tareas)
        if "PDF" in self.c:
            salida["pdf"] = a_pdf(tareas)
        return salida

    def cerrar(self):
        if hasattr(self.almacen, "cerrar"):
            self.almacen.cerrar()
