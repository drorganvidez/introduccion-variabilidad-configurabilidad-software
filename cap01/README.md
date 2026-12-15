# Capítulo 1. Por qué varía el software

## Práctica. Cuenta las opciones de un programa que uses a diario

Elige `git`, VS Code, Firefox o tu shell y busca dónde guarda sus opciones. En `git` basta con `git help config`, en Firefox con `about:config` y en VS Code con su `settings.json`. Cuenta cuántas hay aproximadamente y clasifícalas en booleanas, numéricas y de texto. Después busca dos opciones que dependan una de otra, es decir, que una solo tenga efecto si la otra está activada.

Ese par de opciones es una restricción. En el capítulo 4 aprenderás a escribirla en un modelo.

## Ficheros

`explosion.py` calcula cuántas configuraciones tiene un programa con n opciones booleanas independientes y cuánto se tardaría en probarlas a un segundo cada una. Lo usa el ejercicio E1.3.

```
python explosion.py 10 20 30
```

Las soluciones están en `../soluciones/cap01.md`.
