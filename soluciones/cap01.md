# Soluciones del capítulo 1

## E1.1

Windows 11 Home y Windows 11 Pro son variantes. Existen a la vez y difieren en funcionalidad, porque la edición Pro añade, entre otras cosas, el cifrado BitLocker y la virtualización con Hyper-V.

Ubuntu 24.04 y Ubuntu 24.10 son versiones. Son el mismo producto en dos momentos distintos.

Una app con y sin modo oscuro es una personalización. El usuario cambia el aspecto sin que el producto cambie.

## E1.2

Con cuatro clones corriges el fallo cuatro veces, una por copia, y lo pruebas también cuatro veces.

Si cada copia ha divergido un 30 % del original, el parche que funciona en una no tiene por qué aplicarse en otra. Puede que el código afectado haya cambiado de sitio, de nombre o de forma, y entonces cada corrección es un trabajo nuevo que hay que entender, adaptar y probar por separado. Además crece el riesgo de olvidar una copia, que es justo lo que pasa en el ejemplo del capítulo. El coste ya no es cuatro veces el de una corrección sino algo mayor, y aumenta con cada mes de divergencia.

## E1.3

Con 10 opciones booleanas independientes hay 2^10 = 1 024 configuraciones. A un segundo por prueba son 1 024 segundos, unos 17 minutos.

Con 20 opciones hay 2^20 = 1 048 576 configuraciones, que son algo más de 12 días sin parar.

Cada opción nueva duplica el tiempo. Con 30 opciones serían unos 34 años. El script `cap01/explosion.py` hace las cuentas para cualquier número de opciones.

```
python ../cap01/explosion.py 10 20 30
```

```
   10 opciones                      1 024 configuraciones  17,1 minutos
   20 opciones                  1 048 576 configuraciones  12,1 días
   30 opciones              1 073 741 824 configuraciones  34,0 años
```

## E1.4

La respuesta depende del repositorio que elijas. Busca condiciones como `if plan == "premium"`, `if cliente in CLIENTES_ESPECIALES` o `if os.environ.get("ENTORNO") == "produccion"`.

Al añadir un cliente más hay que localizar todas las condiciones de ese tipo repartidas por el código y decidir en cada una qué debe hacer el cliente nuevo. Si alguna se olvida, el cliente recibe el comportamiento por defecto sin que nadie lo haya decidido. Y como las condiciones no están descritas en ningún sitio, nadie puede saber qué combinaciones de cliente, plan y entorno se han probado.

## Práctica

Las cifras dependen de la versión de cada programa. Con Git 2.56.1, `git help --config` lista 1023 nombres de variables. Su salida tiene 1025 líneas, porque termina con una línea en blanco y otra que remite a `git help config`, así que `git help --config | wc -l` da 1025 y, en PowerShell, `(git help --config | Measure-Object -Line).Lines` da 1024, porque no cuenta la línea en blanco. Con Bash 5.3, `shopt` muestra 60 opciones y `set -o`, 28. Todas las de Bash son booleanas, porque cada una aparece como `on` u `off`.

En Git hay de los tres tipos. `commit.gpgSign` es booleana, `core.compression` es numérica y `user.name` es de texto.

Un ejemplo de dependencia está en la firma de commits. `gpg.format` elige el formato de la firma y solo tiene efecto cuando Git firma algo, por ejemplo con `commit.gpgSign` activada.
