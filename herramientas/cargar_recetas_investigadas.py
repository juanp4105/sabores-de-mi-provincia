# -*- coding: utf-8 -*-
"""Carga en data/recetas.json las recetas investigadas en la web (fichas_recetas_datos.py).

Uso:  python herramientas/cargar_recetas_investigadas.py
- Solo se cargan las recetas que tienen pasos publicados (19 de 20).
- Conserva nombre, cantón, tipo, ocasiones, imagen, portador y establecimientos.
- Estado: «en_revision»; contenido_ejemplo pasa a false (contenido con fuente, no inventado).
- Cada ingrediente lleva un nombre fijo por clave (para el recomendador) y un «detalle»
  con la descripción tal como la da la fuente.
"""
import json
import os
import sys
from urllib.parse import urlparse

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from fichas_recetas_datos import FUENTES, RECETAS  # noqa: E402

RUTA = os.path.join(os.path.dirname(AQUI), "data", "recetas.json")

NOMBRE_ES = {
    "aji": "ají", "alino": "aliño", "anis": "anís", "azucar": "azúcar", "mani": "maní",
    "maiz-amarillo": "maíz amarillo", "harina-de-maiz": "harina de maíz", "limon": "limón",
    "oregano": "orégano", "platano-maduro": "plátano maduro", "platano-verde": "plátano verde",
    "rabano": "rábano", "tallarin": "tallarín",
}
NOMBRE_EN = {
    "aceite": "oil", "achiote": "achiote", "agua": "water", "aguacate": "avocado", "aji": "hot pepper",
    "ajo": "garlic", "alino": "seasoning paste", "anis": "anise", "apio": "celery", "arroz": "rice",
    "azucar": "sugar", "caldo": "broth", "camote": "sweet potato", "carne-de-cerdo": "pork",
    "carne-de-chivo": "goat meat", "carne-de-res": "beef", "cebolla-blanca": "white onion",
    "cebolla-colorada": "red onion", "ceniza": "wood ash", "cerveza": "beer", "choclo": "fresh corn",
    "cilantro": "cilantro", "col": "cabbage", "comino": "cumin", "cuero-de-cerdo": "pork skin",
    "cuy": "guinea pig", "especias": "spices", "gallina-criolla": "free-range hen",
    "granos-tiernos": "fresh beans", "guineo-verde": "green banana", "harina-de-maiz": "toasted corn flour",
    "hoja-de-achira": "achira leaves", "hoja-de-choclo": "corn husks", "hoja-de-guineo": "banana leaves",
    "huevo": "egg", "leche": "milk", "lechuga": "lettuce", "limon": "lime", "maiz-amarillo": "yellow corn",
    "mani": "peanut", "manteca-de-cerdo": "pork lard", "mantequilla": "butter", "mote": "hominy",
    "naranja-agria": "sour orange", "oregano": "oregano", "papa": "potato", "perejil": "parsley",
    "pescado-seco": "dried fish", "pimienta": "pepper", "pimiento": "bell pepper",
    "platano-maduro": "ripe plantain", "platano-verde": "green plantain", "pollo": "chicken",
    "polvo-de-hornear": "baking powder", "quesillo": "quesillo (fresh cheese)", "queso-fresco": "fresh cheese",
    "rabano": "radish", "sal": "salt", "tallarin": "noodles", "tomate": "tomato",
    "tripa-de-cerdo": "pork casing", "yuca": "cassava", "zapallo": "squash",
}


def nombre_fijo(clave):
    return NOMBRE_ES.get(clave, clave.replace("-", " "))


def dominio(ref):
    url = ref.split(" ")[-1] if "http" in ref else ""
    return urlparse(url).netloc.replace("www.", "")


def ingrediente(i):
    es, en, cant, unidad, clave, sust = i
    fijo = nombre_fijo(clave)
    d = {"nombre": {"es": fijo, "en": NOMBRE_EN[clave]}, "cantidad": cant, "unidad": unidad, "clave": clave,
         "sustitutos": []}
    if es != fijo:
        d["detalle"] = {"es": es, "en": en}
    if sust:
        d["sustitutos"].append({"clave": "", "nombre": {"es": sust, "en": ""}, "nota": {"es": "", "en": ""}})
    return d


def main():
    with open(RUTA, encoding="utf-8") as f:
        datos = json.load(f)
    por_id = {r["id"]: r for r in RECETAS}
    cargadas = []
    for r in datos["recetas"]:
        inv = por_id.get(r["id"])
        if not inv or not inv["pasos"]:
            continue
        nuevas = [{"tipo": "web", "referencia_apa": FUENTES[k]} for k in inv["fuentes"]]
        doms = {dominio(f["referencia_apa"]) for f in nuevas}
        antiguas = [f for f in r.get("fuentes", [])
                    if f.get("referencia_apa") and dominio(f["referencia_apa"]) not in doms]
        r.update({
            "descripcion": {"es": inv["descripcion"], "en": ""},
            "historia": {"es": inv["historia"], "en": ""},
            "porciones": inv["porciones"],
            "tiempo_min": inv["tiempo_min"],
            "dificultad": inv["dificultad"],
            "ingredientes": [ingrediente(i) for i in inv["ingredientes"]],
            "pasos": [{"texto": {"es": t, "en": ""}, "temporizador_seg": s} for t, s in inv["pasos"]],
            "consejos": [{"es": c, "en": ""} for c in inv["consejos"]],
            "acompanamientos": {"es": inv["acompanamientos"], "en": ""},
            "alergenos": inv["alergenos"],
            "fuentes": nuevas + antiguas,
            "validacion": {"estado": "en_revision", "revisor": None, "rol": None, "fecha": None},
            "contenido_ejemplo": False,
            "traduccion_revisada": False,
        })
        cargadas.append(r["id"])
    datos["actualizado"] = "2026-12-04"
    datos["nota_investigacion"] = ("Desde el 04-dic-2026, 19 recetas tienen ingredientes y pasos tomados de fuentes "
                                   "publicadas (ver fuentes de cada receta). Siguen «en_revision» hasta su validación "
                                   "con portadores del saber.")
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Cargadas {len(cargadas)} recetas:", ", ".join(cargadas))


if __name__ == "__main__":
    main()
