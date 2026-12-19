# Bitácora del proyecto «Sabores de mi provincia»

Registro de sesiones de trabajo con Claude Code. Sirve como declaración del uso de inteligencia artificial que exige la guía didáctica del módulo de titulación: muestra qué hizo la herramienta y qué decidió el autor.

## Estado actual
- **Etapa:** 0 terminada. Etapa 1 con primer diseño construido y verificado, **pendiente de revisión y aprobación de la persona responsable**.
- **Próxima tarea:** Etapa 2 (21–27 nov): ficha de receta, modo cocina, buscador y filtros. Empezar solo después de aprobar el diseño de la etapa 1.
- **Pendientes de la persona:**
  1. Ver el sitio y responder las 5 preguntas de diseño (ver abajo).
  2. Carril de contenido: contactar validadores y portadores; preparar el consentimiento; primeras entrevistas. Meta del 27 de noviembre: **10 recetas completas** entregadas.
  3. Decidir dónde vivirá la carpeta del proyecto (ver «Observaciones técnicas»).
  4. Compartir el cronograma oficial del tutor.

---

## Sesión 2026-11-10

**Lo que pidió el autor**
- Terminar la etapa 0 y avanzar la etapa 1 hasta tener un primer diseño visible en teléfono y computadora.
- Explicar todo en lenguaje sencillo; no cambiar las decisiones de la skill sin consultar; no inventar recetas; avisar «Contenido de ejemplo»; pedir confirmación antes de borrar o publicar (hoy no se publica).

**Lo que hizo Claude Code**
- *Etapa 0:* revisó la carpeta (vacía; faltaban Git y Node), creó la estructura de `references/arquitectura-y-datos.md`, copió la skill a `.claude/skills/` y los datos semilla a `data/`, creó `README.md`, esta bitácora y `.gitignore`, e inició el control de versiones.
- *Etapa 1:* paleta y tipografía de `references/diseno-y-accesibilidad.md` como tokens CSS (con modo oscuro); cabecera con nombre y subtítulo, navegación, pie y selector ES/EN; portada (propuesta de valor, acceso por cantón, recomendador «Próximamente», 4 recetas destacadas); catálogo de las 20 recetas agrupadas por los 16 cantones con insignias «En revisión», «Contenido de ejemplo» e «Imagen provisional»; ilustraciones sencillas en lugar de fotos; páginas «Próximamente» para Recomendador y Acerca (para que ningún enlace quede roto). Textos de interfaz en `data/i18n/es.json` y `en.json`; las traducciones al inglés las redactó Claude Code y **no están revisadas por la persona**.
- *Herramientas propias:* `herramientas/servidor.py` (ver el sitio), `verificar-datos.py` (esquema de los datos), `contraste.py` (contrastes de la paleta), `auditoria-contraste.js` y `auditoria-estructura.js` (revisiones sobre la página abierta).
- No inventó ninguna receta: las 20 recetas son la semilla de la skill, sin ingredientes, cantidades, pasos ni historia, todas marcadas `contenido_ejemplo: true`.

**Decisiones del autor**
- Instalar Git en el computador (aceptado). Nada más fue decidido todavía: el resto de las decisiones de diseño espera su opinión.

**Decisiones de Claude Code que la persona debe conocer (reversibles)**
- La verificación de datos se escribió en **Python** (no en Node como pedía la skill) porque Node no está instalado.
- Las **recetas destacadas** de la portada (repe lojano, humitas de maíz, yuca con salsa de maní, cuy asado con papas) están fijadas en `assets/js/portada.js`, no en los datos, para no cambiar el esquema de `recetas.json`.
- Las tarjetas **aún no son enlaces**: la ficha de receta es de la etapa 2.
- Se quitó el desplazamiento suave de la página (movimiento innecesario y dificultaba comprobar el foco).
- Identidad de Git del repositorio: marcador local `autor@sabores.local`, para no exponer ningún correo; se puede cambiar antes de publicar.

