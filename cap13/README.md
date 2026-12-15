# Capítulo 13. Una línea de producto completa con SPLENT

SPLENT necesita Git, GNU Make y Docker con al menos 4 CPU, 8 GB de memoria y unos 20 GB de disco libres, y funciona en Linux, macOS o WSL. La instalación está en el capítulo y en https://docs.splent.io. Todo lo de esta carpeta se comprobó en diciembre de 2026 con la CLI 1.71.2 y el framework 1.38.0. Si tu versión es otra y algo no coincide, manda la documentación.

## Ficheros

| Fichero | Para qué sirve |
|---|---|
| `splent_feature_notes/` | Código de la característica de notas de las secciones 13.8 y 13.9 |
| `splent_feature_notes_tags/` | Código de la refinadora de etiquetas de la sección 13.10 |
| `gestor-splent.uvl` | Modelo de partida de la práctica final |

`splent feature:create splent-io/splent_feature_notes` genera la característica en `splent_feature_notes/`, con el código en `splent_feature_notes/src/splent_io/splent_feature_notes/`. Copia encima los ficheros de `splent_feature_notes/` de esta carpeta, respetando las subcarpetas de `templates`. `__init__.py` y `repositories.py` son los que genera el comando y no hace falta cambiarlos. Están aquí para que veas el conjunto. Con la refinadora pasa lo mismo después de `splent feature:refine splent_feature_notes_tags`.

Estos ficheros son módulos que carga Flask dentro del contenedor, no scripts que se ejecuten con `python`.

`gestor-splent.uvl` es un modelo de partida para la línea de producto, con los atributos `org` y `package` que SPLENT usa para encontrar cada paquete. Sustituye `tu-org` por tu organización. `auth` y `session_filesystem` son características ya publicadas de `splent-io`. La segunda está porque una aplicación de SPLENT necesita alguna característica que guarde las sesiones, y sin ella la derivación falla.

## Sin Docker

Puedes analizar el modelo de la práctica con flamapy desde la carpeta `cap13`, con el entorno del README de la raíz activado.

```bash
python -c "from flamapy.interfaces.python.flamapy_feature_model import FLAMAFeatureModel as F; fm = F('gestor-splent.uvl'); print(fm.configurations_number(), fm.core_features())"
```

```
8 ['gestor_spl', 'auth', 'session_filesystem', 'tasks']
```

Son las 8 configuraciones que cuenta también `splent spl:configurations gestor_spl`.

## Práctica. El gestor de tareas como línea de producto

El enunciado, dividido en pasos con su comprobación, está en el capítulo. La solución, con el código de cada característica y los comandos, está en `../soluciones/cap13.md`.
