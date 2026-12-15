# Modelos UVL del libro

| Fichero | Capítulo | Contenido |
|---|---|---|
| `gestor-tareas.uvl` | 4 y siguientes | El gestor de tareas completo, con 288 configuraciones |
| `reloj.uvl` | 4 y 5 | El reloj inteligente de la figura 4.1, con 48 configuraciones |
| `smartwatch-aritmetico.uvl` | 4 | El reloj de la asignatura EGC de la Universidad de Sevilla, con atributos de potencia y una característica entera |
| `plan-cardinalidad.uvl` | 4 | Un grupo con cardinalidad `[1..2]`, con 6 configuraciones |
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
- Si se añade la restricción `Watt <= 12`, Z3 cuenta 31 configuraciones, cada una con un valor concreto de `Watt`.

Cualquier recuento de un modelo con atributos que no haya hecho Z3 ignora las restricciones aritméticas, aunque el número parezca normal.
