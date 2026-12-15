# Soluciones del capítulo 5

## E5.1

Se abrevian los nombres. R es Reloj, Pa es Pantalla, Ta es Tactil, Es es Estandar, Pg es Pago, Gp es GPS, Se es Sensores, Pu es Pulso, Su es Sueno y Ox es Oxigeno.

```
R
∧ (R ↔ Pa)
∧ (Pa ↔ (Ta ∨ Es)) ∧ ¬(Ta ∧ Es)
∧ (Pg → R) ∧ (Gp → R) ∧ (Se → R)
∧ (Se ↔ (Pu ∨ Su ∨ Ox))
∧ (Pg → Ta)
```

La primera línea es la raíz. La segunda es el hijo obligatorio. La tercera es el grupo alternativo de la pantalla. La cuarta son los tres hijos opcionales. La quinta es el grupo or de los sensores y la última, la restricción entre ramas.

## E5.2

Sin la restricción, la pantalla aporta 2 opciones, el pago 2, el GPS 2 y los sensores 8, que son no llevarlos o llevar cualquiera de los 7 subconjuntos no vacíos de tres sensores. Son 2 · 2 · 2 · 8 = 64 productos.

La restricción `Pago => Tactil` elimina los que llevan pago con pantalla estándar, que son 1 · 1 · 2 · 8 = 16. Quedan 48.

Desde la carpeta `cap05` se comprueba así.

```
python analiza.py ../modelos/reloj.uvl
```

flamapy da 48 con el modelo `modelos/reloj.uvl` y 64 si se borra la restricción. Al borrarla hay que borrar también la línea `constraints`, porque el bloque se queda vacío y flamapy 2.9.0 no lo acepta. Responde `Syntax error at line 18, column 0: mismatched input '<EOF>' expecting NEWLINE` y `Parsing failed due to syntax errors`.

## E5.3

Una característica falsa opcional es la que el árbol no declara obligatoria pero aparece en todos los productos en los que aparece su padre. Si su padre es la raíz, eso equivale a aparecer en todos los productos. Basta con que una restricción la exija a partir de algo obligatorio (`e5-3-falsa-opcional.uvl`).

```
features
    Sistema
        mandatory
            Nucleo
        optional
            Registro

constraints
    Nucleo => Registro
```

Una característica muerta no aparece en ningún producto. Aquí `Temas` exigiría a la vez las dos pantallas de un grupo alternativo (`e5-3-muerta.uvl`).

```
features
    Sistema
        mandatory
            Interfaz
                alternative
                    Terminal
                    Grafica
        optional
            Temas

constraints
    Temas => Grafica
    Temas => Terminal
```

flamapy devuelve `['Registro']` como falsa opcional en el primero y `['Temas']` como muerta en el segundo. `fm.explain_false_optional("Registro")` señala la relación obligatoria de `Nucleo` y la restricción `Nucleo => Registro`.

## E5.4

El script `cap05/muertas.py` recorre un directorio de forma recursiva, analiza cada fichero `.uvl` y lista los que tienen alguna característica muerta. Usa `backend="auto"` para que flamapy elija Z3 cuando el modelo tiene atributos o características con tipo, y no se detiene si un modelo no se puede leer.

```
python muertas.py ruta/al/conjunto/de/uvlhub
```

Sobre las carpetas del repositorio (`python muertas.py ..`) encuentra, entre otros, `modelos/gestor-muertas.uvl` con Web, Memoria y OAuth, y `soluciones/modelos/e5-3-muerta.uvl` con Temas. Informa aparte de `modelos/gestor-vacio.uvl`, que no admite ningún producto y en el que, por tanto, todas las características están muertas, y de `modelos/tienda-cardinalidad.uvl`, que ningún solver de flamapy 2.9.0 sabe analizar porque usa una cardinalidad de característica. Si recibe un fichero `.uvl` en lugar de una carpeta, analiza solo ese modelo, y si la ruta no existe o no contiene ningún modelo, lo dice y termina. Sin argumento, el script muestra cómo se usa.

## E5.5

Un BDD representa todas las soluciones de la fórmula en un grafo. Una vez construido, contar productos cuesta un recorrido del grafo, proporcional a su tamaño. Un solver SAT solo dice si existe una solución, y para contar tiene que enumerar soluciones o recurrir a un contador \#SAT, que es mucho más caro. Si vas a contar muchas veces, o a hacer muchas preguntas sobre el mismo modelo, el BDD amortiza su construcción.

Deja de ser preferible cuando el BDD no se puede construir. Su tamaño depende mucho del orden de las variables y, en modelos grandes con muchas restricciones entre ramas, puede crecer de forma exponencial con cualquier orden razonable. También es peor opción si solo necesitas una respuesta puntual, como saber si una configuración parcial es válida, porque una llamada al solver SAT es mucho más barata que construir el grafo entero.

## Práctica

Con las restricciones `Notificaciones` y `CLI` añadidas, el modelo `modelos/gestor-muertas.uvl` tiene tres características muertas.

- Web muere porque `CLI` es obligatoria y la interfaz es un grupo alternativo.
- Memoria muere porque las notificaciones son obligatorias y `Notificaciones => !Memoria`.
- OAuth muere porque exige Web, que ya está muerta.

Las configuraciones pasan de 288 a 96. El script `cap05/explica.py` imprime las explicaciones que da flamapy, que coinciden con este razonamiento.

```
Web
    (alternative) Interfaz[1,1]CLI Web
    (Constraint 4) CLI
```

La primera línea es el grupo alternativo de la interfaz y la segunda, la quinta restricción del fichero, porque flamapy las numera desde cero.

flamapy marca además como falsas opcionales a Notificaciones, a CLI y a UsuarioPassword. Notificaciones y CLI están en todos los productos. UsuarioPassword solo está en 48 de los 96, pero está en todos los que tienen autenticación, porque al morir OAuth es la única autenticación posible. Por eso cuenta como falsa opcional aunque no esté en todos los productos.
