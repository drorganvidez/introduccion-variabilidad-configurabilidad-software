# Soluciones del capítulo 11

Las cifras se obtuvieron con `comparar.py` y flamapy 2.9.0.

## Práctica

```bash
for v in postgresql telegram-web refactor sin-memoria; do
  python comparar.py gestor-v1.uvl gestor-v2-$v.uvl
done
```

| Propuesta | Productos | Se pierden | Aparecen | Edición |
|---|---|---|---|---|
| postgresql | 416 | 0 | 128 | generalización |
| telegram-web | 224 | 64 | 0 | especialización |
| refactor | 288 | 0 | 0 | refactorización |
| sin-memoria | 384 | 32 | 128 | arbitraria |

Los 64 productos perdidos son exactamente los que llevan Telegram y CLI. Como la edición es una especialización, la nueva versión de la característica de notificaciones es una versión mayor.

La línea SPLENT del capítulo 13 no tiene Telegram ni interfaces, así que allí se ensaya una especialización equivalente sobre una copia del modelo. Desde `gestor_full` seleccionado:

```bash
cp splent_spl_gestor/gestor_spl.uvl /tmp/v2.uvl
printf '    notify_mail => tasks_priority\n' >> /tmp/v2.uvl
splent product:validate --only config --model /tmp/v2.uvl
splent product:validate --only config --model /tmp/v2.uvl \
    --features auth,session_filesystem,tasks,notify_mail
```

El producto completo sigue siendo válido. La segunda selección falla en la fase de configuración.

```
❌ Configuration is NOT satisfiable under UVL constraints
   the constraint notify_mail => tasks_priority does not hold: notify_mail is selected, tasks_priority is not
```

El ensayo de la publicación no cambia nada. Con una característica recién creada, sin remoto ni credenciales, termina así.

```bash
splent feature:release splent_feature_notify_mail --dry-run --bump major
```

```
version  0.0.1 -> 1.0.0 in [project].version of pyproject.toml
Dry run. Nothing was changed: no file, no commit, no tag, nothing pushed or uploaded.
A real release would be refused right now:
  - the repository has no 'origin' remote
  - forge: SPLENT_FORGE_TOKEN is not set
  - pypi: PyPI credentials are not set
```

Por debajo de la 1.0.0, el número que anuncia un cambio incompatible es el menor, así que una característica que ya estuviera en la 0.x subiría de 0.4.2 a 0.5.0. Un fichero de cambios razonable diría algo así.

```
## 2.0.0
Cambio incompatible. Las notificaciones por correo necesitan la
prioridad de las tareas. Los productos con notify_mail y sin
tasks_priority dejan de ser válidos. Si usas uno, añade
tasks_priority antes de fijar esta versión. Si no usas
notify_mail, no tienes que hacer nada.
```

## E11.1

| Edición | Productos después | Se pierden | Aparecen | Tipo |
|---|---|---|---|---|
| Exportación obligatoria | 216 | 72 | 0 | especialización |
| `Etiquetas` opcional sin restricciones | 576 | 0 | 288 | generalización |
| `Idioma` de `alternative` a `or` | 432 | 0 | 144 | generalización |

Hacer obligatoria la exportación elimina los productos sin exportación y no crea ninguno. `Etiquetas` duplica los productos, porque cada producto antiguo sigue existiendo sin etiquetas y aparece otro igual con ellas. Pasar `Idioma` a `or` conserva los productos con un idioma y añade los que tienen los dos.

## E11.2

Sean `P` y `P'` los conjuntos de productos antes y después. Con inclusión no estricta, ser generalización significa `P ⊆ P'` y ser especialización significa `P' ⊆ P`. Si se cumplen las dos, todo elemento de `P` está en `P'` y todo elemento de `P'` está en `P`, así que `P = P'`, que es la definición de refactorización. Es la propiedad antisimétrica de la inclusión. Por eso el capítulo usa inclusión estricta, para que los cuatro tipos no se solapen.

## E11.3

| Paso | Edición | Productos | Tipo | Versión |
|---|---|---|---|---|
| 0 | modelo original | 288 | | 1.0.0 |
| 1 | añadir `PostgreSQL` a la persistencia | 416 | generalización | 1.1.0 |
| 2 | quitar `Notificaciones => !Memoria` | 512 | generalización | 1.2.0 |
| 3 | quitar `Memoria` | 384 | especialización | 2.0.0 |

El paso 3 pierde 128 productos, todos los que usan memoria. El resultado final coincide con `gestor-v2-sin-memoria.uvl`. Dividir el cambio permite publicar primero lo que no rompe nada, avisar de que la memoria va a desaparecer y retirarla después en una versión mayor.

## E11.4

`comparar.py` busca cada producto antiguo, tal cual, entre los nuevos. Si la característica nueva es obligatoria, todos los productos nuevos la contienen y ningún producto antiguo la contiene. Los dos conjuntos son disjuntos, se pierden todos los productos antiguos y la edición sale arbitraria.

Es correcto en el sentido estricto, porque ningún producto antiguo es válido sin cambios. En la práctica suele bastar con que el producto antiguo más la característica nueva sea válido. Para comprobarlo habría que añadir la característica a cada producto antiguo antes de buscarlo, y la comparación ya no sería la de Thüm, Batory y Kästner.

## E11.5

1. Para cada rama, lista las diferencias con la rama principal y agrúpalas por la funcionalidad que añaden o cambian. Cada grupo es una característica candidata.
2. Identifica las características que se repiten en varias ramas con implementaciones distintas. Hay que unificarlas o declararlas como alternativas.
3. Escribe el modelo de características con las características candidatas y las restricciones que observes, por ejemplo las que nunca aparecen juntas en ninguna rama.
4. Lleva el código de cada característica a la rama principal con un mecanismo de implementación del capítulo 7, de modo que se active o no según la configuración.
5. Escribe la configuración de cada cliente y comprueba que el producto derivado se comporta como su rama.
6. Cuando todas las configuraciones pasen las pruebas, archiva las ramas.

Necesitas de cada rama su historia de cambios, sus pruebas y, sobre todo, a alguien que sepa por qué se hizo cada cambio. Las diferencias de código no dicen qué es una característica y qué es una corrección que nunca se llevó a las demás ramas.

## E11.6

Si no haces nada, no cambia nada. El producto sigue fijado a la 1.4.2, que está en la caché como copia de solo lectura, y se reconstruye igual. Lo que pierde es acceso a lo que traiga la 2.0.0 y a las correcciones posteriores, que `feature:versions --status` señala como versiones de retraso.

Con `feature:attach` y la versión 2.0.0, la nueva versión sustituye a la antigua en el `pyproject.toml` del producto, se instala en el contenedor y la aplicación se recarga. Como es una versión mayor, puede haber cambios incompatibles. Antes de adoptarla hay que leer su fichero de cambios, validar el producto y, si la característica tiene migraciones, aplicarlas.
