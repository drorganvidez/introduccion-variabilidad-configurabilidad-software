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
`cap08` y la versión completa como línea de producto se construye en el
capítulo 13.

## Uso

No necesita nada que no traiga Python. Usa el entorno `.venv` de la raíz
del material, el del `README.md` de la raíz, y ejecuta las órdenes desde
esta carpeta, `gestor`.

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

El material no trae ningún `gestor.toml`. Si quieres uno, créalo en esta
carpeta. Este es un ejemplo.

```toml
persistencia = "sqlite"
ruta = "mis-tareas.db"
idioma = "en"
```

Una clave que no sea `persistencia`, `ruta` o `idioma`, por ejemplo una mal
escrita como `idoma`, hace que el gestor se niegue a arrancar y diga cuál
es.
Si creas un `gestor.toml` para probar, bórralo al terminar. Las prácticas
que parten de esta carpeta suponen que no hay ninguno.

## Pruebas

pytest ya viene en el `requirements.txt` de la raíz.

```
python -m pytest
```
