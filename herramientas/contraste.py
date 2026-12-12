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


# Mismos valores que los tokens de assets/css/styles.css (un solo tema: verde, dorado y crema)
CLARO = {
    "fondo": "#FFF4DF", "superficie": "#FFFAF0", "texto": "#48200F",
    "suave": "#6B4330", "titulo": "#063D25", "primario": "#116B3A", "secundario": "#116B3A",
    "acento": "#FFBF24", "sobre_acento": "#48200F", "sobre_primario": "#FFFFFF",
    "aviso_fondo": "#FFE9A8", "aviso_texto": "#4A3000", "aviso_borde": "#8A5A00",
    "revision_fondo": "#F5E3C3", "revision_texto": "#48200F",
    "borde": "#8A6A50", "foco": "#0B4F9C",
    "pie_fondo": "#063D25", "pie_texto": "#FFF4DF", "foco_pie": "#FFD86A",
    "verde_bosque": "#063D25", "esmeralda": "#116B3A", "crema": "#FFF4DF", "oro": "#FFBF24", "oro_claro": "#FFD86A",
    "cacao": "#48200F", "blanco": "#FFFFFF", "terracota": "#A84C29",
    "panel_mapa": "#0B4A2C", "mapa_a": "#8A6200", "mapa_b": "#2E7D32", "mapa_c": "#A84C29", "mapa_d": "#7B5A3A",
    "ilu_fondo": "#FFE29A", "ilu_trazo": "#7A3A1F",
    "ilu_b_fondo": "#D5E6B8", "ilu_b_trazo": "#2F5230",
    "ilu_c_fondo": "#F2CBB5", "ilu_c_trazo": "#7A3A1F",
}

# (texto, fondo, mínimo, descripción)
PARES = [
    ("texto", "fondo", 4.5, "Texto principal sobre fondo crema"),
    ("texto", "superficie", 4.5, "Texto en tarjetas"),
    ("suave", "fondo", 4.5, "Texto suave sobre fondo"),
    ("suave", "superficie", 4.5, "Texto suave en tarjetas"),
    ("titulo", "fondo", 4.5, "Títulos verde bosque sobre crema"),
    ("titulo", "superficie", 4.5, "Títulos verde bosque en tarjetas"),
    ("primario", "fondo", 4.5, "Enlaces verdes sobre fondo"),
    ("primario", "superficie", 4.5, "Enlaces verdes en tarjetas"),
    ("terracota", "fondo", 4.5, "Terracota sobre crema (detalles)"),
    ("sobre_primario", "primario", 4.5, "Texto blanco sobre verde esmeralda"),
    ("crema", "esmeralda", 4.5, "Insignia «Receta» (crema sobre esmeralda)"),
    ("crema", "verde_bosque", 4.5, "Texto crema sobre verde bosque (encabezado, mapa, pie)"),
    ("crema", "esmeralda", 4.5, "Menú crema sobre el degradado verde"),
    ("oro_claro", "verde_bosque", 4.5, "Títulos dorados sobre verde bosque"),
    ("oro_claro", "esmeralda", 4.5, "Nombre del proyecto sobre el degradado verde"),
    ("cacao", "oro", 4.5, "Texto cacao sobre botones dorados"),
    ("cacao", "oro_claro", 4.5, "Texto cacao sobre dorado claro (hover)"),
    ("verde_bosque", "superficie", 4.5, "Nombre de cantón en tarjeta"),
    ("blanco", "mapa_a", 4.5, "Nombre de cantón en el mapa (dorado oscuro)"),
    ("blanco", "mapa_b", 4.5, "Nombre de cantón en el mapa (verde)"),
    ("blanco", "mapa_c", 4.5, "Nombre de cantón en el mapa (terracota)"),
    ("blanco", "mapa_d", 4.5, "Nombre de cantón en el mapa (marrón)"),
    ("oro_claro", "panel_mapa", 3.0, "Resalte del cantón seleccionado (gráfico, 3:1)"),
    ("aviso_texto", "aviso_fondo", 4.5, "Insignia «Contenido de ejemplo»"),
    ("revision_texto", "revision_fondo", 4.5, "Insignias de estado"),
    ("pie_texto", "pie_fondo", 4.5, "Texto del pie de página"),
    ("ilu_trazo", "ilu_fondo", 3.0, "Ilustración maíz (gráfico, mínimo 3:1)"),
    ("ilu_b_trazo", "ilu_b_fondo", 3.0, "Ilustración oliva (gráfico, mínimo 3:1)"),
    ("ilu_c_trazo", "ilu_c_fondo", 3.0, "Ilustración terracota (gráfico, mínimo 3:1)"),
    ("borde", "fondo", 3.0, "Borde de controles sobre fondo (mín. 3:1)"),
    ("borde", "superficie", 3.0, "Borde de controles sobre tarjeta (mín. 3:1)"),
    ("foco", "fondo", 3.0, "Anillo de foco sobre fondo (mín. 3:1)"),
    ("foco", "superficie", 3.0, "Anillo de foco sobre tarjeta (mín. 3:1)"),
    ("foco_pie", "pie_fondo", 3.0, "Anillo de foco sobre el pie (mín. 3:1)"),
    ("aviso_borde", "aviso_fondo", 3.0, "Borde del aviso (mín. 3:1)"),
]


def main():
    fallos = 0
    for nombre, paleta in (("PALETA ÚNICA", CLARO),):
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
