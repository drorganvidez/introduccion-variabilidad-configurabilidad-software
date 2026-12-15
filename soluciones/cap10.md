# Soluciones del capítulo 10

Las cifras se han obtenido con flamapy 2.9.0 y los scripts de `../cap10`.

## El error de la práctica

`SQLite.guardar` y `SQLite.todas` devuelven la fecha como `str`, porque SQLite la guarda como texto y el código no la convierte al leer. `Telegram.avisar` la formatea con `{tarea.vence:%d/%m}`, que solo funciona con objetos `date`. El fallo solo aparece en los 64 productos con `SQLite` y `Telegram`.

La pieza que incumple el contrato es `SQLite`, porque las otras persistencias devuelven siempre una `Tarea` con una fecha de verdad. La corrección es

```python
    def guardar(self, tarea):
        ...
        return Tarea(fila[0], date.fromisoformat(fila[1]))

    def todas(self):
        filas = self.con.execute(
            "SELECT titulo, vence FROM tareas ORDER BY id")
        return [Tarea(t, date.fromisoformat(v)) for t, v in filas]
```

Con ella, `python probar.py todas` termina con `0 fallan` (`288 productos probados en 3.0 s, 0 fallan` en un ordenador con Windows).

Después de la corrección, `python rendimiento.py` ya no omite ningún producto. Esta es la salida de una ejecución en el mismo ordenador con Windows que la tabla 10.2.

```
aprendizaje 40 productos, validación 40
término         ms   intervalo del 95 %
base          -0.9      -6.7 a     3.9
Web           -0.0      -6.6 a     6.6
JSON          96.2      89.5 a   102.5
SQLite       472.7     467.9 a   478.7
Correo         3.2      -3.2 a     9.5
Telegram       4.3      -2.0 a    10.7
CSV            0.0      -4.2 a     5.2
PDF            0.3      -4.6 a     5.2
OAuth         -1.1      -8.3 a     6.2
EN             1.5      -3.0 a     6.4
error relativo mediano en validación 3%
```

Los milisegundos dependen de la máquina y cambian un poco en cada ejecución. Lo que se mantiene es que SQLite pesa varias veces más que JSON, JSON mucho más que el resto y que la base y las demás características quedan en unos pocos milisegundos, con intervalos que contienen el cero o se quedan muy cerca de él. El modelo es parecido al de la tabla 10.2, pero ahora incluye productos con SQLite y Telegram, que antes no se podían medir.

## E10.1

```python
import tempfile
from datetime import date
import gestor

def test_sqlite_guarda_y_lee():
    with tempfile.TemporaryDirectory() as d:
        s = gestor.SQLite(d)
        t = s.guardar(gestor.Tarea("x", date(2026, 12, 15)))
        assert t.titulo == "x"
        assert len(s.todas()) == 1
        s.cerrar()

def test_telegram_avisa():
    tg = gestor.Telegram(gestor.TEXTOS["ES"])
    tg.avisar(gestor.Tarea("x", date(2026, 12, 15)))
    assert tg.enviados == ["*x* vence el 15/12"]
```

Las dos pasan con el código defectuoso. La de Telegram construye la tarea a mano con una `date`, que es lo que Telegram espera, y la de SQLite no mira el tipo de la fecha. Una estrategia basada en características prueba cada pieza con datos que el autor de esa pieza considera normales. El error está en la frontera entre dos piezas, en lo que una devuelve y la otra supone, y esa frontera solo existe cuando las dos están en el mismo producto.

## E10.2

Corregir en `Telegram`, por ejemplo con `date.fromisoformat(str(tarea.vence))`, hace que el aviso funcione, pero deja a `SQLite` devolviendo un tipo distinto del que devuelven `Memoria` y `JSON`. La siguiente característica que use la fecha de una tarea volverá a tropezar. Corregir en `SQLite` restablece el contrato implícito de todas las persistencias, que es devolver tareas con fechas.

Para proteger ese contrato, una prueba parametrizada sobre todas las persistencias.

```python
import tempfile
from datetime import date
import pytest
import gestor

@pytest.mark.parametrize(
    "clase", [gestor.Memoria, gestor.JSON, gestor.SQLite])
def test_contrato_persistencia(clase):
    with tempfile.TemporaryDirectory() as d:
        a = clase(d)
        try:
            t = a.guardar(gestor.Tarea("x", date(2026, 12, 15)))
            assert isinstance(t.vence, date)
            assert all(isinstance(x.vence, date)
                       for x in a.todas())
        finally:
            if hasattr(a, "cerrar"):
                a.cerrar()
```

Con el código original falla solo `SQLite`. Con la corrección pasan las tres. Esta prueba es una prueba de una característica, pero comprueba lo que las demás necesitan de ella, que es la forma barata de atrapar interacciones antes de que existan.

## E10.3

Una forma de introducirlo, sobre el código original, es que Telegram solo formatee la fecha en inglés.

```python
    def avisar(self, tarea):
        if self.t is TEXTOS["EN"]:
            fecha = f"{tarea.vence:%m/%d}"
        else:
            fecha = str(tarea.vence)
        texto = f"*{tarea.titulo}* {self.t['vence']} {fecha}"
        self.enviados.append(texto)
```

Fallan **32** productos, la mitad de los 64 anteriores, los que además eligen `EN`.

- `python probar.py 2wise` prueba 13 productos y 2 fallan. La muestra que genera `t_wise_sampling(2)` lo encuentra, pero por suerte.
- Con `fm.covering_array(2, seed=s)` y las semillas 0 a 9, las muestras de las semillas 1, 3, 5, 6 y 8 no contienen ningún producto defectuoso. Cinco de diez muestras 2-wise se lo saltan.
- `fm.t_wise_sampling(3)` genera 32 productos y 4 fallan. Con t = 3 la detección está garantizada.

## E10.4

Hay 288 − 32 = 256 productos sanos.

1 − C(256, 13) / C(288, 13) ≈ **0,791**

Una muestra aleatoria de 13 productos lo encuentra cuatro de cada cinco veces. Con el error de grado dos, que afectaba al doble de productos, la probabilidad era 0,965.

## E10.5

Llama m al número de tareas creadas. Reescribir el fichero en cada inserción cuesta un tiempo proporcional al tamaño del fichero, que crece con cada tarea, así que crear m tareas cuesta del orden de m². Un modelo que lo capture es

Π(c, m) = β₀ + β₁·m + Σᵢ βᵢ·cᵢ + β_SQLite·SQLite·m + β_JSON·JSON·m²

El término `JSON·m²` es una interacción entre una característica y la carga. Para aprenderlo hay que medir cada producto con varios valores de m, por ejemplo 100, 1 000 y 5 000, y no solo con 100. El término `SQLite·m` recoge que SQLite cuesta lo mismo por inserción, sea cual sea el tamaño de la tabla.

## E10.6

Probar en cada cambio la muestra 2-wise es una buena práctica, pero no permite olvidarse del resto por tres motivos.

- Solo garantiza los errores de grado dos o menor. El E10.3 muestra un error de grado tres que la mitad de las muestras 2-wise no encuentran.
- La muestra depende del modelo. Si se añade una característica o cambia una restricción, la muestra antigua ya no cubre todos los pares y hay que regenerarla.
- Encontrar el producto no basta. La prueba de cada producto tiene que ejercitar el código donde está la interacción.

Una política razonable es la muestra 2-wise en cada cambio, una muestra 3-wise o todos los productos cada noche si el coste lo permite, y regenerar la muestra cada vez que cambie el modelo.
