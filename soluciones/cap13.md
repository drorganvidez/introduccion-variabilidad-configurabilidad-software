# Soluciones del capítulo 13

SPLENT cambia a menudo. Estas soluciones se ejecutaron en diciembre de 2026 con la CLI 1.71.2 y el framework 1.38.0, siguiendo el capítulo y la documentación oficial en https://docs.splent.io. Si un comando ha cambiado, manda la documentación.

## Práctica

El modelo de partida está en `cap13/gestor-splent.uvl`. Hace obligatorias `auth`, `session_filesystem` y `tasks`, y deja como opcionales `tasks_priority`, `export_csv` y `notify_mail`. `auth` y `session_filesystem` son características publicadas de `splent-io`. La segunda hace falta porque la aplicación necesita un sitio donde guardar las sesiones, y sin ninguna característica que lo diga la derivación se detiene con un error sobre `SESSION_TYPE`. Las restricciones dicen que las tareas necesitan autenticación y que la prioridad y la exportación necesitan las tareas. `notify_mail` no depende de `tasks` en el modelo, y eso es lo que le impide importar su código.

La comprobación se hizo con la organización `splent-io` también para las características nuevas, que es lo que usan los comandos y el código de abajo. Mientras no publiques nada sirve igual. Si usas tu propia organización, cámbiala en el modelo (donde pone `tu-org`) y en los comandos, y cambia `splent_io` en los `import` por el espacio de nombres que genere `feature:create`.

### Paso 1. La línea y su modelo

```
splent product:deselect
splent spl:create gestor_spl
```

El modelo queda en `splent_spl_gestor/gestor_spl.uvl`. Sustitúyelo por el de `cap13/gestor-splent.uvl`.

Comprobación. flamapy y `splent spl:configurations gestor_spl` cuentan 8 configuraciones, y las características núcleo son `gestor_spl`, `auth`, `session_filesystem` y `tasks`. El README de `cap13` trae la orden de flamapy.

### Paso 2. Las cuatro características

```
splent feature:create splent-io/splent_feature_tasks
splent feature:create splent-io/splent_feature_tasks_priority
splent feature:create splent-io/splent_feature_export_csv --type service
splent feature:create splent-io/splent_feature_notify_mail --type service
```

Comprobación. En `/workspace` aparecen `splent_feature_tasks`, `splent_feature_tasks_priority`, `splent_feature_export_csv` y `splent_feature_notify_mail`.

### Paso 3. El código

Todos los ficheros van en `src/splent_io/splent_feature_<nombre>/` dentro de la carpeta de cada característica. `__init__.py` y `repositories.py` se quedan como los genera `feature:create`.

`tasks/models.py`

```python
from splent_framework.db import db


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, nullable=False, default=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
```

`tasks/signals.py`

```python
from splent_framework.signals.signal_utils import define_signal

task_created = define_signal("task-created", "splent_feature_tasks")
```

`tasks/services.py`

```python
from splent_io.splent_feature_tasks.repositories import TasksRepository
from splent_io.splent_feature_tasks.signals import task_created
from splent_framework.services.BaseService import BaseService


class TasksService(BaseService):
    def __init__(self):
        super().__init__(TasksRepository())

    def create_task(self, user_id, title):
        task = self.create(user_id=user_id, title=title)
        task_created.send(self, task=task)
        return task

    def of_user(self, user_id):
        return self.repository.model.query.filter_by(user_id=user_id).all()
```

`tasks/routes.py`

```python
from flask import redirect, render_template, request, url_for
from flask_login import current_user
from splent_io.splent_feature_auth.decorators import login_required
from splent_io.splent_feature_tasks import tasks_bp
from splent_framework.services.service_locator import service_proxy

tasks_service = service_proxy("TasksService")


@tasks_bp.route("/tasks", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        tasks_service.create_task(current_user.id, request.form["title"])
        return redirect(url_for("tasks.index"))
    tasks = tasks_service.of_user(current_user.id)
    return render_template("tasks/index.html", tasks=tasks)
```

`tasks/templates/tasks/index.html`. Si la refinadora está en el producto, cada tarea muestra su prioridad.

```html
{% extends shell('app') %}
{% block content %}
<h1>Tasks</h1>
<form method="post">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <input name="title"><button type="submit">Add</button>
</form>
<ul>{% for t in tasks %}<li class="task">{{ t.title }}{% if t.priority is defined %} [{{ t.priority }}]{% endif %}</li>{% endfor %}</ul>
{% endblock %}
```

`notify_mail/signals.py`. El receptor no importa nada de `tasks`. En lugar de enviar un correo de verdad, escribe una línea en un fichero, para poder comprobar que se ejecuta sin un servidor de correo.

