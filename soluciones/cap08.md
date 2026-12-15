# Soluciones del capítulo 8

## Práctica

La solución es la carpeta `cap08`. Su `README.md` tiene las órdenes y la
salida que deben dar, y `python -m pytest tests`, lanzado desde `cap08`,
pasa 23 pruebas. Además de lo que pide el enunciado, la solución se niega a
arrancar si falta `flags.json` o si `gestor.toml` tiene una clave
desconocida, avisa y sigue si un plugin activo se ha desinstalado y exporta
a PDF textos con tildes o con el símbolo del euro.

## E8.1. Capas de configuración

Con `gestor.toml` pidiendo SQLite, `GESTOR_PERSISTENCIA=memoria` y
`--persistencia json`, las tareas van a `tareas.json`. El argumento es la
capa más alta. Si se quita el argumento, gana la variable de entorno y las
tareas se guardan en memoria, de modo que desaparecen al terminar la orden.
El fichero no llega a contar en ningún caso. Comprobado con el gestor base,
desde la carpeta `gestor` y con un `gestor.toml` que contiene
`persistencia = "sqlite"`.

```
$ GESTOR_PERSISTENCIA=memoria python -m gestor --persistencia json nueva a
Tarea 1 creada
$ GESTOR_PERSISTENCIA=memoria python -m gestor nueva b
Tarea 1 creada
$ GESTOR_PERSISTENCIA=memoria python -m gestor lista
No hay tareas
```

La segunda orden también dice `Tarea 1` porque la memoria empieza vacía en
cada ejecución. Es un buen ejemplo de configuración válida para el programa
pero absurda para quien la usa.

## E8.2. Cubetas

`soluciones/cap08/cubetas.py` lo calcula.

```
$ python cubetas.py
20 %: 202 usuarios, 50 %: 478 usuarios
todos los del 20 % siguen en el 50 %: True
```

Las cifras no son exactamente 200 y 500 porque el hash reparte los usuarios
de forma aproximadamente uniforme, no exacta. Que el primer grupo esté
contenido en el segundo se deduce de la regla, ya que si la cubeta de un
usuario es menor que 20 también es menor que 50. Importa porque un usuario
que ya usaba la funcionalidad no la pierde al ampliar el despliegue. Si el
gestor sorteara en cada ejecución, la exportación aparecería y desaparecería
para la misma persona.

## E8.3. Flags consultados y declarados

`soluciones/cap08/test_flags_usados.py`. Busca en el código las llamadas
`.activo("nombre")` con una expresión regular y añade los flags
`exportar_<plugin>`, que el gestor forma con el nombre de cada exportador
disponible. Después compara con las claves de `flags.json`.

Hay que decidir qué hacer con los flags de exportación que no están
declarados. Como el gestor los consulta con `defecto=True`, que falten
significa que ese exportador no tiene restricciones, así que la prueba los
admite. Un flag declarado que nadie consulta, en cambio, siempre es un
error o un resto olvidado.

Los exportadores de terceros se cuentan a partir de los `pyproject.toml`
que hay en `cap08`, no de lo que esté instalado. Así el resultado no cambia
si el plugin de Markdown se ha desinstalado, como queda tras la sesión del
capítulo. Si se borrara la carpeta `plugin-markdown` sin quitar
`exportar_md` de `flags.json`, la prueba lo marcaría como huérfano, que es
justo el resto que deja en producción un plugin retirado.

## E8.4. Opción o flag

| Variación | Qué es |
|---|---|
| Tema oscuro | Opción de configuración. La elige el usuario y dura siempre. |
| Ordenación nueva que se compara con la actual | Flag de experimento, con porcentaje y fecha de fin. |
| Apagar la exportación a PDF si satura el servidor | Flag de operación, un interruptor de emergencia que puede vivir mucho. |
| Límite de tareas para las cuentas gratuitas | Flag de permiso o, mejor aún, una regla de negocio con su propio modelo de datos. El valor del límite es una opción. |

## E8.5. Docker

Suponiendo una imagen llamada `gestor` cuyo punto de entrada es
`python -m gestor` (esta solución no se ha ejecutado contra una imagen
real).

```
docker run --rm -v datos-gestor:/datos \
  -e GESTOR_PERSISTENCIA=sqlite \
  -e GESTOR_RUTA=/datos/tareas.db \
  -e GESTOR_IDIOMA=en \
  gestor lista
```

El volumen hace falta para que la base de datos sobreviva al contenedor.
Dentro de la imagen no se ponen nunca credenciales, como el token del bot de
Telegram o la contraseña del servidor de correo, ni nada que cambie entre
despliegues, como rutas o direcciones de servidores. Todo eso llega por
variables de entorno o por los secretos de la plataforma.

## E8.6. Demasiados mandos

Opciones del gestor de `cap08`.

- `persistencia`, `ruta`, `idioma`, con sus tres vías (fichero, entorno y
  argumento).
- `--usuario`.
- La lista de plugins activos en `plugins.json`.
- Cuatro flags en `flags.json`.

Una propuesta siguiendo las pautas de Xu et al.

- Quitar `orden_por_titulo`. Está caducado. Si el experimento salió bien,
  la ordenación por título pasa a ser el comportamiento normal y si salió
  mal se borra.
- Quitar `exportar_pdf` cuando llegue al 100 %, junto con su rama.
- `ruta` puede calcularse a partir de `persistencia` en casi todos los
  casos, como ya hace el gestor con su valor por defecto. Se mantiene pero
  no hace falta documentarla en primer plano.
- `persistencia=memoria` solo sirve para pruebas. Se puede dejar fuera de la
  documentación de usuario o reservarla para las pruebas automáticas.
- `solo_lectura` se queda. Es un interruptor de emergencia que casi nunca se
  toca pero que tiene que estar cuando se necesita.