**Verificación realizada** (detalle en `evidencias/accesibilidad/etapa1-verificacion.md`)
- Portada y catálogo revisados a 360 px y a 1280 px (capturas en `evidencias/capturas/`), en modo claro y oscuro.
- Contraste de cada texto renderizado: 0 fallos en las 4 páginas, claro y oscuro (mínimo 5.18:1 en claro y 7:1 en oscuro). Paleta: `contraste.py` sin fallos.
- Estructura: un solo h1, títulos sin saltos, zonas completas, sin enlaces rotos, sin desborde a 320 px. Objetivos táctiles ≥ 24 px.
- Teclado: orden lógico, sin trampas, foco visible y nunca tapado. Selector de idioma, salto al contenido y enlace directo a un cantón funcionan.
- Problemas hallados y corregidos: foco azul invisible en el pie; texto claro sobre maíz en modo oscuro; desplazamiento suave; catálogo demasiado largo en computadora; cuarta destacada sola; letra de la insignia «Próximamente».
- **Sin hacer todavía:** Lighthouse, axe/WAVE, lector de pantalla (NVDA/TalkBack), teléfono real, zoom 200 %. Corresponden a la etapa 4; no se afirma que el sitio ya cumpla WCAG 2.2 AA en su totalidad.

**Observaciones técnicas**
- La carpeta actual está dentro de una ruta muy larga (carpeta temporal de la aplicación). Windows limita las rutas a 260 caracteres; se activó `core.longpaths` en Git para este repositorio. Conviene mover el proyecto a una ruta corta (por ejemplo `C:\proyectos\sabores-de-mi-provincia`) antes de seguir y antes de publicar.
- Las tipografías se cargan desde Google Fonts: sin internet se ven letras de reemplazo.
- El panel del navegador integrado fallaba al capturar con la ventana oculta; las capturas se hicieron con Microsoft Edge sin ventana.

**Guardado (commit)**
- Punto 1: «Etapa 0: estructura, skill, datos semilla, README y bitácora»
- Punto 2: «Etapa 1: primer diseño (portada, catálogo por cantón, idioma, accesibilidad)»

**Publicación (adelantada por decisión de la persona)**
- El proyecto se trasladó a una carpeta de Google Drive y se subió a https://github.com/juanp4105/sabores-de-mi-provincia (repositorio público).
- GitHub Pages activado desde `main`, carpeta raíz. Dirección: https://juanp4105.github.io/sabores-de-mi-provincia/
- Comprobado en línea: portada y catálogo cargan (20 recetas, 16 cantones). Todo sigue marcado «Contenido de ejemplo».
- Nota: la guía pedía publicar tras la auditoría de la etapa 4; aquí se publica antes para poder revisar el diseño en vivo. No hay recetas reales ni datos personales en el sitio.

**Pendiente para la próxima sesión**
- Recoger las respuestas de la persona sobre el diseño y aplicarlas.
- Mover el proyecto a una ruta corta (con confirmación).
- Cuando la persona apruebe la etapa 1: iniciar la etapa 2.

---

## Sesión 2026-11-11

**Lo que pidió el autor**
- Cambiar el plato típico de Gonzanamá a «Sango con huevo frito» y el de Espíndola a «Yuca cuadrada».
- Colocar las fotos de Loja (5) y de otros cantones: chanfaina (Celica), yuca cuadrada (Espíndola), sango con huevo frito (Gonzanamá), molloco (Chaguarpamba), madre olla (Calvas) y cecina (Catamayo).
- Quitar la insignia «Imagen provisional» en las recetas con foto.
- Preparar una presentación y una rúbrica de calificación para el focus group (archivos locales: no se publican).

**Lo que hizo Claude Code**
- Renombró las dos recetas (ids `sango-con-huevo-frito` y `yuca-cuadrada`), con nombre en inglés propuesto y sin revisar.
- Copió 11 fotos a `assets/img/recetas/` con texto alternativo en español e inglés, y las conectó a los datos.
- Publicó el proyecto en GitHub Pages y registró su dirección en el README (sesión anterior).

**Decisiones del autor**
- Los dos platos nuevos reemplazan a «Arveja con guineo» y «Achiras con queso».
- Las recetas con foto no llevan la insignia «Imagen provisional» (9 recetas siguen con ilustración y esa insignia).