```python
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("task-created", "splent_feature_notify_mail")
def on_task_created(sender, task, **kwargs):
    with open("/tmp/notify_mail.log", "a") as fh:
        fh.write(f"mail for task {task.title}\n")
```

`export_csv/services.py`. Puede importar el modelo de `tasks`, porque el modelo dice `export_csv => tasks`.

```python
import csv
import io

from splent_io.splent_feature_tasks.models import Task


class ExportCsvService:
    def export(self, user_id):
        out = io.StringIO()
        writer = csv.writer(out)
        writer.writerow(["id", "title", "done"])
        for t in Task.query.filter_by(user_id=user_id).all():
            writer.writerow([t.id, t.title, t.done])
        return out.getvalue()
```

### Paso 4. El producto completo y la refinadora

`product:create` se niega a crear un producto si hay otro seleccionado, por eso el paso 1 empieza deseleccionando.

```
splent product:create gestor_full --spl gestor_spl
splent product:select gestor_full
splent feature:attach splent-io/splent_feature_auth v1.28.2
splent feature:attach splent-io/splent_feature_session_filesystem v1.3.1
splent feature:add splent-io/splent_feature_tasks
splent feature:add splent-io/splent_feature_export_csv
splent feature:add splent-io/splent_feature_notify_mail
splent feature:refine splent_feature_tasks_priority
```

Las versiones de `feature:attach` son las de diciembre de 2026. `splent feature:versions splent_feature_session_filesystem --latest` da la última. En `feature:refine` elige `tasks` como base y extiende el modelo `Task`. El asistente escribe `[tool.splent.refinement]` con `refines = "splent_feature_tasks"`, genera el esqueleto `TaskPriorityMixin`, registra el mixin en `__init__.py` con `refine_model("Task", TaskPriorityMixin)` y añade la refinadora al producto. Declara la columna en `tasks_priority/models.py`.

```python
from splent_framework.db import db


class TaskPriorityMixin:
    priority = db.Column(db.Integer, nullable=False, default=0)
```

Añade las cuatro características a la línea para que `spl:add-feature` escriba las restricciones que deduce del código, y valida.

```
splent product:deselect
splent spl:add-feature gestor_spl splent_feature_tasks
splent spl:add-feature gestor_spl splent_feature_export_csv
splent spl:add-feature gestor_spl splent_feature_notify_mail
splent spl:add-feature gestor_spl splent_feature_tasks_priority
splent product:select gestor_full
splent product:validate
```

Comprobación. La validación termina con `Product is valid.`

### Paso 5. Derivar y migrar

```
splent product:derive --dev
splent db:migrate splent_feature_tasks
splent db:upgrade
splent db:migrate splent_feature_tasks_priority -m "add priority to tasks"
splent db:upgrade
```

Las migraciones van en dos tandas, primero las de la base y después las de la refinadora. Si generas la de la refinadora antes de que exista la tabla `task`, no detecta ninguna columna nueva.

Comprobación. Desde una terminal con Docker, la base de datos del producto enseña las columnas de la tabla.

```
docker exec gestor_full_db sh -c 'mariadb -uroot -p"$MARIADB_ROOT_PASSWORD" -e "SHOW COLUMNS FROM task" $MARIADB_DATABASE'
```

Deben salir `id`, `title`, `done`, `user_id` y `priority`.

### Paso 6. Crear una tarea

Si has cambiado código después de derivar, reinicia con `splent product:restart`. Entra con `user1@example.com` y `1234` y crea una tarea desde `/tasks`.

Comprobación. La tarea aparece en la lista. El receptor de `notify_mail` ha escrito en el contenedor de la aplicación.

```
docker exec gestor_full_web cat /tmp/notify_mail.log
```

```
mail for task Comprar
```

Esa línea sale aunque `notify_mail` no importa nada de `tasks`. En la comprobación la tarea se llamaba `Comprar`.

### Paso 7. El producto mínimo

```
splent product:deselect
splent product:create gestor_min --spl gestor_spl
splent product:select gestor_min
splent feature:attach splent-io/splent_feature_auth v1.28.2
splent feature:attach splent-io/splent_feature_session_filesystem v1.3.1
splent feature:add splent-io/splent_feature_tasks
splent product:validate
splent product:derive --dev
```

La migración de `tasks` ya existe, así que la derivación crea la tabla.

Comprobación. Con la orden del paso 5 y `gestor_min_db` en lugar de `gestor_full_db`, la tabla `task` tiene `id`, `title`, `done` y `user_id`. La columna de prioridad no aparece porque la migración que la crea pertenece a `tasks_priority` y esa característica no está en el producto. La variabilidad ha llegado al esquema de la base de datos.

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

La restricción nueva es una especialización, porque quita productos sin añadir ninguno. Con `gestor_full` seleccionado, se ensaya sobre una copia del modelo.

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
