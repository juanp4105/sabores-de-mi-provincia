// Página del recomendador (recomendador.html). El cálculo está en recomendar.js.
// Las preferencias se guardan solo en este dispositivo para precargar el formulario.
// Los textos de esta página viven aquí (español e inglés) para no depender de otros archivos en edición.

import { h } from './dom.js';
import { idiomaActual, enIdioma } from './i18n.js';
import { cargarRecetas, cargarCantones } from './datos.js';
import { recomendar, vocabulario, BASICOS, PESOS } from './recomendar.js';
import { leer, guardar } from './preferencias.js';

const TEXTOS = {
  es: {
    titulo: 'Recomendador de recetas · Sabores de mi provincia',
    h1: 'Recomendador de recetas',
    intro: 'Marque lo que tiene en su cocina y, si quiere, el cantón, la ocasión, el tiempo y su nivel. Le sugerimos hasta tres recetas tradicionales de Loja y otras ideas caseras para cocinar con lo que tiene, y le explicamos por qué.',
    privacidad: 'Funciona en su propio navegador: no hay cuentas y sus respuestas se guardan solo en este dispositivo.',
    ingredientes: '¿Qué ingredientes tiene?',
    buscar: 'Buscar un ingrediente',
    basicos: 'Tengo lo básico de cocina (sal, agua, aceite, ajo, cebolla, comino, pimienta, achiote)',
    marcados: (n) => (n === 1 ? '1 ingrediente marcado' : `${n} ingredientes marcados`),
    ninguno: 'Ningún ingrediente coincide con la búsqueda.',
    limpiar: 'Desmarcar todos',
    opciones: 'Preferencias (opcionales)',
    canton: 'Cantón', ocasion: 'Ocasión', tiempo: 'Tiempo máximo', nivel: 'Nivel de dificultad máximo',
    cualquiera: 'Cualquiera',
    ocasiones: { desayuno: 'Desayuno', almuerzo: 'Almuerzo', merienda: 'Merienda', fiesta: 'Fiesta', domingo_familiar: 'Domingo en familia', festividad_religiosa: 'Festividad religiosa' },
    tiempos: { 30: 'Hasta 30 minutos', 60: 'Hasta 1 hora', 120: 'Hasta 2 horas' },
    niveles: { facil: 'Fácil', media: 'Media', dificil: 'Difícil' },
    boton: 'Recomendar recetas',
    resultados: 'Recetas sugeridas para usted',
    cercanas: 'Ninguna receta coincide lo suficiente. Estas son las que más se acercan:',
    vacio: 'Con estas condiciones no hay recetas. Pruebe a quitar el tiempo máximo o el nivel.',
    tieneN: (a, b) => `Tiene ${a} de ${b} ingredientes.`,
    reemplazo: (a, b) => `Puede reemplazar ${a} por ${b}.`,
    faltan: 'Le falta: ',
    nadaFalta: 'Tiene todos los ingredientes.',
    deCanton: (c) => `Es del cantón que eligió (${c}).`,
    deOcasion: (o) => `Es ideal para: ${o.toLowerCase()}.`,
    sinTiempo: 'El tiempo de preparación aún no está indicado.',
    coincidencia: (p) => `Coincidencia: ${p} %`,
    ver: 'Ver la receta',
    sinDatos: (n) => `${n === 1 ? '1 receta aún no participa' : `${n} recetas aún no participan`} en las recomendaciones porque todavía no tiene(n) sus ingredientes cargados.`,
    ideasTitulo: 'Otras ideas con lo que tiene en casa',
    ideasIntro: 'Platos caseros ecuatorianos publicados por otras personas. No forman parte de las recetas tradicionales de Loja.',
    ideasVer: 'Ver ingredientes y preparación',
    ideasIngr: 'Ingredientes', ideasPasos: 'Preparación', ideasAcomp: 'Se acompaña con: ',
    credito: (autor, lugar) => `Receta compartida por ${[autor, lugar].filter(Boolean).join(', ')} en `,
    creditoMedio: 'Receta publicada en ',
    abre: ' (se abre en otra página)',
    como: '¿Cómo funciona este recomendador?',
    comoTexto: [
      'Es un sistema de recomendación basado en contenido: compara lo que usted marca con los ingredientes y datos de cada receta del corpus. No usa inteligencia artificial generativa ni aprende de otras personas.',
      `Por cada receta calcula cuántos de sus ingredientes tiene usted (un ingrediente que puede reemplazar cuenta ${PESOS.sustituto * 100} %). Esa cobertura pesa ${PESOS.cobertura * 100} %; suma ${PESOS.canton * 100} puntos si la receta es del cantón elegido y ${PESOS.ocasion * 100} si es para la ocasión elegida.`,
      'Si fija un tiempo o un nivel, las recetas que lo superan se descartan. Se muestran las tres de mayor puntaje; si ninguna llega al 30 %, se lo dice y le muestra las más cercanas.',
      'Primero muestra las recetas tradicionales de esta plataforma. Debajo, con el mismo cálculo de ingredientes, sugiere otras ideas caseras publicadas en otras fuentes, siempre con el crédito a quien las compartió. Siempre explica por qué. El asistente conversacional con IA generativa forma parte de la fase 2 del proyecto.',
    ],
    anunciado: (n) => (n ? `${n} recetas sugeridas.` : 'No hay recetas sugeridas.'),
  },
  en: {
    titulo: 'Recipe recommender · Sabores de mi provincia',
    h1: 'Recipe recommender',
    intro: 'Tick what you have in your kitchen and, if you like, the canton, the occasion, the time and your level. We suggest up to three traditional Loja recipes and other home-cooking ideas for what you have, and explain why.',
    privacidad: 'It runs in your own browser: there are no accounts and your answers are saved only on this device.',
    ingredientes: 'Which ingredients do you have?',
    buscar: 'Search for an ingredient',
    basicos: 'I have kitchen basics (salt, water, oil, garlic, onion, cumin, pepper, annatto)',
    marcados: (n) => (n === 1 ? '1 ingredient ticked' : `${n} ingredients ticked`),
    ninguno: 'No ingredient matches the search.',
    limpiar: 'Untick all',
    opciones: 'Preferences (optional)',
    canton: 'Canton', ocasion: 'Occasion', tiempo: 'Maximum time', nivel: 'Maximum difficulty',
    cualquiera: 'Any',
    ocasiones: { desayuno: 'Breakfast', almuerzo: 'Lunch', merienda: 'Evening meal', fiesta: 'Celebration', domingo_familiar: 'Family Sunday', festividad_religiosa: 'Religious festivity' },
    tiempos: { 30: 'Up to 30 minutes', 60: 'Up to 1 hour', 120: 'Up to 2 hours' },
    niveles: { facil: 'Easy', media: 'Medium', dificil: 'Hard' },
    boton: 'Recommend recipes',
    resultados: 'Recipes suggested for you',
    cercanas: 'No recipe is a close enough match. These come closest:',
    vacio: 'No recipes meet these conditions. Try removing the maximum time or level.',
    tieneN: (a, b) => `You have ${a} of ${b} ingredients.`,
    reemplazo: (a, b) => `You can replace ${a} with ${b}.`,
    faltan: 'Missing: ',
    nadaFalta: 'You have every ingredient.',
    deCanton: (c) => `It is from the canton you chose (${c}).`,
    deOcasion: (o) => `Ideal for: ${o.toLowerCase()}.`,
    sinTiempo: 'Preparation time is not listed yet.',
    coincidencia: (p) => `Match: ${p}%`,
    ver: 'See the recipe',
    sinDatos: (n) => `${n === 1 ? '1 recipe does' : `${n} recipes do`} not take part in recommendations yet because the ingredients are not loaded.`,
    ideasTitulo: 'Other ideas with what you have at home',
    ideasIntro: 'Ecuadorian home dishes published by other people. They are not part of the traditional Loja recipes.',
    ideasVer: 'See ingredients and method',
    ideasIngr: 'Ingredients', ideasPasos: 'Method', ideasAcomp: 'Served with: ',
    credito: (autor, lugar) => `Recipe shared by ${[autor, lugar].filter(Boolean).join(', ')} on `,
    creditoMedio: 'Recipe published in ',
    abre: ' (opens another page)',
    como: 'How does this recommender work?',
    comoTexto: [
      'It is a content-based recommender: it compares what you tick with the ingredients and data of each recipe in the collection. It does not use generative AI and does not learn from other people.',
      `For each recipe it works out how many ingredients you have (an ingredient you can replace counts ${PESOS.sustituto * 100}%). That coverage weighs ${PESOS.cobertura * 100}%; it adds ${PESOS.canton * 100} points if the recipe is from the chosen canton and ${PESOS.ocasion * 100} if it suits the chosen occasion.`,
      'If you set a time or a level, recipes above it are left out. The three highest scores are shown; if none reaches 30%, it says so and shows the closest ones.',
      'It first shows the traditional recipes on this platform. Below, using the same ingredient calculation, it suggests other home-cooking ideas published elsewhere, always crediting whoever shared them. It always explains why. The conversational assistant with generative AI belongs to phase 2 of the project.',
    ],
    anunciado: (n) => (n ? `${n} recipes suggested.` : 'No recipes suggested.'),
  },
};
const tx = () => TEXTOS[idiomaActual()] || TEXTOS.es;

