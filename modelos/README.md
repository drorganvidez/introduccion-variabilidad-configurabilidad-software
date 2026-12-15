# Modelos UVL del libro

| Fichero | Capítulo | Contenido |
|---|---|---|
| `gestor-tareas.uvl` | 4 y siguientes | El gestor de tareas completo, con 288 configuraciones |
| `reloj.uvl` | 4 y 5 | El reloj inteligente de la figura 4.1, con 48 configuraciones |
| `smartwatch-aritmetico.uvl` | 4 | El reloj de la asignatura EGC de la Universidad de Sevilla, con atributos de potencia y una característica entera |
| `plan-cardinalidad.uvl` | 4 | Un grupo con cardinalidad `[1..2]`, con 6 configuraciones |
| `gestor-muertas.uvl` | 5 | El gestor de la práctica del capítulo 5, con tres características muertas |
| `hamburguesa-portada.uvl` | portada | La hamburguesa de la portada, con 88 configuraciones |

Todos se leen con flamapy 2.9.0. El modelo aritmético necesita el solver Z3 para que la restricción `sum(Power) <= Watt` se tenga en cuenta.

```python
fm = FLAMAFeatureModel("smartwatch-aritmetico.uvl")
print(fm.satisfiable(backend="z3"))
```

Contar sus configuraciones no tiene sentido, porque `Watt` es un entero sin límite y admite infinitos valores.
