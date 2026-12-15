"""Cuánto se tarda en probar todas las configuraciones.

Uso: python explosion.py 10 20 30
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")

SEGUNDOS_POR_PRUEBA = 1


def es(numero, decimales=0):
    """Escribe el número como en el libro, 1 024 y 17,1."""
    texto = f"{numero:,.{decimales}f}"
    return texto.replace(",", " ").replace(".", ",")


def duracion(segundos):
    unidades = [("años", 365 * 24 * 3600), ("días", 24 * 3600),
                ("horas", 3600), ("minutos", 60)]
    for nombre, tam in unidades:
        if segundos >= tam:
            return f"{es(segundos / tam, 1)} {nombre}"
    return f"{es(segundos)} segundos"


def main(valores):
    for n in valores:
        total = 2 ** n
        tiempo = duracion(total * SEGUNDOS_POR_PRUEBA)
        print(f"{n:>5} opciones  {es(total):>25} configuraciones"
              f"  {tiempo}")


if __name__ == "__main__":
    main([int(v) for v in sys.argv[1:]] or [10, 20, 30, 64])
