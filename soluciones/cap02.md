# Soluciones del capítulo 2

## E2.1

En `git`, la firma de commits es una característica. El formato de la firma, que se elige con la opción `gpg.format`, es un punto de variación. Sus variantes son `openpgp`, `x509` y `ssh`.

## E2.2

Es las dos cosas. Es configurabilidad porque el modo oscuro es una opción prevista que el usuario elige sin tocar el código, y toda configurabilidad es variabilidad. Su binding time es la ejecución, porque se cambia con la aplicación abierta. En las aplicaciones que obligan a reiniciar para aplicarlo, el binding time es el arranque.

## E2.3

La frase «el producto puede usar SQLite» pertenece al espacio del problema. Describe qué puede variar en términos que entiende el cliente.

La directiva `#ifdef USE_SQLITE` pertenece al espacio de la solución. Es la forma en que el código implementa la variante al compilar.

La línea `DB_ENGINE=sqlite` de un fichero `.env` también pertenece al espacio de la solución. Es el mecanismo con el que el producto recibe la decisión al arrancar. Que se lea como una elección no la convierte en parte del modelo, que es donde vive el espacio del problema.

## E2.4

Un caso conocido es el de los puntos de administración que muchos frameworks web ofrecen para depurar una aplicación. En Spring Boot, por ejemplo, los endpoints de Actuator pueden exponer las variables de entorno, el volcado de memoria o el estado interno. Si se exponen con una opción del fichero de configuración, que se lee al arrancar, y nadie la cambia al pasar a producción, la aplicación queda expuesta y puede filtrar contraseñas o claves. Con la decisión tomada al empaquetar, el código de depuración ni siquiera estaría en el producto de producción.

En rendimiento el patrón es parecido. Un registro de trazas muy detallado, controlado por una opción que se cambia con la aplicación en marcha, puede quedarse activado y multiplicar la escritura en disco.

Cualquier caso, real o verosímil, sirve si muestra la misma idea. Retrasar la decisión hace que el código de todas las variantes viaje en el producto y que una combinación no probada llegue a producción.

## E2.5

Se cuentan primero las configuraciones que incumplen la regla, que son las que tienen OAuth con interfaz de terminal.

- interfaz, solo CLI, 1
- persistencia, 3
- idioma, 2
- autenticación, solo OAuth, 1
- notificaciones, 4
- exportación, 4

Son 1 · 3 · 2 · 1 · 4 · 4 = 96. Sobreviven 576 − 96 = 480 configuraciones.

El modelo `soluciones/modelos/e2-5-solo-oauth.uvl` contiene el gestor con esa única restricción, y flamapy da también 480.

## Práctica

No hay una única respuesta. Esta es una posible, que parte de la tabla de «Cómo usar este libro».

| Característica | Momento | Quién decide y cuándo |
|---|---|---|
| Interfaz | empaquetado, se mantiene | Quien integra, al construir el producto de cada cliente. El producto de terminal no necesita llevar el código web. |
| Persistencia | arranque, se mantiene | Quien administra, en el fichero de configuración al instalar. Cambiarla con el programa en marcha obligaría a trasladar los datos sin pararlo. |
| Autenticación | arranque, se mantiene | Quien administra, al instalar. OAuth exige interfaz web, que ya se decidió al empaquetar. |
| Notificaciones | ejecución, se mantiene | El usuario, cuando quiere recibir avisos o dejar de recibirlos, sin reiniciar. |
| Exportación | ejecución, se mantiene | El usuario, cada vez que exporta. |
| Idioma | arranque, se cambia a ejecución | Cada usuario, en sus preferencias, sin que quien administra tenga que reiniciar el programa. |

La característica dudosa es el idioma. Al arranque, el programa carga un solo idioma y es más fácil de probar, pero cambiarlo exige reiniciar y afecta a todos los usuarios a la vez. En ejecución, cada usuario elige el suyo, pero todas las traducciones viajan en el producto y hay más combinaciones que probar.
