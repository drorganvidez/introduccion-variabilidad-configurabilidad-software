# Introducción a la configurabilidad y variabilidad del software

Material para el lector del libro *Introducción a la configurabilidad y variabilidad del software*, de David Romero Organvídez (Universidad de Sevilla, grupo Diverso Lab).

Aquí están los modelos UVL, los scripts, los ficheros de partida de las prácticas y las soluciones de los ejercicios. El texto del libro no forma parte de este repositorio.

## Cómo está organizado

Cada capítulo tiene su carpeta, de `cap01` a `cap13`, con un `README.md` que repite el enunciado de la práctica y explica qué hace cada fichero. La carpeta `apA` acompaña al apéndice de lógica y la carpeta `gestor` contiene el código del gestor de tareas, el ejemplo que recorre todo el libro.

La carpeta `modelos` reúne todos los modelos UVL que aparecen en el libro. Los scripts de los capítulos los leen con rutas relativas como `../modelos/gestor-tareas.uvl`, así que se ejecutan desde la carpeta de su capítulo.

La carpeta `soluciones` tiene un fichero por capítulo con las soluciones completas de los ejercicios y de las prácticas, y una subcarpeta `modelos` con los modelos que aparecen en ellas. El apéndice E del libro recoge solo una selección, de los capítulos 1 a 6, 10, 11 y 13.

La carpeta `autoevaluacion` tiene los modelos y los scripts del test de autoevaluación de los apéndices F y G, con su propio `README.md`.

La carpeta `figuras` tiene todas las figuras del libro, cada una en PDF y en SVG, con un índice en su `README.md`. Puedes usarlas en clases, presentaciones y material propio, también modificadas, citando el libro.

## Instalación

Los scripts usan Python 3.12. flamapy 2.9.0 necesita Python 3.11 o posterior, pero una de sus dependencias, `python-sat`, solo publica paquetes ya compilados para la 3.11 y la 3.12. Con versiones posteriores pip intenta compilarla y falla si no tienes un compilador de C.

Instala Python 3.12 desde https://www.python.org/downloads/. En Windows deja marcada en el instalador la casilla del lanzador `py`, instala Git desde https://git-scm.com y trabaja en Git Bash o en PowerShell. No uses `python3` en Windows, porque si no hay un Python registrado con ese nombre abre un aviso para instalarlo desde la Microsoft Store.

Clona el repositorio y crea un único entorno virtual, `.venv`, en su raíz. Sirve para todos los capítulos.

```
git clone https://github.com/drorganvidez/introduccion-variabilidad-configurabilidad-software.git
cd introduccion-variabilidad-configurabilidad-software
```

| Sistema | Crear el entorno | Activarlo |
|---|---|---|
| Linux y macOS | `python3.12 -m venv .venv` | `source .venv/bin/activate` |
| Windows, Git Bash | `py -3.12 -m venv .venv` | `source .venv/Scripts/activate` |
| Windows, PowerShell | `py -3.12 -m venv .venv` | `.venv\Scripts\Activate.ps1` |

Con el entorno activo, la terminal muestra `(.venv)` al principio de la línea. Hay que activarlo de nuevo en cada terminal que abras. Después, desde la raíz del material, instala los paquetes.

```
pip install -r requirements.txt
```

`requirements.txt` fija cuatro paquetes. flamapy analiza modelos de características desde el capítulo 5, kconfiglib lee ficheros Kconfig (capítulo 9), numpy ajusta el modelo de rendimiento (capítulo 10) y pytest ejecuta las pruebas de `cap07`, `cap08` y `gestor`. El exportador a Markdown del capítulo 8 es un paquete aparte que la práctica instala desde `cap08` con `pip install ./plugin-markdown`.

pip instala además las dependencias de esos cuatro paquetes, unos veinte más, en la última versión que encuentre. `requirements-lock.txt` es el fichero de bloqueo del capítulo 11. Fija los 26 paquetes en las versiones con las que se comprobó el material en diciembre de 2026, con Python 3.12. Si dentro de un tiempo algo no funciona con `requirements.txt`, crea un entorno nuevo e instala desde el fichero de bloqueo.

```
pip install -r requirements-lock.txt
```

Para comprobar que todo funciona, analiza el modelo del gestor de tareas.

```
cd cap05
python analiza.py ../modelos/gestor-tareas.uvl
```

Debe decir que el modelo es satisfacible y que tiene 288 configuraciones. El aviso sobre el `namespace` que aparece antes es normal.

### Si algo falla

- `Failed building wheel for python-sat`. El entorno se creó con un Python posterior a la 3.12. Borra `.venv` y créalo de nuevo con la 3.12.
- `No suitable Python runtime found` al ejecutar `py -3.12`. `py -0` lista las versiones que conoce el lanzador. Si la 3.12 no aparece, reinstálala desde python.org con la casilla del lanzador marcada.
- `ModuleNotFoundError: No module named 'flamapy'`. El entorno no está activo.
- `No such file or directory` al abrir un modelo. Los scripts se ejecutan desde la carpeta de su capítulo, porque leen los modelos con rutas como `../modelos/gestor-tareas.uvl`.
- Tildes rotas en la terminal. Ejecuta `export PYTHONUTF8=1` en Bash o `$env:PYTHONUTF8 = "1"` en PowerShell antes del script.

El capítulo 13 usa SPLENT, que necesita Docker y funciona en Linux, macOS o WSL. Su instalación está en el propio capítulo y en https://docs.splent.io.

## Recursos para seguir

- [UVL](https://uvl-ecosystem.org), la web oficial del lenguaje, con la gramática y el catálogo de herramientas.
- [Marketplace de SPLENT](https://marketplace.splent.io), con características y líneas de producto reutilizables y un configurador en el navegador.
- [Variabilidad software y pensamiento computacional](https://diversolab.us.es/rea-variabilidad/), recurso educativo abierto de Diverso Lab.
- [Test de pensamiento en variabilidad](https://diversolab.us.es/tvt/), diez preguntas para medir cómo razonas sobre la variabilidad.

## Licencia

El código y los modelos de este repositorio se distribuyen con licencia MIT, cuyo texto está en `LICENSE`. El texto del libro y las figuras de la carpeta `figuras` se publican con licencia Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0).
