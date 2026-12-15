# Capítulo 7. Mecanismos de implementación

## Práctica. Implementar las notificaciones de tres formas

Parte de una copia de la carpeta `gestor` y añade los avisos por correo y
por Telegram de tres maneras.

1. **Anotativa.** Marca el código de cada canal con bloques
   `# #if Correo` ... `# #endif` y deriva los cuatro productos con
   `preproc.py`.
2. **Composicional.** Añade al núcleo un mecanismo de eventos y escribe
   cada canal como un módulo que se registra solo. Deriva con
   `componer.py`.
3. **Parámetros e inyección de dependencias.** Haz que el servicio reciba
   los notificadores como parámetro y que la configuración decida cuáles
   se crean.

En las tres debe respetarse la restricción `Notificaciones => !Memoria`
del modelo. Al terminar, mide tus versiones con `medir.py` y compáralas
con las cifras del capítulo.

Las carpetas `a_anotativo`, `b_composicional` y `c_inyeccion` son las
soluciones. En todas el envío real se ha cambiado por `print`.

## Cómo se ejecuta

Este capítulo no tiene instalación propia. Usa el entorno `.venv` de la
raíz del material, creado con `pip install -r requirements.txt` como
explica el `README.md` de la raíz. Las órdenes siguientes empiezan en esta
carpeta, `cap07`, y vuelven a ella al terminar cada bloque. El primer bloque
vale en cualquier terminal.

```
cd a_anotativo
python preproc.py gestor producto/gestor Telegram
cd producto
python -m gestor nueva "regar las plantas"
cd ../..

cd b_composicional
python componer.py producto Correo
cd producto
python -m gestor nueva "regar"
cd ../..
```

La versión de parámetros lee los canales de una variable de entorno, que se
fija de forma distinta en cada terminal. En Bash, Git Bash, Linux o macOS:

```
cd c_inyeccion
GESTOR_NOTIFICACIONES=correo,telegram python -m gestor nueva "regar"
cd ..
```

En PowerShell:

```
cd c_inyeccion
$env:GESTOR_NOTIFICACIONES = "correo,telegram"
python -m gestor nueva "regar"
Remove-Item Env:GESTOR_NOTIFICACIONES
cd ..
```

Para terminar, en cualquier terminal:

```
python medir.py
```

`preproc.py` y `componer.py` comprueban los nombres contra
`../modelos/gestor-tareas.uvl` y se niegan a derivar si alguno no es una
característica del modelo, por ejemplo `telegram` en minúsculas. En
`c_inyeccion` los canales también se pueden poner en un `gestor.toml`, como
lista (`notificaciones = ["correo", "telegram"]`) o como texto separado por
comas (`notificaciones = "correo,telegram"`).

### Resultado esperado

```
[telegram] Nueva tarea 1. regar las plantas
Tarea 1 creada
[correo] Nueva tarea 1. regar
Tarea 1 creada
[correo] Nueva tarea 1. regar
[telegram] Nueva tarea 1. regar
Tarea 1 creada
```

y después la tabla de `medir.py` que aparece en el capítulo. Si repites las
órdenes, el número de tarea crece, porque cada producto guarda sus tareas en
un `tareas.json` de su carpeta.

## Pruebas

```
python -m pytest tests
```

Las pruebas derivan los cuatro productos de cada versión, comprueban qué
canales avisan, verifican que las tres versiones rechazan la persistencia en
memoria con el mismo mensaje y que los nombres mal escritos se rechazan.
