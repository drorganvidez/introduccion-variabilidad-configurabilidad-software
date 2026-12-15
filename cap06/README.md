# Capítulo 6. Contar, muestrear y explorar configuraciones

Material del capítulo 6. Todos los scripts usan el modelo `gestor-tareas.uvl` de esta carpeta y se ejecutan desde ella.

## Preparar el entorno

Este capítulo no tiene instalación propia. Usa el entorno `.venv` que se crea en la raíz del material siguiendo el `README.md` de la raíz, con `pip install -r requirements.txt`, que ya instala flamapy 2.9.0. Actívalo y entra en esta carpeta con `cd cap06`.

## Scripts

| Script | Qué hace |
|---|---|
| `contar.py [modelo.uvl]` | Cuenta los productos con SAT y con BDD, da la estimación sin restricciones y la distribución por número de características |
| `replicar.py k` | Construye una familia con k copias del gestor y compara el tiempo de contar enumerando y compilando a un BDD |
| `sesgo.py` | Genera 10 000 productos recorriendo el árbol al azar y muestra el sesgo frente a las frecuencias reales |
| `muestrear.py` | Compara la cobertura de pares de muestras uniformes con la de una muestra 2-wise |
| `configurador.py [+Caract -Caract ...]` | Configurador mínimo que propaga decisiones y explica conflictos. Sin argumentos pregunta las decisiones una a una. Un nombre sin signo se toma como `+` |
| `comun.py` | Funciones compartidas por los scripts anteriores |

## Práctica. Contar las configuraciones del gestor y de un modelo grande de UVLHub

1. Ejecuta `python contar.py`. Debes obtener 288 con los dos backends y una estimación de 576.
2. Ejecuta `python replicar.py k` con k igual a 1, 2, 5 y 20 y anota los tiempos del BDD en tu máquina.
3. Entra en https://www.uvlhub.io, descarga un modelo de más de cien características y cuenta sus productos con `python contar.py ruta/al/modelo.uvl`. Si el backend SAT tarda más de un minuto, interrúmpelo.
4. Genera para ese modelo una muestra 2-wise y otra aleatoria del mismo tamaño y compara su cobertura con `fm.coverage(muestra, 2)`.
5. Escribe un párrafo que explique qué técnica usarías para probar esa línea si cada producto tardara diez minutos en compilarse.

Las soluciones de los ejercicios están en `../soluciones/cap06.md`.
