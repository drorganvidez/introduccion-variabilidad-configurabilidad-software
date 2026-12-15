# Soluciones del capítulo 6

Las cifras se han obtenido con flamapy 2.9.0 y los scripts de `../cap06`.

## E6.1

Sin `OAuth => Web`, el bloque de interfaz y autenticación admite cinco combinaciones. Con CLI puedes no tener autenticación, tener usuario y contraseña o tener OAuth. Con Web, la restricción `Web => Autenticacion` sigue obligando a elegir una de las dos autenticaciones. Los otros bloques no cambian.

5 · 9 · 2 · 4 = **360** productos.

Para comprobarlo, borra la línea de la restricción en una copia del modelo y ejecuta `python contar.py copia.uvl`. Sale 360.

## E6.2

Tres pares inválidos por razones distintas.

- `Web` seleccionada y `Autenticacion` deseleccionada. Lo prohíbe la restricción `Web => Autenticacion`.
- `CLI` seleccionada y `Web` seleccionada. Lo prohíbe el grupo alternativo de la interfaz.
- `Memoria` seleccionada y `Correo` seleccionada. `Correo` obliga a seleccionar a su padre `Notificaciones`, y `Notificaciones => !Memoria` lo impide. Es inválido por una cadena de dos reglas.

Una muestra 2-wise no necesita cubrirlos porque ningún producto los contiene, así que ninguna prueba podría ejercitarlos. La cobertura se mide sobre los 593 pares válidos, no sobre los 760 teóricos.

## E6.3

El muestreo ingenuo genera la interfaz y la autenticación, la persistencia y las notificaciones, el idioma y la exportación de forma independiente, y descarta lo inválido.

- Interfaz y autenticación válidas. CLI (1/2) con ninguna autenticación (1/2) o con usuario y contraseña (1/4) da 3/8. Web (1/2) con cualquiera de las dos autenticaciones (1/4 + 1/4) da 1/4. Total 5/8.
- Persistencia y notificaciones válidas. Memoria (1/3) sin notificaciones (1/2) da 1/6. JSON o SQLite (2/3) con cualquier opción da 2/3. Total 5/6.
- Probabilidad de aceptar un intento, 5/8 · 5/6 = 25/48 ≈ 0,521. `sesgo.py` aceptó 10 000 de 19 168 intentos, 0,522.

Entre los productos aceptados, la probabilidad de memoria es (1/6) / (5/6) = **1/5 = 0,2**. El script midió 0,202. La real es 1/9 ≈ 0,111. El muestreo ingenuo casi la duplica porque reparte la probabilidad entre las tres persistencias sin saber que memoria tiene muchos menos productos detrás.

## E6.4

Cuatro decisiones. Por ejemplo

```
python configurador.py +OAuth +Memoria +ES -Exportacion
```

termina con `productos compatibles 1`.

`+OAuth` fija todo el bloque de interfaz y autenticación (fuerza Web y Autenticacion). `+Memoria` fija el de persistencia y notificaciones (prohíbe las notificaciones). `+ES` fija el idioma y `-Exportacion` la exportación.

No se puede con menos porque el modelo tiene cuatro bloques sin restricciones entre ellos (tabla 6.1). Una decisión sobre una característica solo puede forzar o prohibir características de su propio bloque, y cada bloque tiene más de una opción, así que cada uno necesita al menos una decisión.

## E6.5

Las cincuenta copias son independientes. El BDD de la familia es, en la práctica, cincuenta BDD pequeños encadenados, y su tamaño crece de forma lineal con el número de copias. Contar sobre él es recorrerlo una vez.

En un modelo real las restricciones cruzan el árbol. El tamaño de un BDD depende del orden de las variables, y con muchas restricciones entre ramas lejanas hay fórmulas para las que cualquier orden produce un diagrama de tamaño exponencial. Construirlo puede agotar la memoria antes de terminar. Lo favorable del ejemplo es la ausencia de restricciones entre copias y que el orden natural de las variables agrupa las de cada copia.

## E6.6

```python
t3 = fm.t_wise_sampling(3)
len(t3)               # 32
fm.coverage(t3, 2)    # 1.0
fm.coverage(t3, 3)    # 1.0
```

La muestra 3-wise tiene 32 productos, 19 más que la 2-wise, y cubre también todos los pares, como cualquier muestra 3-wise, porque cada par está contenido en alguna terna válida.

Crece tanto porque el número de combinaciones que cubrir se dispara. Con 20 características hay 8 · C(20, 3) = 9 120 ternas en teoría y **5 944** válidas en el gestor, frente a 593 pares válidos. Cada producto cubre C(20, 3) = 1 140 ternas, pero muchas de las que quedan sin cubrir solo aparecen en unos pocos productos, y el algoritmo tiene que ir a buscarlas una a una.

## Práctica

`python contar.py` en `cap06` da exactamente esto (los milisegundos cambian
de una máquina a otra).

```
estimación sin restricciones: 576
sat: 288 configuraciones en 1.7 ms
bdd: 288 configuraciones en 4.0 ms
configuraciones por número de características:
   7 características: 6
   9 características: 38
  10 características: 10
  11 características: 76
  12 características: 46
  13 características: 52
  14 características: 48
  15 características: 12
```

`python replicar.py k` cuenta 288, 82 944, 288⁵ = 1 981 355 655 168 y
288²⁰ productos para k igual a 1, 2, 5 y 20. Los tiempos del BDD dependen de
la máquina. En una ejecución de referencia fueron 0,00 s, 0,01 s, 0,03 s y
0,30 s. Lo que tiene que repetirse es que crecen despacio mientras el número
de productos se dispara. SAT solo se intenta con k = 1 y k = 2, y con k = 2
tardó 14,45 s en la misma máquina. Cada ejecución deja un fichero
`familia-k.uvl` en la carpeta, que puedes borrar.

Para la parte de UVLHub no hay una cifra única, porque depende del modelo
que elijas. Este script compara la muestra 2-wise con una aleatoria del
mismo tamaño. Guárdalo en `cap06` y pásale la ruta del modelo.

```python
import random
import sys

from comun import cargar

fm = cargar(sys.argv[1] if len(sys.argv) > 1 else "gestor-tareas.uvl")
pares = fm.t_wise_sampling(2)
random.seed(1)
azar = fm.sampling(len(pares))
print("productos", len(pares))
print("cobertura 2-wise de la muestra t-wise", fm.coverage(pares, 2))
print("cobertura 2-wise de la muestra aleatoria",
      round(fm.coverage(azar, 2), 3))
```

Con el gestor da 13 productos, cobertura 1.0 para la muestra 2-wise y 0.904
para la aleatoria. Con tu modelo la muestra 2-wise debe dar 1.0 y la
aleatoria algo menos. `coverage` acepta las dos muestras aunque `sampling`
devuelve diccionarios y `t_wise_sampling` objetos `Configuration`. Si
necesitas las características elegidas de cualquiera de las dos, usa la
función `seleccionadas` de `comun.py`.

Si cada producto tarda diez minutos en compilarse, probar los 13 productos
de la muestra 2-wise del gestor lleva poco más de dos horas, y probar los
288, dos días. Con un modelo de UVLHub la diferencia suele ser mucho mayor,
y la muestra 2-wise es la opción razonable. La aleatoria solo compensa si
quieres estimar qué fracción de la línea falla.
