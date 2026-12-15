# Soluciones del capítulo 3

## E3.1

Hay muchas respuestas válidas. Una cocina modular es un buen ejemplo. Los activos base son los módulos de ancho estándar, las encimeras, los herrajes y el catálogo de frentes y acabados. Cada cocina se configura combinándolos dentro de unas reglas, como que un horno integrado exige un módulo columna o que una encimera de piedra exige muebles con refuerzo.

Comprueba que tu ejemplo tiene un conjunto de productos, una parte común gestionada, un mercado acotado y una forma definida de obtener cada producto.

## E3.2

La adopción extractiva, porque ya existen productos y la plataforma común se puede sacar de ellos.

1. Compara los cinco clones entre sí y con el código del que partieron para inventariar qué tienen en común y en qué difieren.
2. Escribe un modelo de variabilidad a partir de esas diferencias, con las restricciones que descubras entre ellas.
3. Extrae el código común a una plataforma y convierte cada diferencia en una característica, empezando por migrar un solo cliente para validar el enfoque antes de mover los demás.

## E3.3

Si el framework solo ofrece librerías y herramientas, el equipo está en el escalón de infraestructura estandarizada. Si además contiene la funcionalidad de negocio común y solo las pantallas se programan aparte, está en el de plataforma. En ninguno de los dos casos es todavía una línea de producto, porque la mayoría de lo que distingue a cada cliente se sigue escribiendo a mano.

## E3.4

Encaja mejor como sistema configurable. Quien configura es el usuario o quien administra el sitio, no el fabricante. El binding time es tardío, porque los plugins se instalan y se activan con el sitio en marcha. Y el modelo es implícito, ya que las dependencias y las incompatibilidades entre plugins no están descritas en ningún modelo común.

Tiene rasgos de línea de producto, como un núcleo compartido y piezas reutilizables, y por eso es un buen ejemplo de que las dos tradiciones se estudian juntas.

## Práctica

No hay una única respuesta. Este es un ejemplo con Windows 11 Home y Windows 11 Pro, la pareja del ejercicio E1.1.

| Diferencia | Quién decide | Cuándo |
|---|---|---|
| Qué trae cada edición | Microsoft | al diseñar las ediciones |
| BitLocker y Hyper-V, solo en Pro | quien compra el equipo o la licencia | al comprar |
| Paso de Home a Pro | el usuario | después, con una clave de producto y sin reinstalar |

Las dos ediciones comparten el núcleo del sistema, la interfaz y las aplicaciones, y se distinguen por un conjunto de funciones que el fabricante decide de antemano. La edición se obtiene siempre de la misma manera, con la licencia, y no con un desarrollo aparte para cada cliente. Por eso encaja mejor como línea de producto planificada que como familia que creció clonando y adaptando.

Una respuesta con otra familia es buena si para cada diferencia dice quién la decide y cuándo, y si la conclusión se apoya en la definición del capítulo, sobre todo en si hay una parte común gestionada y una forma prescrita de obtener cada producto.
