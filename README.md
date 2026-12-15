# Introducción a la configurabilidad y variabilidad del software

Material para el lector del libro *Introducción a la configurabilidad y variabilidad del software*, de David Romero Organvídez (Universidad de Sevilla, grupo Diverso Lab).

Aquí están los modelos UVL, los scripts, los ficheros de partida de las prácticas y las soluciones de los ejercicios. El texto del libro no forma parte de este repositorio.

## Cómo está organizado

Cada capítulo tiene su carpeta, de `cap01` a `cap13`, con un `README.md` que repite el enunciado de la práctica y explica qué hace cada fichero. La carpeta `apA` acompaña al apéndice de lógica y la carpeta `gestor` contiene el código del gestor de tareas, el ejemplo que recorre todo el libro.

La carpeta `modelos` reúne todos los modelos UVL que aparecen en el libro. Los scripts de los capítulos los leen con rutas relativas como `../modelos/gestor-tareas.uvl`, así que conviene ejecutarlos desde la carpeta de su capítulo.

La carpeta `soluciones` tiene un fichero por capítulo con las soluciones completas de los ejercicios y de las prácticas, y una subcarpeta `modelos` con los modelos que aparecen en ellas. El apéndice E del libro recoge solo una selección.

## Instalación

Los scripts usan Python y flamapy 2.9.0. Esa versión de flamapy necesita Python 3.11 o posterior, pero una de sus dependencias, `python-sat`, solo publica paquetes ya compilados para la 3.11 y la 3.12. Con versiones posteriores pip intenta compilarla y falla si no tienes un compilador de C. Usa Python 3.12.

```
git clone https://github.com/drorganvidez/introduccion-variabilidad-configurabilidad-software.git
cd introduccion-variabilidad-configurabilidad-software
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Algunos capítulos tienen su propio `requirements.txt` con dependencias adicionales, que se instalan igual desde su carpeta. En PowerShell el entorno se activa con `.venv\Scripts\Activate.ps1`. Para comprobar que todo funciona, analiza el modelo del gestor de tareas.

```
cd cap05
python analiza.py ../modelos/gestor-tareas.uvl
```

Debe decir que el modelo es satisfacible y que tiene 288 configuraciones. El aviso sobre el `namespace` que aparece antes es normal.

El capítulo 13 usa SPLENT, que necesita Docker y funciona en Linux, macOS o WSL. Su instalación está en el propio capítulo y en https://docs.splent.io.

## Recursos para seguir

- [UVL](https://uvl-ecosystem.org), la web oficial del lenguaje, con la gramática y el catálogo de herramientas.
- [Marketplace de SPLENT](https://marketplace.splent.io), con características y líneas de producto reutilizables y un configurador en el navegador.
- [Variabilidad software y pensamiento computacional](https://diversolab.us.es/rea-variabilidad/), recurso educativo abierto de Diverso Lab.
- [Test de pensamiento en variabilidad](https://diversolab.us.es/tvt/), diez preguntas para medir cómo razonas sobre la variabilidad.

## Licencia

El código y los modelos de este repositorio se distribuyen con licencia MIT, cuyo texto está en `LICENSE`. El texto del libro se publica con licencia Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0).
