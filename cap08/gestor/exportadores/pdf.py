"""PDF de una página escrito a mano, sin dependencias.

La fuente Helvetica con WinAnsiEncoding admite los caracteres de
cp1252, que incluye las tildes, la ñ y el símbolo del euro. Los
que no están en cp1252 se escriben como ?.
"""


def _bytes(texto):
    return texto.encode("cp1252", errors="replace")


def _escapar(texto):
    texto = texto.replace("\\", "\\\\")
    return texto.replace("(", "\\(").replace(")", "\\)")


def exportar(tareas, ruta):
    lineas = [f"[{'x' if t.hecha else ' '}] {t.id} {t.titulo}"
              for t in tareas]
    flujo = "BT /F1 11 Tf 56 780 Td 14 TL\n"
    flujo += "".join(f"({_escapar(x)}) '\n" for x in lineas)
    flujo += "ET"
    objetos = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842]"
        " /Contents 4 0 R /Resources << /Font << /F1 5 0 R >>"
        " >> >>",
        f"<< /Length {len(_bytes(flujo))} >>\n"
        f"stream\n{flujo}\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica"
        " /Encoding /WinAnsiEncoding >>",
    ]
    salida = b"%PDF-1.4\n"
    posiciones = []
    for n, obj in enumerate(objetos, 1):
        posiciones.append(len(salida))
        salida += _bytes(f"{n} 0 obj\n{obj}\nendobj\n")
    xref = len(salida)
    salida += f"xref\n0 {len(objetos) + 1}\n".encode()
    salida += b"0000000000 65535 f \n"
    for p in posiciones:
        salida += f"{p:010d} 00000 n \n".encode()
    salida += (f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R"
               f" >>\nstartxref\n{xref}\n%%EOF\n").encode()
    with open(ruta, "wb") as f:
        f.write(salida)
