from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import json
import os

def cargar_json(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return []

def agregar_titulo(documento, texto, nivel=1):
    documento.add_heading(texto, level=nivel)

def agregar_parrafo(documento, texto, bold=False):
    p = documento.add_paragraph()
    run = p.add_run(texto)
    run.bold = bold
    p.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT

def agregar_tabla(documento, hallazgos, tipo):
    if not hallazgos:
        documento.add_paragraph(f"No se detectaron vulnerabilidades de tipo {tipo}.")
        return

    tabla = documento.add_table(rows=1, cols=4)
    hdr_cells = tabla.rows[0].cells
    hdr_cells[0].text = 'Parámetro'
    hdr_cells[1].text = 'Payload'
    hdr_cells[2].text = 'Tipo'
    hdr_cells[3].text = 'Evidencia'

    for h in hallazgos:
        fila = tabla.add_row().cells
        fila[0].text = h.get("parametro", "N/A")
        fila[1].text = h.get("payload", "N/A")
        fila[2].text = tipo
        fila[3].text = h.get("respuesta", "")[:100]

def generar_informe():
    doc = Document()

    # Marca de agua manual (nota)
    header = doc.sections[0].header
    p = header.paragraphs[0]
    p.text = "Informe de Seguridad Ética Automatizada"
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    p.runs[0].font.size = Pt(10)

    # Título
    doc.add_heading("Informe de Seguridad Web Automatizada", 0)

    # Sumario ejecutivo
    agregar_titulo(doc, "1. Sumario Ejecutivo")
    agregar_parrafo(doc, "Este informe presenta los hallazgos obtenidos a través de un conjunto de pruebas automatizadas de seguridad web, enfocadas en detección de rutas ocultas, formularios, cabeceras HTTP, escaneo de puertos y vulnerabilidades como SQLi y XSS.")

    # Resultados
    agregar_titulo(doc, "2. Hallazgos de Seguridad")
    sqli = cargar_json("logs/sqli_resultados.json")
    xss = cargar_json("logs/xss_resultados.json")

    agregar_parrafo(doc, "\n2.1 Vulnerabilidades SQL Injection:", bold=True)
    agregar_tabla(doc, sqli, "SQLi")

    agregar_parrafo(doc, "\n2.2 Vulnerabilidades Cross-Site Scripting:", bold=True)
    agregar_tabla(doc, xss, "XSS")

    # Recomendaciones
    agregar_titulo(doc, "3. Recomendaciones Técnicas")
    agregar_parrafo(doc, "- Validar y sanear todos los datos de entrada del usuario.")
    agregar_parrafo(doc, "- Usar consultas parametrizadas para evitar inyecciones SQL.")
    agregar_parrafo(doc, "- Implementar filtros de salida para prevenir XSS.")
    agregar_parrafo(doc, "- Mantener los servicios actualizados.")

    # Nivel de criticidad
    agregar_titulo(doc, "4. Nivel de Criticidad")
    nivel = "Alto" if sqli or xss else "Bajo"
    agregar_parrafo(doc, f"Según los hallazgos detectados, el nivel de criticidad del sistema evaluado es: {nivel}")

    # Guardar documento
    doc.save("Informe_Seguridad.docx")
    print("[+] Informe generado: Informe_Seguridad.docx")

if __name__ == "__main__":
    generar_informe()
