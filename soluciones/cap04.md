# Soluciones del capítulo 4

Todos los modelos de este capítulo están en `soluciones/modelos`.

## E4.1

```
features
    Paella
        mandatory
            Arroz
            Caldo
            Proteina
                alternative
                    Pollo
                    Marisco
                    Verduras
        optional
            Alcachofa
            Garrofon

constraints
    Garrofon => Pollo
```

Sin la restricción habría 3 · 2 · 2 = 12 paellas. La restricción elimina las cuatro que llevan garrofón con marisco o con verduras, así que quedan 8. Es la cifra que da flamapy con `e4-1-paella.uvl`.

## E4.2

«A excluye B» se escribe `!(A & B)`, o de forma equivalente `A => !B`.

«A requiere B o C» se escribe `A => B | C`. No hacen falta paréntesis porque `|` tiene más prioridad que `=>`.

## E4.3

La raíz es Paella. Cuelgan de ella Arroz, Caldo y Proteina con círculo relleno, porque son obligatorias, y Alcachofa y Garrofon con círculo vacío, porque son opcionales. Proteina es abstracta, va en caja gris y abre un grupo alternativo, que se dibuja con un arco vacío bajo ella, con Pollo, Marisco y Verduras como hijos. La restricción `Garrofon => Pollo` se escribe debajo del árbol.

```
Paella
├── ● Arroz
├── ● Caldo
├── ● Proteina          (abstracta, grupo alternativo)
│     ├── Pollo
│     ├── Marisco
│     └── Verduras
├── ○ Alcachofa
└── ○ Garrofon

Garrofon => Pollo
```

Puedes comprobar el dibujo pegando el modelo en https://ide.flamapy.org o en https://uvlstudio.diversolab.net.

## E4.4

```
include
    Arithmetic.aggregate-function
    Type

features
    Portatil
        mandatory
            Procesador
                alternative
                    Basico {Precio 300}
                    Potente {Precio 550}
            Memoria
                alternative
                    GB16 {Precio 80}
                    GB32 {Precio 160}
            Integer Presupuesto
        optional
            GraficaDedicada {Precio 400}
            PantallaOLED {Precio 200}

constraints
    sum(Precio) <= Presupuesto
    GraficaDedicada => Potente
```

`Integer Presupuesto` es una característica con tipo, así que el modelo necesita el nivel `Type`. `sum` necesita `Arithmetic.aggregate-function`. Los nombres de las características no pueden empezar por un dígito, por eso la memoria se llama `GB16` y no `16GB`.

El análisis de este modelo necesita el solver Z3. Con los solvers booleanos flamapy avisa de que ignora la restricción aritmética.

```python
from flamapy.interfaces.python.flamapy_feature_model import (
    FLAMAFeatureModel)

fm = FLAMAFeatureModel("e4-4-portatil.uvl")
print(fm.satisfiable(backend="z3"))   # True
```

No le pidas el número de configuraciones sin pensar. `fm.configurations_number()` usa por defecto un BDD, deja fuera `sum(Precio) <= Presupuesto`, avisa de que el resultado no es exacto y da 12, los portátiles que admite el árbol con la restricción de la gráfica. Con `backend="z3"` no termina, porque `Presupuesto` no tiene límite y cada valor cuenta como una configuración distinta. Para contar con Z3 hay que acotarlo con otra restricción. Con `Presupuesto <= 1500` Z3 da 8172 configuraciones, una por cada combinación de componentes y valor de presupuesto que cabe, y tarda unos quince segundos.

## E4.5

La respuesta depende de las opciones que encontraras. Este es un ejemplo con las opciones de firma de `git`. `gpg.format` elige el formato, `commit.gpgSign` y `tag.gpgSign` activan la firma de commits y de etiquetas, `user.signingKey` indica la clave y `pull.rebase` cambia cómo se integra lo que descargas. Con el formato SSH, `git` necesita saber qué clave usar.

```
features
    Git
        optional
            Firma
                mandatory
                    Formato
                        alternative
                            OpenPGP
                            X509
                            SSH
                optional
                    FirmarCommits
                    FirmarEtiquetas
            ClaveDeFirma
            PullConRebase

constraints
    SSH => ClaveDeFirma
```

El modelo admite 44 configuraciones. Es el fichero `e4-5-git.uvl`.

## E4.6

No tiene una única solución. Las características que comparten todos los productos son la raíz y las obligatorias que cuelgan de ella por caminos de obligatorias. Las que varían son las opcionales y los hijos de los grupos, y las restricciones entre ramas limitan cómo se combinan.

La procedencia figura en la descripción y en los metadatos del conjunto de datos. Un modelo de un trabajo de clase suele ser pequeño y limpio. Uno extraído de un sistema real suele ser grande, con muchas restricciones, y dice más sobre cómo es la variabilidad de verdad.

## Práctica

El modelo del gestor admite 288 productos. Si mueves `Autenticacion`, con sus tres líneas, al grupo `mandatory`, admite 216, porque desaparecen los 72 productos sin autenticación, y la autenticación pasa a ser una característica núcleo. Si cambias la palabra `optional` por `mandatory`, Notificaciones y Exportación también pasan a obligatorias y quedan 108. Los atributos `{Coste 10}` y `{Coste 2}` no cambian el recuento, que sigue en 216, porque ninguna restricción los usa. Para que influyan hace falta una restricción que los use. Con `sum(Coste) < 5` y el solver Z3, OAuth queda muerta y el modelo baja a 144 productos. Sin Z3, flamapy ignora esa restricción y sigue dando 216.
