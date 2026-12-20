"""
Archivo     : tools/generar_manual_pdf.py
Proyecto    : Simulador de Algoritmos de Planificación de CPU
Responsable : José Oropeza (Guardián de Pruebas y Archivos) - Equipo 6

Descripción :
    Genera docs/manual/manual_usuario.pdf a partir de manual_usuario.md:
      1. Quita el bloque «Notas del borrador» si quedara alguno.
      2. Cambia cada marca ⟦CAPTURA: …⟧ por su imagen de docs/capturas/ con
         un pie de figura numerado (ver FIGURAS).
      3. Convierte el Markdown a HTML (paquete «markdown») con un estilo
         sobrio para tamaño Carta.
      4. Lo imprime a PDF con Microsoft Edge sin ventana (--headless), que
         viene con Windows 11, así no hace falta instalar otro programa.
    Al final informa cuántas páginas salieron (la rúbrica pide 6 a 8).

Uso: python tools/generar_manual_pdf.py
Requisitos: pip install markdown pypdf   (pypdf solo para contar páginas)
"""
import html
import os
import re
import subprocess
import sys

import markdown

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MD = os.path.join(RAIZ, "docs", "manual", "manual_usuario.md")
HTML = os.path.join(RAIZ, "docs", "manual", "manual_usuario.html")
PDF = os.path.join(RAIZ, "docs", "manual", "manual_usuario.pdf")
CAPTURAS = os.path.join(RAIZ, "docs", "capturas")

# Texto de la marca ⟦CAPTURA: …⟧ -> (archivo en docs/capturas, pie de figura, alto máximo en mm)
FIGURAS = {
    "carpeta del paquete descomprimida": ("08_paquete.png", "Contenido del paquete de entrega descomprimido.", "38"),
    "consola con la compilación terminada": ("07_compilacion.png", "Compilación terminada con build en la consola de las Build Tools.", "42"),
    "VS Code con el kit elegido": ("06_vscode_kit.png", "VS Code con CMake Tools configurado (kit Clang en macOS).", "52"),
    "menú principal": ("01_menu_principal.png", "Menú principal y estado actual.", "42"),
    "carga del Conjunto 1": ("02_carga_conjunto1.png", "Conjunto 1 cargado en Gestionar procesos.", "70"),
    "ejemplo con errores y mensajes por línea": ("03_ejemplo_errores.png", "Archivo con errores: cada línea inválida con su motivo.", "70"),
    "Gantt y tabla de FCFS con el Conjunto 1": ("04_fcfs_conjunto1.png", "Resultado de FCFS con el Conjunto 1: Gantt, tabla por proceso y métricas.", "60"),
    "tabla comparativa y gráfico de barras": ("05_comparacion_graficos.png", "Comparación de algoritmos: tabla, gráficos de barras y conclusión.", "76"),
}

CSS = """
@page { size: Letter; margin: 13mm 15mm 13mm 15mm; }
body { font-family: "Segoe UI", Calibri, Arial, sans-serif; font-size: 9.4pt; line-height: 1.34;
       color: #1d1d1f; margin: 0; }
h1 { font-size: 17pt; margin: 0 0 4pt; color: #0b3d66; }
h2 { font-size: 12.5pt; color: #0b3d66; border-bottom: 1.2pt solid #0b3d66; padding-bottom: 2pt;
     margin: 12pt 0 5pt; break-after: avoid; }
h3 { font-size: 10.6pt; margin: 9pt 0 3pt; color: #12344d; break-after: avoid; }
h4 { font-size: 9.8pt; margin: 7pt 0 3pt; break-after: avoid; }
p, li { margin: 2.5pt 0; }
ul, ol { margin: 2pt 0 4pt; padding-left: 17pt; }
code { font-family: Consolas, "Cascadia Mono", monospace; font-size: 8.7pt; background: #f1f3f5;
       padding: 0 2pt; border-radius: 2pt; }
pre { background: #f1f3f5; padding: 5pt 7pt; border-radius: 3pt; margin: 4pt 0; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 8.3pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 6pt; font-size: 8.5pt; break-inside: avoid; }
th, td { border: 0.6pt solid #b8c2cc; padding: 2.2pt 4.5pt; vertical-align: top; text-align: left; }
th { background: #e7eef5; }
hr { display: none; }
figure { margin: 5pt 0 7pt; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; width: auto; border: 0.6pt solid #c9d1d9; border-radius: 3pt; }
figcaption { font-size: 8.3pt; color: #4a5560; margin-top: 2pt; font-style: italic; }
.pareja { white-space: nowrap; text-align: center; break-inside: avoid; }
.pareja figure { display: inline-block; vertical-align: top; width: 48.5%; white-space: normal; margin: 5pt 0.5%; }
.pareja figure img { max-height: none; width: 100%; }
"""


def figura(n, marca):
    if marca not in FIGURAS:
        sys.exit(f"Marca de captura sin imagen asignada: {marca}")
    archivo, pie, alto = FIGURAS[marca]
    ruta = os.path.join(CAPTURAS, archivo)
    if not os.path.exists(ruta):
        sys.exit(f"Falta la captura {ruta}")
    src = "../capturas/" + archivo
    return (f'<figure><img src="{src}" style="max-height:{alto}mm" alt="{html.escape(pie)}">'
            f"<figcaption>Figura {n}. {html.escape(pie)}</figcaption></figure>")


def main():
    texto = open(MD, encoding="utf-8").read()
    # 1. Sin notas del borrador (un bloque de citas que empieza con «Notas del borrador»).
    texto = re.sub(r"\n> \*\*Notas del borrador.*?(?=\n\n)", "", texto, flags=re.S)
    if "⟦PENDIENTE" in texto:
        sys.exit("El manual todavía tiene marcas ⟦PENDIENTE⟧.")

    # 2. Capturas: dos marcas seguidas van lado a lado.
    contador = [0]

    def siguiente(marca):
        contador[0] += 1
        return figura(contador[0], marca.strip())

    def reemplazar(m):
        if m.group(2):  # dos capturas seguidas: lado a lado
            primera = siguiente(m.group(1))
            return '\n<div class="pareja">' + primera + siguiente(m.group(2)) + "</div>\n"
        return "\n" + siguiente(m.group(1)) + "\n"

    # Una sola pasada, para que las figuras se numeren en orden de aparición.
    texto = re.sub(r"⟦CAPTURA: ([^⟧]+)⟧(?:\n⟦CAPTURA: ([^⟧]+)⟧)?", reemplazar, texto)

    # 3. Markdown -> HTML
    cuerpo = markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists"])
    pagina = ("<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\">"
              "<title>Manual de usuario - Simulador de Planificación de CPU - Equipo 6</title>"
              f"<style>{CSS}</style></head><body>{cuerpo}</body></html>")
    open(HTML, "w", encoding="utf-8").write(pagina)

    # 4. HTML -> PDF con Edge
    edge = next((p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                             r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")
                 if os.path.exists(p)), None)
    if edge is None:
        sys.exit(f"No se encontró Microsoft Edge. Abra {HTML} en un navegador e imprímalo a PDF.")
    url = "file:///" + HTML.replace("\\", "/")
    subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", f"--print-to-pdf={PDF}", url],
                   check=True, capture_output=True, timeout=120)
    os.remove(HTML)

    try:
        from pypdf import PdfReader
        paginas = len(PdfReader(PDF).pages)
        print(f"{PDF}: {paginas} páginas, {contador[0]} figuras")
    except ImportError:
        print(f"{PDF}: generado ({contador[0]} figuras)")


if __name__ == "__main__":
    main()
