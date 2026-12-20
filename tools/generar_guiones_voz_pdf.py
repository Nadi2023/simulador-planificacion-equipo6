"""
Archivo     : tools/generar_guiones_voz_pdf.py
Proyecto    : Simulador de Algoritmos de Planificación de CPU
Responsable : José Oropeza (Guardián de Pruebas y Archivos) - Equipo 6

Descripción :
    Arma docs/guion_video_voces/guiones_de_voz_equipo6.pdf con los guiones
    de voz de Samuel, Nadibeth, Paola y Franco (una página cada uno y una
    portada con el reparto), para mandarlo por el grupo. José graba la
    pantalla, así que su guion no va. Imprime con Microsoft Edge sin ventana.

Uso: python tools/generar_guiones_voz_pdf.py
Requisitos: pip install markdown
"""
import os
import subprocess
import sys

import markdown

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = os.path.join(RAIZ, "docs", "guion_video_voces")
PDF = os.path.join(BASE, "guiones_de_voz_equipo6.pdf")
ORDEN = ["samuel", "nadibeth", "paola", "franco"]

CSS = """@page{size:Letter;margin:11mm 15mm}
body{font-family:"Segoe UI",Calibri,Arial,sans-serif;font-size:9.6pt;line-height:1.36;color:#1d1d1f;margin:0}
h1{font-size:15pt;color:#0b3d66;margin:0 0 4pt}
h2{font-size:11.5pt;color:#0b3d66;border-bottom:1pt solid #0b3d66;padding-bottom:1pt;margin:8pt 0 3pt;break-after:avoid}
p,li{margin:2.5pt 0} ol{padding-left:16pt;margin:2pt 0}
code{font-family:Consolas,monospace;font-size:8.6pt;background:#f1f3f5;padding:0 2pt;border-radius:2pt}
blockquote{margin:3pt 0 4pt;padding:5pt 10pt;background:#fff7e0;border-left:3.5pt solid #e0a526;border-radius:3pt;font-size:10.8pt;line-height:1.45;break-inside:avoid}
blockquote p{margin:0}
.persona{break-before:page}
table{border-collapse:collapse;width:100%;font-size:10.5pt;margin:6pt 0}
th,td{border:0.6pt solid #b8c2cc;padding:3pt 6pt;text-align:left} th{background:#e7eef5}
.portada{font-size:11pt}"""

PORTADA = """# Guiones de voz · Video del simulador · Equipo 6

José graba la pantalla y hace el montaje. Cada uno graba **solo su voz**, con el texto de su página.

| Integrante | Escenas | Página |
|---|---|---|
| Samuel Parra | 1, 8 y 9 | 2 |
| Nadibeth Buiz | 5, 6 y 7 | 3 |
| Paola Zambrano | 10 y 11 | 4 |
| Franco Luca Medina | 12 y 13 | 5 |

El video completo dura **15 minutos como máximo**, así que cada escena tiene un tiempo tope. Mándenle los audios a José por privado, con el nombre que indica su página.
"""


def main():
    partes = ['<div class="portada">' + markdown.markdown(PORTADA, extensions=["tables"]) + "</div>"]
    for nombre in ORDEN:
        texto = open(os.path.join(BASE, nombre + ".md"), encoding="utf-8").read()
        texto = texto.replace("\nPara ver la escena completa, con las teclas, está el guion general: `docs/guion_video.md`.\n", "\n")
        texto = texto.replace("**Tu texto:**\n\n", "")
        partes.append('<div class="persona">' + markdown.markdown(texto, extensions=["tables"]) + "</div>")
    pagina = ('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Guiones de voz - Equipo 6</title>'
              f"<style>{CSS}</style></head><body>{''.join(partes)}</body></html>")
    html = os.path.join(BASE, "_guiones.html")
    open(html, "w", encoding="utf-8").write(pagina)
    edge = next((p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                             r"C:\Program Files\Microsoft\Edge\Application\msedge.exe") if os.path.exists(p)), None)
    if edge is None:
        sys.exit(f"No se encontró Microsoft Edge. Abra {html} en un navegador e imprímalo a PDF.")
    subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={PDF}", "file:///" + html.replace("\\", "/")],
                   check=True, capture_output=True, timeout=120)
    os.remove(html)
    try:
        from pypdf import PdfReader
        print(f"{PDF}: {len(PdfReader(PDF).pages)} páginas")
    except ImportError:
        print(f"{PDF}: generado")


if __name__ == "__main__":
    main()
