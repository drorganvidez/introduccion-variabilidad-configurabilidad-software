"""Variantes ES y EN de Idioma."""

TEXTOS = {
    "es": {
        "creada": "Tarea {id} creada",
        "hecha": "Tarea {id} completada",
        "borrada": "Tarea {id} borrada",
        "vacia": "No hay tareas",
        "no_existe": "No existe la tarea {id}",
    },
    "en": {
        "creada": "Task {id} created",
        "hecha": "Task {id} done",
        "borrada": "Task {id} deleted",
        "vacia": "No tasks",
        "no_existe": "Task {id} does not exist",
    },
}


def traductor(idioma):
    textos = TEXTOS[idioma]
    return lambda clave, **datos: textos[clave].format(**datos)
