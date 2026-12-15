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

Desde esta carpeta.

```
pip install ./plugin-markdown
python -m gestor nueva "regar"
python -m gestor plugins
python -m gestor activa csv
python -m gestor exporta csv tareas.csv
python -m gestor activa pdf
python -m gestor --usuario ana exporta pdf tareas.pdf
python -m gestor --usuario luis exporta pdf tareas.pdf
python -m gestor flags
```

Con el `flags.json` de ejemplo, `ana` cae dentro del 20 % que ve la
exportación a PDF y `luis` no. El flag `orden_por_titulo` está caducado a
propósito, para que `flags` tenga algo que decir. Si no pasas `--usuario`,
se usa el usuario del sistema.

## Pruebas

```
python -m pytest tests
```
