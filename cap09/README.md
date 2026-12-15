# Capítulo 9. El kernel de Linux como caso de estudio

| Fichero | Qué contiene |
|---|---|
| `Kconfig` | El gestor de tareas escrito en Kconfig |
| `contar_kconfig.py` | Cuenta símbolos, tipos y relaciones de un Kconfig o de un árbol entero |
| `kconfig_a_uvl.py` | Traduce un Kconfig sencillo a UVL |
| `gestor-kconfig.uvl` | Resultado de traducir `Kconfig` con el script anterior |

Los scripts solo usan la biblioteca estándar de Python 3.8 o posterior. Para contar productos hace falta flamapy y para configurar el `Kconfig` del gestor, Kconfiglib.

```bash
pip install flamapy kconfiglib
python contar_kconfig.py Kconfig
python kconfig_a_uvl.py Kconfig Gestor > gestor-kconfig.uvl
python -c "from flamapy.interfaces.python.flamapy_feature_model import FLAMAFeatureModel as F; print(F('gestor-kconfig.uvl').configurations_number())"
```

El último comando imprime 440. El modelo original del gestor tiene 288 productos. La diferencia se explica en el capítulo.

## Configurar el gestor con Kconfiglib

```bash
alldefconfig            # escribe .config con los valores por defecto
setconfig INTERFAZ_WEB=y
setconfig PERSISTENCIA_MEMORIA=y NOTIFICACIONES=y   # lo rechaza
menuconfig              # interfaz de texto, en Windows necesita windows-curses
```

## Descargar solo los Kconfig del kernel

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/torvalds/linux.git
cd linux
git sparse-checkout set --no-cone '**/Kconfig*' '**/Makefile'
python ../contar_kconfig.py .
```

Con la versión 7.4-rc7, descargada el 15 de diciembre de 2026, el recuento da 1973 ficheros, 22987 entradas y 22171 símbolos distintos. Con otra versión saldrán otras cifras.
