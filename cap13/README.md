# Capítulo 13. Una línea de producto completa con SPLENT

SPLENT necesita Git, GNU Make y Docker con al menos 4 CPU y 8 GB de memoria, y funciona en Linux, macOS o WSL. La instalación está en el capítulo y en https://docs.splent.io.

## Práctica. El gestor de tareas como línea de producto

Lleva el gestor de tareas a SPLENT. Crea una línea de producto propia siguiendo la documentación y escribe su modelo UVL a partir del modelo del gestor, con un atributo `package` por característica. Implementa como características `tasks` (arquetipo full), `export_csv` (arquetipo service) y `notify_mail`. Haz que `notify_mail` se entere de cada tarea creada mediante una señal, sin importar nada de `tasks`. Añade una refinadora `tasks_priority` que incorpore un campo de prioridad. Deriva dos productos, uno con todas las características y otro solo con `tasks`, y comprueba que el segundo no tiene la columna de prioridad en su base de datos.

## Ficheros

`gestor-splent.uvl` es un modelo de partida para la línea de producto, con los atributos `org` y `package` que SPLENT usa para encontrar cada paquete. Sustituye `tu-org` por tu organización. flamapy lo lee y da 8 configuraciones.

La solución, paso a paso, está en `../soluciones/cap13.md`.
