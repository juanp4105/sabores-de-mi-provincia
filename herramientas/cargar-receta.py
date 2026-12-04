"""Carga en data/recetas.json una receta entregada por la autora (archivo JSON con el mismo formato).

Uso:  python herramientas/cargar-receta.py ruta/receta.json            (muestra qué cambiaría)
      python herramientas/cargar-receta.py ruta/receta.json --aplicar   (guarda los cambios)

- Reemplaza solo los campos que vienen en el archivo; nombre, cantón, foto, etc. se conservan.
- Mantiene el nombre común de cada ingrediente (el que ya usan las demás recetas con la misma clave)
  y guarda la redacción de la autora en «detalle», que es lo que muestra la ficha. Así el recomendador
  reconoce el mismo ingrediente en todas las recetas y el verificador no marca nombres distintos.
- Conserva el formato del archivo (sangría de 2 espacios y saltos de línea de Windows).
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, "data", "recetas.json")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    nuevo = json.load(open(sys.argv[1], encoding="utf-8"))
    aplicar = "--aplicar" in sys.argv
    datos = json.load(open(RUTA, encoding="utf-8"))
    receta = next((r for r in datos["recetas"] if r["id"] == nuevo["id"]), None)
    if receta is None:
        print(f"No existe la receta «{nuevo['id']}» en recetas.json")
        return 1

    # Nombre común de cada clave en las OTRAS recetas
    comun = {}
    for r in datos["recetas"]:
        if r["id"] == receta["id"]:
            continue
        for i in r.get("ingredientes", []):
            comun.setdefault(i["clave"], i["nombre"])
    # Si la clave solo existe en esta receta, se conserva el nombre que ya tenía
    for i in receta.get("ingredientes", []):
        comun.setdefault(i["clave"], i["nombre"])

    for ing in nuevo.get("ingredientes", []):
        base = comun.get(ing["clave"])
        if base and base.get("es") != ing["nombre"].get("es"):
            ing["detalle"] = {"es": ing["nombre"]["es"], "en": ing["nombre"].get("en", "")}
            ing["nombre"] = dict(base)

    cambios = [k for k, v in nuevo.items() if k != "id" and receta.get(k) != v]
    print(f"Receta: {receta['nombre']['es']}")
    print("Campos que cambian:", ", ".join(cambios) if cambios else "ninguno")
    if "fuentes" in cambios:
        antes = {f["referencia_apa"] for f in receta.get("fuentes", [])}
        despues = {f["referencia_apa"] for f in nuevo["fuentes"]}
        for f in sorted(antes - despues):
            print("  fuente que se quita:", f[:110])
        for f in sorted(despues - antes):
            print("  fuente que se agrega:", f[:110])

    if aplicar:
        for k in cambios:
            receta[k] = nuevo[k]
        with open(RUTA, "w", encoding="utf-8", newline="\r\n") as f:
            f.write(json.dumps(datos, ensure_ascii=False, indent=2) + "\n")
        print("Guardado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
