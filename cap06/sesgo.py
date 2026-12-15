"""Un muestreo ingenuo que recorre el árbol tirando monedas y
descarta lo inválido. Compara sus frecuencias con las reales.

Uso: python sesgo.py
"""
import random
import sys

from comun import cargar

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

fm = cargar()
real = fm.feature_inclusion_probability()


def moneda():
    return random.random() < 0.5


def no_vacio(hijos):
    while True:
        elegidos = [h for h in hijos if moneda()]
        if elegidos:
            return elegidos


def ingenua():
    c = {"Gestor", "Interfaz", "Persistencia", "Idioma"}
    c.add(random.choice(["CLI", "Web"]))
    c.add(random.choice(["Memoria", "JSON", "SQLite"]))
    c.add(random.choice(["ES", "EN"]))
    if moneda():
        c |= {"Autenticacion",
              random.choice(["UsuarioPassword", "OAuth"])}
    if moneda():
        c |= {"Notificaciones", *no_vacio(["Correo", "Telegram"])}
    if moneda():
        c |= {"Exportacion", *no_vacio(["CSV", "PDF"])}
    return c


def valida(c):
    return (("Web" not in c or "Autenticacion" in c)
            and ("Notificaciones" not in c or "Memoria" not in c)
            and ("OAuth" not in c or "Web" in c))


random.seed(1)
muestra, intentos = [], 0
while len(muestra) < 10000:
    intentos += 1
    c = ingenua()
    if valida(c):
        muestra.append(c)
print(f"descartadas {intentos - 10000} de {intentos}")
print(f"{'característica':16} {'real':>6} {'ingenua':>8}")
for f in ("Web", "Memoria", "OAuth", "Notificaciones", "Telegram"):
    frec = sum(f in c for c in muestra) / len(muestra)
    print(f"{f:16} {real[f]:6.3f} {frec:8.3f}")
