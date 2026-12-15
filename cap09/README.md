# Capítulo 9. El kernel de Linux como caso de estudio

| Fichero | Qué contiene |
|---|---|
| `Kconfig` | El gestor de tareas escrito en Kconfig |
| `contar_kconfig.py` | Cuenta símbolos, tipos y relaciones de un Kconfig o de un árbol entero |
| `kconfig_a_uvl.py` | Traduce un Kconfig sencillo a UVL |
| `gestor-kconfig.uvl` | Resultado de traducir `Kconfig` con el script anterior |

## Preparar el entorno

Este capítulo no tiene instalación propia. Usa el entorno `.venv` que se crea en la raíz del material siguiendo el `README.md` de la raíz, con `pip install -r requirements.txt`, que ya instala flamapy 2.9.0 y Kconfiglib 14.1.0. Actívalo y entra en esta carpeta con `cd cap09`. Todas las órdenes de este fichero se lanzan desde aquí.

## Traducir el gestor a UVL

```bash
python contar_kconfig.py Kconfig
python kconfig_a_uvl.py Kconfig Gestor > gestor-kconfig.uvl
python -c "from flamapy.interfaces.python.flamapy_feature_model import FLAMAFeatureModel as F; print(F('gestor-kconfig.uvl').configurations_number())"
```

`kconfig_a_uvl.py` avisa de que ignora `MAX_TAREAS`, que no es booleana. El último comando imprime 440. El modelo original del gestor tiene 288 productos. La diferencia se explica en el capítulo.

## Configurar el gestor con Kconfiglib

Las órdenes de Kconfiglib leen el fichero `Kconfig` de la carpeta actual. Desde otra carpeta fallan con `No such file or directory: 'Kconfig'`.

```bash
alldefconfig            # escribe .config con los valores por defecto
setconfig INTERFAZ_WEB=y
setconfig PERSISTENCIA_MEMORIA=y NOTIFICACIONES=y   # lo rechaza
menuconfig              # interfaz de texto; en Windows, antes: pip install windows-curses
```

## Descargar solo los Kconfig del kernel

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/torvalds/linux.git
cd linux
git sparse-checkout set --no-cone '**/Kconfig*' '**/Makefile'
cd ..
python contar_kconfig.py linux
```

Con la versión 7.4-rc7, descargada el 15 de diciembre de 2026, el clon ocupa menos de 40 MB (unos 30 MB de ficheros, 37 MB en disco) y el recuento da 1973 ficheros, 22987 entradas y 22171 símbolos distintos. Con otra versión saldrán otras cifras.

Las soluciones de los ejercicios están en `../soluciones/cap09.md`.
