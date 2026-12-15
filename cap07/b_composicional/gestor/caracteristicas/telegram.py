"""Característica Telegram. El envío real se sustituye por print."""

TEXTOS = {"creada": "Nueva tarea {id}. {titulo}",
          "completada": "Tarea {id} completada"}


def avisar(evento, tarea):
    if evento in TEXTOS:
        texto = TEXTOS[evento].format(**tarea.__dict__)
        print(f"[telegram] {texto}")


def instalar(servicio):
    servicio.oyentes.append(avisar)
