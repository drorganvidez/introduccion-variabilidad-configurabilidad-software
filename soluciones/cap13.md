# Soluciones del capítulo 13

SPLENT evoluciona deprisa. Estas soluciones se han ejecutado con la CLI 1.71.2 y el framework 1.38.0, siguiendo el capítulo y la documentación oficial en https://docs.splent.io. Si un comando ha cambiado, manda la documentación.

## Práctica

El modelo de partida está en `cap13/gestor-splent.uvl`. Sustituye `tu-org` por el nombre de tu organización y crea tus características con ese mismo espacio de nombres. El modelo hace obligatorias `auth`, `session_filesystem` y `tasks`, y deja como opcionales `tasks_priority`, `export_csv` y `notify_mail`. `auth` y `session_filesystem` son características publicadas de `splent-io`. La segunda hace falta porque la aplicación necesita un sitio donde guardar las sesiones, y sin ninguna característica que lo diga la derivación se detiene con un error sobre `SESSION_TYPE`. Las restricciones dicen que las tareas necesitan autenticación y que la prioridad y la exportación necesitan las tareas. `notify_mail` no depende de `tasks` en el modelo, y eso es lo que le impide importar su código. SPLENT cuenta 8 configuraciones válidas con `spl:configurations`.

El orden de trabajo es este.

1. Crea la línea con `splent spl:create gestor_spl`. El modelo queda en `splent_spl_gestor/gestor_spl.uvl`. Sustitúyelo por el de `cap13/gestor-splent.uvl`.
2. Crea cada característica con `feature:create`. `tasks` y `tasks_priority` usan el arquetipo por defecto, `full`. `export_csv` y `notify_mail` se crean con `--type service`.
3. En `tasks`, escribe el modelo `Task` con una clave ajena `user_id` hacia `user.id`, el servicio y una ruta protegida con `login_required` de `splent_feature_auth`. Define la señal con `define_signal("task-created", "splent_feature_tasks")` y emítela al guardar una tarea. En `notify_mail`, conéctate con `connect_signal("task-created", "splent_feature_notify_mail")`. Así el correo se entera de cada tarea sin un solo `import` de `tasks`. `export_csv` sí puede importar el modelo de `tasks`, porque el modelo dice `export_csv => tasks`.
4. Con la línea sin producto seleccionado, crea el primer producto y selecciónalo. `product:create` se niega a crear un producto si hay otro seleccionado.

```
splent product:deselect
splent product:create gestor_full --spl gestor_spl
splent product:select gestor_full
splent feature:attach splent-io/splent_feature_auth v1.28.2
splent feature:attach splent-io/splent_feature_session_filesystem v1.3.1
splent feature:add tu-org/splent_feature_tasks
splent feature:add tu-org/splent_feature_export_csv
splent feature:add tu-org/splent_feature_notify_mail
```

5. Ejecuta `splent feature:refine splent_feature_tasks_priority`, elige `tasks` como base y extiende el modelo `Task`. El asistente escribe `[tool.splent.refinement]` con `refines = "splent_feature_tasks"`, genera el esqueleto `TaskPriorityMixin` y añade la refinadora al producto. En el mixin declara la columna, por ejemplo `priority = db.Column(db.Integer, nullable=False, default=0)`.
6. Comprueba las dependencias con `check:deps` y valida con `product:validate`. Deriva con `product:derive --dev`.
7. Genera y aplica las migraciones en dos tandas, primero las de la base y después las de la refinadora. Si generas la de la refinadora antes de que exista la tabla `task`, no detecta ninguna columna nueva.

```
splent db:migrate splent_feature_tasks
splent db:upgrade
splent db:migrate splent_feature_tasks_priority -m "add priority to tasks"
splent db:upgrade
```

8. Crea una tarea desde `/tasks`. El receptor de `notify_mail` se ejecuta, aunque `notify_mail` no importa nada de `tasks`.
9. Deselecciona, crea un segundo producto `gestor_min` que solo declare `auth`, `session_filesystem` y `tasks`, y derívalo. La migración de `tasks` ya existe, así que la derivación crea la tabla. Mira su esquema.

```
splent product:deselect
splent product:create gestor_min --spl gestor_spl
splent product:select gestor_min
splent feature:attach splent-io/splent_feature_auth v1.28.2
splent feature:attach splent-io/splent_feature_session_filesystem v1.3.1
splent feature:add tu-org/splent_feature_tasks
splent product:derive --dev
```

