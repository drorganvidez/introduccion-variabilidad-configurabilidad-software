# Capítulo 1. Por qué varía el software

## Práctica. Cuenta las opciones de un programa que uses a diario

Elige `git`, VS Code, Firefox o tu shell y busca dónde documenta sus opciones. En `git` basta con `git help --config`, que lista los nombres de sus variables de configuración, en Firefox con `about:config`, en VS Code con la orden `Preferences: Open Default Settings (JSON)` y en Bash con `shopt` y `set -o`. Cuenta cuántas hay aproximadamente y clasifícalas en booleanas, numéricas y de texto. Después busca dos opciones que dependan una de otra, es decir, que una solo tenga efecto si la otra está activada.

Esa dependencia entre dos opciones es una restricción.

## Ficheros

`explosion.py` calcula cuántas configuraciones tiene un programa con n opciones booleanas independientes y cuánto se tardaría en probarlas a un segundo cada una. Lo usa el ejercicio E1.3.

```
python explosion.py 10 20 30
```

Debe escribir esto.

```
   10 opciones                      1 024 configuraciones  17,1 minutos
   20 opciones                  1 048 576 configuraciones  12,1 días
   30 opciones              1 073 741 824 configuraciones  34,0 años
```

Las soluciones de los ejercicios y de la práctica están en `../soluciones/cap01.md`.
