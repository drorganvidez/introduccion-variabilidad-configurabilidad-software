"""Canales de aviso. El envío real se sustituye por print."""


class Correo:
    def enviar(self, texto):
        print(f"[correo] {texto}")


class Telegram:
    def enviar(self, texto):
        print(f"[telegram] {texto}")


CANALES = {"correo": Correo, "telegram": Telegram}


def crear(nombres):
    return [CANALES[n]() for n in nombres]