En `gestor_full` la tabla `task` tiene las columnas `id`, `title`, `done`, `user_id` y `priority`. En `gestor_min` tiene las cuatro primeras. La columna de prioridad no aparece porque la migración que la crea pertenece a `tasks_priority` y esa característica no está en el producto.

El último paso es la comprobación importante. La variabilidad ha llegado al esquema de la base de datos.

## E13.1

`check:deps` marca el `import` como error.

```
[✖] notes imports profile  UNDECLARED, no UVL constraint between notes and profile
```

El modelo no dice nada entre `notes` y `profile`. Según la regla de dependencias, una característica solo puede importar código de otra si el modelo dice que la necesita. Sin esa restricción existen productos con notas y sin perfil, y en ellos el `import` fallaría porque el paquete del perfil no está instalado. Hay dos salidas. Si las notas necesitan de verdad el perfil, se escribe `notes => profile` en el modelo. Si solo necesitan enterarse de algo que pasa en el perfil, se usa una señal y el `import` desaparece.

El otro error que detecta el comando es la dependencia invertida. Si el modelo dijera `profile => notes`, el perfil podría importar las notas, pero no al revés.

## E13.2

La configuración de `my_first_app` lleva `auth` y `profile`. Copia el modelo de la línea, añade al final de sus restricciones una como esta y valida contra la copia.

```
    profile => !auth
```

```
splent product:validate --model candidato.uvl
```

Falla la primera fase, la que comprueba la selección contra el modelo UVL.

```
1. Configuration  (UVL, splent product:validate --only config)
   ❌ Configuration is NOT satisfiable under UVL constraints
      the constraint profile => !auth does not hold: profile, auth are selected
```

Es la operación de configuración válida del capítulo 5. Con `--model` el modelo real no se toca.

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

`feature:status` lo enseña con un círculo vacío en la tercera posición del progreso, como en `●─●─○─●` para `public` o `theme` en `my_first_app`.

## E13.6

Las dos ideas modifican un programa base sin copiarlo. Un delta de la programación orientada a deltas puede añadir, modificar y también eliminar elementos, y los deltas se ordenan entre sí, de modo que uno puede aplicarse después de otro y retocar lo que este ha hecho.

Una refinadora de SPLENT es más restrictiva. Solo toca lo que la característica base declaró extensible en su contrato, no puede sobrescribir un atributo que ya existe y no admite cadenas en las que una refinadora refina a otra. A cambio, esas limitaciones permiten validar el refinamiento antes de arrancar, comparando contratos.

Lo que un delta puede hacer y una refinadora no es, por tanto, eliminar elementos del programa base, cambiar partes que el base no ofreció como extensibles y encadenarse con otros deltas.

## E13.7

La respuesta depende de las dos características que elijas. Lo que hay que mirar en cada página es el arquetipo y qué aporta la característica. Una de arquetipo service tiene lógica pero no interfaz, como un envío de correo. Una de arquetipo light tiene interfaz pero no tablas propias, como un panel.

En el ciclo de vida ninguna de las dos tiene tablas propias, así que ninguna tiene migraciones y las dos siguen el camino del ejercicio E13.5, sin pasar por `migrated`. La diferencia no está en el ciclo sino en lo que aportan al producto. La light añade algo que el usuario ve en la interfaz, y la service ofrece lógica que usan otras características sin que tenga pantalla propia.

## E13.8

La línea del gestor de la práctica no tiene Telegram ni interfaces, así que el ejercicio ensaya una especialización parecida sobre una copia del modelo. Desde `gestor_full` seleccionado:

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

El fichero de cambios de `notify_mail` debe decir que los productos con `notify_mail` y sin `tasks_priority` dejan de ser válidos, y que quien use uno tiene que añadir `tasks_priority` antes de fijar la nueva versión.

## Práctica del marketplace

No tiene una única solución. Comprueba tres cosas. Las características que el configurador marca por ti antes de elegir nada deben coincidir con las características núcleo que da flamapy sobre el UVL descargado. Cada característica que el configurador marca o descarta después de una elección debe poder explicarse con una rama del árbol o una restricción del modelo. Y el producto que crean los comandos debe arrancar con exactamente las características que elegiste, cosa que puedes ver con `splent feature:status`.
