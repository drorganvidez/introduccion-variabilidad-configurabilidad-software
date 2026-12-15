import csv


def exportar(tareas, ruta):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "titulo", "hecha"])
        for t in tareas:
            w.writerow([t.id, t.titulo, int(t.hecha)])
