# Capítulo 10. Probar y medir sistemas configurables

Material del capítulo 10. Contiene una versión mínima y autocontenida del gestor de tareas, `gestor.py`, que construye cualquiera de sus 288 productos a partir de una lista de características. **El código tiene un error de interacción a propósito.** Intenta encontrarlo con las pruebas antes de leer la solución.

## Preparar el entorno

Probado con flamapy 2.9.0, numpy 2.5 y Python 3.12. Con Python 3.13 o posterior pip intenta compilar `python-sat` y falla si no tienes un compilador de C, así que conviene usar 3.12.

```
python -m venv venv
venv/Scripts/activate        # en Linux o macOS, source venv/bin/activate
pip install -r requirements.txt
```

## Ficheros

| Fichero | Qué hace |
|---|---|
| `gestor.py` | El gestor configurable. Persistencias, notificaciones, exportación, idioma y autenticación |
| `comun.py` | Carga el modelo y define `probar(conf)`, una prueba de humo que crea dos tareas y exporta |
| `probar.py todas` | Prueba los 288 productos |
| `probar.py 2wise` | Prueba una muestra 2-wise, muestra las características comunes a los fallos y cuenta los productos sanos que tienen cada una |
| `probar.py aleatoria N [semilla]` | Prueba N productos elegidos de forma uniforme |
| `deteccion.py` | Mide con qué frecuencia una muestra aleatoria contiene algún producto defectuoso |
| `rendimiento.py [n]` | Mide el tiempo de una muestra de productos y aprende un modelo de influencia lineal |

## Práctica. Encontrar una interacción defectuosa en el gestor con muestreo 2-wise

1. Ejecuta `python probar.py 2wise`. Anota qué productos fallan y qué características tienen en común.
2. Sin mirar `gestor.py`, escribe tu hipótesis sobre la interacción responsable y explica qué te dice sobre ella la última línea de la salida, que cuenta los productos sanos que contienen cada característica sospechosa.
3. Abre `gestor.py`, localiza el error y corrígelo en la pieza que incumple lo que las demás esperan de ella.
4. Ejecuta `python probar.py todas` y comprueba que no falla ningún producto.
5. Ejecuta `python rendimiento.py` y comprueba que ya no se omite ninguno.

Los tiempos de `rendimiento.py` dependen de tu máquina. Lo importante es qué términos pesan y cuáles quedan por debajo del ruido.

Las soluciones de los ejercicios están en `../soluciones/cap10.md`.
