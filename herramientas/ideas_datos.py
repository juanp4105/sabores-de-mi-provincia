"""Ideas para cocinar en casa: platos caseros ecuatorianos publicados en la web (7-dic-2026).

No son recetas del corpus lojano: alimentan el bloque «Otras ideas con lo que tiene en casa» del recomendador.
Cada ingrediente conserva el texto de la fuente y lleva una clave común con las 20 recetas, para que el
recomendador los reconozca. Los pasos están resumidos fielmente, sin añadir nada, y cada idea enlaza a su fuente.

Uso:  python herramientas/ideas_datos.py   -> escribe data/ideas.json y la lista para revisión de la autora
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Nombre común (es, en) de las claves nuevas; las demás se toman de data/recetas.json
CLAVES_NUEVAS = {
    "zanahoria": ("zanahoria", "carrot"), "fideo": ("fideo", "noodles"), "chorizo": ("chorizo", "chorizo"),
    "crema-de-leche": ("crema de leche", "cream"), "chicharron": ("chicharrón", "pork crackling"),
    "quinua": ("quinua", "quinoa"), "tocino": ("tocino", "bacon"), "harina-de-trigo": ("harina de trigo", "wheat flour"),
    "arroz-de-cebada": ("arroz de cebada", "barley grits"), "menudo-de-res": ("menudo de res", "beef tripe"),
    "salchicha": ("salchicha", "sausage"), "arveja": ("arveja", "peas"), "lenteja": ("lenteja", "lentils"),
    "salsa-de-soya": ("salsa de soya", "soy sauce"), "salsa-de-tomate": ("salsa de tomate", "ketchup"),
    "pepa-de-zambo": ("pepa de zambo", "squash seeds"), "coco": ("coco", "coconut"), "cangrejo": ("cangrejo", "crab"),
    "hierbas-de-monte": ("chillangua y chirarán", "chillangua and chirarán herbs"),
}

O = "Orígenes Ecuador"
IDEAS = [
 dict(id="seco-de-pollo", nombre=("Seco de pollo", "Chicken stew (seco de pollo)"),
  fuente=dict(autor="Johana Eudalia Flores Castillo", lugar="Loja", medio=O, url="https://origenesecuador.com/seco-de-pollo-2/",
              apa="Flores Castillo, J. E. (s. f.). Seco de pollo [Receta]. Orígenes Ecuador. https://origenesecuador.com/seco-de-pollo-2/"),
  ingredientes=[("pollo","2 lb de pollo"),("tomate","4 tomates"),("pimiento","2 pimientos verdes picados en cuadritos"),
   ("cebolla-colorada","1 cebolla colorada picada en cuadritos"),("ajo","3 dientes de ajo picados"),("cilantro","2 ramitas de culantro"),
   ("agua","½ litro de agua"),("manteca-de-cerdo","2 cucharadas de manteca de chancho"),("sal","1 cucharada de sal"),
   ("comino","1 cucharada de comino"),("achiote","1 cucharada de achiote")],
  pasos=["Hacer un refrito en una olla con manteca de chancho, ajo, cebolla, pimiento, sal y comino.",
   "Dorar las presas de pollo, retirarlas y reservar.","Agregar el agua, dejar hervir, incorporar las presas y revolver.",
   "Cocinar 30 minutos.","Agregar el culantro picado y cocinar a fuego alto 5 minutos."],
  acomp="Arroz, yuca o plátano cocido y ensalada."),
 dict(id="sopa-de-fideo", nombre=("Sopa de fideo con quesillo", "Noodle soup with quesillo"),
  fuente=dict(autor="María Herrera", lugar="Loja", medio=O, url="https://origenesecuador.com/caldo-de-gallina-criolla-17/",
              apa="Herrera, M. (s. f.). Sopa de fideo [Receta]. Orígenes Ecuador. https://origenesecuador.com/caldo-de-gallina-criolla-17/"),
  ingredientes=[("papa","1 lb de papa"),("fideo","½ libra de fideo"),("agua","2 litros de agua"),("cebolla-blanca","1 taza de cebolla picada"),
   ("cilantro","culantro picado"),("quesillo","½ de quesillo"),("leche","1 litro de leche"),("aceite","2 cucharadas de aceite"),
   ("comino","½ cucharada de comino"),("sal","1 cucharada de sal")],
  pasos=["Pelar la papa y cortarla en cuadros pequeños.","Sofreír la cebolla con aceite, sal y comino; agregar la papa y el agua, y cocinar 15 minutos.",
   "Freír el fideo en aceite hasta que se dore.","Agregar el fideo a la olla y cocinar 10 minutos más.",
   "Incorporar la leche y el quesillo y, al final, el culantro picado."], acomp=""),
 dict(id="sopa-de-pollo-criollo", nombre=("Sopa de pollo con fideo o arroz", "Chicken soup with noodles or rice"),
  fuente=dict(autor="Kerlly José Quimí y Keyra José Quimí", lugar="Comuna Sacachún (Santa Elena)", medio=O, url="https://origenesecuador.com/sopa-de-pollo-criollo/",
              apa="José Quimí, K. y José Quimí, K. (s. f.). Sopa de pollo criollo [Receta]. Orígenes Ecuador. https://origenesecuador.com/sopa-de-pollo-criollo/"),
  ingredientes=[("zanahoria","1 zanahoria"),("pollo","3 libras de pollo criollo"),("cebolla-colorada","1 cebolla colorada"),("pimiento","1 pimiento"),
   ("ajo","2 cabezas de ajo"),("papa","1 papa"),("platano-verde","1 verde"),("fideo","¼ de fideos o 1 taza de arroz"),("cilantro","1 ramita de hierbita"),
   ("agua","agua"),("sal","sal al gusto")],
  pasos=["Poner a hervir el agua; pelar la zanahoria, la papa y el verde.","Picar la zanahoria con la cebolla colorada y agregarlas al agua hirviendo con el pollo.",
   "Agregar el ajo, el verde picado y la papa; hervir unos 10 minutos.","Agregar el fideo o el arroz y, al final, la hierbita picada y sal al gusto."], acomp=""),
 dict(id="locro-de-papa", nombre=("Locro de papa", "Potato soup (locro de papa)"),
  fuente=dict(autor="Consuelo Almeida", lugar="Tambillo (Pichincha)", medio=O, url="https://origenesecuador.com/locro-de-papa-tambillo/",
              apa="Almeida, C. (s. f.). Locro de papa – Tambillo [Receta]. Orígenes Ecuador. https://origenesecuador.com/locro-de-papa-tambillo/"),
  ingredientes=[("papa","2 libras de papa"),("cebolla-blanca","1 cebolla blanca"),("cebolla-colorada","1 cebolla colorada"),("ajo","2 dientes de ajo"),
   ("comino","½ cucharada de comino"),("achiote","1 cucharada de achiote"),("manteca-de-cerdo","1 cucharadita de manteca de cerdo"),("agua","1 litro de agua"),
   ("leche","1 litro de leche"),("crema-de-leche","½ litro de crema de leche"),("mantequilla","1 cucharadita de mantequilla"),("sal","sal al gusto")],
  pasos=["Pelar las papas y cortarlas en cubitos; picar las cebollas.","Calentar el achiote, la mantequilla y la manteca y sofreír las cebollas, el ajo y el comino.",
   "Incorporar las papas y agua hasta el ras de la papa; hervir hasta que se ablanden.","Incorporar la leche, la sal y la crema de leche."],
  acomp="Aguacate, queso y ají."),
 dict(id="llapingachos", nombre=("Llapingachos (tortillas de papa)", "Potato patties (llapingachos)"),
  fuente=dict(autor="Fernando Rodríguez", lugar="Ambato (Tungurahua)", medio=O, url="https://origenesecuador.com/llapingachos/",
              apa="Rodríguez, F. (s. f.). Llapingachos [Receta]. Orígenes Ecuador. https://origenesecuador.com/llapingachos/"),
  ingredientes=[("papa","2 lb de papa"),("huevo","1 huevo"),("chorizo","5 chorizos"),("aguacate","1 aguacate"),("ajo","3 dientes de ajo"),
   ("lechuga","½ lechuga"),("cebolla-colorada","2 cebollas coloradas"),("tomate","2 tomates"),("cilantro","2 ramas de cilantro"),("limon","2 limones"),
   ("sal","1 cucharada de sal"),("pimienta","1 cucharada de pimienta")],
  pasos=["Pelar las papas y cocinarlas en agua con sal.","Hacer un puré, agregar el huevo, la sal y la pimienta hasta que no tenga grumos; formar tortillas y freírlas.",
   "Dorar el chorizo y freír los huevos.","Preparar una salsa de tomate, cebolla y cilantro, sazonada con sal y pimienta."],
  acomp="Chorizo, huevo frito, aguacate y lechuga."),
 dict(id="estofado-de-pollo", nombre=("Estofado de pollo", "Chicken stew (estofado)"),
  fuente=dict(autor="Cisne Beatriz de la Cruz Guandinango", lugar="Imbabura", medio=O, url="https://origenesecuador.com/estofado-de-pollo-de-campo/",
              apa="de la Cruz Guandinango, C. B. (s. f.). Estofado de pollo de campo [Receta]. Orígenes Ecuador. https://origenesecuador.com/estofado-de-pollo-de-campo/"),
  ingredientes=[("ajo","½ de ajo"),("cebolla-colorada","2 cebollas paiteñas"),("tomate","3 tomates riñón"),("pepa-de-zambo","¼ de pepa de zambo"),
   ("achiote","1 cucharada de achiote"),("pimienta","½ cucharada de pimienta molida"),("comino","½ de comino"),("limon","1 limón"),("pollo","1 lb de pollo criollo"),
   ("aceite","aceite")],
  pasos=["Refreír en aceite el achiote, el ajo, la cebolla, el tomate, el comino y la pimienta.","Cocinar el pollo cerca de 1 hora; luego freír las presas en aceite hasta dorarlas.",
   "Agregar el refrito, un poco de caldo y la pepa de zambo licuada; cocinar 3 minutos más.","Si se desea, agregar arveja, zanahoria amarilla picada y brócoli."], acomp=""),
 dict(id="patacones", nombre=("Patacones", "Fried green plantain (patacones)"),
  fuente=dict(autor="Rosa Elena Peralta", lugar="Loja", medio=O, url="https://origenesecuador.com/patacon/",
              apa="Peralta, R. E. (s. f.). Patacón [Receta]. Orígenes Ecuador. https://origenesecuador.com/patacon/"),
  ingredientes=[("platano-verde","2 plátanos verdes"),("sal","2 cucharadas de sal"),("alino","1 cucharada de aliño"),("aceite","1 taza de aceite")],
  pasos=["Pelar los plátanos y cortarlos en diagonal o rectos, 4 o 5 pedazos por plátano.","Remojarlos 5 minutos en agua fría con sal y aliño, y escurrir bien.",
   "Calentar el aceite a fuego alto, poner los plátanos y bajar a fuego medio."], acomp="Huevo frito y queso rallado."),
 dict(id="tigrillo", nombre=("Tigrillo", "Mashed plantain with egg and cheese (tigrillo)"),
  fuente=dict(autor="Marjorie Katherine Tigre Ponce", lugar="Cazaderos, Zapotillo (Loja)", medio=O, url="https://origenesecuador.com/tigrillo/",
              apa="Tigre Ponce, M. K. (s. f.). Tigrillo [Receta]. Orígenes Ecuador. https://origenesecuador.com/tigrillo/"),
  ingredientes=[("platano-verde","6 plátanos"),("huevo","4 huevos"),("queso-fresco","1 lb de queso"),("cebolla-colorada","1 cebolla colorada picada finamente"),
   ("cebolla-blanca","1 cebolla blanca picada finamente"),("ajo","1 cabeza de ajo picado"),("pimiento","1 pimiento picado"),("manteca-de-cerdo","2 cucharadas de manteca de cerdo"),
   ("achiote","2 cucharaditas de achiote"),("agua","6 tazas de agua"),("sal","1 cucharada de sal"),("comino","1 cucharada de comino, al gusto")],
  pasos=["Poner el agua y el verde en una olla y cocinar 30 minutos desde que empieza a hervir.","Sacar del fuego y aplastar el verde cocinado.",
   "En un sartén, poner la manteca, el achiote, la cebolla, el ajo y el pimiento; agregar los huevos y batir; añadir el verde majado con el queso amasado y volver a batir.",
   "Rectificar la sal y el comino. La cocción toma unos 20 minutos."], acomp=""),
 dict(id="bolon-de-verde", nombre=("Bolón de verde", "Green plantain dumpling (bolón)"),
  fuente=dict(autor="Jenny Guamán Durazno", lugar="Loja", medio=O, url="https://origenesecuador.com/bolon/",
              apa="Guamán Durazno, J. (s. f.). Bolón [Receta]. Orígenes Ecuador. https://origenesecuador.com/bolon/"),
  ingredientes=[("platano-verde","4 plátanos verdes"),("chicharron","½ de chicharrón"),("queso-fresco","½ libra de queso"),("mantequilla","1 cucharada de mantequilla"),
   ("aceite","2 cucharadas de aceite"),("sal","2 cucharadas de sal")],
  pasos=["Pelar el verde y cortarlo en cubos.","Freír los verdes cortados en un sartén.","Majar el verde frito con un mazo.","Añadir sal al gusto y la mantequilla.",
   "Agregar el chicharrón y el queso rallado y amasar hasta mezclar bien.","Formar los bolones con las manos."], acomp=""),
 dict(id="sopa-de-quinua", nombre=("Sopa de quinua", "Quinoa soup"),
  fuente=dict(autor="Rosa Morocho", lugar="Nabón (Azuay)", medio=O, url="https://origenesecuador.com/sopa-de-quinua-nabon/",
              apa="Morocho, R. (s. f.). Sopa de quinua – Nabón [Receta]. Orígenes Ecuador. https://origenesecuador.com/sopa-de-quinua-nabon/"),
  ingredientes=[("quinua","1 libra de quinua"),("agua","8 tazas de agua"),("papa","½ libra de papas"),("carne-de-cerdo","1 libra de cerdo"),
   ("manteca-de-cerdo","1 cucharada de manteca"),("cebolla-blanca","1 cebolla blanca"),("ajo","½ cucharada de ajo molido"),("sal","sal al gusto"),("comino","1 cucharada de comino")],
  pasos=["Remojar la quinua 1 hora, escurrirla y quitar las impurezas.","Cocinar en una olla el agua, la quinua y la carne 20 minutos o hasta que la quinua esté blanda.",
   "Saltear la cebolla y el ajo en la manteca y sazonar con sal y comino.","Agregar el refrito y las papas al caldo y cocinar hasta que las papas estén suaves."], acomp=""),
 dict(id="crema-de-zapallo", nombre=("Crema de zapallo", "Squash cream soup"),
  fuente=dict(autor="María Soledad Navas", lugar="", medio=O, url="https://origenesecuador.com/crema-de-zapallo/",
              apa="Navas, M. S. (s. f.). Crema de zapallo [Receta]. Orígenes Ecuador. https://origenesecuador.com/crema-de-zapallo/"),
  ingredientes=[("zapallo","500 g de zapallo"),("tocino","2 lonjas de tocineta ahumada"),("quesillo","200 g de quesillo fresco"),("cebolla-blanca","1 ramita de cebolla blanca larga"),
   ("mantequilla","1 cucharada de mantequilla"),("harina-de-trigo","1 cucharada de harina de trigo"),("leche","1 taza de leche"),("crema-de-leche","2 cucharadas de nata de leche"),
   ("sal","1 cucharadita de sal"),("ajo","1 cucharadita de ajo en polvo"),("pimienta","pimienta al gusto")],
  pasos=["Cortar el zapallo en cuadrados grandes, cocinarlo 10 minutos hasta que esté suave y dejar enfriar.",
   "Licuarlo con la leche, la cebolla, la nata y el ajo en polvo, y ponerlo en la olla.","Sofreír la tocineta en cuadritos en un sartén y reservarla para decorar.",
   "En el mismo sartén, unir la mantequilla y la harina e ir agregando leche hasta espesar; pasar a la olla y sazonar con sal y pimienta.",
   "Hervir 10 minutos y servir con la tocineta y el quesillo en cubitos."], acomp=""),
 dict(id="sopa-de-arroz-de-cebada", nombre=("Sopa de arroz de cebada", "Barley soup"),
  fuente=dict(autor="José Luis Sisalima", lugar="El Cisne, Loja", medio=O, url="https://origenesecuador.com/sopa-de-arroz-de-cebada/",
              apa="Sisalima, J. L. (s. f.). Sopa de arroz de cebada [Receta]. Orígenes Ecuador. https://origenesecuador.com/sopa-de-arroz-de-cebada/"),
  ingredientes=[("arroz-de-cebada","1 lb de arroz de cebada"),("papa","3 papas picadas en cubos"),("carne-de-cerdo","½ taza de carne de cerdo o res picada en cubos"),
   ("caldo","2 cubos de caldo de costilla"),("cebolla-blanca","1 cebolla blanca"),("sal","1 cucharada de sal"),("comino","1 cucharada de comino"),("agua","2 litros de agua"),
   ("alino","1 cucharada de aliño")],
  pasos=["Remojar el arroz de cebada unas 2 horas.","Poner el agua en una olla y, antes de que hierva, agregar la carne, la cebolla y la sal.",
   "Cuando la carne esté cocida, agregar las papas, los cubos de caldo, el aliño y el arroz de cebada.","Cocinar 20 minutos."], acomp=""),
 dict(id="guatita", nombre=("Guatita (guata)", "Tripe in peanut sauce (guatita)"),
  fuente=dict(autor="Andrea Fanny Herrera Granda", lugar="Loja", medio=O, url="https://origenesecuador.com/guata/",
              apa="Herrera Granda, A. F. (s. f.). Guata [Receta]. Orígenes Ecuador. https://origenesecuador.com/guata/"),
  ingredientes=[("menudo-de-res","2 lb de menudo de res"),("mani","½ lb de maní"),("leche","2 tazas de leche"),("cebolla-colorada","1 taza de cebolla colorada picada"),
   ("cebolla-blanca","2 tazas de cebolla blanca picada"),("pimiento","½ pimiento rojo o verde, picado"),("manteca-de-cerdo","2 cucharadas de manteca de chancho"),
   ("ajo","4 dientes de ajo picaditos"),("achiote","2 cucharadas de achiote"),("comino","1 cucharada de comino"),("oregano","1 cucharada de orégano seco"),
   ("papa","4 papas blancas peladas y en cubitos"),("sal","1 cucharada de sal"),("cilantro","2 ramitas de culantro"),("agua","10 tazas de agua")],
  pasos=["Cocinar el menudo en olla de presión con las 10 tazas de agua, la rama de cebolla, el pimiento, el ajo y la sal, 30 minutos.",
   "Picar el menudo en cuadros pequeños y licuar el maní con 2 tazas de agua.","Preparar un refrito con manteca, achiote, comino, sal, orégano, cebolla, pimiento y ajo.",
   "Añadir el menudo y el refrito a la olla y cocinar 5 minutos; luego agregar la papa.",
   "Incorporar el agua de cocción del menudo y el maní licuado; cocinar 30 minutos más y terminar con culantro picado."],
  acomp="Arroz, aguacate y ensalada."),
 dict(id="seco-de-carne", nombre=("Seco de carne", "Beef stew (seco de carne)"),
  fuente=dict(autor="Esmeralda Ortega Rodríguez", lugar="Loja", medio=O, url="https://origenesecuador.com/seco-de-carne/",
              apa="Ortega Rodríguez, E. (s. f.). Seco de carne de res [Receta]. Orígenes Ecuador. https://origenesecuador.com/seco-de-carne/"),
  ingredientes=[("carne-de-res","1 lb de carne de res"),("cebolla-colorada","1 cebolla picada en cuadritos"),("pimiento","1 pimiento picado en cuadros"),
   ("ajo","1 cucharada de pasta de ajo"),("agua","2 tazas de agua"),("manteca-de-cerdo","2 cucharadas de manteca de chancho"),("tomate","2 tomates picados"),
   ("alino","2 cucharadas de aliño"),("perejil","3 ramitas de perejil picado"),("cilantro","3 ramitas de culantro picado"),("sal","2 cucharadas de sal"),
   ("comino","1 cucharada de comino"),("achiote","1 cucharada de achiote")],
  pasos=["Calentar la manteca con el achiote y sellar la carne poco a poco hasta dorarla.","Agregar la cebolla, el pimiento, el ajo, el comino y la sal; cocinar a fuego lento 10 minutos.",
   "Añadir las 2 tazas de agua caliente y cocinar 20 minutos.","Agregar el perejil y el culantro picados."],
  acomp="Arroz, yuca o plátano cocido y ensalada."),
 dict(id="arroz-relleno", nombre=("Arroz relleno", "Mixed rice with chicken and sausage"),
  fuente=dict(autor="Mónica Buri", lugar="Chuquiribamba, Loja", medio=O, url="https://origenesecuador.com/arroz-relleno/",
              apa="Buri, M. (s. f.). Arroz relleno [Receta]. Orígenes Ecuador. https://origenesecuador.com/arroz-relleno/"),
  ingredientes=[("arroz","2 tazas de arroz"),("manteca-de-cerdo","1 cucharada de manteca de chancho"),("aceite","½ taza de aceite"),("cebolla-blanca","½ cebolla blanca picada"),
   ("cilantro","1 cucharada de culantro picado"),("pimiento","1 pimiento rojo y 1 verde, picados en cubos"),("salchicha","½ libra de salchicha picada en cubos"),
   ("pollo","½ libra de carne de pollo desmenuzada"),("arveja","1 taza de arvejas tiernas"),("agua","4 tazas de agua"),("platano-maduro","2 plátanos fritos"),("sal","sal al gusto")],
  pasos=["Lavar el arroz y dejarlo secar al ambiente.","Sofreír el arroz y la cebolla en aceite; agregar los pimientos.",
   "Dorar la carne en otro sartén y añadirla; agregar la salchicha.","Cuando esté dorada, incorporar 3 tazas de agua hirviendo, las arvejas y sal; tapar y cocinar a fuego lento hasta que se consuma el líquido.",
   "Mezclar suavemente, agregar otra taza de agua caliente y cocinar tapado hasta que el arroz esté cocido."],
  acomp="Plátanos fritos, mayonesa y salsa de tomate."),
 dict(id="encocado-de-cangrejo", nombre=("Encocado de cangrejo", "Crab in coconut sauce"),
  fuente=dict(autor="", lugar="Vuelta Larga, Río Verde (Esmeraldas)", medio=O, url="https://origenesecuador.com/encocado/",
              apa="Orígenes Ecuador. (s. f.). Encocado [Receta]. https://origenesecuador.com/encocado/"),
  ingredientes=[("cangrejo","1 cangrejo"),("coco","1 coco maduro"),("platano-maduro","1 plátano maduro"),("cebolla-blanca","1 cebolla blanca"),
   ("cebolla-colorada","1 cebolla colorada"),("ajo","2 dientes de ajo"),("hierbas-de-monte","hojas de chillangua y chirarán"),("sal","sal al gusto")],
  pasos=["Limpiar y lavar bien el cangrejo con agua caliente y ponerlo a cocinar.","Sacar la leche del coco rallado y exprimido (o licuado y cernido).",
   "Licuar las cebollas, el ajo, la chillangua y el chirarán para el aliño.","Cocinar el cangrejo con el maduro en rodajas, el aliño, sal y el agua de coco 5 minutos; añadir la leche de coco y cocinar 3 minutos más."],
  acomp="Arroz con patacones."),
 dict(id="tallarin-con-pollo", nombre=("Tallarín con pollo", "Noodles with chicken"),
  fuente=dict(autor="Jenny Martínez", lugar="", medio="El Comercio", url="https://www.elcomercio.com/sabores/tallarin-con-pollo-ecuatoriano-delicia-para-tu-mesa/",
              apa="Martínez, J. (2024). Tallarín con pollo, una delicia para tu mesa. El Comercio. https://www.elcomercio.com/sabores/tallarin-con-pollo-ecuatoriano-delicia-para-tu-mesa/"),
  ingredientes=[("pollo","500 g de pechuga de pollo en tiras"),("ajo","3 dientes de ajo picados"),("cebolla-colorada","1 cebolla picada"),("pimiento","1 pimiento rojo en tiras"),
   ("tomate","2 tomates pelados y picados"),("salsa-de-soya","¼ taza de salsa de soya"),("salsa-de-tomate","¼ taza de salsa de tomate"),("comino","1 cucharadita de comino"),
   ("sal","sal y pimienta al gusto"),("aceite","aceite vegetal"),("tallarin","400 g de tallarines"),("cilantro","perejil o cilantro picado")],
  pasos=["Cocinar los tallarines en agua con sal (8 a 10 minutos), escurrir y reservar.","Sofreír el ajo y la cebolla en aceite hasta que la cebolla esté transparente.",
   "Añadir el pollo y dorarlo; incorporar el pimiento y los tomates.","Agregar la salsa de soya, la salsa de tomate, el comino, sal y pimienta; cocinar 10 a 15 minutos.",
   "Mezclar con los tallarines, cocinar 5 minutos a fuego bajo y servir con perejil o cilantro."], acomp=""),
 dict(id="menestra-de-lenteja", nombre=("Menestra de lenteja", "Lentil stew (menestra)"),
  fuente=dict(autor="Gabriela Yánez A.", lugar="", medio="El Diario", url="https://www.eldiario.ec/gastronomia/el-paso-a-paso-para-que-la-menestra-de-lenteja-quede-en-su-punto-11042026/",
              apa="Yánez, G. (2026, 11 de abril). El paso a paso para que la menestra de lenteja quede en su punto. El Diario. https://www.eldiario.ec/gastronomia/el-paso-a-paso-para-que-la-menestra-de-lenteja-quede-en-su-punto-11042026/"),
  ingredientes=[("lenteja","250 g de lenteja seca"),("cebolla-colorada","1 cebolla colorada"),("pimiento","1 pimiento verde"),("ajo","2 dientes de ajo"),
   ("achiote","1 cucharada de achiote"),("comino","comino"),("sal","sal"),("cilantro","cilantro fresco"),("agua","1 litro de agua")],
  pasos=["Lavar la lenteja y cocinarla en un litro de agua a fuego medio, 30 a 45 minutos, sin sal al inicio.",
   "Sofreír en achiote la cebolla, el pimiento y el ajo picados finos, con comino.","Cuando la lenteja esté blanda, añadir el refrito y la sal y hervir 10 minutos más.",
   "Agregar el cilantro picado antes de apagar el fuego."], acomp="Arroz blanco, carne asada y patacones o maduro frito."),
 dict(id="arroz-moro", nombre=("Arroz moro de lenteja", "Rice with lentils (arroz moro)"),
  fuente=dict(autor="Jenny Martínez", lugar="", medio="El Comercio", url="https://www.elcomercio.com/sabores/prepara-delicioso-arroz-moro-ecuatoriano-receta-facil/",
              apa="Martínez, J. (2026). Prepara un delicioso arroz moro ecuatoriano con esta receta fácil. El Comercio. https://www.elcomercio.com/sabores/prepara-delicioso-arroz-moro-ecuatoriano-receta-facil/"),
  ingredientes=[("arroz","2 tazas de arroz"),("lenteja","1 taza de lentejas"),("cebolla-colorada","1 cebolla paiteña picada fina"),("ajo","3 dientes de ajo picados"),
   ("pimiento","1 pimiento verde picado"),("achiote","2 cucharadas de aceite con achiote"),("comino","1 cucharadita de comino"),("oregano","½ cucharadita de orégano seco"),
   ("agua","4 tazas de agua o caldo"),("cilantro","2 cucharadas de cilantro picado"),("sal","sal y pimienta al gusto")],
  pasos=["Cocinar las lentejas hasta que estén suaves pero firmes; escurrir y guardar parte del líquido.","Sofreír la cebolla, el ajo y el pimiento en el aceite con achiote 5 minutos; añadir comino, orégano, sal y pimienta.",
   "Agregar el arroz lavado y sofreírlo 2 minutos.","Verter el agua o caldo; al hervir, incorporar las lentejas.",
   "Tapar y cocinar hasta que se reduzca el líquido; bajar al mínimo y cocinar 15 a 18 minutos. Reposar 5 minutos."],
  acomp="Huevo frito, carne asada, maduro frito o ensalada."),
 dict(id="aguado-de-pollo", nombre=("Aguado de pollo", "Chicken and rice soup (aguado)"),
  fuente=dict(autor="Gabriela Yánez A.", lugar="", medio="El Diario", url="https://www.eldiario.ec/gastronomia/como-preparar-un-aguado-de-pollo-ecuatoriano-ingredientes-y-receta-facil-16062026/",
              apa="Yánez, G. (2026, 16 de junio). Cómo preparar un aguado de pollo ecuatoriano: ingredientes y receta fácil. El Diario. https://www.eldiario.ec/gastronomia/como-preparar-un-aguado-de-pollo-ecuatoriano-ingredientes-y-receta-facil-16062026/"),
  ingredientes=[("pollo","1 kilogramo de pollo"),("arroz","200 g de arroz blanco"),("cebolla-colorada","1 cebolla colorada grande"),("pimiento","1 pimiento verde"),
   ("ajo","2 dientes de ajo picados"),("zanahoria","1 zanahoria mediana en cubitos"),("arveja","100 g de arvejas tiernas"),("papa","2 papas medianas en cubos"),
   ("achiote","1 cucharada de achiote en aceite"),("agua","1,5 litros de agua"),("sal","sal, comino y pimienta al gusto"),("cilantro","1 atado de cilantro picado")],
  pasos=["Sofreír en achiote la cebolla, el pimiento y el ajo picados 5 minutos, con sal, comino y pimienta.","Sellar las presas de pollo 3 minutos.",
   "Añadir el agua hirviendo y el arroz lavado; cocinar a fuego medio-bajo 20 minutos.","Agregar la zanahoria, las arvejas y las papas y cocinar 15 minutos más.",
   "Rectificar la sal, espolvorear el cilantro y servir caliente."], acomp=""),
]

# Observaciones para la revisión de la autora
NOTAS = {
    "encocado-de-cangrejo": "Ingredientes poco comunes en casa (cangrejo, coco, chillangua). Sugerencia: no incluirlo.",
    "menestra-de-lenteja": "El Diario indica que el artículo se redactó con apoyo de IA. Sugerencia: no incluirlo o buscar otra fuente.",
    "aguado-de-pollo": "El Diario indica que el artículo se redactó con apoyo de IA. Sugerencia: no incluirlo o buscar otra fuente.",
    "llapingachos": "La fuente menciona salsa de maní en los pasos, pero no la incluye en los ingredientes.",
    "arroz-relleno": "La fuente menciona perejil y mantequilla en los pasos, pero no en los ingredientes; aquí no se incluyen.",
}


def construir():
    recetas = json.load(open(os.path.join(RAIZ, "data", "recetas.json"), encoding="utf-8"))["recetas"]
    nombres = {}
    for r in recetas:
        for i in r.get("ingredientes", []):
            nombres.setdefault(i["clave"], i["nombre"])
    for k, (es, en) in CLAVES_NUEVAS.items():
        nombres.setdefault(k, {"es": es, "en": en})
    salida = []
    for idea in IDEAS:
        faltan = [c for c, _ in idea["ingredientes"] if c not in nombres]
        assert not faltan, (idea["id"], faltan)
        salida.append({
            "id": idea["id"],
            "nombre": {"es": idea["nombre"][0], "en": idea["nombre"][1]},
            "ingredientes": [{"clave": c, "nombre": nombres[c], "texto": {"es": t, "en": ""}} for c, t in idea["ingredientes"]],
            "pasos": [{"es": p, "en": ""} for p in idea["pasos"]],
            "acompanamientos": {"es": idea["acomp"], "en": ""},
            "fuente": idea["fuente"],
        })
    return salida


def escribir(ideas, incluir=None):
    if incluir is not None:
        ideas = [i for i in ideas if i["id"] in incluir]
    ruta = os.path.join(RAIZ, "data", "ideas.json")
    with open(ruta, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(json.dumps({"version": 1, "ideas": ideas}, ensure_ascii=False, indent=2) + "\n")
    return ruta


def lista_revision(ideas):
    lineas = ["# Ideas para cocinar en casa — lista para revisión", "",
              "Platos caseros ecuatorianos encontrados en la web para el bloque «Otras ideas con lo que tiene en casa» del recomendador.",
              "Están separados de las 20 recetas tradicionales de Loja. Marque cuáles se publican.", ""]
    for n, i in enumerate(ideas, 1):
        f = i["fuente"]
        quien = ", ".join(x for x in (f["autor"], f["lugar"]) if x)
        lineas += [f"## {n}. {i['nombre']['es']}", f"- **Fuente:** {f['apa']}"]
        if quien:
            lineas.append(f"- **Compartida por:** {quien}")
        lineas.append("- **Ingredientes:** " + "; ".join(x["texto"]["es"] for x in i["ingredientes"]))
        lineas.append(f"- **Pasos:** {len(i['pasos'])}" + (f" · **Se acompaña con:** {i['acompanamientos']['es']}" if i["acompanamientos"]["es"] else ""))
        if i["id"] in NOTAS:
            lineas.append(f"- **Observación:** {NOTAS[i['id']]}")
        lineas.append("")
    return "\n".join(lineas)


if __name__ == "__main__":
    ideas = construir()
    destino = os.path.join(RAIZ, "documentos titulacion", "ideas-para-cocinar-en-casa.md")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(lista_revision(ideas))
    print(f"{len(ideas)} ideas · lista para revisión: {destino}")