let recetas = [];
let ideas = [];
let cantones = [];
let vocab = [];
let pref = { ingredientes: [], basicos: true, canton: '', ocasion: '', tiempoMax: 0, nivel: '' };
let resultado = null; // se calcula al pulsar el botón
let resultadoIdeas = null;
let busqueda = '';

export async function iniciar() {
  try {
    [recetas, cantones] = await Promise.all([cargarRecetas(), cargarCantones()]);
  } catch (error) {
    console.error(error);
    document.getElementById('reco').replaceChildren(h('p', { class: 'estado estado--error' }, 'No se pudieron cargar las recetas.'));
    return;
  }
  try {
    const r = await fetch('data/ideas.json', { cache: 'no-cache' });
    if (r.ok) ideas = (await r.json()).ideas || [];
  } catch (error) { console.error(error); }
  vocab = vocabulario([...recetas, ...ideas]);
  try {
    const guardadas = JSON.parse(leer('recomendador', 'null'));
    if (guardadas) pref = { ...pref, ...guardadas };
  } catch { /* preferencias dañadas: se ignoran */ }
  pref.ingredientes = pref.ingredientes.filter((c) => vocab.some((v) => v.clave === c));
  renderizar();
}

const nombreIng = (clave) => {
  const v = vocab.find((x) => x.clave === clave);
  return v ? (enIdioma(v.nombre) || clave) : clave;
};

