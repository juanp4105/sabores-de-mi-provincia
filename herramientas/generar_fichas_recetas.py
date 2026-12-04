# -*- coding: utf-8 -*-
"""Genera un documento Word por receta (y un índice) a partir de fichas_recetas_datos.py.

Uso:  python herramientas/generar_fichas_recetas.py
Salida: documentos titulacion/recetas investigadas/  (carpeta local, no se publica)
"""
import json
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fichas_recetas_datos import FUENTES, RECETAS  # noqa: E402

RAIZ = os.path.dirname(AQUI)
SALIDA = os.path.join(RAIZ, "documentos titulacion", "recetas investigadas")
FECHA = "4 de diciembre de 2026"

TIPOS = {"sopa": "Sopa", "plato_fuerte": "Plato fuerte", "desayuno": "Desayuno",
         "entrada": "Entrada", "postre": "Postre", "bebida": "Bebida"}
OCAS = {"desayuno": "desayuno", "almuerzo": "almuerzo", "merienda": "merienda", "fiesta": "fiesta",
        "domingo_familiar": "domingo familiar", "festividad_religiosa": "festividad religiosa"}
DIFIC = {"facil": "Fácil", "media": "Media", "dificil": "Difícil"}
VERDE, GRIS, ROJO = RGBColor(0x1E, 0x5E, 0x3B), RGBColor(0x55, 0x55, 0x55), RGBColor(0x9A, 0x2B, 0x1E)


def num(x):
    if x is None:
        return ""
    fr = {0.25: "¼", 0.5: "½", 0.75: "¾", 1.5: "1 ½", 2.5: "2 ½"}
    if x in fr:
        return fr[x]
    return str(int(x)) if float(x).is_integer() else str(x)


def sombrear(celda, color="E8F1EC"):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tcPr.append(shd)


def tabla(doc, encabezado, filas, anchos=None):
    t = doc.add_table(rows=1, cols=len(encabezado))
    t.style = "Table Grid"
    for i, h in enumerate(encabezado):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        sombrear(c)
    for fila in filas:
        celdas = t.add_row().cells
        for i, v in enumerate(fila):
            celdas[i].text = str(v)
    if anchos:
        for fila in t.rows:
            for i, w in enumerate(anchos):
                fila.cells[i].width = Cm(w)
    for fila in t.rows:
        for c in fila.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
    return t


def aviso(doc, texto, color=ROJO):
    p = doc.add_paragraph()
    r = p.add_run(texto)
    r.italic = True
    r.font.color.rgb = color
    return p


def tiempo_txt(seg):
    if not seg:
        return ""
    m = seg // 60
    return f"{m // 60} h {m % 60} min" if m >= 60 and m % 60 else (f"{m // 60} h" if m >= 60 else f"{m} min")


def completitud(r):
    if r.get("completitud"):
        return r["completitud"]
    if not r["pasos"]:
        return "Sin fuente"
    con_cant = sum(1 for i in r["ingredientes"] if i[2] is not None)
    return "Completa" if con_cant >= len(r["ingredientes"]) * 0.6 else "Parcial (sin cantidades)"


def json_prototipo(r):
    """Bloque con el esquema de data/recetas.json (solo campos de contenido)."""
    return {
        "id": r["id"],
        "descripcion": {"es": r["descripcion"], "en": ""},
        "historia": {"es": r["historia"], "en": ""},
        "porciones": r["porciones"],
        "tiempo_min": r["tiempo_min"],
        "dificultad": r["dificultad"],
        "ingredientes": [
            {"nombre": {"es": i[0], "en": i[1]}, "cantidad": i[2], "unidad": i[3], "clave": i[4],
             "sustitutos": ([{"clave": "", "nombre": {"es": i[5], "en": ""}, "nota": {"es": "", "en": ""}}] if i[5] else [])}
            for i in r["ingredientes"]],
        "pasos": [{"texto": {"es": p[0], "en": ""}, "temporizador_seg": p[1]} for p in r["pasos"]],
        "consejos": [{"es": c, "en": ""} for c in r["consejos"]],
        "alergenos": r["alergenos"],
        "fuentes": [{"tipo": "web", "referencia_apa": FUENTES[k]} for k in r["fuentes"]],
        "validacion": {"estado": "en_revision", "revisor": None, "rol": None, "fecha": None},
        "contenido_ejemplo": True,
        "traduccion_revisada": False,
    }


