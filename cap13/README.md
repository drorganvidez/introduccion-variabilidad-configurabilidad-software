# Capítulo 13. Una línea de producto completa con SPLENT

SPLENT necesita Git, GNU Make y Docker con al menos 4 CPU, 8 GB de memoria y unos 20 GB de disco libres, y funciona en Linux, macOS o WSL. La instalación está en el capítulo y en https://docs.splent.io. Todo lo de esta carpeta se ha comprobado con la CLI 1.71.2 y el framework 1.38.0.

## Práctica. El gestor de tareas como línea de producto

Lleva el gestor de tareas a SPLENT. Crea una línea de producto propia siguiendo la documentación y escribe su modelo UVL a partir del modelo del gestor, con un atributo `package` por característica. Esta carpeta trae un modelo de partida. Implementa como características `tasks` (arquetipo full), `export_csv` (arquetipo service) y `notify_mail`. Haz que `notify_mail` se entere de cada tarea creada mediante una señal, sin importar nada de `tasks`. Añade una refinadora `tasks_priority` que incorpore un campo de prioridad. Deriva dos productos, uno con todas las características y otro sin ninguna opcional, y comprueba que el segundo no tiene la columna de prioridad en su base de datos.

## Ficheros

`gestor-splent.uvl` es un modelo de partida para la línea de producto, con los atributos `org` y `package` que SPLENT usa para encontrar cada paquete. Sustituye `tu-org` por tu organización. `auth` y `session_filesystem` son características ya publicadas de `splent-io`. La segunda está porque una aplicación de SPLENT necesita alguna característica que guarde las sesiones, y sin ella la derivación falla. flamapy lo lee y da 8 configuraciones, las mismas que cuenta `splent spl:configurations`.

La solución, paso a paso, está en `../soluciones/cap13.md`.