function campoSelect(id, etiqueta, valor, opciones) {
  const select = h('select', { id },
    h('option', { value: '' }, tx().cualquiera),
    ...Object.entries(opciones).map(([v, texto]) => h('option', { value: v, selected: String(valor) === v ? '' : null }, texto)));
  return h('div', { class: 'campo' }, h('label', { for: id }, etiqueta), select);
}

function listaIngredientes() {
  const t = tx();
  const filtro = busqueda.trim().toLowerCase();
  // Con «Tengo lo básico» marcado, esos ingredientes no se repiten en la lista.
  const visibles = vocab.filter((v) => !(pref.basicos && BASICOS.includes(v.clave))).filter((v) => !filtro
    || enIdioma(v.nombre).toLowerCase().includes(filtro) || v.nombre.es.toLowerCase().includes(filtro));
  if (!visibles.length) return h('p', { class: 'nota-suave' }, t.ninguno);
  return h('ul', { class: 'reco__ingredientes' }, visibles.map((v) => {
    const id = `ing-${v.clave}`;
    const caja = h('input', { type: 'checkbox', id, value: v.clave, checked: pref.ingredientes.includes(v.clave) ? '' : null });
    caja.addEventListener('change', () => {
      pref.ingredientes = caja.checked
        ? [...pref.ingredientes, v.clave]
        : pref.ingredientes.filter((c) => c !== v.clave);
      document.getElementById('reco-marcados').textContent = t.marcados(pref.ingredientes.length);
    });
    return h('li', {}, caja, h('label', { for: id }, enIdioma(v.nombre) || v.clave));
  }));
}