def documento(n, r):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)

    h = doc.add_heading(f"{n:02d}. {r['nombre']}", level=0)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p = doc.add_paragraph()
    p.add_run(f"Cantón {r['canton']} · {TIPOS[r['tipo']]}").bold = True
    p.add_run(f"\nFicha de investigación web para el prototipo «Sabores de mi provincia» · {FECHA}").font.color.rgb = GRIS
    aviso(doc, "Estado: EN REVISIÓN. Contenido recopilado de fuentes publicadas en internet; no es todavía la receta "
               "validada por un portador del saber. En el prototipo debe mostrarse con la insignia «En revisión».")

    doc.add_heading("1. Ficha para el prototipo", level=1)
    filas = [
        ("id (no cambiar)", r["id"]),
        ("Nombre (es / en)", f"{r['nombre']} / {r['en']}"),
        ("Cantón", r["canton"]),
        ("Tipo", TIPOS[r["tipo"]]),
        ("Ocasiones", ", ".join(OCAS[o] for o in r["ocasiones"])),
        ("Porciones", r["porciones"] if r["porciones"] else "Por confirmar"),
        ("Tiempo total (min)", r["tiempo_min"] if r["tiempo_min"] else "Por confirmar"),
        ("Dificultad (propuesta)", DIFIC[r["dificultad"]]),
        ("Alérgenos", ", ".join(r["alergenos"]) if r["alergenos"] else "Ninguno de los principales"),
        ("Completitud de la receta", completitud(r)),
        ("Estado de validación", "En revisión (pendiente de portador del saber)"),
    ]
    tabla(doc, ["Campo", "Valor"], filas, [5, 11])
    aviso(doc, "La dificultad, el tipo y las ocasiones son propuestas de clasificación; confírmalas con la persona validadora.", GRIS)

    doc.add_heading("2. Descripción corta", level=1)
    doc.add_paragraph(r["descripcion"])

    doc.add_heading("3. Historia y contexto", level=1)
    doc.add_paragraph(r["historia"])

    doc.add_heading("4. Ingredientes", level=1)
    doc.add_paragraph(r["base_nota"]).runs[0].italic = True
    filas = [(i[0], num(i[2]), i[3], i[4], i[5]) for i in r["ingredientes"]]
    tabla(doc, ["Ingrediente", "Cant.", "Unidad", "Clave (recomendador)", "Sustituto"], filas, [5.2, 1.3, 2.6, 3.3, 4])

    doc.add_heading("5. Preparación paso a paso", level=1)
    if r["pasos"]:
        for texto, seg in r["pasos"]:
            pp = doc.add_paragraph(texto, style="List Number")
            if seg:
                rr = pp.add_run(f"  [Temporizador: {tiempo_txt(seg)}]")
                rr.font.color.rgb = VERDE
                rr.bold = True
        aviso(doc, "Los temporizadores salen de los tiempos que indica la fuente; en el modo cocina solo arrancan cuando la persona los inicia.", GRIS)
    else:
        aviso(doc, "No se encontró en internet una preparación publicada para este plato. Hay que levantarla en entrevista.")

    doc.add_heading("6. Acompañamientos y consejos", level=1)
    doc.add_paragraph(f"Acompañamientos: {r['acompanamientos']}")
    for c in r["consejos"]:
        doc.add_paragraph(c, style="List Bullet")

    doc.add_heading("7. Variantes encontradas en otras fuentes", level=1)
    for v in r["variantes"]:
        doc.add_paragraph(v, style="List Bullet")

    doc.add_heading("8. Pendiente de confirmar con el portador del saber", level=1)
    for v in r["vacios"]:
        doc.add_paragraph(v, style="List Bullet")

    doc.add_heading("9. Fuentes (APA 7)", level=1)
    if r["fuentes"]:
        for k in sorted(r["fuentes"], key=lambda k: FUENTES[k]):
            pp = doc.add_paragraph(FUENTES[k])
            pp.paragraph_format.left_indent = Cm(1.25)
            pp.paragraph_format.first_line_indent = Cm(-1.25)
    else:
        doc.add_paragraph("Sin fuente publicada. Citar la entrevista cuando se realice (comunicación personal, con consentimiento).")

    doc.add_heading("Anexo. Bloque de datos para data/recetas.json", level=1)
    aviso(doc, "Uso técnico: Claude Code copia este bloque al prototipo cuando la autora lo apruebe. Los textos en inglés se completan después.", GRIS)
    pj = doc.add_paragraph()
    rj = pj.add_run(json.dumps(json_prototipo(r), ensure_ascii=False, indent=1))
    rj.font.name = "Consolas"
    rj.font.size = Pt(7.5)

    nombre = f"{n:02d}_{r['id']}.docx"
    doc.save(os.path.join(SALIDA, nombre))
    return nombre


def indice(nombres):
    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.add_heading("Recetas investigadas en la web: índice", level=0)
    doc.add_paragraph(f"Sabores de mi provincia · {FECHA}. Un documento por receta en esta misma carpeta.")
    aviso(doc, "Todas las recetas siguen «En revisión»: provienen de fuentes publicadas, no de la validación con portadores del saber.")
    filas = []
    for n, r in enumerate(RECETAS, 1):
        base = FUENTES[r["base"]].split(". (")[0] if r["base"] else "—"
        filas.append((f"{n:02d}", r["nombre"], r["canton"], completitud(r), base, nombres[n - 1]))
    tabla(doc, ["N.º", "Receta", "Cantón", "Completitud", "Fuente base", "Archivo"], filas, [1, 3.6, 2.4, 3, 4, 4])
    doc.add_heading("Cómo leer la completitud", level=1)
    for t in ["Completa: la fuente base trae cantidades y pasos; falta solo la validación.",
              "Parcial: hay pasos e ingredientes, pero ninguna fuente publica cantidades; hay que completarlas en entrevista.",
              "Sin fuente: no se encontró el plato documentado en internet."]:
        doc.add_paragraph(t, style="List Bullet")
    doc.add_heading("Fuentes que no se pudieron leer", level=1)
    for t in ["El Telégrafo (recetas de tamal lojano y humitas): acceso bloqueado (error 403).",
              "UTPL, sitio gastronomia.liidutpl.ec (sango de maíz): página no encontrada (404).",
              "GAD parroquial de Amarillos y EcuRed (molloco): sin respuesta del servidor.",
              "Revista gastronómica en PDF del GAD de Celica (chanfaina): enlazada, no revisada."]:
        doc.add_paragraph(t, style="List Bullet")
    doc.save(os.path.join(SALIDA, "00_indice_recetas.docx"))


if __name__ == "__main__":
    os.makedirs(SALIDA, exist_ok=True)
    nombres = [documento(n, r) for n, r in enumerate(RECETAS, 1)]
    indice(nombres)
    for r in RECETAS:
        print(f"{r['id']:28s} {completitud(r)}")
    print("Listo:", SALIDA)
