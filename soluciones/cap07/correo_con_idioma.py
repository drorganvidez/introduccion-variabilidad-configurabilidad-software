"""Ejercicio E7.3. Característica Correo que respeta el idioma.

Sustituye a caracteristicas/correo.py. En caracteristicas/
__init__.py la llamada pasa a ser modulo.instalar(servicio, conf).
"""

TEXTOS = {
    "es": {"creada": "Nueva tarea {id}. {titulo}",
           "completada": "Tarea {id} completada"},
    "en": {"creada": "New task {id}. {titulo}",
           "completada": "Task {id} done"},
}


def instalar(servicio, conf):
    textos = TEXTOS[conf["idioma"]]

    def avisar(evento, tarea):
        if evento in textos:
            texto = textos[evento].format(**tarea.__dict__)
            print(f"[correo] {texto}")

    servicio.oyentes.append(avisar)