**Pendientes**
- **Fuentes:** las fuentes anteriores respaldaban los platos reemplazados, por lo que Sango con huevo frito y Yuca cuadrada quedaron como «fuente por confirmar». Necesitan una fuente real.
- **Fotos:** falta registrar el origen, el autor y la licencia de las 11 imágenes. Antes de usarlas como fotos reales de la receta, confirmar si son fotografías o imágenes generadas con IA, y declararlo.
- **Clasificación:** el tipo y la ocasión de los dos platos nuevos (desayuno y plato fuerte) son propuestas por confirmar con los validadores.
- La semilla original dentro de `.claude/skills/` aún lista los platos anteriores; la fuente vigente es `data/recetas.json`.

**Mapa clicable de la provincia (misma sesión)**
- *Lo que pidió el autor:* incluir el mapa de la provincia de Loja con los cantones clicables, para entrar al plato típico de cada uno.
- *Decisión del autor:* usar los límites reales de OpenStreetMap (en lugar de un dibujo esquemático o de calcar una imagen).
- *Lo que hizo Claude Code:* descargó una sola vez los contornos de los 16 cantones desde OpenStreetMap (Nominatim y Overpass, 67 KB, sin datos personales), los simplificó y los guardó en `data/cantones-mapa.json` (30 KB). El mapa se dibuja en SVG, sin librerías, en la portada y en el catálogo, junto a la lista de cantones (el mapa nunca es la única vía). Cada cantón es un enlace con el nombre del plato; el clic lleva a su tarjeta en el catálogo.
- *Verificación:* los 16 enlaces apuntan al plato correcto; el clic enfoca el título del cantón; funciona en español e inglés; contraste de las letras del mapa ≥ 9:1 en claro y oscuro; auditorías de estructura y contraste sin fallos.
- *Pendientes:* la ficha completa de receta (etapa 2), a la que enlazará el mapa cuando exista. Los cantones pequeños (Olmedo, Chaguarpamba) son difíciles de tocar en un teléfono; la lista de cantones es la alternativa. Se cita «© colaboradores de OpenStreetMap» (licencia ODbL) bajo el mapa.


### 2026-11-11 (cambios del día, parte 2)
- Paltas: el plato típico pasa a ser **Yuca con salsa de maní** (antes «Miel con quesillo»); fuente por confirmar. La portada la destaca en lugar de la miel.
- Se quitó de las tarjetas la etiqueta de tipo de plato (desayuno, plato fuerte, postre, entrada, bebida, sopa). El dato sigue en 
ecetas.json para el recomendador de la etapa 3.
- Se subieron 9 fotos más (yuca con salsa de maní, tamal de guineo, ceviche de carne, humitas, longaniza, cuy, seco de gallina, chivo al hueco, hornado): 20 de 20 recetas ya tienen foto. **Pendiente:** declarar autor/origen/licencia de las fotos y confirmar con validadores las recetas.


- Loja: se cambió la **Horchata lojana** por **Guineos fritos con huevo** (desayuno; fuente por confirmar). Se retiró la foto de la horchata.


- Página **Acerca del proyecto**: ahora explica el propósito y el vínculo con el trabajo de titulación (modelo de negocio ↔ prototipo como instrumento de validación), en español e inglés. Metodología, fuentes, validación, licencia y uso de IA siguen pendientes de detallar.

- Pie de página: ahora dice solo «Sabores de mi provincia / Prototipo académico de la Maestría en Gestión Empresarial (EDES, UTPL) / Licencia: CC BY-NC-SA 4.0 / Elaborado por Vilma Ordoñez / 2026» (se retiraron los avisos de contenido de ejemplo y de uso de IA del pie; el uso de IA se explicará en «Acerca»).

- Encabezado: el logo ahora es la silueta de la provincia de Loja (assets/img/silueta-loja.svg, generada con los contornos de OpenStreetMap del mapa; cambia de color en modo oscuro). El icono de pestaña sigue siendo el anterior.


