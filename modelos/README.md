# Modelos UVL del libro

| Fichero | Capítulo | Contenido |
|---|---|---|
| `gestor-tareas.uvl` | 4 y siguientes | El gestor de tareas completo, con 288 configuraciones |
| `reloj.uvl` | 4 y 5 | El reloj inteligente de la figura 4.1, con 48 configuraciones |
| `smartwatch-aritmetico.uvl` | 4 | El reloj de la asignatura EGC de la Universidad de Sevilla, con atributos de potencia y una característica entera |
| `smartwatch-acotado.uvl` | 5 | El mismo reloj con la restricción `Watt <= 12`, que Z3 cuenta en menos de un segundo |
| `plan-cardinalidad.uvl` | 4 | Un grupo con cardinalidad `[1..2]`, con 6 configuraciones |
| `tienda-cardinalidad.uvl` | 4 | La tienda del listado 4.3, con una cardinalidad de característica y otra de grupo. flamapy 2.9.0 no sabe contarla (se explica abajo) |
| `gestor-muertas.uvl` | 5 | El gestor de la práctica del capítulo 5, con tres características muertas |
| `gestor-vacio.uvl` | 5 | El gestor con las restricciones `Notificaciones` y `Memoria`, que no admite ningún producto |
| `hamburguesa-portada.uvl` | portada | La hamburguesa de la portada, con 88 configuraciones |

Todos se leen con flamapy 2.9.0. Las características que el libro presenta como abstractas llevan la marca `{abstract}`. La marca no cambia ninguna cifra, y el gestor sigue teniendo 288 configuraciones.

Los modelos con bloque `include` hacen que flamapy escriba `Includes are not yet supported in flama`. Es un aviso, no un error. flamapy 2.9.0 no lee ese bloque y deduce el nivel del lenguaje de lo que el modelo usa.

## El modelo aritmético

El modelo aritmético necesita el solver Z3 para que la restricción `sum(Power) <= Watt` se tenga en cuenta.

```python
fm = FLAMAFeatureModel("smartwatch-aritmetico.uvl")
print(fm.satisfiable(backend="z3"))   # True
```

Contar sus configuraciones no tiene sentido, porque `Watt` es un entero sin límite y cada valor da una configuración distinta. Con flamapy 2.9.0 pasa esto.

- `fm.configurations_number()` usa por defecto un BDD, que deja fuera la restricción aritmética. Avisa de que el resultado no es exacto y da 32, las combinaciones del árbol sin la restricción. Con `backend="sat"` da lo mismo.
- Con `backend="z3"`, o con `backend="auto"`, que elige Z3, no termina. Desde la terminal, `flamapy configurations_number smartwatch-aritmetico.uvl --backend z3 --timeout 60` se rinde al cabo de un minuto.
- Con la restricción `Watt <= 12`, que es `smartwatch-acotado.uvl`, Z3 cuenta 31 configuraciones. Cada una es una combinación de características junto con un valor de `Watt`, entre 7 y 12, y salen de solo 10 combinaciones distintas de características. `Watt` está en las 31, aunque el árbol la declara opcional, porque sin ella Z3 no da por cumplida la restricción de la potencia.

```
flamapy configurations_number smartwatch-acotado.uvl --backend z3
```

Cualquier recuento de un modelo con atributos que no haya hecho Z3 ignora las restricciones aritméticas, aunque el número parezca normal.

## La tienda con almacenes

`tienda-cardinalidad.uvl` usa una cardinalidad de característica, `Almacen cardinality [1..3]`. Ningún solver de flamapy 2.9.0 la tiene en cuenta. Con `--backend auto` se niega a analizar el modelo (`No installed backend can run 'configurations_number' on this model`). Con el backend por defecto, con `sat`, `bdd` o `z3`, avisa de que el resultado no es exacto y da 7, que son las configuraciones del árbol si `Almacen` fuera una característica obligatoria normal, sin copias.
