# Capítulo 11. Evolución de la variabilidad

| Fichero | Cambio respecto a `gestor-v1.uvl` | Edición |
|---|---|---|
| `gestor-v1.uvl` | Modelo original del gestor, 288 productos | |
| `gestor-v2-postgresql.uvl` | Añade `PostgreSQL` como cuarta persistencia | generalización |
| `gestor-v2-telegram-web.uvl` | Añade la restricción `Telegram => Web` | especialización |
| `gestor-v2-refactor.uvl` | El grupo `or` de notificaciones pasa a `optional` con una restricción | refactorización |
| `gestor-v2-sin-memoria.uvl` | Sustituye `Memoria` por `PostgreSQL` y quita su restricción | arbitraria |
| `comparar.py` | Clasifica la edición entre dos modelos comparando sus productos | |

## Preparar el entorno

Este capítulo no tiene instalación propia. Usa el entorno `.venv` que se crea en la raíz del material siguiendo el `README.md` de la raíz, con `pip install -r requirements.txt`, que ya instala flamapy 2.9.0. Actívalo y entra en esta carpeta con `cd cap11`.

## Práctica

```bash
python comparar.py gestor-v1.uvl gestor-v2-telegram-web.uvl
```

Resultados con flamapy 2.9.0.

| Propuesta | Productos | Se pierden | Aparecen | Edición |
|---|---|---|---|---|
| postgresql | 416 | 0 | 128 | generalización |
| telegram-web | 224 | 64 | 0 | especialización |
| refactor | 288 | 0 | 0 | refactorización |
| sin-memoria | 384 | 32 | 128 | arbitraria |

`comparar.py` enumera todas las configuraciones. Sirve para modelos de unos pocos cientos o miles de productos, no para modelos grandes.
