# Capítulo 12. Cómo empezar a investigar en variabilidad

| Fichero | Para qué sirve |
|---|---|
| `plantilla-lectura.md` | Plantilla para leer un artículo en tres pasadas y clasificarlo |
| `lista-replicacion.md` | Lista de comprobación para replicar un resultado |
| `analizar_carpeta.py` | Cuenta características y configuraciones de todos los `.uvl` de una carpeta, con tiempo límite |

Copia la plantilla y la lista para cada artículo que leas y rellénalas a medida que avanzas.

El script recibe la carpeta y, opcionalmente, el tiempo límite en segundos por modelo, 60 por defecto. Necesita flamapy 2.9.0, instalado como se explica en el `README.md` de la raíz.

```bash
python analizar_carpeta.py carpeta-con-modelos 60 > resultados.csv
```

Sobre los modelos del capítulo 11, con `python analizar_carpeta.py ../cap11`, imprime esto.

```
modelo,caracteristicas,configuraciones,exacto
gestor-v1.uvl,20,288,si
gestor-v2-postgresql.uvl,21,416,si
gestor-v2-refactor.uvl,20,288,si
gestor-v2-sin-memoria.uvl,20,384,si
gestor-v2-telegram-web.uvl,20,224,si
```

flamapy cuenta como características la raíz y las intermedias, no solo las hojas.

La última columna vale `no` cuando flamapy avisa de que su recuento deja fuera alguna restricción que no es booleana. Con `python analizar_carpeta.py ../modelos` pasa con los dos relojes que suman potencias y con la tienda de los almacenes.

```
modelo,caracteristicas,configuraciones,exacto
gestor-muertas.uvl,20,96,si
gestor-tareas.uvl,20,288,si
gestor-vacio.uvl,20,0,si
hamburguesa-portada.uvl,15,88,si
plan-cardinalidad.uvl,4,6,si
reloj.uvl,10,48,si
smartwatch-acotado.uvl,9,32,no
smartwatch-aritmetico.uvl,9,32,no
tienda-cardinalidad.uvl,6,7,no
```

Esas 32 configuraciones de los relojes son las del árbol y las restricciones lógicas, sin la restricción `sum(Power) <= Watt`. No son las configuraciones válidas. Con un `Integer Watt` sin límites no se pueden contar, y con `Watt <= 12` Z3 cuenta 31. Las 7 de la tienda tratan `Almacen` como una característica obligatoria normal, sin sus copias. El `README.md` de `modelos` explica los dos casos.
