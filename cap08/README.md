# Capítulo 8. Configuración al arrancar y en ejecución

Esta carpeta parte del gestor base y le añade dos cosas.

- Un sistema de plugins de exportación (`gestor/plugins.py`). Vienen dos
  exportadores en `gestor/exportadores` (CSV y PDF, este último escrito a
  mano sin dependencias) y un tercero, a Markdown, como paquete aparte en
  `plugin-markdown`, que se anuncia con un entry point.
- Un gestor de feature flags mínimo (`gestor/flags.py`) que lee
  `flags.json`, con los cuatro tipos de flag, despliegue gradual por
  porcentaje y fechas de caducidad.

## Práctica. Convertir la exportación en un plugin activable en ejecución

1. Parte de la carpeta `gestor` del repositorio.
2. Crea el paquete `exportadores` con un módulo para CSV y otro para PDF,
   cada uno con una función `exportar(tareas, ruta)`.
3. Escribe una clase que descubra los exportadores sin importarlos, los
   active y desactive y guarde la lista de activos en un fichero.
4. Añade las órdenes `plugins`, `activa`, `desactiva` y `exporta`.
5. Crea un paquete instalable con un exportador a Markdown, anúncialo con un
   entry point en el grupo `gestor.exportadores` e instálalo con `pip`.
6. Pon la exportación a PDF detrás de un flag de release con despliegue
   gradual y fecha de caducidad.

## Cómo se ejecuta

Este capítulo no tiene instalación propia salvo el plugin de Markdown. Usa
el entorno `.venv` de la raíz del material, creado con
`pip install -r requirements.txt` como explica el `README.md` de la raíz, y
actívalo. Todas las órdenes se lanzan desde esta carpeta, `cap08`, porque el
gestor busca aquí `flags.json` y guarda aquí `plugins.json` y las tareas.

El plugin se instala en ese mismo entorno, también desde `cap08`.

```
pip install ./plugin-markdown
```

pip deja en `plugin-markdown` las carpetas `build` y `gestor_md.egg-info`,
que puedes borrar. Para quitar el plugin, `pip uninstall gestor-md`.

```
python -m gestor nueva "regar"
python -m gestor plugins
python -m gestor activa csv
python -m gestor exporta csv tareas.csv
python -m gestor activa pdf
python -m gestor --usuario ana exporta pdf tareas.pdf
python -m gestor --usuario luis exporta pdf tareas.pdf
python -m gestor flags
```

### Resultado esperado

```
Tarea 1 creada
  csv
  md
  pdf
pdf aún no está disponible para luis
orden_por_titulo caducó el 2026-11-30, bórralo
```

`activa` y `exporta` no escriben nada cuando todo va bien. Quedan en la
carpeta `tareas.csv`, con la cabecera `id,titulo,hecha` y la fila
`1,regar,0`, y `tareas.pdf`, exportado para `ana`. Con el `flags.json` de
ejemplo, `ana` cae dentro del 20 % que ve la exportación a PDF y `luis` no.
El flag `orden_por_titulo` está caducado a propósito, para que `flags` tenga
algo que decir. Antes del 1 de diciembre de 2026 no dice nada, y a partir
del 2 de marzo de 2027 avisa también de `exportar_pdf`, porque la fecha de
`caduca` es el último día válido. Sin el plugin instalado, `plugins` no muestra `md`. Si
repites las órdenes, el número de tarea crece, porque las tareas se guardan
en `tareas.json`.

## Qué hace el gestor cuando algo falta

- Sin `flags.json` en la carpeta actual, o con un `flags.json` que no es
  JSON válido, el gestor no arranca. Suponer que no hay flags encendería la
  exportación a PDF para todos y apagaría `solo_lectura`.
- Una clave desconocida en `gestor.toml`, por ejemplo `idoma`, también
  impide arrancar, y el mensaje dice cuál es.
- Si un plugin activo deja de estar instalado, el gestor avisa, lo ignora y
  sigue. `python -m gestor desactiva md` lo quita de `plugins.json`.
- El exportador a PDF escribe los caracteres de cp1252, que incluye las
  tildes, la ñ y el euro. Los demás salen como `?`.

## Una limitación a propósito

El usuario sale de `--usuario`, o del usuario del sistema si no lo pasas, y
cualquiera puede escribir `--usuario ana`. Para probar el despliegue gradual
basta, pero el flag de permiso `exportar_md` no protege nada. En un programa
real el usuario lo da la autenticación, por ejemplo la sesión iniciada en la
web, nunca un dato que escribe quien lanza la orden.

## Pruebas

```
python -m pytest tests
```
