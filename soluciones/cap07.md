# Soluciones del capítulo 7

## E7.1. Avisar cuando se borra una tarea

**Anotativa.** Solo cambia `servicio.py`. En `borrar` se añaden dos bloques,
uno por canal.

```python
    def borrar(self, id):
        tarea = self._buscar(id)
        self.repo.borrar(id)
        # #if Correo
        avisar_correo(f"Tarea {id} borrada")
        # #endif
        # #if Telegram
        avisar_telegram(f"Tarea {id} borrada")
        # #endif
        return tarea
```

Son seis líneas más en el núcleo, cuatro de ellas directivas.

**Composicional.** Hay que tocar el núcleo, porque no existe ningún evento
de borrado al que engancharse. Se añade `self._emitir("borrada", tarea)` en
`borrar` y una entrada `"borrada": "Tarea {id} borrada"` en el diccionario
`TEXTOS` de `correo.py` y de `telegram.py`. Un fichero del núcleo y dos
módulos de característica. Si solo se cambiara el núcleo no se rompería nada,
porque `avisar` ignora los eventos que no conoce.

**Parámetros.** Basta con añadir `self._avisar(f"Tarea {id} borrada")` en
`borrar`. Un fichero del núcleo y una línea.

La conclusión es que el mecanismo composicional solo deja extender lo que el
núcleo ha previsto. Cuando falta un punto de extensión, crearlo exige volver
al núcleo, igual que en los otros dos. Lo que se gana es que, una vez creado,
cualquier característica futura lo puede usar sin tocarlo de nuevo.

## E7.2. Un error escondido en un bloque

Con `avisar_telegran` en lugar de `avisar_telegram` dentro de `crear` pasa
lo siguiente (comprobado con el código del repositorio).

- Los productos sin Telegram funcionan, porque el preprocesador elimina el
  bloque y el error desaparece con él.
- Los productos con Telegram arrancan y listan tareas sin problemas. Fallan
  al crear una tarea, con `NameError: name 'avisar_telegran' is not defined`.

En C el fallo aparecería al compilar, pero solo al compilar una variante con
Telegram. En Python aparece aún más tarde, al ejecutar esa línea. En los dos
casos nadie lo ve hasta que alguien prueba precisamente esa variante, que es
la razón por la que el capítulo 10 insiste en probar muestras de
configuraciones. Como aquí las anotaciones son comentarios, hay un remedio
barato. Un analizador estático pasado sobre el código 150 %, sin preprocesar,
ve todos los bloques a la vez.

```
$ python -m pyflakes gestor/servicio.py
gestor/servicio.py:21:9: undefined name 'avisar_telegran'
```

## E7.3. Avisos en inglés

Con `--idioma en` y los avisos por correo, el gestor responde `Task 1
created` pero el aviso dice `Nueva tarea 1. regar`. Los textos de los avisos
están escritos a mano en español en las tres versiones. Cada característica
funciona bien por separado y el fallo solo aparece cuando están juntas
Notificaciones e Idioma EN, que es la definición de interacción entre
características.

En la versión composicional la corrección consiste en pasar la configuración
a `instalar` y elegir los textos según el idioma. El fichero
`soluciones/cap07/correo_con_idioma.py` tiene la versión corregida de
`correo.py`. En `caracteristicas/__init__.py` la llamada pasa de
`modulo.instalar(servicio)` a `modulo.instalar(servicio, conf)`. La prueba
está en `soluciones/cap07/test_soluciones.py`.

Una solución más limpia es que los avisos usen el mismo traductor que el
resto del gestor, añadiendo sus claves a `idioma.py`. Así la interacción se
resuelve una vez en lugar de una por canal.

## E7.4. Script de trazabilidad

Está en `soluciones/cap07/trazabilidad.py`. Lee el modelo, saca las hijas de
`Notificaciones` siguiendo la sangría de UVL y las compara con los módulos de
la carpeta.

```
$ python trazabilidad.py ../../modelos/gestor-tareas.uvl \
      ../../cap07/b_composicional/gestor/caracteristicas
```

Termina con código 0 si todo cuadra. Si borras `telegram.py` y creas un
`sms.py` vacío, imprime una línea por cada problema y termina con código 1,
lo que permite usarlo en la integración continua. Para modelos con
`imports` o con nombres entre comillas complejos conviene leer el modelo con
flamapy en lugar de con este analizador mínimo.

## E7.5. Homogéneos y heterogéneos

- **Avisos de la práctica.** Homogéneo. Se añade el mismo tipo de llamada en
  `crear` y en `completar`. Encaja con eventos u oyentes, que es casi lo que
  haría un aspecto.
- **Auditoría de cambios.** Homogéneo. Una línea de registro al principio o
  al final de cada operación que modifica datos. Es el ejemplo clásico de
  aspecto. En Python se puede resolver con un decorador aplicado a los
  métodos que modifican datos o con los mismos eventos de la versión
  composicional.
- **Idioma.** Heterogéneo. Cada mensaje es distinto y cada punto necesita su
  propio texto. Lo razonable es centralizar los textos en un módulo, como
  `idioma.py`, y pasar el traductor como parámetro.

## E7.6. Mecanismo por característica

Una propuesta, que tiene que cuadrar con el binding time de tu práctica del
capítulo 2.

| Característica | Mecanismo | Binding time |
|---|---|---|
| Interfaz (CLI o Web) | composicional, dos paquetes de interfaz sobre el mismo núcleo | empaquetado |
| Persistencia | parámetros con una fábrica, como ya hace el gestor | arranque |
| Idioma | parámetros, ficheros de textos | arranque |
| Autenticación | composicional, con un módulo que se engancha a las rutas web | empaquetado |
| Notificaciones | composicional con eventos | empaquetado |
| Exportación | plugins activables, como en el capítulo 8 | ejecución |

Si en el capítulo 2 decidiste resolver la persistencia al compilar, la
fábrica sigue valiendo, pero el producto llevaría el código de las tres
variantes. Tendrías que pasar a un mecanismo composicional para que no
viajara el código que no se usa.
