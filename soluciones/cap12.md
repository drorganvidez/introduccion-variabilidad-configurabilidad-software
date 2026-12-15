# Soluciones del capítulo 12

Los ejercicios de este capítulo no tienen una única respuesta. Lo que sigue es una forma de resolverlos y lo que deberías tener al terminar.

## Práctica

No hay una cifra que comprobar, porque cada uno elige su artículo. Una buena elección cumple tres condiciones. El material está en Zenodo o en un repositorio con una etiqueta que corresponde a la versión del artículo. Los modelos son públicos, o están ya en UVLHub. Y la cifra que replicas se obtiene con una operación que flamapy ofrece, como contar configuraciones, detectar características muertas o calcular las características núcleo.

El informe de una página debe dejar claro qué nivel de la ACM has alcanzado. Si usas los scripts de los autores, es reproducibilidad. Si reimplementas el análisis con flamapy, es replicabilidad. Las diferencias más habituales salen de versiones distintas de los modelos, de traducciones distintas entre formatos y de tiempos límite.

## E12.1

Las actas están en DBLP buscando `VARIABILITY` y abriendo el volumen del año. Para años anteriores a 2026 busca `SPLC`, `VaMoS` o `ICSR`, los tres congresos que se unieron en VARIABILITY. Para clasificar, usa una tabla con una fila por artículo y una columna por problema abierto (ingeniería inversa, escala del análisis, muestreo y prueba, rendimiento, evolución, modelos de lenguaje), y añade una columna «otros». Un artículo puede marcar varias columnas. Cuenta las marcas por columna. El resultado depende del año, pero conviene comprobar si los temas «otros» se repiten, porque pueden ser un problema abierto que el capítulo no recoge.

## E12.2

Ejemplo de resumen tras la primera pasada.

1. El artículo aborda cómo obtener un modelo de características a partir de las dependencias y las descripciones de las opciones de un sistema ya existente.
2. La parte difícil es la jerarquía, porque muchas jerarquías distintas son compatibles con las mismas dependencias.
3. Proponen un procedimiento que propone padres candidatos para cada característica a partir de las dependencias y de la similitud entre las descripciones textuales, y deja la decisión final a una persona.
4. Lo validan con los modelos de variabilidad de sistemas reales de software de sistemas, como el kernel de Linux, comparando los padres sugeridos con los de los modelos reales.
5. La conclusión es que la combinación de dependencias y texto reduce mucho el trabajo de quien construye el modelo, aunque no lo elimina.

Comprueba en la segunda pasada qué sistemas exactos usan y con qué medidas evalúan las sugerencias.

## E12.3

El artículo de UVLHub presenta un repositorio de modelos y su implementación. En las categorías de Shaw la pregunta es de método o medio de desarrollo, porque plantea cómo compartir y reutilizar modelos de características siguiendo principios de ciencia abierta. El resultado es una herramienta o notación, el propio repositorio con su integración con Zenodo y flamapy. Para la validación, busca en el artículo si hay un ejemplo de uso, una evaluación con usuarios o datos de uso del sistema, y clasifícala como ejemplo, experiencia o evaluación según lo que encuentres. Justifica cada categoría con una frase del artículo.

## E12.4

1. Entra en `https://www.uvlhub.io`, busca un conjunto de datos con al menos veinte modelos y descárgalo.
2. Descomprímelo en una carpeta vacía.
3. Ejecuta el script del material.

```bash
python analizar_carpeta.py carpeta-descargada 60 > resultados.csv
```

4. Ordena el CSV por número de características. El más grande es la última fila.
5. Las filas con `no terminado` son los modelos que flamapy no ha podido contar en un minuto, y las de `error`, los que no ha podido leer. Prueba los primeros con otro motor de flamapy o con más tiempo, y revisa los segundos con uvlstudio o con el IDE de flamapy para ver qué construcción falla.

Con modelos de unos pocos cientos de características el recuento suele tardar poco. Los que no terminan suelen ser los de miles de características con muchas restricciones entre ramas.

## E12.5

Ejemplo de propuesta.

- Pregunta. ¿Las restricciones que SPLENT deduce del código de una característica coinciden con las que escribiría a mano su autor?
- Datos. Las características de la línea de ejemplo de SPLENT y de dos líneas creadas en asignaturas, con el modelo UVL escrito a mano por sus autores.
- Método. Quitar las restricciones del modelo, añadir las características una a una con `spl:add-feature` y comparar las restricciones deducidas con las originales. Medir cuántas coinciden, cuántas faltan y cuántas sobran.
- Criterio. La respuesta es sí si las deducidas cubren al menos la mayoría de las originales y ninguna de las que sobran prohíbe un producto que se use. Fija el umbral antes de mirar los datos.

Una buena propuesta para un trabajo de fin de ciclo o de grado cabe en un semestre, usa datos que ya existen y tiene un criterio de éxito decidido de antemano.