### 2026-11-19 (informe del grupo focal y versión mejorada)
- *Lo que pidió la autora:* informe de validación (grupo focal de 7 personas) y mejoras al prototipo según sus comentarios.
- *Lo que hizo Claude Code:* filtro por cantón en el catálogo (sección propia), ficha de receta (`receta.html`) con ingredientes/medidas, pasos, fuente y estado, sección «Dónde probar este plato» (establecimientos ficticios rotulados) y opiniones por receta guardadas solo en el dispositivo; capturas en `evidencias/capturas/informe-v2/`; informe en `informe/`.
- *Pendientes:* ingredientes, medidas y pasos reales (requieren validación con portadores del saber); direcciones reales de locales con autorización escrita; opiniones en un servicio compartido. Sin confirmar con la autora: nota global «80» (P7) y hoja sin nota global (P5) excluidas del promedio global.

### 2026-12-04 (revisión y publicación de la versión del 19-nov)
- Se probó en local: filtro por cantón, ficha de receta, «Dónde probar este plato», opiniones en el dispositivo, inglés y teléfono (360 px); auditorías de estructura y contraste sin fallos.
- Correcciones: el foco del teclado ya no se pierde al elegir un cantón en el filtro (va al título del cantón o al botón «Todos»); la ficha ya no muestra una fuente vacía cuando está «por confirmar».
- Publicado en GitHub Pages. El informe de validación (PDF), `informe/` y las capturas de la V2 quedan solo en local.

### 2026-12-04 (investigación web de las 20 recetas)
- *Lo que pidió la autora:* buscar en la web cada receta y armar un documento por receta con ingredientes, pasos, preparación y lo necesario para el prototipo.
- *Lo que hizo Claude Code:* consultó unas 60 páginas (Prefectura de Loja, GAD de Catamayo, Celica, Macará y Paltas, Diario Crónica, Orígenes Ecuador, tesis UNL 2025 sobre Olmedo, Patrimonio Alimentario, El Comercio, entre otras). Generó 20 documentos Word y un índice en `documentos titulacion/recetas investigadas/` (carpeta local, no se publica). Cada documento trae ficha para el prototipo, ingredientes con clave para el recomendador, pasos con temporizadores, variantes, vacíos por confirmar, fuentes APA 7 y el bloque de datos para `data/recetas.json`. Los datos están en `herramientas/fichas_recetas_datos.py` y el generador en `herramientas/generar_fichas_recetas.py`.
- *Resultado:* 12 recetas con cantidades y pasos, 7 con pasos pero sin cantidades publicadas, 1 sin fuente (Guineos fritos con huevo). Ninguna se marcó como validada: todas quedan «En revisión».
- *Pendientes:* que la autora revise los documentos y decida si se cargan al prototipo; entrevistas para completar cantidades (madre olla, chanfaina, molloco, yuca cuadrada, longaniza, hornado) y para el plato sin fuente. Varias recetas base son de cantones vecinos, no del cantón asignado (ver cada documento).

### 2026-12-04 (carga de las recetas investigadas en el prototipo)
- *Lo que pidió la autora:* cargar en el prototipo las recetas investigadas en la web.
- *Lo que hizo Claude Code:* cargó 19 recetas en `data/recetas.json` con `herramientas/cargar_recetas_investigadas.py`: descripción, historia, porciones, tiempo, dificultad, ingredientes con medidas y sustitutos, pasos con tiempos, consejos, acompañamientos, alérgenos y fuentes APA. Todas quedan con estado «en revisión»; se retiró el aviso «Contenido de ejemplo» porque ya no es contenido inventado, sino tomado de fuentes citadas. Guineos fritos con huevo sigue como contenido de ejemplo (no tiene fuente).
- La ficha de receta (`receta.html`) ahora muestra la descripción, porciones, tiempo y dificultad, las medidas en forma legible («2 tazas de agua»), los sustitutos, los tiempos de cada paso, los consejos y la historia. En inglés, los pasos se muestran en español con un aviso, hasta revisar la traducción.
- Cambio en el esquema (aditivo): cada ingrediente puede llevar un campo opcional «detalle» con la descripción de la fuente («ajo machacado»), y se añadió «acompanamientos». El nombre de cada ingrediente queda fijo por clave para el recomendador.
- *Verificación:* verificador de datos sin errores; auditorías de estructura y contraste sin fallos (contraste mínimo 5,18:1); probado a 375 px en español e inglés.
- *Pendientes:* publicar en GitHub Pages cuando la autora lo apruebe; traducir y revisar pasos en inglés; completar cantidades en entrevistas; validación con portadores del saber.

