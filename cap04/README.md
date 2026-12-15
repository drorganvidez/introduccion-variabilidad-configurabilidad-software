# Capítulo 4. Modelos de características

## Práctica. Tu primer modelo en flamapy IDE

Abre https://ide.flamapy.org y pega el modelo del gestor de tareas, que está en `../modelos/gestor-tareas.uvl`. Comprueba que el editor lo acepta, que dibuja el árbol y que cuenta 288 productos. Haz después obligatoria solo la autenticación. Para eso corta la línea de `Autenticacion` junto con las tres que cuelgan de ella y pégalas detrás del bloque de `Idioma`, con la misma sangría, para que queden dentro del grupo `mandatory`. El modelo pasa a 216 productos, porque desaparecen los 72 que no tienen autenticación. Si en lugar de eso cambias la palabra `optional` por `mandatory`, el cambio afecta a todo el grupo, también a Notificaciones y a Exportación, y salen 108. Añade luego el atributo `{Coste 10}` a OAuth y `{Coste 2}` a UsuarioPassword. El recuento sigue en 216, porque ninguna restricción usa esos atributos. Por último, descarga un modelo de UVLHub y localiza en él un grupo or, un grupo alternativo y una restricción entre ramas.

## Modelos del capítulo

Todos están en `../modelos`.

- `reloj.uvl` es el reloj inteligente de la figura 4.1.
- `plan-cardinalidad.uvl` es el plan con cardinalidad `[1..2]`.
- `tienda-cardinalidad.uvl` es la tienda con almacenes del listado 4.3. flamapy 2.9.0 no sabe contarla, como explica `../modelos/README.md`.
- `smartwatch-aritmetico.uvl` es el reloj con atributos de potencia. Lee en `../modelos/README.md` qué ocurre al contar sus productos.
- `smartwatch-acotado.uvl` es el mismo reloj con la restricción `Watt <= 12`.
- `gestor-tareas.uvl` es el gestor de tareas completo.

Las soluciones de los ejercicios, con sus modelos, están en `../soluciones/cap04.md` y `../soluciones/modelos`.
