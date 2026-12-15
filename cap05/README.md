# Capítulo 5. Razonamiento automático

Los scripts usan flamapy 2.9.0, que necesita Python 3.11 o 3.12. Ejecútalos desde esta carpeta.

| Script | Qué hace |
|---|---|
| `analiza.py` | Satisfacibilidad, número de configuraciones, núcleo, muertas y falsas opcionales de un modelo |
| `explica.py` | Explica por qué muere cada característica muerta de un modelo |
| `muertas.py` | Recorre un directorio y lista los modelos con características muertas (ejercicio E5.4) |

```
python analiza.py ../modelos/gestor-tareas.uvl
python explica.py ../modelos/gestor-muertas.uvl
python muertas.py ..
```

## Práctica. Provoca una característica muerta

Abre el modelo del gestor en https://ide.flamapy.org y ejecuta el análisis de características muertas. Debe salir vacío. Añade ahora la restricción `Notificaciones` a secas, que obliga a que siempre haya notificaciones, y la restricción `CLI`. Vuelve a analizar. ¿Qué características han muerto y por qué? Pide después a flamapy una explicación con `fm.explain_dead_feature("Web")` y compárala con tu razonamiento. Termina contando las configuraciones antes y después del cambio.

El modelo ya modificado está en `../modelos/gestor-muertas.uvl`, por si quieres comparar con el tuyo. La solución está en `../soluciones/cap05.md`.