### 2026-12-04 (recomendador de recetas, etapa 3)
- *Lo que pidió la autora:* construir el recomendador.
- *Lo que hizo Claude Code:* recomendador basado en contenido en el navegador (`recomendador.html`, `assets/js/recomendar.js` para el cálculo y `assets/js/recomendador.js` para la pantalla). La persona marca ingredientes (con buscador y la opción «Tengo lo básico de cocina») y, si quiere, cantón, ocasión, tiempo y nivel. Puntaje = 0,75 × cobertura de ingredientes (un sustituto vale 0,6) + 0,15 si coincide el cantón + 0,10 si coincide la ocasión; tiempo y nivel descartan; muestra las 3 mejores, o las más cercanas si ninguna llega a 0,3. Cada resultado explica cuántos ingredientes tiene, qué le falta, qué puede reemplazar y si coincide cantón u ocasión. Preferencias guardadas solo en el dispositivo. Sección «¿Cómo funciona?» que aclara que no es IA generativa (fase 2).
- *Decisión confirmada por la autora (4-dic):* la casilla «Tengo lo básico de cocina» (sal, agua, aceite, ajo, cebollas, comino, pimienta, achiote), marcada por defecto, para no obligar a marcar la despensa; sube el puntaje de todas las recetas por igual.
- *Verificación:* 7 pruebas del cálculo (`herramientas/probar-recomendador.js`, en el navegador porque no hay Node.js) sin fallas; auditorías de estructura y contraste sin fallos en claro y oscuro; 360 px sin desborde; foco al título de resultados y anuncio para lectores de pantalla; español e inglés.
- *Pendientes:* los sustitutos cargados en las recetas aún no tienen clave, así que todavía no suman puntaje (sí se ven en la ficha); «Guineos fritos con huevo» no participa hasta tener ingredientes. Recetas similares en la ficha y asistente guiado: siguientes pasos.

- Tamal lojano: se comparó la versión de la autora con la cargada; ingredientes, cantidades y pasos ya coincidían (el sitio muestra el «detalle» de cada ingrediente, con su misma redacción). Único cambio: vuelve a marcarse «Contenido de ejemplo». La fuente Vizhco y Sacta (2022), que no venía en su versión, se quitó por decisión de la autora (4-dic).

- Fuentes en la ficha (decisión de la autora, 4-dic): en pantalla cada fuente se muestra solo como «Autor (año)»; los acompañamientos y consejos se muestran sin las citas entre paréntesis. La referencia APA completa sigue guardada en `data/recetas.json` para el informe. Aplica a las 20 recetas.
- Repe lojano: se comparó la versión de la autora con la cargada; ya coincidía. Único cambio: vuelve a marcarse «Contenido de ejemplo». Nueva herramienta `herramientas/cargar-receta.py` para cargar las próximas recetas de la autora (muestra qué cambia antes de guardar y conserva el nombre común de cada ingrediente).
- A pedido de la autora (4-dic), también los sustitutos y la historia se muestran sin citas entre paréntesis; las citas quedan solo en la sección «Fuente» (Autor, año) y completas en los datos.
- Gallina cuyada: la versión de la autora ya coincidía con la cargada. Cambios: vuelve a marcarse «Contenido de ejemplo» y se quitó la fuente Lima Campoverde (2017), que no venía en su versión, por decisión de la autora (4-dic).
- Fritada lojana: la versión de la autora ya coincidía con la cargada. Único cambio: vuelve a marcarse «Contenido de ejemplo» (4-dic).
- Madre olla: la versión de la autora ya coincidía con la cargada (los ingredientes se muestran con su misma redacción). Único cambio: vuelve a marcarse «Contenido de ejemplo» (4-dic). `cargar-receta.py` ahora conserva también el nombre de los ingredientes que solo aparecen en la receta que se carga.

