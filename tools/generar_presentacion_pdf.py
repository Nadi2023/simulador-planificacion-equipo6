"""
Archivo     : tools/generar_presentacion_pdf.py
Proyecto    : Simulador de Algoritmos de Planificación de CPU
Responsable : José Oropeza (Guardián de Pruebas y Archivos) - Equipo 6

Descripción :
    Imprime las diapositivas (docs/presentacion/presentacion.html, formato
    16:9) a docs/presentacion_equipo6.pdf con Microsoft Edge sin ventana,
    que viene con Windows 11. empaquetar.bat copia ese PDF al paquete.

Uso: python tools/generar_presentacion_pdf.py
"""
import os
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HTML = os.path.join(RAIZ, "docs", "presentacion", "presentacion.html")
PDF = os.path.join(RAIZ, "docs", "presentacion_equipo6.pdf")


def main():
    edge = next((p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                             r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")
                 if os.path.exists(p)), None)
    if edge is None:
        sys.exit(f"No se encontró Microsoft Edge. Abra {HTML} en un navegador e imprímalo a PDF.")
    url = "file:///" + HTML.replace("\\", "/")
    subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", f"--print-to-pdf={PDF}", url],
                   check=True, capture_output=True, timeout=120)
    try:
        from pypdf import PdfReader
        print(f"{PDF}: {len(PdfReader(PDF).pages)} diapositivas")
    except ImportError:
        print(f"{PDF}: generado")


if __name__ == "__main__":
    main()
