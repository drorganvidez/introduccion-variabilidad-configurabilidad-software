# Soluciones del capítulo 9

Las cifras se obtuvieron con flamapy 2.9.0, Kconfiglib 14.1.0 y la versión 7.4-rc7 del kernel, descargada el 15 de diciembre de 2026.

## Práctica

Las órdenes se lanzan desde la carpeta `cap09`, con el clon parcial del kernel en `cap09/linux`.

```bash
python contar_kconfig.py linux
python contar_kconfig.py linux/fs/ext4
python contar_kconfig.py linux/arch/riscv
```

| Árbol | Símbolos | bool | tristate |
|---|---|---|---|
| completo | 22171 | 9951 | 12225 |
| `fs/ext4` | 6 | 4 | 2 |
| `arch/riscv` | 180 | 163 | 3 |

En el árbol completo hay más `tristate` que `bool`. En `arch/riscv` casi todo es `bool`. Las opciones de una arquitectura describen el procesador y la plataforma, y ese código forma parte del núcleo del kernel, que tiene que estar presente desde el arranque y no se puede cargar después como módulo. Los controladores y los sistemas de ficheros, que son la mayor parte del árbol, sí pueden ser módulos, y por eso son `tristate`. En `fs/ext4` son `tristate` el propio sistema de ficheros (`EXT4_FS`) y sus pruebas (`EXT4_KUNIT_TESTS`), que pueden ir en un módulo. Las otras cuatro opciones son `bool` porque modifican el comportamiento de ese módulo y no tienen sentido por separado.

Traducción del gestor.

```bash
python kconfig_a_uvl.py Kconfig Gestor > gestor-kconfig.uvl
```

flamapy cuenta 440 productos. Para volver a los 288 hay que añadir al bloque `constraints` las dos restricciones que expresan los grupos `or` del modelo original.

```
NOTIFICACIONES => CORREO | TELEGRAM
EXPORTACION => CSV | PDF
```

Con solo la primera salen 360. Con las dos, 288.

## E9.1

```
choice
	prompt "Idioma"
	default IDIOMA_ES

config IDIOMA_ES
	bool "Espanol"

config IDIOMA_EN
	bool "Ingles"

endchoice

choice
	prompt "Metodo de autenticacion"
	depends on AUTENTICACION
	default AUTH_USUARIO_PASSWORD

config AUTH_USUARIO_PASSWORD
	bool "Usuario y contrasena"

config AUTH_OAUTH
	bool "OAuth"
	depends on INTERFAZ_WEB

endchoice
```

Un `choice` con prompt y sin la palabra `optional` obliga a elegir una opción en cuanto es visible. El segundo solo es visible con la autenticación activada, que es lo que hace en UVL el grupo `alternative` bajo una característica opcional. El `depends on INTERFAZ_WEB` dentro de la elección es la restricción `OAuth => Web`.

## E9.2

```
config NOTIFICACIONES
	def_bool CORREO || TELEGRAM

config CORREO
	bool "Correo"
	depends on !PERSISTENCIA_MEMORIA

config TELEGRAM
	bool "Telegram"
	depends on !PERSISTENCIA_MEMORIA
```

`NOTIFICACIONES` no tiene prompt, así que el usuario no la elige. Vale `y` exactamente cuando hay algún canal. Con eso ya no existe la configuración con notificaciones y sin canales. La restricción `Notificaciones => !Memoria` tiene que pasar a los canales, porque son los únicos símbolos visibles. Con Kconfiglib, `setconfig CORREO=y` produce `CONFIG_NOTIFICACIONES=y` sin que nadie lo pida.

## E9.3

```
config A
	bool "A"
	select B

config B
	bool "B"
	depends on C

config C
	bool "C"
```

Si el fichero se llama `Kconfig` y las órdenes se lanzan desde su carpeta, la salida es esta.

```
$ alldefconfig
Configuration saved to '.config'
$ setconfig A=y
Loaded configuration '.config'
warning: B (defined at Kconfig:5) has direct dependencies C with value n, but is currently being y-selected by the following symbols:
 - A (defined at Kconfig:1), with value y, direct dependencies y (value: y)
Configuration saved to '.config'
```

El `.config` resultante tiene `CONFIG_A=y`, `CONFIG_B=y` y `C` desactivado, una configuración que viola `depends on C`. Kconfiglib avisa, pero escribe la configuración. Para evitarlo, `A` debería declarar también `depends on C`, o seleccionar `C`.

## E9.4

El fichero solo se compila cuando `A` vale `y` o `m`. En ese caso `B` vale `n`, porque `A` depende de `!B`. El bloque `#ifdef CONFIG_B` no se compila en ninguna configuración válida. Es un bloque muerto, el defecto que detecta la herramienta de Tartler y colaboradores. O el bloque sobra, o la dependencia del `Kconfig` está mal.

## E9.5

Con `#ifdef` el preprocesador elimina el bloque antes de que el compilador lo vea, así que un error dentro de él solo aparece al compilar con la opción activada. Con `if (IS_ENABLED(...))` el bloque es código C normal, el compilador lo analiza siempre y después elimina la rama que no se usa porque la condición es una constante.

No se puede usar cuando el bloque menciona algo que solo existe con la opción activada, como una función declarada solo en ese caso o un campo de una estructura que se añade con `#ifdef`. Tampoco sirve fuera de las funciones, para incluir cabeceras, declarar variables globales o añadir campos a una estructura. En esos casos sigue haciendo falta el preprocesador.

## E9.6

El número de cifras de `2^9951 · 3^12225` es `⌊9951·log10(2) + 12225·log10(3)⌋ + 1`.

```
9951 · 0,30103 ≈ 2995,55
12225 · 0,47712 ≈ 5832,80
total ≈ 8828,36, así que 8829 cifras
```

La cifra real es mucho menor por varios motivos. Las dependencias impiden activar la mayoría de los símbolos sin activar antes otros. Cada `choice` deja elegir uno de sus símbolos, no cualquier combinación. Muchos símbolos no tienen prompt y su valor se deduce de los demás. Y cada configuración pertenece a una sola arquitectura, de modo que los símbolos de las otras veinte no cuentan.