### 2026-12-07 (presentación de las recetas)
- *Lo que pidió la autora:* que todas las recetas muestren la etiqueta «Receta» y quitar todo lo que hable de revisión o falta de validación, para que el prototipo se vea más armado y usable.
- *Lo que hizo Claude Code:* las tarjetas y la ficha muestran ahora una sola etiqueta, «Receta» («Recipe» en inglés); se quitaron las insignias «En revisión» y «Contenido de ejemplo», el aviso «Esta ficha es una vista de ejemplo…», la línea «Estado: en revisión. Aún sin validación de un portador del saber.» y el aviso «Prototipo en construcción…» de la portada y el catálogo. La sección «Fuente y validación» se llama ahora «Fuente». Si en el futuro una receta se marca como validada, se mostrará además «Validada: quién».
- Los datos no cambian: `validacion` y `contenido_ejemplo` siguen guardados en `data/recetas.json` para el informe; solo cambia lo que se ve. Se mantienen los rótulos de establecimientos ficticios.
- Molloco: la versión de la autora ya coincidía con la cargada; se guardó tal cual.
- *Verificación:* verificador de datos sin errores; auditorías de estructura y contraste sin fallos (mínimo 5,18:1); sin errores en la consola; 20 tarjetas con la etiqueta «Receta».
- Página «Acerca» (a pedido de la autora): se quitó la frase de que las recetas son de ejemplo hasta su validación (ahora: «cada receta muestra sus fuentes y los establecimientos de ejemplo están rotulados como ficticios») y «El prototipo está en construcción» y «la validación» de la nota final. El recomendador ya no figura «en construcción», porque está terminado; se describe con sus criterios reales.
- Sango con huevo frito: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Ceviche de carne: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).

- Sección «Fuente» (decisión de la autora, 7-dic): se quitó de la ficha de todas las recetas. Las referencias APA completas siguen guardadas en `data/recetas.json` para el informe. Se ajustaron los textos que prometían fuentes visibles: portada («con su origen y su preparación paso a paso»), descripción de la página y «Acerca» («las recetas se basan en fuentes documentadas»).
- Tamal de guineo: la versión de la autora ya coincidía con la cargada; se guardó tal cual.
- Yuca con salsa de maní: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Humitas de maíz: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Longaniza: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Seco de gallina criolla: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Cuy asado con papas: la versión de la autora ya coincidía con la cargada. Se quitó de los datos la fuente La Hora (s. f.), que no venía en su versión, por decisión de la autora (7-dic).
- Hornado de gallina criolla: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Chivo al hueco: la versión de la autora ya coincidía con la cargada; se guardó tal cual (7-dic).
- Guineos fritos con huevo: la autora entregó la receta (2 porciones, 5 ingredientes, 4 pasos) y se cargó con su redacción; los rangos («de 3 a 4» guineos, «de 2 a 3» huevos) se muestran tal cual, y lo opcional (cebolla, tomate o queso fresco) va en «Se acompaña con». La descripción y los alérgenos se derivaron de su texto. Sin fuente publicada, tiempo ni dificultad. Ya participa en el recomendador. La autora indicó que cecina, chanfaina y yuca cuadrada ya estaban cargadas (7-dic).

### 2026-12-07 (recomendador: ideas para cocinar en casa)
- *Lo que pidió la autora:* incluir más ingredientes y platos caseros que no están entre las 20 recetas (seco de pollo, fideos con pollo…), para que el recomendador sirva para cocinar con lo que se tiene en casa.
- *Decisiones de la autora:* los platos nuevos salen de recetas publicadas en la web (no se inventan) y se muestran en un bloque aparte, debajo de las recetas tradicionales de Loja.
- *Lo que hizo Claude Code:* buscó 20 platos caseros con receta publicada: 16 de Orígenes Ecuador (8 de Loja), 2 de El Comercio y 2 de El Diario. Preparó la lista para revisión (`documentos titulacion/ideas-para-cocinar-en-casa.md`, local). La autora aprobó 17; quedaron fuera el encocado de cangrejo (ingredientes poco comunes en casa) y la menestra de lenteja y el aguado de pollo (El Diario declara que esos artículos se redactaron con apoyo de IA).
- Datos en `data/ideas.json` (generado por `herramientas/ideas_datos.py`): cada ingrediente conserva el texto de la fuente y usa la misma clave que las 20 recetas; los pasos se resumen fielmente; cada idea guarda autor, lugar, medio, enlace y referencia APA.
- Recomendador: la lista de ingredientes pasa de 63 a 82 (70 visibles con «Tengo lo básico»). Debajo de las recetas aparece «Otras ideas con lo que tiene en casa»: hasta 3 ideas con al menos 30 % de coincidencia, calculada solo por ingredientes, con lo que falta, ingredientes y preparación desplegables y el crédito con enlace a la fuente. Se quitó el aviso «Contenido en proceso de validación» de los resultados.
- *Verificación:* ejemplo con pollo, fideo, papa, tomate, pimiento y cilantro: seco de pollo 91 %, sopa de pollo con fideo o arroz 82 %, estofado de pollo 80 %. 7 pruebas del cálculo sin fallas; auditorías de estructura y contraste sin fallos; 375 px sin desborde; español e inglés; sin errores en la consola.

