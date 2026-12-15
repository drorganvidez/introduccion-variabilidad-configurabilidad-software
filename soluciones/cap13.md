# Soluciones del capítulo 13

SPLENT evoluciona deprisa. Estas soluciones siguen el capítulo y la documentación oficial en https://docs.splent.io. Si un comando ha cambiado, manda la documentación.

## Práctica

El modelo de partida está en `cap13/gestor-splent.uvl`. Sustituye `tu-org` por el nombre de tu organización. El modelo hace obligatorias `auth` y `tasks`, y deja como opcionales `tasks_priority`, `export_csv` y `notify_mail`. Las restricciones dicen que las tareas necesitan autenticación y que la prioridad y la exportación necesitan las tareas. `notify_mail` no depende de `tasks` en el modelo, y eso es lo que le impide importar su código.

El orden de trabajo es el del capítulo.

1. Crea cada característica con `feature:create` desde el espacio de trabajo, sin producto seleccionado. `tasks` usa el arquetipo por defecto, `full`. `export_csv` se crea con `--type service`.
2. En `tasks`, define la señal con `define_signal("task-created", ...)` y emítela al guardar una tarea. En `notify_mail`, conéctate con `connect_signal("task-created", ...)`. Así el correo se entera de cada tarea sin un solo `import` de `tasks`.
3. Crea `tasks_priority` y ejecuta `feature:refine` con el producto seleccionado. En el `pyproject.toml` de la refinadora, la sección `[tool.splent.refinement]` debe decir que refina a `tasks` y extender su modelo con un mixin que añade la columna de prioridad. Para que sea posible, el contrato de `tasks` tiene que declarar su modelo como extensible.
4. Añade cada característica a la línea con `spl:add-feature` y comprueba las dependencias con `check:deps`.
5. Deriva el primer producto con todas las características, valida con `product:validate`, genera y aplica las migraciones con `db:migrate` y `db:upgrade`, y arráncalo con `product:derive --dev`.
6. Crea un segundo producto que solo declare `auth` y `tasks`, derívalo y mira el esquema de la tabla de tareas. La columna de prioridad no aparece, porque la migración que la crea pertenece a `tasks_priority` y esa característica no está en el producto.

El último paso es la comprobación importante. La variabilidad ha llegado al esquema de la base de datos.

## E13.1

El modelo dice `reports => notes`. Según la regla de dependencias, `reports` puede importar código de `notes`, pero `notes` no puede importar código de `reports`. El `import` que añades va justo en el sentido prohibido, así que `check:deps` lo marca como error.

La razón es que existen productos con notas y sin informes. En ellos el `import` fallaría, porque el paquete de informes no está instalado. Si las notas necesitan reaccionar a algo de los informes, deben hacerlo con una señal.

## E13.2

La configuración de `my_first_app` lleva `session_redis` y `profile`. Una restricción como esta la vuelve inválida.

```
constraints
    profile => !session_redis
```

Falla la primera fase de `product:validate`, la que comprueba la selección contra el modelo UVL. Es la operación de configuración válida del capítulo 5. Si pruebas la restricción en un modelo candidato con `--model candidato.uvl`, no tocas el modelo real.

## E13.3

- El tema oscuro es un parámetro si solo cambia colores y tipografía, porque se resuelve con un valor. Si trae plantillas propias, es una característica.
- El tamaño máximo de un fichero adjunto es un parámetro, una variable de entorno con su valor por defecto.
- La barra de depuración va en `features_dev`, para que exista en desarrollo y nunca llegue a producción.
- El pago con tarjeta es una característica. Tiene su lógica, sus rutas y probablemente sus tablas, y hay productos que no lo llevan.

## E13.4

- La auditoría de cambios es un interés homogéneo, porque hace lo mismo en todos los puntos que modifican datos. En SPLENT encaja con señales. Cada característica emite sus eventos y una característica de auditoría se conecta a todos ellos.
- El enlace en el menú lateral es heterogéneo, porque cada característica aporta un enlace distinto en el mismo sitio. Se resuelve con el punto de extensión de la plantilla, registrando una función con `register_template_hook`.
- El correo al crear una tarea es heterogéneo, porque es código específico que reacciona a un evento concreto. Se resuelve con una señal, como en la práctica.

## E13.5

El ciclo es el mismo, pero una característica light no tiene tablas propias ni migraciones. El estado que pierde sentido es `migrated`, porque no hay ninguna tabla que crear. La característica pasa de `installed` a `active` sin que `db:upgrade` tenga nada que hacer por ella, y tampoco hay migraciones que deshacer antes de quitarla.

```
cached → declared → installed → active
```

## E13.6

Las dos ideas modifican un programa base sin copiarlo. Un delta de la programación orientada a deltas puede añadir, modificar y también eliminar elementos, y los deltas se ordenan entre sí, de modo que uno puede aplicarse después de otro y retocar lo que este ha hecho.

Una refinadora de SPLENT es más restrictiva. Solo toca lo que la característica base declaró extensible en su contrato, no puede sobrescribir un atributo que ya existe y no admite cadenas en las que una refinadora refina a otra. A cambio, esas limitaciones permiten validar el refinamiento antes de arrancar, comparando contratos.

Lo que un delta puede hacer y una refinadora no es, por tanto, eliminar elementos del programa base, cambiar partes que el base no ofreció como extensibles y encadenarse con otros deltas.
