"""Exportador a Markdown que se instala como paquete aparte."""


def exportar(tareas, ruta):
    with open(ruta, "w", encoding="utf-8") as f:
        for t in tareas:
            f.write(f"- [{'x' if t.hecha else ' '}] {t.titulo}\n")