### 2026-12-07 (inicio: sin «Próximamente»)
- *Lo que pidió la autora:* quitar la etiqueta «Próximamente» del recomendador en la página de inicio, porque ya funciona.
- Se eliminó la etiqueta de `index.html` y el texto `insignia.proximamente` en español e inglés.
- El botón del recomendador en el inicio pasa de «Saber más» a «Usar el recomendador» («Use the recommender»).

### 2026-12-10 (fichas: sin «cantidad por confirmar»)
- *Lo que pidió la autora:* quitar de todas las recetas el texto «cantidad por confirmar».
- Cuando la fuente no da la medida, la ficha muestra solo el nombre del ingrediente (en español e inglés). No se inventaron cantidades; los datos de `recetas.json` no cambian.

### 2026-12-11 (fichas: siguiente receta y dónde probar)
- *Lo que pidió la autora:* (1) un enlace «Siguiente receta» junto a «Volver al catálogo», para seguir navegando sin volver al catálogo; (2) lugares reales para «Dónde probar este plato», con sus enlaces.
- *Siguiente receta:* sigue el orden del catálogo (la última vuelve a la primera); funciona en español e inglés.
- *Dónde probar:* se cargaron 9 locales indicados por la autora: Mama Lola y Salón Lolita (repe, gallina cuyada); El Tamal Lojano, Café Indera y Emporio Lojano (tamal lojano; Emporio también guineos fritos con huevo); Picantería Carmita (fritada); Cecinas Mary y Cecinas La Y (cecina); Doña Panchita (chivo al hueco). Los enlaces son los que dio la autora (sitios web, Facebook de El Tamal Lojano, Instagram @emporiolojano); se comprobó que responden. Café Indera, Picantería Carmita, Cecinas Mary, Cecinas La Y y Doña Panchita no tienen sitio o red verificable en la web, así que se muestran solo con nombre y dirección; no se inventó ningún enlace.
- Los 3 locales ficticios de ejemplo ya no aparecen en las fichas; siguen guardados en `data/establecimientos.json` por si se necesitan. El validador ahora acepta locales reales (`ficticio: false`) y revisa sus enlaces.
- *Verificación:* datos correctos; auditorías de estructura y contraste sin fallos; 375 px sin desborde.

### 2026-12-11 (diseño: paleta más viva)
- *Lo que pidió la autora:* colores más claros, vivos y llamativos que representen la gastronomía lojana (en el celular se veía en tonos marrones apagados, porque el teléfono usa modo oscuro).
- *Paleta nueva:* rojo ají/achiote `#C4321A` (títulos, botones y portada), amarillo maíz `#FFC21A` (acentos y botones), verde hoja de achira `#1E7B3C` (cantones y etiquetas) y fondo crema maíz `#FFF3D6`. En modo oscuro: fondo vino de mora `#2A1018`, naranja `#FFB04D`, verde claro `#8BE28F` y maíz.
- Cambios visibles: portada en degradado rojo ají; franja roja-amarilla-verde bajo la cabecera; mapa y cantones con colores vivos (maíz, verde, coral y durazno); recuadro del recomendador con borde amarillo; tarjetas de cantón con borde verde.
- *Verificación:* `herramientas/contraste.py` (valores actualizados) y las auditorías de contraste y estructura cumplen WCAG 2.2 AA en modo claro y oscuro, en las 5 páginas; 375 px sin desborde. No se tocaron fotos ni textos.

