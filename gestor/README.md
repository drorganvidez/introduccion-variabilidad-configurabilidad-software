# El gestor de tareas

Es el ejemplo que recorre todo el libro. Esta carpeta contiene la versión
de partida, pequeña a propósito, escrita en Python sin dependencias
externas. Implementa estas características del modelo
`modelos/gestor-tareas.uvl`.

| Característica | Dónde está |
|---|---|
| Interfaz CLI | `gestor/cli.py` |
| Persistencia Memoria, JSON y SQLite | `gestor/persistencia.py` |
| Idioma ES y EN | `gestor/idioma.py` |

La interfaz web, la autenticación, las notificaciones y la exportación no
están aquí. Las notificaciones se añaden en `cap07`, la exportación en
`cap08` y la versión completa como línea de producto se construye con
SPLENT en el capítulo 13.

## Uso

Necesitas Python 3.11 o posterior.

```
python -m gestor nueva "regar las plantas"
python -m gestor lista
python -m gestor hecha 1
python -m gestor --persistencia sqlite --idioma en lista
```

## Configuración

`gestor/config.py` lee la configuración por capas y cada capa pisa a la
anterior.

1. Valores por defecto (JSON en `tareas.json`, español).
2. Fichero `gestor.toml` en el directorio actual.
3. Variables de entorno `GESTOR_PERSISTENCIA`, `GESTOR_RUTA` y
   `GESTOR_IDIOMA`.
4. Argumentos `--persistencia`, `--ruta` e `--idioma`.

Ejemplo de `gestor.toml`.

```toml
persistencia = "sqlite"
ruta = "mis-tareas.db"
idioma = "en"
```

## Pruebas

```
pip install pytest
python -m pytest
```
