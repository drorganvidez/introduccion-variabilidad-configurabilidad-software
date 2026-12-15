# Test de autoevaluación

Material del apéndice F, el test de autoevaluación, y del apéndice G, sus soluciones. Haz el test antes de ejecutar nada de esta carpeta, porque las salidas contienen las respuestas.

Usa el entorno `.venv` de la raíz del material, como explica el `README.md` de la raíz, y lanza las órdenes desde esta carpeta.

| Fichero | Pregunta | Qué contiene |
|---|---|---|
| `con-errores.uvl` | P9 | Un modelo del gestor con tres errores |
| `cafetera.uvl` | P17 | El modelo que analiza `prediccion.py` |
| `prediccion.py` | P17 | El script cuya salida hay que predecir |
| `kconfig/Kconfig` | P22 | Parte del gestor en Kconfig, con un error |
| `kconfig/Kconfig.corregido` | P22 | La corrección |
| `comprobar.py` | todas | Recalcula con flamapy las cifras de las soluciones |

```
python ../cap05/analiza.py con-errores.uvl
python prediccion.py
python comprobar.py
```

Las dos órdenes de Kconfiglib se lanzan desde `kconfig`. La primera crea un `.config` con los valores por defecto y la segunda intenta guardar en memoria con avisos por Telegram.

```
cd kconfig
alldefconfig
setconfig PERSISTENCIA_MEMORIA=y TELEGRAM=y
```

Con el fichero corregido, la misma asignación se rechaza.

```
alldefconfig Kconfig.corregido
setconfig --kconfig Kconfig.corregido PERSISTENCIA_MEMORIA=y TELEGRAM=y
```