function explicacion(e) {
  const t = tx();
  const canton = cantones.find((c) => c.id === e.receta.canton);
  const puntos = [h('li', {}, t.tieneN(e.tiene.length, e.total))];
  e.reemplazos.forEach((r) => puntos.push(h('li', {}, t.reemplazo(nombreIng(r.clave), nombreIng(r.por)))));
  puntos.push(h('li', {}, e.faltan.length ? t.faltan + e.faltan.map(nombreIng).join(', ') + '.' : t.nadaFalta));
  if (e.mismoCanton) puntos.push(h('li', {}, t.deCanton(canton?.nombre || e.receta.canton)));
  if (e.mismaOcasion) puntos.push(h('li', {}, t.deOcasion(t.ocasiones[pref.ocasion])));
  if (pref.tiempoMax && !e.receta.tiempo_min) puntos.push(h('li', {}, t.sinTiempo));
  return h('ul', { class: 'reco__porque' }, puntos);
}

function tarjetaResultado(e) {
  const t = tx();
  const canton = cantones.find((c) => c.id === e.receta.canton);
  const enlace = `receta.html?id=${encodeURIComponent(e.receta.id)}`;
  return h('li', { class: 'reco__resultado' },
    e.receta.imagen?.src ? h('img', { src: e.receta.imagen.src, alt: '', loading: 'lazy', width: '1536', height: '1024' }) : null,
    h('div', { class: 'reco__cuerpo' },
      h('p', { class: 'tarjeta__canton' }, canton?.nombre || e.receta.canton),
      h('h3', { class: 'reco__nombre' }, h('a', { href: enlace }, enIdioma(e.receta.nombre))),
      h('p', { class: 'reco__puntaje' }, t.coincidencia(Math.round(Math.min(1, e.puntaje) * 100))),
      explicacion(e)));
}

function tarjetaIdea(e) {
  const t = tx();
  const idea = e.receta;
  const f = idea.fuente || {};
  const quien = f.autor || f.lugar ? t.credito(f.autor, f.lugar) : t.creditoMedio;
  const acomp = enIdioma(idea.acompanamientos);
  return h('li', { class: 'reco__resultado reco__idea' },
    h('div', { class: 'reco__cuerpo' },
      h('h4', { class: 'reco__nombre' }, enIdioma(idea.nombre)),
      h('p', { class: 'reco__puntaje' }, t.coincidencia(Math.round(e.cobertura * 100))),
      h('ul', { class: 'reco__porque' },
        h('li', {}, t.tieneN(e.tiene.length, e.total)),
        h('li', {}, e.faltan.length ? t.faltan + e.faltan.map(nombreIng).join(', ') + '.' : t.nadaFalta)),
      h('details', { class: 'reco__detalle' },
        h('summary', {}, t.ideasVer),
        h('h5', {}, t.ideasIngr),
        h('ul', {}, idea.ingredientes.map((i) => h('li', {}, i.texto.es))),
        h('h5', {}, t.ideasPasos),
        h('ol', {}, idea.pasos.map((p) => h('li', {}, p.es))),
        acomp ? h('p', {}, h('strong', {}, t.ideasAcomp), acomp) : null,
        h('p', { class: 'nota-suave' }, quien,
          h('a', { href: f.url, target: '_blank', rel: 'noopener' }, f.medio, h('span', { class: 'solo-lectores' }, t.abre)), '.'))));
}

function bloqueIdeas() {
  if (!resultadoIdeas || !resultadoIdeas.recomendaciones.length) return null;
  const t = tx();
  return h('section', { class: 'reco__ideas', 'aria-labelledby': 'reco-ideas' },
    h('h3', { id: 'reco-ideas' }, t.ideasTitulo),
    h('p', { class: 'nota-suave' }, t.ideasIntro),
    h('ul', { class: 'reco__resultados' }, resultadoIdeas.recomendaciones.map(tarjetaIdea)));
}

function bloqueResultados() {
  if (!resultado) return null;
  const t = tx();
  const lista = resultado.recomendaciones.length ? resultado.recomendaciones : resultado.cercanas;
  return h('section', { class: 'reco__salida', 'aria-labelledby': 'reco-res' },
    h('h2', { id: 'reco-res', tabindex: '-1' }, t.resultados),
    (!resultado.recomendaciones.length && lista.length > 0) ? h('p', {}, t.cercanas) : null,
    lista.length
      ? h('ul', { class: 'reco__resultados' }, lista.map(tarjetaResultado))
      : h('p', {}, t.vacio),
    resultado.sinDatos.length > 0 ? h('p', { class: 'nota-suave' }, t.sinDatos(resultado.sinDatos.length)) : null,
    bloqueIdeas());
}