### 2026-12-11 (diseño: fondo más colorido)
- *Lo que pidió la autora:* un fondo más colorido.
- Modo claro: el fondo pasa de crema a amarillo maíz `#FFE9A0` (rojo y verde de los textos algo más profundos: `#B82D16` y `#18703A`, para que se lean bien). Modo oscuro: de marrón a vino de mora más saturado `#3A0F2A`, con tarjetas `#54183B`.
- Contrastes y auditorías sin fallos en las 5 páginas, en modo claro y oscuro.

### 2026-12-11 (diseño: paleta «Loja» verde, dorado y crema)
- *Lo que pidió la autora:* aplicar la paleta y el diseño de referencia (verde bosque, amarillo dorado, crema y terracota), sin tocar textos, funciones, rutas ni fotos.
- *Colores:* verde bosque `#063D25` y esmeralda `#116B3A` (encabezado en degradado, mapa y pie), amarillo dorado `#FFBF24` / `#FFD86A` (botones, menú activo, idioma), crema `#FFF4DF` y marfil `#FFFAF0` (fondos y tarjetas), marrón cacao `#48200F` (textos) y terracota `#A84C29` (cantón del mapa).
- *Diseño:* encabezado verde con menú crema y botón activo dorado; portada crema con título verde bosque y botones dorado y de contorno; zona verde de ancho completo con el mapa y las tarjetas de cantones en crema; el mapa usa dorado oscuro, verde, terracota y marrón con nombres en blanco, y el cantón elegido se resalta con borde dorado grueso (en el filtro, además, con una marca ✓). Pie verde con filete dorado.
- *Modo oscuro:* se retiró; el sitio usa una sola paleta en todos los teléfonos y computadoras (el verde y el crema ya dan el contraste), así se ve igual que en el diseño.
- Se recolorearon la silueta de Loja del logotipo (ahora dorada, para verse sobre el verde) y la ilustración decorativa de la portada; las fotos de las recetas no se tocaron.
- *Verificación:* `herramientas/contraste.py` (todas las combinaciones cumplen WCAG 2.2 AA, mínimo medido 6,04:1 en las 5 páginas); auditorías de estructura y contraste sin fallos; 375 px sin desborde.

### 2026-12-18 (diseño: fondo blanco en el mapa)
- *Lo que pidió la autora:* cambiar solo el fondo del mapa a blanco o negro para que los cantones resalten mejor.
- *Cambio:* el panel del mapa pasa a blanco (`--mapa-panel: #FFFFFF`) con borde dorado; los textos de su interior van en cacao, el enlace de OpenStreetMap en verde esmeralda, y el resalte del cantón elegido en cacao (foco con teclado en azul). El resto de la zona verde no cambia.
- *Verificación:* `herramientas/contraste.py` cumple WCAG 2.2 AA; revisado a 375 px.

### 2026-12-18 (página «Acerca»: metodología, fuentes, licencia e IA)
- *Lo que pidió la autora:* reemplazar el aviso «La metodología, las fuentes, la licencia y el uso de inteligencia artificial se detallarán… en una próxima etapa».
- *Cambio:* el aviso se quitó y se agregaron cuatro secciones en `acerca.html` (español e inglés en `data/i18n`): Metodología (etapas, recomendador basado en contenido, validación con grupo focal y prueba de usabilidad), Fuentes (tipos de documentos públicos, enlaces de los locales y OpenStreetMap), Licencia (CC BY-NC-SA 4.0, con enlace al texto) y Uso de inteligencia artificial (el recomendador no usa IA; el sitio se programó con apoyo de Claude, bajo revisión de la autora; la fase 2 prevé IA generativa).
- *Pendiente de confirmar por la autora:* que la declaración de IA describa bien su uso en textos y traducciones.

### 2026-12-18 (página «Acerca»: se quita la frase de la fase 2)
- *Lo que pidió la autora:* eliminar «La fase 2 prevé un asistente con inteligencia artificial generativa, que se declarará aquí cuando exista.» de la sección de uso de IA (español e inglés).
