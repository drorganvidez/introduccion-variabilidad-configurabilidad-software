# Capítulo 5. Razonamiento automático

Los scripts usan flamapy 2.9.0 con Python 3.12, como explica el README raíz. Ejecútalos desde esta carpeta.

| Script | Qué hace |
|---|---|
| `analiza.py` | Satisfacibilidad, número de configuraciones, núcleo, muertas y falsas opcionales de un modelo |
| `explica.py` | Explica por qué muere cada característica muerta de un modelo |
| `diagnostico.py` | Da un conflicto mínimo y los diagnósticos de un modelo que no admite ningún producto |
| `muertas.py` | Recorre un directorio y lista los modelos con características muertas (ejercicio E5.4). También acepta un solo fichero `.uvl` |
| `cli-oauth.csvconf` | Configuración parcial con CLI y OAuth para `flamapy satisfiable_configuration` |
| `telegram.csvconf` | Configuración parcial con Telegram para `flamapy commonality` |

```
python analiza.py ../modelos/gestor-tareas.uvl
python explica.py ../modelos/gestor-muertas.uvl
python diagnostico.py ../modelos/gestor-vacio.uvl
python muertas.py ..
```

## Práctica. Provoca una característica muerta

Abre el modelo del gestor en https://ide.flamapy.org y ejecuta el análisis de características muertas. Debe salir vacío. Añade ahora la restricción `Notificaciones`, sola en su línea, que obliga a que siempre haya notificaciones, y la restricción `CLI`. Vuelve a analizar. ¿Qué características han muerto y por qué? Pide después a flamapy, desde Python, una explicación con `fm.explain_dead_feature("Web")` y compárala con tu razonamiento. Termina contando las configuraciones antes y después del cambio.

El modelo ya modificado está en `../modelos/gestor-muertas.uvl`, por si quieres comparar con el tuyo. La solución está en `../soluciones/cap05.md`.

## La orden flamapy

Desde la raíz del repositorio, con el entorno activado.

```
flamapy configurations_number modelos/gestor-tareas.uvl
flamapy satisfiable_configuration modelos/gestor-tareas.uvl cap05/cli-oauth.csvconf
flamapy commonality modelos/gestor-tareas.uvl cap05/telegram.csvconf
flamapy plan configurations_number modelos/gestor-tareas.uvl
flamapy configurations_number modelos/gestor-tareas.uvl --backend sat -v
flamapy configurations_number modelos/smartwatch-acotado.uvl --backend z3
```

Las opciones `--backend` y `-v` se escriben después del nombre de la suborden, y lo más cómodo es ponerlas al final. Escritas delante de la suborden, flamapy responde con un error. Cada orden va en una sola línea, así que se pueden pegar igual en Bash y en PowerShell.

La documentación oficial de flamapy está en https://docs.flamapy.org.
