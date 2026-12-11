"""Calcula el contraste (WCAG 2.2) de las combinaciones de color del sitio.

Uso:  python herramientas/contraste.py
Sale con código 1 si alguna combinación no cumple el mínimo (así se puede
ejecutar cada vez que se cambie un color).
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")


def luminancia(hex_color):
    h = hex_color.lstrip("#")
    canales = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canales]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contraste(a, b):
    la, lb = luminancia(a), luminancia(b)
    claro, oscuro = max(la, lb), min(la, lb)
    return (claro + 0.05) / (oscuro + 0.05)


# Mismos valores que los tokens de assets/css/styles.css
CLARO = {
    "fondo": "#FFF3D6", "superficie": "#FFFFFF", "texto": "#2E1A12",
    "suave": "#6A4A38", "primario": "#C4321A", "secundario": "#1E7B3C",
    "acento": "#FFC21A", "sobre_acento": "#2E1A12", "sobre_primario": "#FFFFFF",
    "aviso_fondo": "#FFE9A8", "aviso_texto": "#4A3000", "aviso_borde": "#8A5A00",
    "revision_fondo": "#FFE2B8", "revision_texto": "#4D2A12",
    "borde": "#9A5F45", "foco": "#0B4F9C",
    "pie_fondo": "#2E1A12", "pie_texto": "#FFF3D6", "foco_pie": "#FFD166",
    "ilu_fondo": "#FFE08A", "ilu_trazo": "#7A3A1F",
    "hero_fondo": "#C13A12", "hero_texto": "#FFFFFF", "mapa_d": "#FFD3A1",
    "ilu_b_fondo": "#B9E8A8", "ilu_b_trazo": "#1B5A2B",
    "ilu_c_fondo": "#FFC4AE", "ilu_c_trazo": "#8A2A10",
}
OSCURO = {
    "fondo": "#2A1018", "superficie": "#3C1824", "texto": "#FFF1DC",
    "suave": "#E5C3AE", "primario": "#FFB04D", "secundario": "#8BE28F",
    "acento": "#FFC21A", "sobre_acento": "#2E1A12", "sobre_primario": "#2A1018",
    "aviso_fondo": "#4A3510", "aviso_texto": "#FFE9A8", "aviso_borde": "#FFC21A",
    "revision_fondo": "#52202F", "revision_texto": "#FFE3CC",
    "borde": "#B08A7A", "foco": "#FFD166",
    "pie_fondo": "#170709", "pie_texto": "#FFF1DC", "foco_pie": "#FFD166",
    "ilu_fondo": "#5A4410", "ilu_trazo": "#FFE08A",
    "hero_fondo": "#C13A12", "hero_texto": "#FFFFFF", "mapa_d": "#5A2A44",
    "ilu_b_fondo": "#1F5A2B", "ilu_b_trazo": "#C9F5BE",
    "ilu_c_fondo": "#7A2A14", "ilu_c_trazo": "#FFC2A8",
}

# (texto, fondo, mínimo, descripción)
PARES = [
    ("texto", "fondo", 4.5, "Texto principal sobre fondo"),
    ("texto", "superficie", 4.5, "Texto en tarjetas"),
    ("suave", "fondo", 4.5, "Texto suave sobre fondo"),
    ("suave", "superficie", 4.5, "Texto suave en tarjetas"),
    ("primario", "fondo", 4.5, "Enlaces/títulos terracota sobre fondo"),
    ("primario", "superficie", 4.5, "Enlaces/títulos terracota en tarjetas"),
    ("secundario", "fondo", 4.5, "Etiqueta de cantón (verde) sobre fondo"),
    ("secundario", "superficie", 4.5, "Etiqueta de cantón (verde) en tarjetas"),
    ("sobre_primario", "primario", 4.5, "Texto de botón sobre terracota"),
    ("aviso_texto", "aviso_fondo", 4.5, "Insignia «Contenido de ejemplo»"),
    ("revision_texto", "revision_fondo", 4.5, "Insignia «En revisión»"),
    ("sobre_acento", "acento", 4.5, "Texto oscuro sobre maíz (insignias decorativas)"),
    ("pie_texto", "pie_fondo", 4.5, "Texto del pie de página"),
    ("hero_texto", "hero_fondo", 4.5, "Texto del encabezado de la portada"),
    ("texto", "ilu_fondo", 4.5, "Nombre de cantón en el mapa (color 1)"),
    ("texto", "ilu_b_fondo", 4.5, "Nombre de cantón en el mapa (color 2)"),
    ("texto", "ilu_c_fondo", 4.5, "Nombre de cantón en el mapa (color 3)"),
    ("texto", "mapa_d", 4.5, "Nombre de cantón en el mapa (color 4)"),
    ("ilu_trazo", "ilu_fondo", 3.0, "Ilustración maíz (gráfico, mínimo 3:1)"),
    ("ilu_b_trazo", "ilu_b_fondo", 3.0, "Ilustración achira (gráfico, mínimo 3:1)"),
    ("ilu_c_trazo", "ilu_c_fondo", 3.0, "Ilustración barro (gráfico, mínimo 3:1)"),
    ("borde", "fondo", 3.0, "Borde de controles sobre fondo (mín. 3:1)"),
    ("borde", "superficie", 3.0, "Borde de controles sobre tarjeta (mín. 3:1)"),
    ("foco", "fondo", 3.0, "Anillo de foco sobre fondo (mín. 3:1)"),
    ("foco", "superficie", 3.0, "Anillo de foco sobre tarjeta (mín. 3:1)"),
    ("foco_pie", "pie_fondo", 3.0, "Anillo de foco sobre el pie (mín. 3:1)"),
    ("aviso_borde", "aviso_fondo", 3.0, "Borde del aviso (mín. 3:1)"),
]


def main():
    fallos = 0
    for nombre, paleta in (("MODO CLARO", CLARO), ("MODO OSCURO", OSCURO)):
        print(f"\n{nombre}")
        for t, f, minimo, desc in PARES:
            r = contraste(paleta[t], paleta[f])
            ok = r >= minimo
            fallos += 0 if ok else 1
            print(f"  {'OK ' if ok else 'FALLA'} {r:5.2f}:1 (mín {minimo})  {desc}  [{paleta[t]} sobre {paleta[f]}]")
    print(f"\nResultado: {'todo cumple WCAG 2.2 AA' if fallos == 0 else str(fallos) + ' combinación(es) no cumplen'}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
