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

```
cd a_anotativo
python preproc.py gestor producto/gestor Telegram
cd producto && python -m gestor nueva "regar las plantas"

cd b_composicional
python componer.py producto Correo
cd producto && python -m gestor nueva "regar"

cd c_inyeccion
GESTOR_NOTIFICACIONES=correo,telegram python -m gestor nueva "regar"

python medir.py
```

En Windows con PowerShell la variable de entorno se fija con
`$env:GESTOR_NOTIFICACIONES = "correo,telegram"`.

## Pruebas

```
python -m pytest tests
```

Las pruebas derivan los cuatro productos de cada versión, comprueban qué
canales avisan y verifican la restricción con la persistencia en memoria.