export function renderizar() {
  const t = tx();
  document.title = t.titulo;
  const raiz = document.getElementById('reco');

  const buscador = h('input', { type: 'search', id: 'reco-buscar', value: busqueda, autocomplete: 'off' });
  const contenedorLista = h('div', { id: 'reco-lista' }, listaIngredientes());
  buscador.addEventListener('input', () => {
    busqueda = buscador.value;
    contenedorLista.replaceChildren(listaIngredientes());
  });

  const basicos = h('input', { type: 'checkbox', id: 'reco-basicos', checked: pref.basicos ? '' : null });
  basicos.addEventListener('change', () => {
    pref.basicos = basicos.checked;
    contenedorLista.replaceChildren(listaIngredientes());
  });

  const limpiar = h('button', { type: 'button', class: 'boton boton--secundario' }, t.limpiar);
  limpiar.addEventListener('click', () => {
    pref.ingredientes = [];
    contenedorLista.replaceChildren(listaIngredientes());
    document.getElementById('reco-marcados').textContent = t.marcados(0);
  });

  const formulario = h('form', { class: 'reco__form' },
    h('fieldset', { class: 'reco__grupo' },
      h('legend', {}, t.ingredientes),
      h('div', { class: 'campo campo--check' }, basicos, h('label', { for: 'reco-basicos' }, t.basicos)),
      h('div', { class: 'campo' }, h('label', { for: 'reco-buscar' }, t.buscar), buscador),
      contenedorLista,
      h('div', { class: 'reco__acciones-lista' },
        h('p', { id: 'reco-marcados', class: 'nota-suave', 'aria-live': 'polite' }, t.marcados(pref.ingredientes.length)),
        limpiar)),
    h('fieldset', { class: 'reco__grupo reco__opciones' },
      h('legend', {}, t.opciones),
      campoSelect('reco-canton', t.canton, pref.canton, Object.fromEntries(cantones.map((c) => [c.id, c.nombre]))),
      campoSelect('reco-ocasion', t.ocasion, pref.ocasion, t.ocasiones),
      campoSelect('reco-tiempo', t.tiempo, pref.tiempoMax || '', t.tiempos),
      campoSelect('reco-nivel', t.nivel, pref.nivel, t.niveles)),
    h('button', { type: 'submit', class: 'boton boton--primario' }, t.boton));

  formulario.addEventListener('submit', (ev) => {
    ev.preventDefault();
    pref.canton = formulario.querySelector('#reco-canton').value;
    pref.ocasion = formulario.querySelector('#reco-ocasion').value;
    pref.tiempoMax = Number(formulario.querySelector('#reco-tiempo').value) || 0;
    pref.nivel = formulario.querySelector('#reco-nivel').value;
    guardar('recomendador', JSON.stringify(pref));
    resultado = recomendar(recetas, pref);
    // Las ideas no tienen cantón, ocasión, tiempo ni nivel: se comparan solo por ingredientes.
    resultadoIdeas = recomendar(ideas, { ingredientes: pref.ingredientes, basicos: pref.basicos }, 3);
    const salida = bloqueResultados();
    document.getElementById('reco-salida').replaceChildren(salida);
    document.getElementById('reco-res')?.focus();
    const zona = document.getElementById('anuncios');
    if (zona) zona.textContent = t.anunciado((resultado.recomendaciones.length || resultado.cercanas.length) + (resultadoIdeas?.recomendaciones.length || 0));
  });

  raiz.replaceChildren(
    h('h1', {}, t.h1),
    h('p', { class: 'reco__intro' }, t.intro),
    h('p', { class: 'nota-suave' }, t.privacidad),
    formulario,
    h('div', { id: 'reco-salida' }, bloqueResultados()),
    h('details', { class: 'reco__como' },
      h('summary', {}, t.como),
      ...t.comoTexto.map((p) => h('p', {}, p))));
}

