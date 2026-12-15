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
modelo,caracteristicas,configuraciones
gestor-v1.uvl,20,288
gestor-v2-postgresql.uvl,21,416
gestor-v2-refactor.uvl,20,288
gestor-v2-sin-memoria.uvl,20,384
gestor-v2-telegram-web.uvl,20,224
```

flamapy cuenta como características la raíz y las intermedias, no solo las hojas.
